#!/usr/bin/env python3
"""check_t5.py RESULT.json -- independent check of the t=5 counterexample from result_b.json (Q1).
PREDICATES (fixed first): C1 the partition read from result_b.json is realizable: an explicit word is built
(one bit per functional in a basis of the annihilator of K) and its classes, obtained by operator simulation of
walker+register, are exactly: the listed merged pairs' closure, all other histories alone.  C2 for 20 random real
potentials (seed 20261113, V(x) uniform in [-pi,pi]) the simulated position weights differ from the count by
the reported worst absolute value (float, no threshold; reported).  C3 the tag is not injective (classes < 32).
C4 at V=0 (exact integers) the position weights*32 equal the count."""
import sys, json, random, math, cmath, itertools
from build2 import setup, rank_f2
R = json.load(open('result_b.json')); out = open(sys.argv[1], 'x')
ex = R["Q1"]["per_t"]["5"]["examples"][0]; t = 5
H, P, S, E, NV, idx = setup(t); hi = {h: i for i, h in enumerate(H)}
vs = [E[hi[tuple(a)]] ^ E[hi[tuple(b)]] for a, b, _ in ex]
rk, kb = rank_f2(vs); N = len(idx)
ann = []
for j in range(N):
    if j in kb: continue
    L = 1 << j
    for hb in sorted(kb):
        if bin(L & kb[hb]).count("1") % 2: L ^= 1 << hb
    ann.append(L)
assert all(bin(L & v).count("1") % 2 == 0 for L in ann for v in vs) and rank_f2(list(ann))[0] == N - rk
def sim(V, exact=False):
    st = {(0, 1, 0): 1}
    for s in range(1, t + 1):
        new = {}
        for (x, a, c), z in st.items():
            if not exact: z = z * cmath.exp(-1j * V[x]) / math.sqrt(2)
            for b in (1, -1):
                zz = -z if (a == -1 and b == -1) else z
                c2 = c; vi = idx[(s, x + b, b)]
                for bi, L in enumerate(ann):
                    if (L >> vi) & 1: c2 ^= 1 << bi
                new[(x + b, b, c2)] = new.get((x + b, b, c2), 0) + zz
        st = new
    return st
cnt = {}
for xs in P: cnt[xs[-1]] = cnt.get(xs[-1], 0) + 1
st0 = sim(None, True); w0 = {}
for (x, a, c), z in st0.items(): w0[x] = w0.get(x, 0) + z * z
# classes by tag from the word itself
tagcl = {}
for i, h in enumerate(H):
    c = 0
    for bi, L in enumerate(ann):
        if bin(L & E[i]).count("1") % 2: c |= 1 << bi
    tagcl.setdefault((P[i][-1], h[-1], c), []).append(h)
big = sorted(sorted(v) for v in tagcl.values() if len(v) > 1)
listed = set()
for a, b, _ in ex: listed.add(tuple(a)); listed.add(tuple(b))
rng = random.Random(20261113); worst = 0.0
for _ in range(20):
    V = {x: rng.uniform(-math.pi, math.pi) for x in range(-t, t + 1)}
    st = sim(V); w = {}
    for (x, a, c), z in st.items(): w[x] = w.get(x, 0) + abs(z) ** 2
    worst = max(worst, max(abs(w[x] - cnt[x] / 32) for x in cnt))
res = {"argv": sys.argv, "merged_pairs_with_signproduct": ex, "dim_K": rk, "bits": len(ann),
       "nontrivial_classes": big, "C1": set(h for v in big for h in v) == listed,
       "C2_worst_abs_diff": worst, "C3_classes": len(tagcl), "C3": len(tagcl) < 32, "C4": w0 == cnt,
       "weights_V0_times_32": {str(k): w0[k] for k in sorted(w0)}}
print(json.dumps(res, indent=1)); json.dump(res, out, indent=1, sort_keys=True); out.close()
