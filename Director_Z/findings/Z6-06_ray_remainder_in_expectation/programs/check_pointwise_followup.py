r"""check_pointwise_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_pointwise.py (pointwise run 1:
P0 failed because the start label picked the - band at k = 0; see runs/pointwise_run1/FAILURE_NOTE.txt). Same
definitions, families, admission rule, seed and grids. Changes: the label at k = 0 for family A is the eigenvalue
nearest 1 (lambda_+(0) = e^{-i omega(0)} = 1); in the sweeps both bands are followed from every starting k, and rho
is computed for each: rho^a_t(k) = tr(P_a(k) G_t(k)) - S^a_t(k), a = +, -.

Predicates, fixed before the first run:
 P0' family A, + label fixed at k = 0 by lambda nearest 1 and tracked: max_k |tr(P_+ V) - cos k / sqrt(1 + cos^2 k)|
     < 1e-12 on 4096 points.
 P2' family A: for each band a, m_a(n) = sup over 64 k and t Phi <= 2 of |rho^a_t(k)|; m_a(2n)/m_a(n) <= 0.6 at each
     halving n = 256 -> 2048.
 P3' the same for both bands of every admitted symbol of families B (6) and C (4), drawn as in run 1.
 P5  (exact identity, holds for any unitary U) rho^+_t + rho^-_t = tr G_t - S^+_t - S^-_t = 0 to 1e-9, since
     tr G_t = sum_s tr V(k_s) = sum_s (v_+ + v_-)(k_s). Checked at every point of every sweep.
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
rng = np.random.default_rng(20261211)
S = lambda k: np.diag([np.exp(-1j * k), np.exp(1j * k)])
dS = lambda k: np.diag([-1j * np.exp(-1j * k), 1j * np.exp(1j * k)])
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
def haar():
    z = (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) / np.sqrt(2); q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))
def famA(): return (lambda k: S(k) @ H, lambda k: dS(k) @ H)
def famB(C): return (lambda k: S(k) @ C, lambda k: dS(k) @ C)
def famC(C1, C2): return (lambda k: S(k) @ C1 @ S(k) @ C2, lambda k: dS(k) @ C1 @ S(k) @ C2 + S(k) @ C1 @ dS(k) @ C2)
def eigP(Uf, k):
    w, V = np.linalg.eig(Uf(k)); return w, [np.outer(V[:, i], V[:, i].conj()) / np.vdot(V[:, i], V[:, i]).real for i in (0, 1)]
def track(Uf, k, prev):
    w, Ps = eigP(Uf, k); i = int(np.argmax([np.trace(prev @ P).real for P in Ps])); return Ps[i], Ps[1 - i], abs(w[0] - w[1])
def hypotheses(Uf):
    w, Ps = eigP(Uf, 0.0); P = P0 = Ps[0]; gmin = abs(w[0] - w[1])
    for k in 2 * np.pi * np.arange(1, 4097) / 4096:
        P, Q, g = track(Uf, k, P); gmin = min(gmin, g)
    return gmin, bool(np.linalg.norm(P - P0) < 1e-8)
def sweep(Uf, dUf, n, nk=64, T=2.0):
    Phi = 2 * np.pi / n; tmax = int(T / Phi); m = [0.0, 0.0]; e5 = 0.0
    for k in 2 * np.pi * np.arange(nk) / nk + 0.013:
        w, Ps = eigP(Uf, k); Pa = Ps
        Pi = np.eye(2, dtype=complex); G = np.zeros((2, 2), complex); Sa = [0.0, 0.0]; prev = Pa[0]
        for s in range(1, tmax + 1):
            ks = k - s * Phi; U = Uf(ks); V = U.conj().T @ (1j * dUf(ks)); P0s, P1s, _ = track(Uf, ks, prev); prev = P0s
            G += Pi.conj().T @ V @ Pi; Sa[0] += np.trace(P0s @ V).real; Sa[1] += np.trace(P1s @ V).real
            rho = [np.trace(Pa[a] @ G).real - Sa[a] for a in (0, 1)]
            m = [max(m[a], abs(rho[a])) for a in (0, 1)]; e5 = max(e5, abs(rho[0] + rho[1]))
            Pi = U @ Pi
    return m, e5
R = {}; ns = (256, 512, 1024, 2048); E5 = 0.0
Uf, dUf = famA(); w, Ps = eigP(Uf, 0.0); P = Ps[int(np.argmin(abs(w - 1)))]; e = 0.0
for k in 2 * np.pi * np.arange(4096) / 4096:
    if k > 0: P, _, _ = track(Uf, k, P)
    V = Uf(k).conj().T @ (1j * dUf(k)); e = max(e, abs(np.trace(P @ V).real - np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)))
R['P0prime'] = {'pass': bool(e < 1e-12), 'value': e}
def study(Uf, dUf):
    global E5
    ms = {}
    for n in ns:
        m, e5 = sweep(Uf, dUf, n); ms[n] = m; E5 = max(E5, e5)
    rr = [[ms[2 * n][a] / ms[n][a] for n in ns[:-1]] for a in (0, 1)]
    return ms, rr
msA, rrA = study(Uf, dUf)
R['P2prime'] = {'pass': bool(max(max(r) for r in rrA) <= 0.6), 'value': {'m': msA, 'ratios (band 0, band 1)': rrA,
                'm/Phi at 2048': [msA[2048][a] * 2048 / (2 * np.pi) for a in (0, 1)]}}
fams = {}; drawn = {'B': 0, 'C': 0}; ok3 = True
for fam, want in (('B', 6), ('C', 4)):
    got = 0
    while got < want:
        drawn[fam] += 1
        Uf2, dUf2 = famB(haar()) if fam == 'B' else famC(haar(), haar())
        gmin, closes = hypotheses(Uf2)
        if gmin < 0.3 or not closes: continue
        got += 1; ms, rr = study(Uf2, dUf2); ok3 &= max(max(r) for r in rr) <= 0.6
        fams[f'{fam}{got}'] = {'gap': gmin, 'ratios': rr, 'm/Phi at 2048': [ms[2048][a] * 2048 / (2 * np.pi) for a in (0, 1)]}
R['P3prime'] = {'pass': bool(ok3), 'value': {'drawn': drawn, 'symbols': fams}}
R['P5'] = {'pass': bool(E5 < 1e-9), 'value': E5}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k: R[k]['pass'] for k in R}))
print('P0prime', e, 'P5', E5); print('A', rrA, R['P2prime']['value']['m/Phi at 2048']); print('drawn', drawn)
for name, v in fams.items(): print(name, round(v['gap'], 3), [[round(x, 4) for x in r] for r in v['ratios']], [round(x, 3) for x in v['m/Phi at 2048']])
