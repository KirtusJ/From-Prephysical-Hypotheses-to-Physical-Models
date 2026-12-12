"""Own brute force (no import of walklib for the definitions): keys of the law at horizon t, compared with walklib.build;
then exhaustive enumeration of ALL flux maps of width <= 2 (all ordered pairs of row functionals r1, r2 in F_2^P) against
the brute-force keys.  Usage: python3 brute.py <new out.json>.  Predicates fixed before the run:
B1 (t in 5,6,7; both laws) set of nonzero keys, every coefficient, and the set of enclosed sets equal build()'s; no enclosed set is empty.
B2 (t in 5,6; both laws) least rank among passing maps of rank <= 2 (or none), over 2^(2|P|) row pairs, exact integers."""
import sys, os, json
from itertools import product, combinations
import numpy as np
import walklib
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite")
def brute(t, mode):
    P = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s) if (y - (s - 1)) % 2 == 0]
    info = []
    for h in product((1, -1), repeat=t):
        xs = [0]
        for a in h: xs.append(xs[-1] + a)
        aa = [1] + list(h); N = sum(1 for s in range(1, t + 1) if aa[s - 1] == -1 and aa[s] == -1)
        n = [0] * (2 * t + 1)
        for s in range(0, t): n[xs[s] + t] += 1
        info.append((h, xs, (-1) ** N, n))
    keys = {}; regs = set(); npairs = 0
    for (h, xs, sg, n), (h2, xs2, sg2, n2) in combinations(info, 2):
        if xs[t] != xs2[t] or h[-1] != h2[-1]: continue
        npairs += 1
        E = frozenset((s, y) for (s, y) in P if min(xs[s], xs2[s]) < y < max(xs[s], xs2[s]))
        regs.add(E)
        d = tuple(u - v for u, v in zip(n, n2)); dn = tuple(-u for u in d)
        lab = (xs[t], h[-1]) if mode == "vertex" else xs[t]
        k = (lab, frozenset((d, dn))); kd = keys.setdefault(k, {}); kd[E] = kd.get(E, 0) + sg * sg2
    return P, keys, regs, npairs
R = {"B1": [], "B2": []}
for t in (5, 6, 7):
    for mode in ("vertex", "position"):
        P, keys, regs, npairs = brute(t, mode)
        W = walklib.build(t, mode); pl = W["plaq"]
        fs = lambda e: frozenset(pl[i] for i in range(len(pl)) if e >> i & 1)
        wk = {}
        for name, kd in zip(W["keynames"], W["keys"]):
            wk[(name[0], frozenset((name[1], tuple(-u for u in name[1]))))] = {fs(e): c for e, c in kd.items()}
        mine = {k: {E: c for E, c in kd.items() if c != 0} for k, kd in keys.items()}
        ok = (set(mine) == set(wk)) and all(mine[k] == wk[k] for k in mine) and {fs(e) for e in W["regions"]} == regs and frozenset() not in regs and sorted(P) == sorted(pl) and npairs == W["pairs"]
        R["B1"].append({"t": t, "law": mode, "result": "PASS" if ok else "FAIL", "pairs": npairs, "keys": len(mine), "keys with all coefficients zero": sum(1 for k in mine if not mine[k]),
                        "nonzero (key, enclosed set) coefficients compared": sum(len(v) for v in mine.values()), "enclosed sets": len(regs), "plaquettes": len(P),
                        "keys with d = 0": sum(1 for k in mine if all(u == 0 for u in next(iter(k[1]))))})
        if t <= 6:
            nP = len(P); N = 1 << nP; idx = {p: i for i, p in enumerate(P)}
            ar = np.arange(N, dtype=np.int64); par = np.zeros(N, dtype=np.int64)
            for i in range(nP): par ^= (ar >> i) & 1
            Z = {E: (par[ar & sum(1 << idx[p] for p in E)] == 0).astype(np.int64) for E in regs}
            bad = np.zeros((N, N), dtype=bool)
            for k, kd in mine.items():
                if not kd: continue
                Es = list(kd); Zk = np.stack([Z[E] for E in Es]); c = np.array([kd[E] for E in Es], dtype=np.int64)
                bad |= ((Zk * c[:, None]).T @ Zk) != 0
            r1, r2 = np.meshgrid(ar, ar, indexing="ij"); rank = np.where((r1 == 0) & (r2 == 0), 0, np.where((r1 == 0) | (r2 == 0) | (r1 == r2), 1, 2))
            cnt = {str(r): [int(((~bad) & (rank == r)).sum()), int((rank == r).sum())] for r in (0, 1, 2)}
            least = next((r for r in (0, 1, 2) if cnt[str(r)][0] > 0), None)
            R["B2"].append({"t": t, "law": mode, "row pairs enumerated": N * N, "passing row pairs / row pairs, by rank": cnt, "least passing rank <= 2 (None: every passing register has width >= 3)": least})
import z3
R["zero element"] = {"z3.simplify(BitVecVal(0,4) == 0)": str(z3.simplify(z3.BitVecVal(0, 4) == 0))}
with open(out, "x") as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
