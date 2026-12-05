#!/usr/bin/env python3
"""build2b.py RESULT.json -- follow-up to build2.py (imports its helpers). Exact integers. Mode 'x'. No randomness
(seed 20261113 recorded, unused).
PREDICATES (fixed before the first run):
Q1  converse (i) in a wider family: t=3..6, every subspace K spanned by 1, 2 or 3 differences e_h+e_h' of pairs
    with a common end vertex (no prefilter): IF the induced partition (h~h' iff e_h+e_h' in K) has
    (tagged - count) position weights vanishing coefficientwise THEN it is injective.  K != 0 is never injective,
    so Q1 holds iff no K qualifies.  Report number of K examined and number qualifying.
Q2  converse (ii), exhaustive over all 2^22 realizable 1-bit tag functions at t=6: IF (square - tagged) position
    weights vanish coefficientwise THEN the tag is constant on the histories to each end vertex.
    Report number qualifying (expected 2^12 = functions of the end vertex) and violations.
"""
import sys, json, itertools
import numpy as np
from build2 import setup, pairs, rank_f2
def main():
    out = open(sys.argv[1], 'x'); R = {"argv": sys.argv, "seed_unused": 20261113}
    q1 = {}
    for t in range(3, 7):
        H, P, S, E, NV, idx = setup(t); PR = pairs(t, H, P, S, NV)
        bydiff = {}
        for p in PR: bydiff.setdefault(E[p[0]] ^ E[p[1]], []).append(p)
        D = sorted(bydiff)
        contrib = {}
        for v in D:
            c = {}
            for q in bydiff[v]: c[(q[2], q[4])] = c.get((q[2], q[4]), 0) + q[5]
            contrib[v] = c
        seen = set(); qual = 0; ex = []
        for r in (1, 2, 3):
            for combo in itertools.combinations(D, r):
                span = {0}
                for v in combo: span |= {s ^ v for s in span}
                if len(span) != 1 << r: continue
                K = frozenset(span)
                if K in seen: continue
                seen.add(K)
                coef = {}
                for v in K:
                    c = contrib.get(v)
                    if c:
                        for k, val in c.items(): coef[k] = coef.get(k, 0) + val
                if all(val == 0 for val in coef.values()):
                    qual += 1
                    if len(ex) < 3: ex.append([[H[q[0]], H[q[1]], q[5]] for v in K for q in bydiff.get(v, [])])
        q1[t] = {"distinct_pair_differences": len(D), "subspaces_examined": len(seen), "qualifying(=violations)": qual, "examples": ex}
        print("Q1 t", t, {k: v for k, v in q1[t].items() if k != "examples"}); sys.stdout.flush()
    R["Q1"] = {"holds": all(v["qualifying(=violations)"] == 0 for v in q1.values()), "per_t": q1}
    t = 6
    H, P, S, E, NV, idx = setup(t); PR = pairs(t, H, P, S, NV)
    cols = []
    for j in range(len(idx)):
        c = 0
        for i, e in enumerate(E):
            if (e >> j) & 1: c |= 1 << i
        cols.append(c)
    r, basis = rank_f2(cols)
    F = np.zeros(1, dtype=np.uint64)
    for v in basis.values(): F = np.concatenate([F, F ^ np.uint64(v)])
    groups = {}
    for p in PR: groups.setdefault((p[2], p[4]), []).append(p)
    zero = np.ones(len(F), dtype=bool); const = np.ones(len(F), dtype=bool)
    one = np.uint64(1)
    for key, L in groups.items():
        acc = np.zeros(len(F), dtype=np.int16)
        for (i, j, x, a, d, sp) in L:
            sep = (((F >> np.uint64(i)) ^ (F >> np.uint64(j))) & one).astype(np.int16)
            acc += sp * sep
            const &= (sep == 0)
        zero &= (acc == 0)
    R["Q2"] = {"t": 6, "rank": r, "functions": int(len(F)), "qualifying": int(zero.sum()),
               "constant_on_end_vertices": int(const.sum()), "violations": int((zero & ~const).sum()),
               "holds": int((zero & ~const).sum()) == 0}
    print("Q2", R["Q2"])
    json.dump(R, out, indent=1, sort_keys=True); out.close()
main()
