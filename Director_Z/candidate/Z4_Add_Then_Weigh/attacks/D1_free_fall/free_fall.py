r"""free_fall.py OUT -- Director Z6, 11 December 2026. Proposed demolition D1 of Z4 draft 0 (construction round 1):
can gravity be a gain? Ray level only (Hamilton's equations for the band of a walker); not a quantum computation.

Walkers: U_theta(k) = diag(e^{-ik}, e^{ik}) [[c, s], [s, -c]], c = cos theta, s = sin theta. Bands: sin omega = +/- c sin k
(upper band omega_+ = arcsin(c sin k)). (Derivation: tr U = -2ic sin k, det U = -1, so lambda = -ic sin k +/- sqrt(1 -
c^2 sin^2 k) and lambda_+ = e^{-i omega_+}.) Group velocity v = omega'. Different theta = different "composition".

Proposal G-a (gravity is a linear gain, the same for every walker): k' = -Phi, x' = v_theta(k).
Proposal G-b (gravity is a lapse: the local step runs at rate alpha(x) = 1 + g x, H_cl = alpha(x) omega_theta(k), the
ordering and the branch of omega being stipulated): x' = alpha omega', k' = -g omega.
Universality of free fall tested as: two walkers with different theta, started at x = 0 with the same velocity, must
have the same x(tau) for tau in [0, Tf].

Predicates, fixed before the first run:
 F0 (control) omega_+ from the formula equals -angle of the eigenvalue of U_theta(k) nearest it, to 1e-12, on a grid.
 F1 G-a: theta = pi/4 and theta = pi/3, both started at rest (v = 0, i.e. k = pi/2), Phi = 0.01, Tf = 50: the
    positions differ by more than 10 per cent of the larger excursion at Tf (expected: acceleration Phi c/s differs).
 F2 G-b, continuum regime: both walkers started at rest at their band bottom of the upper band (k = -pi/2 gives the
    minimum omega = -arcsin c... reported which), g = 1e-4, Tf = 50: relative difference of x(Tf) between theta = 1.4
    and theta = 1.45 (light walkers? reported) -- REPORTED, with the analytic continuum expectation that both fall
    with the same acceleration g * omega/... (see output). No pass threshold: a measurement of the separation.
 F3 G-b: the sign of the fall of the lower band: started at rest in the lower band, does the walker move the opposite
    way to the upper band? (Predicate: x(Tf) has the opposite sign; expected from k' = -g omega with omega < 0.)
"""
import sys, os, json
import numpy as np
from scipy.integrate import solve_ivp
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def U(th, k):
    c, s = np.cos(th), np.sin(th)
    return np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ np.array([[c, s], [s, -c]])
om = lambda th, k, b=1: b * np.arcsin(np.cos(th) * np.sin(k))
dom = lambda th, k, b=1: b * np.cos(th) * np.cos(k) / np.sqrt(1 - (np.cos(th) * np.sin(k)) ** 2)
R = {}
e = 0.0
for th in (0.3, np.pi / 4, 1.2):
    for k in np.linspace(-3, 3, 61):
        w = np.linalg.eigvals(U(th, k)); target = om(th, k)
        ang = -np.angle(w); e = max(e, min(abs((ang - target + np.pi) % (2 * np.pi) - np.pi)))
R['F0'] = {'pass': bool(e < 1e-12), 'value': e}
def ga(th, Phi, Tf, k0):
    f = lambda t, y: [dom(th, y[1]), -Phi]
    return solve_ivp(f, (0, Tf), [0.0, k0], rtol=1e-11, atol=1e-13).y[0, -1]
xa = {th: ga(th, 0.01, 50, np.pi / 2) for th in (np.pi / 4, np.pi / 3)}
diff = abs(xa[np.pi / 4] - xa[np.pi / 3]) / max(abs(v) for v in xa.values())
R['F1'] = {'pass': bool(diff > 0.10), 'value': {'x(Tf)': {str(k): v for k, v in xa.items()}, 'relative difference': diff}}
def gb(th, g, Tf, k0, b):
    f = lambda t, y: [(1 + g * y[0]) * dom(th, y[1], b), -g * om(th, y[1], b)]
    return solve_ivp(f, (0, Tf), [0.0, k0], rtol=1e-11, atol=1e-13).y[0, -1]
# upper band b = +1: omega = arcsin(c sin k), minimum at k = -pi/2 (omega = -arcsin c), maximum at k = +pi/2.
xb = {th: gb(th, 1e-4, 50, -np.pi / 2, 1) for th in (1.4, 1.45)}
xb_top = {th: gb(th, 1e-4, 50, np.pi / 2, 1) for th in (1.4, 1.45)}
R['F2'] = {'pass': None, 'value': {'upper band, start at its minimum k=-pi/2': {str(k): v for k, v in xb.items()},
           'upper band, start at its maximum k=+pi/2': {str(k): v for k, v in xb_top.items()},
           'relative difference at minimum': abs(xb[1.4] - xb[1.45]) / max(abs(v) for v in xb.values())}}
up = gb(1.4, 1e-4, 50, np.pi / 2, 1); lo = gb(1.4, 1e-4, 50, np.pi / 2, -1)
R['F3'] = {'pass': bool(np.sign(up) == -np.sign(lo) and up != 0), 'value': {'upper band from k=pi/2': up, 'lower band from k=pi/2': lo}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps(R, indent=1, default=str))
