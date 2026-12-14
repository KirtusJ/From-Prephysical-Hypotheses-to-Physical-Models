r"""check_total_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_total.py run 2, where Q2 and
Q4 FAILED. Both failures were thresholds of this checker that had no basis:
 Q4 asked that Var/t^2 change by less than 2 per cent between t = 30 and 60; it changes by 2.7 per cent
    (0.2159 to 0.2102). Nothing in the claim (linear against square-root spreading) needs that number.
 Q2 accepted as "solution" any coin with sum of squared residuals below 1e-18 and then asked for cancellation
    below 1e-7. But a coin within eps of a generalized permutation changes N_p only at order eps^p, so a residual
    of 1e-9 admits eps up to about (1e-9)^(1/p): 1e-3 for p = 3, 6e-3 for p = 4. The two tolerances contradicted
    each other. The run's own figures: 0 of 244 and 0 of 263 solutions with cancellation above 1e-2 at p = 3, 4,
    against 86 of 300 at p = 2.
Both failed predicates are kept in runs/run2. The predicates below restate the claims without those numbers.

Predicates, fixed before the first run:
 Q4' (exact rationals) on the Hadamard line from (0,+): Var(count) = t exactly and Var(square) > t^2/5 for every
     t = 10..200. Reported: the least value of Var(square)/t^2 on that range and its value at 200.
 Q2' (numerical, with the scale stated) search as in Q2, 300 restarts per p. For each solution let
     rho = largest |residual| and delta = distance (largest entry difference) from the coin to the nearest
     generalized permutation matrix (one nonzero entry of modulus 1 in each row and column).
     p = 3, 4: delta <= 10 * rho^(1/p) + 1e-7 for every solution (the scale explained above; factor 10 is slack),
     and delta < 0.05 for every solution.
     p = 2 (control): at least one solution has delta > 0.3.
     p = 1: every solution either has delta < 1e-6 or has all four entries of one sign pattern with no
     cancellation along the walk (largest cancellation below 1e-9) -- the stochastic case.
     Reported: the largest delta for p = 3, 4 and the number of p = 1 solutions of each kind.
"""
import sys, os, json, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import least_squares
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
ist = {(0, 1): 1}; ratios = []; okc = True
for t in range(1, 201):
    new = {}
    for (x, a), amp in ist.items():
        for b in (1, -1):
            w = -amp if (a == -1 and b == -1) else amp
            new[(x + b, b)] = new.get((x + b, b), 0) + w
    ist = new; tot = 2**t; pr = {}
    for (x, a), amp in ist.items(): pr[x] = pr.get(x, 0) + amp * amp
    m = Fr(sum(x * p for x, p in pr.items()), tot); v = Fr(sum(x * x * p for x, p in pr.items()), tot) - m * m
    mc = Fr(sum(x * math.comb(t, (t + x) // 2) for x in range(-t, t + 1, 2)), tot)
    vc = Fr(sum(x * x * math.comb(t, (t + x) // 2) for x in range(-t, t + 1, 2)), tot) - mc * mc
    okc &= (vc == t)
    if t >= 10: ratios.append(v / (t * t))
R["Q4'"] = {"pass": okc and all(r > Fr(1, 5) for r in ratios), "value": {"least Var/t^2 on 10..200": float(min(ratios)), "at 200": float(ratios[-1]), "count variance equals t": okc}}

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
        if 2 * sol.cost < 1e-18: sols.append((float(np.max(np.abs(sol.fun))), delta(sol.x), cancellation(sol.x)))
    info = {"restarts": 300, "solutions": len(sols), "largest delta": max(d for _, d, _ in sols) if sols else None}
    if p in (3, 4):
        okp = bool(sols) and all(d <= 10 * rho**(1.0 / p) + 1e-7 and d < 0.05 for rho, d, _ in sols)
        info["worst ratio delta / rho^(1/p)"] = max(d / max(rho, 1e-300)**(1.0 / p) for rho, d, _ in sols)
    elif p == 2:
        okp = any(d > 0.3 for _, d, _ in sols); info["solutions with delta > 0.3"] = sum(1 for _, d, _ in sols if d > 0.3)
    else:
        kinds = {"generalized permutation": sum(1 for _, d, _ in sols if d < 1e-6), "no cancellation (stochastic kind)": sum(1 for _, d, c in sols if d >= 1e-6 and c < 1e-9), "other": sum(1 for _, d, c in sols if d >= 1e-6 and c >= 1e-9)}
        okp = bool(sols) and kinds["other"] == 0; info["kinds"] = kinds
    info["pass"] = bool(okp); ok &= okp; q2["p=%d" % p] = info
R["Q2'"] = {"pass": bool(ok), "value": q2}
R['summary'] = {"predicates": 2, "passed": sum(1 for k in ("Q4'", "Q2'") if R[k]["pass"]), "failed": [k for k in ("Q4'", "Q2'") if not R[k]["pass"]]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
