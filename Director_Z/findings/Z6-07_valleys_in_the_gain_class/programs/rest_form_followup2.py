r"""rest_form_followup2.py N OUT -- second follow-up. X2prime failed at its tolerance 1e-9 with deviations 4.9e-8 (N = 4)
and 1.0e-7 (N = 8): the tolerance had no basis, because k* comes from a numerical minimisation accurate to about
1e-8 to 1e-7 in k. Here k* is not used: g(k) = Re(e^{-i phi/2} tr U(k)) (sign as before) is expanded on the 720-point
grid, and
 X2second: g has only the harmonics 0 and 1, with first-harmonic amplitude 1: max_k |g(k) - c0 - Re(c1 e^{ik})| <
   1e-12 and | |c1| - 1 | < 1e-12, for every rest carrier (c0, c1 by the discrete Fourier sums, exact on the grid
   for trigonometric polynomials of degree <= 2).
Earlier docstrings follow.
rest_form_followup.py N OUT -- follow-up to rest_form.py, whose X2 failed (rest carriers: deviation 0.586 at N = 4,
1.235 at N = 8). Suspected cause, stated before this run: the half-separation was taken as arcsin(gap/2), which folds
eps > pi/2 back below pi/2, so 2 cos eps lost its sign where cos(k - k*) + b < 0. Here, for carriers with constant
det U = e^{i phi} (X1), 2 cos eps is taken with its sign as Re(e^{-i phi/2} tr U(k)), the square root chosen so that
the value at k* is positive.
 X2prime: Re(e^{-i phi/2} tr U(k)) - cos(k - k*) is constant in k to 1e-9 for every rest carrier.
If X2prime fails, the form is refuted for some rest carriers and the largest deviation is reported.
Original docstring follows.
rest_form.py N OUT -- Director Z6, 11 December 2026. Tests the form assumed in Z6-07's formula for the rest valleys.
Class and enumeration as valleys.py (d = 4). For every carrier with a single massive minimum of the gap whose k* is a
rest point (classified as in valley_fall_followup.py, by mass: a carrier is "rest" if |d eps/dk| < 1e-6 at k*):
 X1 det U(k) is independent of k: max_k |det U(k) - det U(0)| < 1e-9 on 720 k.
 X2 with eps(k) = half the angular separation of the two eigenvalues (gap = 2 sin eps), the function
    2 cos eps(k) - cos(k - k*) is constant in k to 1e-6 (k* refined to 1e-13; 1e-6 allows for that refinement and
    the arccos near its end points; the largest deviation is reported as the separation).
 X3 P = arcsin(m/2)/m to 1e-6 for every such carrier (P by the central difference of valley_fall.py with h = 1e-3,
    whose truncation error is of order h^2 = 1e-6: tolerance 1e-5, stated).
Counts of carriers tested are reported with the totals of single-minimum massive carriers. The moving valleys are
reported under the same three tests without a pass mark.
"""
import sys, os, json, itertools
import numpy as np
from scipy.optimize import minimize_scalar
N = int(sys.argv[1]); out = sys.argv[2]
assert not os.path.exists(out), "refusing to overwrite " + out
targets = [(s, b) for s in (-1, 0, 1) for b in (0, 1)]
roots = np.exp(2j * np.pi * np.arange(N) / N)
k5 = 2 * np.pi * np.arange(5) / 5; K = 2 * np.pi * np.arange(720) / 720; d = 4
def colvec(arcs, ks):
    ks = np.atleast_1d(ks); v = np.zeros((len(ks), 2), complex)
    for (s, b), g in arcs: v[:, b] += roots[g] * np.exp(-1j * ks * s)
    return v
cols = []
for T in itertools.combinations(targets, d):
    for gs in itertools.product(range(N), repeat=d):
        arcs = list(zip(T, gs)); v = colvec(arcs, k5)
        if abs((abs(v) ** 2).sum(axis=1) - d).max() < 1e-9: cols.append(arcs)
V5 = np.array([colvec(c, k5) for c in cols]); VK = np.array([colvec(c, K) for c in cols])
G = np.abs(np.einsum('ikb,jkb->ijk', V5.conj(), V5)).max(axis=2)
pairs = [(i, j) for i in range(len(cols)) for j in range(len(cols)) if G[i, j] < 1e-9]
def Uat(i, j, k): return np.stack([colvec(cols[i], k)[0], colvec(cols[j], k)[0]], axis=1) / 2
def halfsep(w): return np.arcsin(np.clip(abs(w[..., 0] - w[..., 1]) / 2, 0, 1))
stats = {'rest': dict(n=0, x1=0.0, x2=0.0, x3=0.0), 'moving': dict(n=0, x1=0.0, x2=0.0, x3=0.0)}
for i, j in pairs:
    A = np.stack([VK[i], VK[j]], axis=2) / 2; w = np.linalg.eigvals(A); gam = abs(w[:, 0] - w[:, 1]); m = gam.min()
    low = gam < m + 0.05
    if low.all() or int(((low != np.roll(low, 1)) & low).sum()) != 1 or m < 1e-6: continue
    i0 = int(gam.argmin())
    ks = minimize_scalar(lambda k: abs(np.subtract(*np.linalg.eigvals(Uat(i, j, k)))), bracket=(K[i0] - 0.02, K[i0], K[i0] + 0.02), tol=1e-13).x
    def bands(k):
        ww = np.linalg.eigvals(Uat(i, j, k)); e = np.sort(np.angle(ww)); return e
    mm = abs(np.subtract(*np.linalg.eigvals(Uat(i, j, ks))))
    e0 = np.angle(np.linalg.eigvals(Uat(i, j, ks))); c0 = np.angle(np.exp(1j * e0).sum())       # centre direction
    h = 1e-3
    def up(k):
        ww = np.linalg.eigvals(Uat(i, j, k)); a = np.angle(ww * np.exp(-1j * c0)); return max(a), min(a)
    u0, l0 = up(ks); u1, l1 = up(ks + h); u2, l2 = up(ks - h)
    kind = 'rest' if abs(u1 - u2) / (2 * h) < 1e-6 and abs(l1 - l2) / (2 * h) < 1e-6 else 'moving'
    det = np.linalg.det(A); x1 = abs(det - det[0]).max()
    ph = np.angle(det[0]) / 2; tr0 = np.trace(Uat(i, j, ks)); sg = 1.0 if (np.exp(-1j * ph) * tr0).real > 0 else -1.0
    g = sg * (np.exp(-1j * ph) * (A[:, 0, 0] + A[:, 1, 1])).real; c0 = g.mean(); c1 = 2 * (g * np.exp(-1j * K)).mean()
    x2 = max(abs(g - c0 - (c1 * np.exp(1j * K)).real).max(), abs(abs(c1) - 1))
    P = u0 * (u1 - 2 * u0 + u2) / h ** 2; x3 = abs(P - np.arcsin(mm / 2) / mm)
    st = stats[kind]; st['n'] += 1; st['x1'] = max(st['x1'], float(x1)); st['x2'] = max(st['x2'], float(x2)); st['x3'] = max(st['x3'], float(x3))
r = stats['rest']
R = {'N': N, 'qualifying': len(pairs), 'rest': r, 'moving': stats['moving'],
     'X1': {'pass': bool(r['n'] > 0 and r['x1'] < 1e-9)}, 'X2second': {'pass': bool(r['n'] > 0 and r['x2'] < 1e-12)}, 'X3': {'pass': bool(r['n'] > 0 and r['x3'] < 1e-5)}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
