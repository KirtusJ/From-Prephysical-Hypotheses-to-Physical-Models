"""Z6-01, Theorem C (subspace bound, proved by the builder): search for and verify a certificate.

Usage: python3 subspace_bound.py <t> <pattern.json> <target> <node cap> <new result.json>   (refuses to overwrite)
  pattern.json: list of enclosed sets (lists of [s, y]), or a z3shatter result file (its merged sets), or the word
  P9 for the ten-set nine-step pattern of check_pattern.py.

Theorem C(ii): let M be the merged enclosed sets of a register, U the unmerged ones, V = span(M). If A is a subspace of
F_2^P every nonzero element of which lies in U + V, then the register has width >= dim A.
The program works in the quotient F_2^P / V (elements reduced by an echelon basis of V), where the condition is that
every nonzero element of A is the class of an unmerged enclosed set. Depth-first search over bases in canonical order
with the counting prune |candidates| >= 2^target - 2^(current dim); it stops at the first subspace of dimension
<target>, or reports that none exists if the search completes under the node cap, or reports NOT COMPLETED.

Predicates, fixed before the first run.
S0  Control at t = 5 with M = {{(3,0)}}: a certificate of dimension 2 exists and none of dimension 3 (least width 2).
S1  The pattern is closed (span(M) meets the enclosed sets exactly in M) at horizon t.
S2  A certificate of dimension <target> is found, and it verifies by the definition WITHOUT the quotient: for each of
    the 2^target - 1 nonzero combinations a of its basis there is v in V with a + v an unmerged enclosed set (all of V
    is enumerated), and the basis is independent modulo V. (FAIL if the search completes without one, or is cut off;
    which of the two is reported.)
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walklib import build
def echelon(vs):
    b = []
    for v in vs:
        for u in b: v = min(v, v ^ u)
        if v: b.append(v); b.sort(reverse=True)
    return b
def red(v, b):
    for u in b: v = min(v, v ^ u)
    return v
def find(t, mode, pattern, target, cap):
    W = build(t, mode); pidx = W["pidx"]; regions = W["regions"]
    M = {sum(1 << pidx[tuple(p)] for p in e) for e in pattern}
    bV = echelon(sorted(M)); V = {0}
    for u in bV: V |= {x ^ u for x in V}
    closed = all(e in regions for e in M) and {x for x in V if x in regions} == M
    U = regions - M; Ub = {red(u, bV) for u in U}
    if 0 in Ub: return {"closed": closed, "error": "an unmerged set reduces to 0"}
    cand0 = sorted(Ub); nodes = [0]; found = [None]; cut = [False]
    def rec(basis, S, C):
        if found[0] is not None or cut[0]: return
        if len(basis) == target: found[0] = list(basis); return
        if len(C) < (1 << target) - (1 << len(basis)): return
        for i, c in enumerate(C):
            nodes[0] += 1
            if nodes[0] > cap: cut[0] = True; return
            new = [s ^ c for s in S]            # includes c itself (s = 0); all must be classes of unmerged sets
            if any(x not in Ub for x in new): continue
            S2 = S + new; s2 = set(S2)
            C2 = [x for x in C[i + 1:] if x not in s2 and all((x ^ n) in Ub for n in new)]
            rec(basis + [c], S2, C2)
            if found[0] is not None or cut[0]: return
    rec([], [0], cand0)
    info = {"closed": closed, "dim V": len(bV), "plaquettes": len(W["plaq"]), "unmerged enclosed sets": len(U), "classes of unmerged sets": len(Ub),
            "nodes": nodes[0], "search": "found" if found[0] else ("NOT COMPLETED (cap)" if cut[0] else "complete: none of this dimension")}
    if found[0]:
        basis = found[0]; ok = len(echelon(bV + basis)) == len(bV) + len(basis)
        for m in range(1, 1 << len(basis)):
            a = 0
            for j in range(len(basis)):
                if m >> j & 1: a ^= basis[j]
            if not any((a ^ v) in U for v in V): ok = False; break
        info["verified by the definition"] = ok
        info["basis (as plaquette sets)"] = [[list(W["plaq"][i]) for i in range(len(W["plaq"])) if b >> i & 1] for b in basis]
    return info
if __name__ == "__main__":
    t = int(sys.argv[1]); pf = sys.argv[2]; target = int(sys.argv[3]); cap = int(sys.argv[4]); out = sys.argv[5]
    if os.path.exists(out): sys.exit("refuse to overwrite " + out)
    if pf == "P9":
        P = [[(4,-1),(6,-1)],[(4,1),(6,1)],[(2,-1),(3,-2),(4,-1),(7,-2)],[(2,-1),(3,-2),(6,-1),(7,-2)],[(2,-1),(4,-1),(5,0),(7,0)],
             [(2,1),(4,1),(5,0),(7,0)],[(2,-1),(5,0),(6,-1),(7,0)],[(2,1),(5,0),(6,1),(7,0)],[(2,1),(3,2),(4,1),(7,2)],[(2,1),(3,2),(6,1),(7,2)]]
    else:
        P = json.load(open(pf))
        if isinstance(P, dict): P = P["F2"]["value"]["merged sets"]
    c2 = find(5, "vertex", [[(3, 0)]], 2, 10**6); c3 = find(5, "vertex", [[(3, 0)]], 3, 10**6)
    q = find(t, "vertex", P, target, cap)     # enclosed sets do not depend on the law
    R = {"S0": {"result": "PASS" if c2["search"] == "found" and c2["verified by the definition"] and c3["search"].startswith("complete") else "FAIL", "value": {"dim 2": c2["search"], "dim 3": c3["search"]}},
         "S1": {"result": "PASS" if q.get("closed") else "FAIL"},
         "S2": {"result": "PASS" if q.get("search") == "found" and q.get("verified by the definition") else "FAIL", "value": q},
         "report": {"t": t, "pattern": pf, "target": target, "cap": cap, "conclusion": ("every register with exactly this merged pattern has width >= %d" % target) if q.get("search") == "found" and q.get("verified by the definition") else "none"}}
    with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
    print(json.dumps(R)[:1400])
