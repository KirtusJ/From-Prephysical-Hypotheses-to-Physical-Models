r"""free_fall_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to free_fall.py (F3 failed: wrong second band;
see run1/FAILURE_NOTE.txt). Ray level only. Walkers U_theta as before; quasi-energies by lambda = e^{-i eps}:
eps_+ = arcsin(c sin k), eps_- = pi - eps_+ (mod 2 pi). Two valleys: at k = pi/2 the gap is centred on eps = pi/2,
at k = -pi/2 on eps = -pi/2 (half-width pi/2 - arcsin c, about theta for small theta).
Proposal G-b with a stipulated zero eps_0: H_cl = (1 + g x) * wrap(eps - eps_0), wrap to (-pi, pi].
x' = (1 + g x) d/dk wrap(eps - eps_0), k' = -g wrap(eps - eps_0).

Predicates, fixed before the first run:
 FF1 (control) eps_+ and eps_- equal the quasi-energies of the eigenvalues of U_theta(k) to 1e-12 (mod 2 pi).
 FF2 eps_0 = pi/2, valley k = pi/2, start at rest (k = pi/2), g = 1e-4, Tf = 50, theta = 0.05 and 0.1, both bands:
     (a) all four x(Tf) are negative (fall toward slower ticking), and (b) the four values agree to 5 per cent of the
     largest (basis: relativistic universality with corrections of order theta^2 = 0.01).
 FF3 the same eps_0 = pi/2, valley k = -pi/2, start at rest there: the two masses differ by more than 50 per cent
     in x(Tf) for at least one band (the rest energy there is near pi, not the mass).
 FF4 (reported) the ratio x(Tf) / (-g Tf^2 / 2) for every run.
"""
import sys, os, json
import numpy as np
from scipy.integrate import solve_ivp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def U(th, k):
    c, s = np.cos(th), np.sin(th)
    return np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ np.array([[c, s], [s, -c]])
wrap = lambda a: (a + np.pi) % (2 * np.pi) - np.pi
def eps(th, k, band):
    e = np.arcsin(np.cos(th) * np.sin(k)); return e if band == '+' else np.pi - e
def deps(th, k, band):
    c = np.cos(th); d = c * np.cos(k) / np.sqrt(1 - (c * np.sin(k)) ** 2); return d if band == '+' else -d
R = {}; e = 0.0
for th in (0.05, 0.1, 0.7):
    for k in np.linspace(-3, 3, 61):
        q = np.sort(wrap(-np.angle(np.linalg.eigvals(U(th, k))))); p = np.sort(wrap(np.array([eps(th, k, '+'), eps(th, k, '-')])))
        e = max(e, max(abs(q - p)))
R['FF1'] = {'pass': bool(e < 1e-12), 'value': e}
def fall(th, band, k0, eps0, g=1e-4, Tf=50):
    f = lambda t, y: [(1 + g * y[0]) * deps(th, y[1], band), -g * wrap(eps(th, y[1], band) - eps0)]
    sol = solve_ivp(f, (0, Tf), [0.0, k0], rtol=1e-12, atol=1e-14); return sol.y[0, -1], sol.y[1, -1]
ref = -1e-4 * 50 ** 2 / 2
v2 = {f'theta={th},band={b}': fall(th, b, np.pi / 2, np.pi / 2) for th in (0.05, 0.1) for b in '+-'}
xs = np.array([v[0] for v in v2.values()])
R['FF2'] = {'pass': bool(all(xs < 0) and (xs.max() - xs.min()) <= 0.05 * abs(xs).max()), 'value': {k: v[0] for k, v in v2.items()}}
v3 = {f'theta={th},band={b}': fall(th, b, -np.pi / 2, np.pi / 2) for th in (0.05, 0.1) for b in '+-'}
ok3 = False
for b in '+-':
    a, c2 = v3[f'theta=0.05,band={b}'][0], v3[f'theta=0.1,band={b}'][0]
    ok3 |= abs(a - c2) > 0.5 * max(abs(a), abs(c2))
R['FF3'] = {'pass': bool(ok3), 'value': {k: v[0] for k, v in v3.items()}}
R['FF4'] = {'pass': None, 'value': {k: v[0] / ref for k, v in {**{'valley +pi/2 ' + a: b for a, b in v2.items()}, **{'valley -pi/2 ' + a: b for a, b in v3.items()}}.items()}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
