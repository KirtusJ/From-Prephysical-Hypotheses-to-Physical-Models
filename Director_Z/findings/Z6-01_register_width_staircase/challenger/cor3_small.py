"""Exploration of the HYPOTHESIS of Corollary 3 at small t, from the Setting's wording of the
Criterion only (the paper was not read). Usage: python3 cor3_small.py T OUTFILE
PREDICATES fixed before the run:
 C0 every subspace L of F_2^P is enumerated; count must equal the Gaussian-binomial total.
 C1 (vertex law) L passes iff for every end vertex v and every class {d,-d} (d=0 included) the sum of
    sigma(h)sigma(h') over unordered pairs of distinct histories ending at v with E(h,h') in L and
    n_h-n_h' in {d,-d} is 0.   sigma=(-1)^N, N=#{s in 1..t: a_{s-1}=a_s=-1}, a_0=+1;
    n_h = visits to each site at times 0..t-1.
 C2 (position law, MY READING: same pairs, i.e. still a common end vertex, keys pooled by end site x_t).
 Report per law: number of passing L, least codimension of a passing L (= least width, using Setting (b)),
 number of passing L containing a nonempty subset of Z+ (Cor 3 hypothesis is "this number is 0"),
 and the same for Z. Also: least codimension of a fully separating L (no realised E in L).
 H3 Cor 3 hypothesis holds at this t.   H4 least passing width == t-3.   H5 least separating width == t-2.
"""
import sys, os, itertools
t, OUT = int(sys.argv[1]), sys.argv[2]
if os.path.exists(OUT): sys.exit("refuse to overwrite")
out = open(OUT, "x")
def P(*a):
    s = " ".join(str(x) for x in a); print(s); out.write(s + "\n")
P("argv:", " ".join(sys.argv))
PL = [(s, y) for s in range(1, t - 1) for y in range(-(s - 1), s, 2)]; idx = {p: i for i, p in enumerate(PL)}; n = len(PL)
H = list(itertools.product((1, -1), repeat=t))
def info(a):
    x = [0]; N = 0; prev = 1
    for s in a:
        x.append(x[-1] + s); N += (prev == -1 and s == -1); prev = s
    nv = [0] * (2 * t + 1)
    for s in range(t): nv[x[s] + t] += 1
    return x, (-1) ** N, tuple(nv)
I = [info(a) for a in H]
coefV = {}; coefX = {}; R = set()
for i in range(len(H)):
    for j in range(i + 1, len(H)):
        xi, si, ni = I[i]; xj, sj, nj = I[j]
        if xi[t] != xj[t] or H[i][-1] != H[j][-1]: continue
        m = 0
        for s in range(1, t - 1):
            lo, hi = sorted((xi[s], xj[s]))
            for y in range(lo + 1, hi, 2): m |= 1 << idx[(s, y)]
        d = tuple(a - b for a, b in zip(ni, nj)); d = max(d, tuple(-z for z in d)); R.add(m)
        kv = ((xi[t], H[i][-1]), d); kx = (xi[t], d)
        coefV.setdefault(kv, {}); coefV[kv][m] = coefV[kv].get(m, 0) + si * sj
        coefX.setdefault(kx, {}); coefX[kx][m] = coefX[kx].get(m, 0) + si * sj
P(f"t={t} |P|={n} realised enclosed sets={len(R)} vertex keys={len(coefV)} site keys={len(coefX)}")
def span(S, v): return frozenset(S | {x ^ v for x in S})
subs = {frozenset([0])}; frontier = [frozenset([0])]
while frontier:
    new = []
    for S in frontier:
        for v in range(1, 1 << n):
            if v not in S:
                T = span(S, v)
                if T not in subs: subs.add(T); new.append(T)
    frontier = new
def gauss_total(n):
    tot = 0
    for k in range(n + 1):
        num = den = 1
        for i in range(k): num *= (2 ** (n - i) - 1); den *= (2 ** (i + 1) - 1)
        tot += num // den
    return tot
P(f"C0 subspaces enumerated={len(subs)} expected={gauss_total(n)} [{'PASS' if len(subs)==gauss_total(n) else 'FAIL'}]")
def passes(L, coef): return all(sum(c for m, c in tab.items() if m in L) == 0 for tab in coef.values())
import math
def codim(L): return n - int(math.log2(len(L)))
Z = sum(1 << idx[(s, 1 if s % 2 == 0 else 0)] for s in range(1, t - 1))
Zp = sum(1 << idx[(s, 1 + s % 2)] for s in range(2, t - 1))
def hits(L, X): return any(m and (m & ~X) == 0 for m in L)
for name, coef in (("vertex", coefV), ("position(my reading)", coefX)):
    ps = [L for L in subs if passes(L, coef)]
    least = min(codim(L) for L in ps)
    hz = sum(1 for L in ps if hits(L, Zp)); hZ = sum(1 for L in ps if hits(L, Z))
    hzmin = [codim(L) for L in ps if hits(L, Zp)]
    P(f"{name} law: passing L={len(ps)} of {len(subs)}; least passing codim={least} (t-3={t-3}); passing L by codim={ {c: sum(1 for L in ps if codim(L)==c) for c in range(n+1)} }")
    P(f"   passing L containing a nonempty subset of Z+={hz} (least codim among them={min(hzmin) if hzmin else None}); of Z={hZ}")
    P(f"   H3 Cor3 hypothesis holds [{'PASS' if hz==0 else 'FAIL'}]   H4 least passing width==t-3 [{'PASS' if least==t-3 else 'FAIL'}]")
    P(f"   trivial register L=F_2^P passes: {passes(max(subs,key=len),coef)}; L=0 passes: {passes(frozenset([0]),coef)}")
sep = min(codim(L) for L in subs if not any(m in L for m in R))
P(f"least fully separating codim={sep} (t-2={t-2})  H5 [{'PASS' if sep==t-2 else 'FAIL'}]")
out.close()
