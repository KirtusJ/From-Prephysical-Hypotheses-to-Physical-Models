r"""check_total_followup4.py OUT -- Director Z6, 11 December 2026. Fourth follow-up on Q2 of check_total.py.
Q2b and Q2c of follow-up 3 FAILED and are kept: the list L left out a family. Printing the solutions showed it:
"leaky" triangular coins such as [[a, 0], [b, s]] with |a|^p + |b|^p = 1 and s = +1 or -1, in which one rail keeps
everything it receives and the other leaks into it. No two histories with nonzero amplitude ever reach the same
end vertex, so the rule sees no sum of two terms. At p = 1 a further family appeared: columns of absolute sum 1
whose signs are a product r_i c_j, which makes all histories arriving at a vertex agree in sign.
Coin written M = [[a, c], [b, d]] with M[to][from], rail + first. Histories with nonzero amplitude meet at some
end vertex exactly when b c != 0 and (a != 0 or d != 0) (first at t = 3: a b c twice, and a b d with b b c).
Written after the solutions of follow-up 3 had been seen; the factor in Q2f is therefore chosen with knowledge of
their rough size and is marked so.

 Q2d (40 digits) leaky coins: for p in 1, 3/2, 2, 3, 4, for a in 1/5, 2/5, 3/5, 4/5 and both placements
     ([[a,0],[b,1]] and [[1,b],[0,a]], b = (1 - a^p)^(1/p)): |N_p(t) - 1| < 1e-30 for both sharp starts and
     t <= 8, and no end vertex receives two histories of nonzero amplitude.
 Q2e (40 digits) the three-step loophole: for p = 3/2, 3, 4 let x be the root in (0, 1/2) of
     |x^(2/p) - (1-x)^(2/p)|^p - x^2 - (1-x)^2 + (2^p - 2) x (1-x), A = x^(1/p), B = (1-x)^(1/p), coin
     [[A, -B], [B, A]]. Then |N_p(t) - 1| < 1e-30 for t <= 3 from both starts, two histories of opposite sign
     meet (cancellation > 1/10 at some vertex with t <= 3), and |N_p(4) - 1| > 1e-4.
     So consistency through three steps does not exclude interference at these p; the fourth step does here.
 Q2f (numerical, separation; factor chosen after seeing follow-up 3) solutions as in follow-ups 2 and 3 (300
     restarts per p, same seed, t <= 6). mu = |b c| * max(|a|, |d|). For p = 3 and 4 the largest mu over all
     solutions is at least 100 times smaller than the smallest mu over the p = 2 solutions with kappa > 0.3.
 Q2g (numerical) p = 1: every solution has kappa < 1e-9, and every solution has columns of absolute sum within
     1e-6 of 1 or a zero row (funnel).
"""
import sys, os, json
import numpy as np
from mpmath import mp, mpf, findroot
from scipy.optimize import least_squares
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
mp.dps = 40; R = {}
def hist_amps(M, start, T, one=1.0):
    st = {start: [one]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amps in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new.setdefault((x + b, b), []).extend([w * M[ib][ia] for w in amps])
        st = new; res.append(st)
    return res
worst = mpf(0); meet = 0; n = 0
for p in (mpf(1), mpf(3) / 2, mpf(2), mpf(3), mpf(4)):
    for k in (1, 2, 3, 4):
        a = mpf(k) / 5; b = (1 - a**p)**(1 / p)
        for M in ([[a, mpf(0)], [b, mpf(1)]], [[mpf(1), b], [mpf(0), a]]):
            n += 1
            for start in ((0, 1), (0, -1)):
                for st in hist_amps(M, start, 8, mpf(1)):
                    worst = max(worst, abs(sum(abs(sum(v))**p for v in st.values()) - 1))
                    meet += sum(1 for v in st.values() if sum(1 for w in v if w != 0) > 1)
R["Q2d"] = {"pass": bool(worst < mpf(10)**-30 and meet == 0), "value": {"coins": n, "largest |N_p - 1|": mp.nstr(worst, 5), "end vertices receiving two nonzero histories": meet}}
q2e = {}; ok = True
for p in (mpf(3) / 2, mpf(3), mpf(4)):
    f = lambda x: abs(x**(2 / p) - (1 - x)**(2 / p))**p - x**2 - (1 - x)**2 + (2**p - 2) * x * (1 - x)
    x = findroot(f, (mpf('1e-6'), mpf('0.5')), solver='anderson')
    A = x**(1 / p); B = (1 - x)**(1 / p); M = [[A, -B], [B, A]]
    dev3 = mpf(0); canc = mpf(0); dev4 = []
    for start in ((0, 1), (0, -1)):
        H = hist_amps(M, start, 4, mpf(1))
        for st in H[:3]:
            dev3 = max(dev3, abs(sum(abs(sum(v))**p for v in st.values()) - 1))
            canc = max(canc, max(sum(abs(w) for w in v) - abs(sum(v)) for v in st.values()))
        dev4.append(sum(abs(sum(v))**p for v in H[3].values()) - 1)
    okp = 0 < x < mpf(1) / 2 and dev3 < mpf(10)**-30 and canc > mpf(1) / 10 and all(abs(d) > mpf(10)**-4 for d in dev4)
    ok &= bool(okp)
    q2e["p=" + mp.nstr(p, 3)] = {"x": mp.nstr(x, 15), "A": mp.nstr(A, 12), "B": mp.nstr(B, 12), "largest |N_p - 1| for t<=3": mp.nstr(dev3, 5), "largest cancellation t<=3": mp.nstr(canc, 8), "N_p(4) - 1 from each start": [mp.nstr(d, 8) for d in dev4], "pass": bool(okp)}
R["Q2e"] = {"pass": bool(ok), "value": q2e}
def resid(v, p):
    M = [[v[0], v[1]], [v[2], v[3]]]; r = []
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6): r.append(sum(abs(sum(a))**p for a in st.values()) - 1.0)
    return np.array(r)
def cancellation(v):
    M = [[v[0], v[1]], [v[2], v[3]]]; w = 0.0
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6):
            for a in st.values(): w = max(w, sum(abs(x) for x in a) - abs(sum(a)))
    return w
def mu(v): return abs(v[2] * v[1]) * max(abs(v[0]), abs(v[3]))     # v = (M00, M01, M10, M11) = (a, c, b, d)
nrng = np.random.default_rng(20261211); S = {}
for p in (1, 3, 4, 2):
    sols = []
    for _ in range(300):
        v0 = nrng.uniform(-1.2, 1.2, 4)
        try: sol = least_squares(resid, v0, args=(p,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        except Exception: continue
        if 2 * sol.cost < 1e-18: sols.append((sol.x.copy(), mu(sol.x), cancellation(sol.x)))
    S[p] = sols
ref = [m for _, m, c in S[2] if c > 0.3]
q2f = {"p=2 solutions with kappa > 0.3": len(ref), "smallest mu among them": float(min(ref))}; ok = True
for p in (3, 4):
    big = max(m for _, m, _ in S[p]); q2f["p=%d" % p] = {"solutions": len(S[p]), "largest mu": float(big), "ratio": float(min(ref) / big) if big > 0 else None}
    ok &= bool(100 * big <= min(ref))
R["Q2f"] = {"pass": bool(ok), "value": q2f}
kmax = 0.0; stoch = 0; fun = 0; other = 0
for x, m, c in S[1]:
    kmax = max(kmax, c)
    if (abs(x[0]) < 1e-6 and abs(x[1]) < 1e-6) or (abs(x[2]) < 1e-6 and abs(x[3]) < 1e-6): fun += 1
    elif abs(abs(x[0]) + abs(x[2]) - 1) < 1e-6 and abs(abs(x[1]) + abs(x[3]) - 1) < 1e-6: stoch += 1
    else: other += 1
R["Q2g"] = {"pass": bool(kmax < 1e-9 and other == 0), "value": {"solutions": len(S[1]), "columns of absolute sum 1": stoch, "funnel": fun, "other": other, "largest kappa": float(kmax)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
