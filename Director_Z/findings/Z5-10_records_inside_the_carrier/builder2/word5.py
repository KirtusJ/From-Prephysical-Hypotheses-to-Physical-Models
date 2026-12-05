#!/usr/bin/env python3
"""word5.py RESULT.json -- the explicit 3-bit word W5 (t=5; after tick 1: bit1 ^= [a=-1]; after tick 2: bit2 ^= [a=-1];
after tick 3: bit3 ^= [a=-1 and x != -1]), start (0,+1), simulated by operators on walker+register.
PREDICATES (fixed first): W1 the tag is NOT injective on histories to each end vertex (number of joint end states
< 32; report it and the class sizes).  W2 exact (integers): for every end site and every visit-count difference d,
the sum of sign products over merged pairs is 0 (so weights = count for all V by Theorem 7).  W3 exact: at V=0 and
V=pi x/4 the operator-simulated position weights *32 equal the count.  W4 100 random real V (seed 20261113,
uniform [-pi,pi] per site): worst |weight - count| reported (float; no threshold)."""
import sys, json, math, cmath, random, itertools
from build2 import histories, path, sign, zpow, zmul, zadd, znorm
out = open(sys.argv[1], 'x'); t = 5
def write(s, x, a, c):
    if s == 1 and a == -1: c ^= 1
    if s == 2 and a == -1: c ^= 2
    if s == 3 and a == -1 and x != -1: c ^= 4
    return c
def sim(mode, V=None):
    st = {(0, 1, 0): (1, 0, 0, 0) if mode != 'f' else 1 + 0j}
    for s in range(1, t + 1):
        new = {}
        for (x, a, c), z in st.items():
            if mode == 'lin': z = zmul(z, zpow(-x))
            if mode == 'f': z = z * cmath.exp(-1j * V[x]) / math.sqrt(2)
            for b in (1, -1):
                neg = (a == -1 and b == -1)
                zz = (-z if mode == 'f' else tuple(-q for q in z)) if neg else z
                k = (x + b, b, write(s, x + b, b, c))
                new[k] = (new.get(k, 0) + zz) if mode == 'f' else zadd(new.get(k, (0, 0, 0, 0)), zz)
        st = new
    return st
cnt = {}
for h in histories(t): cnt[sum(h)] = cnt.get(sum(h), 0) + 1
classes = {}
for h in histories(t):
    xs = path(h); c = 0
    for s in range(1, 4): c = write(s, xs[s], h[s - 1], c)
    classes.setdefault((xs[-1], h[-1], c), []).append(h)
coef = {}
for key, L in classes.items():
    for h1, h2 in itertools.combinations(L, 2):
        n = {}
        for x in path(h1)[:-1]: n[x] = n.get(x, 0) + 1
        for x in path(h2)[:-1]: n[x] = n.get(x, 0) - 1
        d = tuple(sorted((x, v) for x, v in n.items() if v)); dm = tuple(sorted((x, -v) for x, v in n.items() if v))
        k = (key[0], key[1], max(d, dm)); coef[k] = coef.get(k, 0) + sign(h1) * sign(h2)
W3 = True
for mode in ('zero', 'lin'):
    w = {}
    for (x, a, c), z in sim(mode).items():
        n = znorm(z); o = w.get(x, (0, 0)); w[x] = (o[0] + n[0], o[1] + n[1])
    W3 = W3 and all(w[x] == (cnt[x], 0) for x in cnt)
rng = random.Random(20261113); worst = 0.0
for _ in range(100):
    V = {x: rng.uniform(-math.pi, math.pi) for x in range(-t, t + 1)}
    w = {}
    for (x, a, c), z in sim('f', V).items(): w[x] = w.get(x, 0) + abs(z) ** 2
    worst = max(worst, max(abs(w[x] - cnt[x] / 32) for x in cnt))
res = {"argv": sys.argv, "W1": len(classes) < 32, "joint_end_states": len(classes), "sim_states": len(sim('zero')),
       "nontrivial_classes": [[k, v] for k, v in classes.items() if len(v) > 1],
       "W2": all(v == 0 for v in coef.values()), "W2_coefficients_per_vertex": [[list(k[:2]), list(k[2]), v] for k, v in coef.items()],
       "W3": W3, "W4_worst": worst}
print(json.dumps(res)); json.dump(res, out, indent=1, sort_keys=True); out.close()
