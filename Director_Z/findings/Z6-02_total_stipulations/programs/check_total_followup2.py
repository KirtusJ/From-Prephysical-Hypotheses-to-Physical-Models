r"""check_total_followup2.py OUT -- Director Z6, 11 December 2026. Second follow-up on Q2 of check_total.py.
Q2' (follow-up 1) FAILED and is kept: it asked that every consistent coin at p = 3, 4 be near a generalized
permutation, and the search found exact solutions that are not: coins with a zero row, such as [[1, 1], [0, 0]],
which send both rails onto one rail. From a sharp start exactly one history has nonzero amplitude, so every N_p is 1.
They are not norm-preserving on all vectors, and they have no interference. The claim under test was never about
permutations; it is about interference. Stated on that:

 Q2'' (numerical) 300 restarts per p, solutions as before (sum of squared residuals below 1e-18), rho = largest
      |residual|, kappa = largest cancellation at an end vertex for t <= 6 (sum of |amplitudes| of the arriving
      histories minus |their sum|).
      p = 3, 4: kappa <= 10 * rho^(1/p) + 1e-7 and kappa < 0.05 for every solution.
      p = 1: kappa < 1e-9 for every solution.
      p = 2 (control): kappa > 0.3 for at least one solution.
      Reported per p: the largest kappa, and how many solutions are within 1e-6 of a generalized permutation,
      how many have a row of entries below 1e-6 ("funnel"), how many neither.
"""
import sys, os, json, math
import numpy as np
from scipy.optimize import least_squares
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def hist_amps(M, start, T):
    st = {start: [1.0]}; res = []
    for _ in range(T):
        new = {}
        for (x, a), amps in st.items():
            ia = 0 if a == 1 else 1
            for ib, b in ((0, 1), (1, -1)):
                new.setdefault((x + b, b), []).extend([w * M[ib][ia] for w in amps])
        st = new; res.append(st)
    return res
def resid(v, p):
    M = [[v[0], v[1]], [v[2], v[3]]]; r = []
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6): r.append(sum(abs(sum(a))**p for a in st.values()) - 1.0)
    return np.array(r)
def cancellation(v):
    M = [[v[0], v[1]], [v[2], v[3]]]; worst = 0.0
    for start in ((0, 1), (0, -1)):
        for st in hist_amps(M, start, 6):
            for a in st.values(): worst = max(worst, sum(abs(x) for x in a) - abs(sum(a)))
    return worst
def delta(v):
    best = 9.0
    for pat in ((0, 3), (1, 2)):       # diagonal or antidiagonal support
        for s1 in (1, -1):
            for s2 in (1, -1):
                g = [0.0] * 4; g[pat[0]] = s1; g[pat[1]] = s2
                best = min(best, max(abs(v[k] - g[k]) for k in range(4)))
    return best
nrng = np.random.default_rng(20261211); q2 = {}; ok = True
for p in (1, 3, 4, 2):
    sols = []
    for _ in range(300):
        v0 = nrng.uniform(-1.2, 1.2, 4)
        try: sol = least_squares(resid, v0, args=(p,), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        except Exception: continue
        if 2 * sol.cost < 1e-18:
            x = sol.x; funnel = (abs(x[0]) < 1e-6 and abs(x[1]) < 1e-6) or (abs(x[2]) < 1e-6 and abs(x[3]) < 1e-6)
            sols.append((float(np.max(np.abs(sol.fun))), delta(x), cancellation(x), funnel))
    kinds = {"generalized permutation": sum(1 for _, d, _, f in sols if d < 1e-6), "funnel": sum(1 for _, d, _, f in sols if d >= 1e-6 and f), "neither": sum(1 for _, d, _, f in sols if d >= 1e-6 and not f)}
    info = {"restarts": 300, "solutions": len(sols), "largest kappa": max(c for _, _, c, _ in sols) if sols else None, "kinds": kinds}
    if p in (3, 4): okp = bool(sols) and all(c <= 10 * rho**(1.0 / p) + 1e-7 and c < 0.05 for rho, _, c, _ in sols)
    elif p == 1: okp = bool(sols) and all(c < 1e-9 for _, _, c, _ in sols)
    else: okp = any(c > 0.3 for _, _, c, _ in sols); info["solutions with kappa > 0.3"] = sum(1 for _, _, c, _ in sols if c > 0.3)
    info["pass"] = bool(okp); ok &= okp; q2["p=%d" % p] = info
R["Q2''"] = {"pass": bool(ok), "value": q2}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
