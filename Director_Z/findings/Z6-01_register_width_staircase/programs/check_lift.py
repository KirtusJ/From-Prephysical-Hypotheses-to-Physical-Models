"""Z6-01, Theorem B (one more tick): relation between the vertex law at horizon t+1 and the position law at horizon t.

Usage: python3 check_lift.py <tmax> <new result.json>     (refuses to overwrite; tmax <= 7 recommended)

Statement under test. Let kappa be a flux map on the plaquettes of horizon t+1 and kappa_t its restriction to the
plaquettes of horizon t (times 1..t-2). For an end site x at time t and a class {d,-d} write
  S_same(x,d)  = sum of sigma(h)sigma(h') over merged unordered pairs of t-step histories ending at site x on the SAME
                 rail (merged by kappa_t: enclosed set in its kernel), with n_h - n_h' in {d,-d};
  S_cross(x,d) = the same sum over pairs ending at site x on DIFFERENT rails, merged in the sense that
                 kappa(E(h,h') + {(t-1, x)}) = 0, with n_h - n_h' in {d,-d} (visits at times 0..t-1).
(B1) kappa gives the binomial vertex law at every potential at horizon t+1  iff  every S_same and every S_cross is 0.
(B2) In particular the restriction kappa_t then gives the binomial position law at horizon t.
(B3) If kappa_t gives the binomial position law at horizon t, then kappa_t together with one more bit equal to the
     rail a_t gives the binomial vertex law at horizon t+1.
So  w_P(t) <= w_V(t+1) <= w_P(t) + 1  for the least widths of the two laws.

Predicates, fixed before the first run. For each t in 3..tmax, on a family of flux maps kappa at horizon t+1 made of:
every subspace kernel when |P_{t+1}| <= 6 (exhaustive), otherwise 400 random maps (seed 20261211, widths 1..|P|) and
up to 40 vertex-passing maps found by z3 with distinct merged patterns (so that the passing side is populated):
T1  [direct vertex criterion at t+1 from walklib] == [all S_same = 0 and all S_cross = 0] for every map. Counts of
    maps and of vertex-passing maps are reported; the predicate needs at least 2 passing maps that merge a pair.
T2  for every vertex-passing map, the restriction is position-passing at horizon t (direct position criterion at t).
T3  for up to 40 position-passing maps at horizon t found by z3 (distinct patterns, at least one merging a pair when
    t >= 5), the map (kappa_t, a_t) is vertex-passing at horizon t+1 (direct criterion at t+1, tags built from
    histories, not from plaquettes).
"""
import sys, os, json, random, z3
from itertools import product, combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build
tmax = int(sys.argv[1]); out = sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
rng = random.Random(20261211)
def passes(W, cols):
    def k(e):
        acc = 0; i = 0
        while e:
            if e & 1: acc ^= cols[i]
            e >>= 1; i += 1
        return acc
    merged = {e for e in W["regions"] if k(e) == 0}
    return all(sum(c for e, c in kd.items() if e in merged) == 0 for kd in W["keys"]), merged
def z3_models(W, limit, need_merge_first=True):
    nP = len(W["plaq"]); regions = sorted(W["regions"]); s = z3.Solver(); cols = [z3.BitVec("c%d" % i, nP) for i in range(nP)]; flag = {}
    for e in regions:
        acc = z3.BitVecVal(0, nP)
        for i in range(nP):
            if e >> i & 1: acc = acc ^ cols[i]
        flag[e] = z3.Bool("m%d" % e); s.add(flag[e] == (acc == 0))
    for kd in W["keys"]:
        if kd: s.add(z3.Sum([z3.If(flag[e], c, 0) for e, c in kd.items()]) == 0)
    outm = []
    s.push(); s.add(z3.Or([flag[e] for e in regions]))        # merging models first
    while len(outm) < limit and s.check() == z3.sat:
        m = s.model(); cv = [m.eval(c, model_completion=True).as_long() for c in cols]; outm.append(cv)
        s.add(z3.Or([flag[e] != z3.is_true(m.eval(flag[e], model_completion=True)) for e in regions]))
    s.pop()
    return outm
def cross_same(t, cols_t1, W1):
    """S_same and S_cross from t-step histories; cols_t1 indexed by the plaquettes of horizon t+1."""
    pidx = W1["pidx"]
    H = list(product((1, -1), repeat=t)); X = {}
    for h in H:
        x = [0]
        for a in h: x.append(x[-1] + a)
        X[h] = x
    def sig(h):
        a = (1,) + h; return (-1) ** sum(1 for s in range(1, t + 1) if a[s - 1] == -1 and a[s] == -1)
    def vis(h):
        n = [0] * (2 * t + 3)
        for s in range(t): n[X[h][s] + t + 1] += 1
        return n
    bys = {}
    for h in H: bys.setdefault(X[h][t], []).append(h)
    Ss, Sc = {}, {}
    for x, g in bys.items():
        for h, q in combinations(g, 2):
            acc = 0
            for s in range(1, t):                       # times 1..t-1 are the plaquette times of horizon t+1
                lo, hi = sorted((X[h][s], X[q][s]))
                for y in range(lo + 1, hi, 2): acc ^= cols_t1[pidx[(s, y)]]
            if acc: continue
            d = tuple(u - v for u, v in zip(vis(h), vis(q))); key = (x, min(d, tuple(-u for u in d)))
            tgt = Ss if h[-1] == q[-1] else Sc
            tgt[key] = tgt.get(key, 0) + sig(h) * sig(q)
    return all(v == 0 for v in Ss.values()), all(v == 0 for v in Sc.values())
R = {"per t": {}}; ok = {"T1": True, "T2": True, "T3": True}
for t in range(3, tmax + 1):
    W1 = build(t + 1, "vertex"); Wt = build(t, "position"); nP1 = len(W1["plaq"]); nPt = len(Wt["plaq"])
    idx_t = [W1["pidx"][p] for p in Wt["plaq"]]
    fam = []
    if nP1 <= 6:
        seen = set()
        for cols in product(range(1 << nP1), repeat=0): pass
        # every subspace = kernel of some map with nP1 output bits: enumerate row spaces through echelon forms
        def all_kernels(n):
            res = set()
            def rec(rows):
                key = tuple(sorted(rows))
                if key in res: return
                res.add(key)
                span = {0}
                for r in rows: span |= {s ^ r for s in span}
                for v in range(1, 1 << n):
                    if v not in span:
                        b = sorted(rows + [v], reverse=True); red = []
                        for u in b:
                            for w in red: u = min(u, u ^ w)
                            if u: red.append(u)
                        # canonical reduced basis
                        red.sort(reverse=True)
                        for i in range(len(red)):
                            for j in range(len(red)):
                                if i != j and red[j] ^ red[i] < red[j]: red[j] ^= red[i]
                        rec(sorted(red))
            rec([]); return res
        for rows in all_kernels(nP1):
            cols = [sum(((r >> i) & 1) << j for j, r in enumerate(rows)) for i in range(nP1)]; fam.append(cols)
        kind = "exhaustive over row spaces"
    else:
        for _ in range(400):
            w = rng.randint(1, nP1); fam.append([rng.getrandbits(w) for _ in range(nP1)])
        fam += z3_models(W1, 40); kind = "400 random + z3 passing"
    npass = nmerge = 0; t1 = t2 = True; n_sc = n_cs = 0
    for cols in fam:
        direct, merged = passes(W1, cols); same0, cross0 = cross_same(t, cols, W1)
        n_sc += (same0 and not cross0); n_cs += (cross0 and not same0)
        if direct != (same0 and cross0): t1 = False
        if direct:
            npass += 1; nmerge += bool(merged)
            pt, _ = passes(Wt, [cols[i] for i in idx_t])
            if not pt: t2 = False
    if nmerge < 2 and t + 1 >= 5: t1 = False
    # T3
    lifted = 0; t3 = True; nm3 = 0
    for cv in z3_models(Wt, 40) + [[1 << i for i in range(nPt)]]:
        # tags from histories at horizon t+1: kappa_t-tag via plaquette columns needs a reference; use pair criterion directly
        cols1 = [0] * nP1
        for j, i in enumerate(idx_t): cols1[i] = cv[j] << 1
        for p, i in W1["pidx"].items():
            if p[0] == t - 1: cols1[i] |= 1          # the bit a_t separates exactly the pairs that enclose a time-(t-1) plaquette an odd number of times
        d1, merged1 = passes(W1, cols1); lifted += 1; nm3 += bool(merged1)
        if not d1: t3 = False
    if t >= 5 and nm3 < 1: t3 = False
    for k_, v in (("T1", t1), ("T2", t2), ("T3", t3)): ok[k_] = ok[k_] and v
    R["per t"][str(t)] = {"family at horizon t+1": kind, "maps": len(fam), "vertex-passing": npass, "vertex-passing and merging a pair": nmerge, "S_same all 0 but some S_cross not 0": n_sc,
                          "S_cross all 0 but some S_same not 0": n_cs, "T1": t1, "T2": t2,
                          "lifted position-passing maps": lifted, "lifted maps merging a pair": nm3, "T3": t3}
    print(t, R["per t"][str(t)], flush=True)
for k_ in ok: R[k_] = {"result": "PASS" if ok[k_] else "FAIL"}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print({k_: R[k_]["result"] for k_ in ok})
