r"""lazy_free_fall.py OUT -- Director Z6, 11 December 2026. Gravity proposal G-c: lazy walk
U(k) = diag(e^{-ik}, 1) R(a) diag(1, e^{ik}) R(b) with one light valley (lazy_valley_scan.py), and a lapse
H_cl = (1 + g x) * wrap(eps - eps_0), eps_0 = the centre of the gap at the light valley (stipulated zero of energy).
Ray level only.
Masses: a = 0.22689280275926285 fixed (a grid point of the scan); b chosen by bisection so that the minimum gap is
0.14 (mass M1) and 0.07 (mass M2), at the valley k* the scan found.
Universality criterion at rest: the fall from rest is x(t) ~ -(g/2) eps~(k*) eps~''(k*) t^2, so universality across
masses requires P = eps~ * eps~'' at the valley to be the same for both masses (P = c^2 for a relativistic valley).

Predicates, fixed before the first run:
 C0 (control) at both masses, the numeric gap minimum is the target to 1e-6 and its location is k* (within 2pi/720).
 C1 P(M1) and P(M2) agree to 5 per cent, for both bands (basis: relativistic corrections of order m^2 ~ 0.005).
 C2 ray ODE from rest at the valley, g = 1e-4, Tf = 50: x(Tf)/(-(g/2) P Tf^2) within 2 per cent of 1, all four runs.
 C3 (reported) P at the other band extremum of each band, k* + pi (heavy states), against P at the valley.
"""
import sys, os, json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
A0 = 0.22689280275926285
def U(a, b, k):
    Ra = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); Rb = np.array([[np.cos(b), -np.sin(b)], [np.sin(b), np.cos(b)]])
    return np.diag([np.exp(-1j * k), 1]) @ Ra @ np.diag([1, np.exp(1j * k)]) @ Rb
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
ks = 2 * np.pi * np.arange(720) / 720
def gapmin(b):
    d = [abs(np.subtract(*np.linalg.eigvals(U(A0, b, k)))) for k in ks]; i = int(np.argmin(d)); return d[i], ks[i]
def refine(b):
    from scipy.optimize import minimize_scalar
    g0, k0 = gapmin(b)
    r = minimize_scalar(lambda k: abs(np.subtract(*np.linalg.eigvals(U(A0, b, k)))), bracket=(k0 - 0.02, k0, k0 + 0.02), tol=1e-12)
    return r.fun, r.x
b0 = 0.29670597283903605
bs = {}
for target in (0.14, 0.07):
    f = lambda b: refine(b)[0] - target
    lo, hi = b0 - 0.2, b0 + 0.0
    grid = np.linspace(b0 - 0.25, b0 + 0.25, 101); vals = [f(b) for b in grid]
    j = next(j for j in range(100) if np.sign(vals[j]) != np.sign(vals[j + 1]) and abs(vals[j]) < 0.5)
    bs[target] = brentq(f, grid[j], grid[j + 1], xtol=1e-13)
R = {}; c0 = True; info = {}
for target, b in bs.items():
    gmin, kst = refine(b); c0 &= abs(gmin - target) < 1e-6
    w = np.linalg.eigvals(U(A0, b, kst)); e = np.sort(wrap(-np.angle(w)))
    eps0 = wrap(e[0] + wrap(e[1] - e[0]) / 2)
    info[target] = {'b': b, 'k*': kst, 'eps0': eps0, 'gap': gmin}
R['C0'] = {'pass': bool(c0), 'value': info}
def band_eps(b, k, eps0, band):
    e = wrap(-np.angle(np.linalg.eigvals(U(A0, b, k))) - eps0)
    return max(e) if band == 'up' else min(e)
def P(b, k, eps0, band, h=1e-4):
    e0 = band_eps(b, k, eps0, band); ep = band_eps(b, k + h, eps0, band); em = band_eps(b, k - h, eps0, band)
    return e0 * (ep - 2 * e0 + em) / h ** 2, e0
Pv = {}; Ph = {}
for target, d in info.items():
    for band in ('up', 'down'):
        Pv[(target, band)] = P(d['b'], d['k*'], d['eps0'], band); Ph[(target, band)] = P(d['b'], d['k*'] + np.pi, d['eps0'], band)
ok1 = all(abs(Pv[(0.14, bd)][0] - Pv[(0.07, bd)][0]) <= 0.05 * max(abs(Pv[(0.14, bd)][0]), abs(Pv[(0.07, bd)][0])) for bd in ('up', 'down'))
R['C1'] = {'pass': bool(ok1), 'value': {f'{t},{bd}': {'P': v[0], 'eps~': v[1]} for (t, bd), v in Pv.items()}}
ok2 = True; c2 = {}
for (t, bd), (p, _) in Pv.items():
    d = info[t]; g, Tf, h = 1e-4, 50.0, 1e-6
    def rhs(_, y):
        de = (band_eps(d['b'], y[1] + h, d['eps0'], bd) - band_eps(d['b'], y[1] - h, d['eps0'], bd)) / (2 * h)
        return [(1 + g * y[0]) * de, -g * band_eps(d['b'], y[1], d['eps0'], bd)]
    x = solve_ivp(rhs, (0, Tf), [0.0, d['k*']], rtol=1e-10, atol=1e-13).y[0, -1]
    ratio = x / (-(g / 2) * p * Tf ** 2); c2[f'{t},{bd}'] = {'x(Tf)': x, 'ratio': ratio}; ok2 &= abs(ratio - 1) < 0.02
R['C2'] = {'pass': bool(ok2), 'value': c2}
R['C3'] = {'pass': None, 'value': {f'{t},{bd}': {'P heavy (k*+pi)': v[0], 'eps~ heavy': v[1]} for (t, bd), v in Ph.items()}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
