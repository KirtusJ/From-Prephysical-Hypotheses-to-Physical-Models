"""Z6-01, Computation E: direct check of two explicit merge patterns returned by the solver (kept counterexamples).

Usage: python3 check_pattern.py <new result.json>     (refuses to overwrite)

A PATTERN is a list M of enclosed sets. It is REALIZED by a register iff no enclosed set outside M lies in span(M)
(then L = span(M) is the kernel of a flux map, Theorem "Registers are fluxes" (b) of paper B5, and the register merges
exactly the pairs whose enclosed set is in M). Own enumeration from the definitions; no solver.

Patterns (plaquettes (s, y)):
 P9  (t = 9), ten sets, from runs/z3check_t9_position_run1.
 P10 (t = 10), three sets, from runs/z3check_t10_vertex_run1.

Predicates, fixed before the first run.
G1  P9 is realized: span(P9) meets the enclosed sets of t = 9 in exactly P9. Reported: dim span, merged pairs.
G2  P9 satisfies every position key at t = 9 (binomial position law at every potential).
G3  P9 violates at least one vertex key at t = 9 (so: position-binomial, not vertex-binomial). Count reported.
G4  P9 contains a nonempty subset of Z+ (three are expected: listed).
G5  P10 is realized at t = 10, satisfies every vertex key (hence every position key, checked too), and contains a
    nonempty subset of Z+ (listed).
G6  Control: the paper's five-step pattern {{(3,0)}} is realized at t = 5, satisfies every vertex and position key and
    merges exactly 4 pairs; the pattern {{(1,0)}} at t = 5 violates some position key.
"""
import sys, os, json
from itertools import combinations
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
P9 = [[(4,-1),(6,-1)],[(4,1),(6,1)],[(2,-1),(3,-2),(4,-1),(7,-2)],[(2,-1),(3,-2),(6,-1),(7,-2)],[(2,-1),(4,-1),(5,0),(7,0)],
      [(2,1),(4,1),(5,0),(7,0)],[(2,-1),(5,0),(6,-1),(7,0)],[(2,1),(5,0),(6,1),(7,0)],[(2,1),(3,2),(4,1),(7,2)],[(2,1),(3,2),(6,1),(7,2)]]
P10 = [[(4,1),(5,2),(8,1)],[(3,2),(4,1),(5,0),(7,0),(8,1)],[(1,0),(6,1),(7,0),(7,2),(8,1)]]
def world(t):
    hs = []
    for n in range(1 << t):
        a = [1 if (n >> i) & 1 else -1 for i in range(t)]; x = [0]
        for s in a: x.append(x[-1] + s)
        prev = 1; N = 0
        for s in a:
            N += (prev == -1 and s == -1); prev = s
        vis = [0] * (2 * t + 1)
        for s in range(t): vis[x[s] + t] += 1
        hs.append((x, a[-1], -1 if N % 2 else 1, tuple(vis)))
    grp = {}
    for h in hs: grp.setdefault((h[0][t], h[1]), []).append(h)
    pairs = []
    for v, g in grp.items():
        for p, q in combinations(g, 2):
            e = frozenset((s, y) for s in range(1, t - 1) for y in range(min(p[0][s], q[0][s]) + 1, max(p[0][s], q[0][s]), 2))
            d = tuple(u - w for u, w in zip(p[3], q[3])); dn = tuple(-u for u in d)
            pairs.append((v, min(d, dn), e, p[2] * q[2]))
    return pairs
def check(t, pattern):
    pairs = world(t); M = {frozenset(e) for e in pattern}; ENC = {p[2] for p in pairs}
    span = {frozenset()}
    for e in M: span |= {s ^ e for s in span}
    realized = all(e in ENC for e in M) and (span & ENC) - {frozenset()} == M and frozenset() not in ENC | set() or ((span & ENC) - {frozenset()} == M)
    import math
    kv, kp = {}, {}
    nm = 0
    for v, d, e, sg in pairs:
        if e in M:
            nm += 1
            kv[(v, d)] = kv.get((v, d), 0) + sg; kp[(v[0], d)] = kp.get((v[0], d), 0) + sg
    Z = [(s, 1 + (s % 2)) for s in range(2, t - 1)]
    zsub = [sorted(e) for e in M if e <= set(Z)]
    return {"all sets are enclosed sets": all(e in ENC for e in M), "span meets enclosed sets exactly in the pattern": (span & ENC) - {frozenset()} == M,
            "empty set is an enclosed set": frozenset() in ENC, "dim span": int(math.log2(len(span))), "merged pairs": nm, "pairs": len(pairs),
            "vertex keys touched": len(kv), "vertex keys nonzero": sum(1 for c in kv.values() if c), "position keys touched": len(kp),
            "position keys nonzero": sum(1 for c in kp.values() if c), "subsets of Z+ in the pattern": [[list(p) for p in e] for e in zsub]}
a = check(9, P9); b = check(10, P10); c = check(5, [[(3, 0)]]); c2 = check(5, [[(1, 0)]])
real = lambda r: r["all sets are enclosed sets"] and r["span meets enclosed sets exactly in the pattern"]
R = {"G1": {"result": "PASS" if real(a) else "FAIL"}, "G2": {"result": "PASS" if a["position keys nonzero"] == 0 else "FAIL"},
     "G3": {"result": "PASS" if a["vertex keys nonzero"] > 0 else "FAIL"}, "G4": {"result": "PASS" if len(a["subsets of Z+ in the pattern"]) > 0 else "FAIL"},
     "G5": {"result": "PASS" if real(b) and b["vertex keys nonzero"] == 0 and b["position keys nonzero"] == 0 and len(b["subsets of Z+ in the pattern"]) > 0 else "FAIL"},
     "G6": {"result": "PASS" if real(c) and c["vertex keys nonzero"] == 0 and c["position keys nonzero"] == 0 and c["merged pairs"] == 4 and c2["position keys nonzero"] > 0 else "FAIL"},
     "P9": a, "P10": b, "control W5": c, "control (1,0)": c2}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R, sort_keys=True))
