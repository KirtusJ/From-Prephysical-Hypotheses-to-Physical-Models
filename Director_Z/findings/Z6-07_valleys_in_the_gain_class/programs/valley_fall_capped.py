r"""valley_fall_capped.py N OUT -- second follow-up, for N = 12 within one foreground run: the refinement and P are
computed for at most 200 carriers per mass (the first 200 met in enumeration order: NOT a random sample and not
the whole class; the counts per mass in the output are of carriers analysed, with the class totals in valleys.py
runs/N12). Predicate fixed before the first run:
 W1 at N = 12 the lightest rest valley (m = 0.368 by valleys.py) has P strictly between 0.500 and 0.506, for every
    carrier analysed (basis: the three values 0.559, 0.526, 0.506 at masses 1.445, 1.042, 0.547 decrease toward
    1/2; a value outside that interval refutes the reading "P tends to 1/2 from above").
Earlier docstrings follow.
valley_fall_followup.py N OUT -- follow-up: the same computation, with the count of carriers whose k* is a rest
point of both bands separated by mass (reported; fixed before its first run: the question is which rows of the
free-fall table contain carriers where k* is not a rest point).
Original docstring follows.
valley_fall.py N OUT -- Director Z6, 11 December 2026. Follow-up to valleys.py: free fall from rest under a lapse
(ray level) for the single massive valleys of the d = 4 gain class. Map cell: space/time/gravity (stipulated only).
For a carrier with a single minimum m > 0 of the gap at k*, quasi-energies eps_1,2(k) (lambda = e^{-i eps}), zero
eps_0 = the centre of the gap at k* (stipulated), eps~ = wrap(eps - eps_0). Ray: H = alpha(x) eps~(k); the fall from
rest is x(t) ~ -(g/2) P t^2 with P = eps~(k*) * eps~''(k*) (second derivative by a central difference, h = 1e-3).
Universality of free fall across masses within a class of valleys means P is the same for all of them.
Class and enumeration exactly as valleys.py (d = 4 only).
Predicates, fixed before the first run:
 U0 (control) the number of qualifying d = 4 carriers and of single-minimum massive ones equals valleys.py's counts
    at the same N (N = 8: 28,672 qualifying; single-minimum by m: 0.547: 4,096; 0.765: 2,048; ...).
 U1 (reported, the result) the table (m rounded to 3 places) -> the set of values of P (rounded to 3 places) for the
    upper band, with counts; and the same for the lower band. No pass mark: the question is whether one value of P
    occurs across masses.
 U2 (reported) for each carrier, whether k* is a rest point of both bands (|eps'(k*)| < 1e-6); count.
"""
import sys, os, json, itertools
import numpy as np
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
wrap = lambda x: (x + np.pi) % (2 * np.pi) - np.pi
def eps_at(i, j, k, eps0):
    A = np.stack([colvec(cols[i], k)[0], colvec(cols[j], k)[0]], axis=1) / 2
    e = wrap(-np.angle(np.linalg.eigvals(A)) - eps0); return max(e), min(e)
single = {}; tabU = {}; tabL = {}; rest = 0; tot = 0
for i, j in pairs:
    A = np.stack([VK[i], VK[j]], axis=2) / 2; w = np.linalg.eigvals(A); gam = abs(w[:, 0] - w[:, 1]); m = gam.min()
    low = gam < m + 0.05
    if low.all() or int(((low != np.roll(low, 1)) & low).sum()) != 1 or m < 1e-6: continue
    mk = round(float(m), 3)
    if single.get(mk, 0) >= 200: continue
    single[mk] = single.get(mk, 0) + 1; tot += 1
    i0 = int(gam.argmin())
    # refine k* by golden section on the gap
    from scipy.optimize import minimize_scalar
    gf = lambda k: abs(np.subtract(*np.linalg.eigvals(np.stack([colvec(cols[i], k)[0], colvec(cols[j], k)[0]], axis=1) / 2)))
    ks = minimize_scalar(gf, bracket=(K[i0] - 0.02, K[i0], K[i0] + 0.02), tol=1e-13).x
    e = wrap(-np.angle(np.linalg.eigvals(np.stack([colvec(cols[i], ks)[0], colvec(cols[j], ks)[0]], axis=1) / 2)))
    e = np.sort(e); eps0 = wrap(e[0] + wrap(e[1] - e[0]) / 2)
    h = 1e-3; u0, l0 = eps_at(i, j, ks, eps0); up, lp = eps_at(i, j, ks + h, eps0); um, lm = eps_at(i, j, ks - h, eps0)
    PU = round(float(u0 * (up - 2 * u0 + um) / h ** 2), 3); PL = round(float(l0 * (lp - 2 * l0 + lm) / h ** 2), 3)
    isrest = bool((abs(up - um) / (2 * h) < 1e-6) and (abs(lp - lm) / (2 * h) < 1e-6)); rest += isrest; restm = globals().setdefault('restm', {}); restm.setdefault(mk, [0, 0]); restm[mk][0] += isrest; restm[mk][1] += 1; vel = globals().setdefault('velm', {}); vel.setdefault(mk, set()).add(round(float(abs(up - um) / (2 * h)), 3))
    tabU.setdefault(mk, {}); tabU[mk][PU] = tabU[mk].get(PU, 0) + 1
    tabL.setdefault(mk, {}); tabL[mk][PL] = tabL[mk].get(PL, 0) + 1
R = {'N': N, 'U0': {'qualifying': len(pairs), 'single-minimum massive by m': {str(k): v for k, v in sorted(single.items())}},
     'U1 upper band: m -> {P: count}': {str(k): {str(a): b for a, b in sorted(v.items())} for k, v in sorted(tabU.items())},
     'U1 lower band: m -> {P: count}': {str(k): {str(a): b for a, b in sorted(v.items())} for k, v in sorted(tabL.items())},
     'U2 rest point of both bands at k*': [int(rest), tot], 'U2 by mass [rest, all]': {str(k): v for k, v in sorted(restm.items())}, 'band speed |eps prime| at k* by mass': {str(k): sorted(v) for k, v in sorted(velm.items())}}
if N == 12:
    v = tabU.get(0.368, {}); R['W1'] = {'pass': bool(len(v) > 0 and all(0.500 < p < 0.506 for p in v)), 'values': {str(a): b for a, b in v.items()}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
