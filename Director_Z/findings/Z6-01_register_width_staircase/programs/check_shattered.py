"""Z6-01, Computation A': which sets of plaquettes are shattered.

Usage: python3 check_shattered.py <tmax> <new result.json>     (refuses to overwrite; tmax <= 10 recommended)

Definitions (paper B5 conventions; own enumeration, no shared code). A set X of plaquettes is SHATTERED at horizon t if
every nonempty subset of X is the enclosed set of some pair of histories with a common end vertex. Two plaquettes
(s, y), (s', y') with s < s' are COMPATIBLE if  s' = s + 1 and |y' - y| = 1,  or  s' >= s + 2 and |y' - y| <= s' - s - 2.
(Plaquettes at the same time are not compatible.)

Predicates, fixed before the first run. For every t in 3..tmax:
S1  The shattered sets, found by brute force from the list of enclosed sets (level by level; a set is kept iff every
    nonempty subset is an enclosed set), are exactly the sets of pairwise compatible plaquettes (found separately by
    the rule). Counts by size are reported.
S2  The largest shattered sets have t-2 plaquettes and are exactly Z = {(s, [s even])} and its mirror image
    {(s, -[s even])}, 1 <= s <= t-2 (one set when t = 3).
S3  For t >= 5, Z+ = {(s, 1 + [s odd]) : 2 <= s <= t-2} is shattered; the number of shattered sets of size t-3 is reported.
S4  Control: the two-plaquette set {(2,-1), (2,1)} (same time) is not shattered although each plaquette is an enclosed
    set (t >= 4); and {(1,0), (3,2)} is not shattered (t >= 5) although each plaquette is an enclosed set.
"""
import sys, os, json
from itertools import combinations
tmax = int(sys.argv[1]); out = sys.argv[2]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
def enclosed_sets(t):
    hs = []
    for n in range(1 << t):
        x = [0]
        for i in range(t): x.append(x[-1] + (1 if (n >> i) & 1 else -1))
        hs.append((x, (n >> (t - 1)) & 1))
    grp = {}
    for x, a in hs: grp.setdefault((x[t], a), []).append(x)
    E = set()
    for g in grp.values():
        for p, q in combinations(g, 2):
            e = []
            for s in range(1, t - 1):
                lo, hi = (p[s], q[s]) if p[s] < q[s] else (q[s], p[s])
                e.extend((s, y) for y in range(lo + 1, hi, 2))
            E.add(frozenset(e))
    return E
def compatible(p, q):
    (s, y), (s2, y2) = sorted((p, q))
    if s2 == s: return False
    if s2 == s + 1: return abs(y2 - y) == 1
    return abs(y2 - y) <= s2 - s - 2
R = {"per t": {}}; ok = {"S1": True, "S2": True, "S3": True, "S4": True}
for t in range(3, tmax + 1):
    E = enclosed_sets(t); P = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]
    # brute force, level by level
    level = [frozenset([p]) for p in P if frozenset([p]) in E]; brute = set(level)
    while level:
        nxt = set()
        for X in level:
            for p in P:
                if p in X or p < max(X): continue
                Y = X | {p}
                if Y in nxt: continue
                # all subsets containing p must be enclosed sets (subsets without p are covered by X being shattered)
                good = True; xs = sorted(X)
                for m in range(1 << len(xs)):
                    sub = frozenset([p] + [xs[i] for i in range(len(xs)) if m >> i & 1])
                    if sub not in E: good = False; break
                if good: nxt.add(Y)
        brute |= nxt; level = list(nxt)
    # by the rule
    rule = set(); level = [frozenset([p]) for p in P]; rule |= set(level)
    while level:
        nxt = set()
        for X in level:
            for p in P:
                if p in X or p < max(X): continue
                if all(compatible(p, q) for q in X): nxt.add(X | {p})
        rule |= nxt; level = list(nxt)
    s1 = brute == rule
    sizes = {}
    for X in brute: sizes[len(X)] = sizes.get(len(X), 0) + 1
    top = max(sizes); tops = {X for X in brute if len(X) == top}
    Z = frozenset((s, 1 if s % 2 == 0 else 0) for s in range(1, t - 1)); Zm = frozenset((s, -y) for s, y in Z)
    s2 = top == t - 2 and tops == {Z, Zm}
    Zp = frozenset((s, 1 + (s % 2)) for s in range(2, t - 1))
    s3 = (Zp in brute) if t >= 5 else True
    c = {}
    if t >= 4:
        a, b = frozenset([(2, -1)]), frozenset([(2, 1)]); c["same time"] = (a in E and b in E and (a | b) not in brute)
    if t >= 5:
        a, b = frozenset([(1, 0)]), frozenset([(3, 2)]); c["(1,0),(3,2)"] = (a in E and b in E and (a | b) not in brute)
    s4 = all(c.values())
    for k, v in (("S1", s1), ("S2", s2), ("S3", s3), ("S4", s4)): ok[k] = ok[k] and v
    R["per t"][str(t)] = {"enclosed sets (incl. empty if present)": len(E), "plaquettes": len(P), "shattered sets": len(brute), "by size": {str(k): sizes[k] for k in sorted(sizes)},
                          "S1": s1, "S2": s2, "S3": s3, "S4 controls": c, "brute minus rule": len(brute - rule), "rule minus brute": len(rule - brute)}
for k in ok: R[k] = {"result": "PASS" if ok[k] else "FAIL"}
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps(R, sort_keys=True))
