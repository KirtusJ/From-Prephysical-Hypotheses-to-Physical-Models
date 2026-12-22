"""P5f (fixed before run): uniform-k reading of Prop 5. Class: cycles C_L with a Z3 gain
on the edge opposite x (nu=0, all complex). At length k, A=B=C_L with L>2k+2: every walk of
length k from x has trivial gain (check by enumeration). C = triangle C_3 at k>=9 (all gains
present, from P5e). Build psi+- with each -1 coefficient realised as (w + w^2) on C walks to
the same record (literal walk triples, no abstract negatives). Predicate: (a) all A-gains
trivial; (b) q(psi+;T1xT2)==q(psi-;T1xT2) for all events T1,T2 of A among 400 random subsets
of walks; (c) entangled T separates. Expected TRUE for k in {10,12,14}: then for an all-complex
product-closed class (i) fails at every even k, so 'sufficiently large k' must be per triple."""
import numpy as np, os, sys, json, itertools
OUT = sys.argv[1]
if os.path.exists(OUT): sys.exit("refusing to overwrite")
rng = np.random.default_rng(7); w = np.exp(2j*np.pi/3); res = {}
def walks(L, k):
    e = L//2; out = [(0, 0)]
    def g(a, b):
        return 1 if (a, b) == (e, (e+1) % L) else 2 if (a, b) == ((e+1) % L, e) else 0
    W = [((0,), 0)]
    for _ in range(k):
        W = [(p+(u,), (gg+g(p[-1], u)) % 3) for p, gg in W for u in ((p[-1]+1) % L, (p[-1]-1) % L)]
    return [(p[-1], gg) for p, gg in W]
for k in (10, 12, 14):
    L = 2*k+3; WA = walks(L, k); WC = walks(3, k)
    ends = sorted({v for v, _ in WA}); y0, y1 = ends[0], ends[1]
    idx = {v: i for i, v in enumerate(ends)}; m = len(ends)
    allA_trivial = all(g == 0 for _, g in WA)
    cends = sorted({v for v, _ in WC}); c0, c1 = cends[0], cends[1]
    have = {(v, g) for v, g in WC}
    gC = lambda v: [g for vv, g in WC if vv == v]
    base0, base1 = gC(c0)[0], gC(c1)[0]  # fixed walks w_y used in q
    def cvec(v, g):  # C-space vector of one C walk (records cends, d=1)
        x = np.zeros(len(cends), complex); x[cends.index(v)] = w**g; return x
    f = {c0: cvec(c0, base0), c1: cvec(c1, base1)}
    def av(v):
        x = np.zeros(m); x[idx[v]] = 1; return x
    def neg(cv, v, base):  # -1 * walk at v realised by two C walks with gains base+1, base+2
        assert (v, (base+1) % 3) in have and (v, (base+2) % 3) in have
        return cvec(v, (base+1) % 3) + cvec(v, (base+2) % 3)
    psi = {}
    for s in (1, -1):
        t00 = np.kron(np.kron(av(y0), av(y0)), f[c0])
        t11 = np.kron(np.kron(av(y1), av(y1)), f[c0] if s == 1 else neg(None, c0, base0))
        t01 = np.kron(np.kron(av(y0), av(y1)), f[c1])
        t10 = np.kron(np.kron(av(y1), av(y0)), neg(None, c1, base1) if s == 1 else f[c1])
        psi[s] = t00 + t11 + t01 + t10
    def q(ps, t):
        M = ps.reshape(m*m, -1)
        return sum(abs(np.vdot(t, M @ fy.conj()))**2 for fy in f.values())
    md = 0.0; sc = 0.0
    for _ in range(400):
        T1 = np.zeros(m); T2 = np.zeros(m)
        for v, _ in WA:
            T1[idx[v]] += rng.integers(2); T2[idx[v]] += rng.integers(2)
        t = np.kron(T1, T2); a_, b_ = q(psi[1], t), q(psi[-1], t); md = max(md, abs(a_-b_)); sc = max(sc, a_)
    T = np.kron(av(y0), av(y0)) + np.kron(av(y1), av(y1))
    res[k] = {"L": L, "allA_trivial": allA_trivial, "max_dq_product": md, "rel": md/sc, "scale": sc, "q+T": q(psi[1], T), "q-T": q(psi[-1], T)}
res["P5f"] = all(r["allA_trivial"] and r["rel"] < 1e-12 and r["q+T"] > 1e-8 and r["q-T"] < 1e-8 for r in res.values())
open(OUT, "x").write(json.dumps(res, indent=1, default=str)); print(json.dumps(res, default=str))
