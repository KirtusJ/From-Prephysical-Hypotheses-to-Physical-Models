r"""check_remainder_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_remainder.py (run 1, E1 failed:
the eigenvector gauge from numpy jumps near k = pi/2, see runs/run1/FAILURE_NOTE.txt). Same model, step, ring and
quantities; the band vector is now the analytic smooth gauge u_+(k) = (e^{-ik}, sqrt2 lambda(k) - e^{-ik}) / norm,
lambda(k) = e^{-i omega(k)}, omega = arcsin(sin k / sqrt 2), which solves the first row of (U(k) - lambda) u = 0 and is
smooth and 2 pi periodic.

Predicates, fixed before the first run:
 E0 (control) the analytic u_+ is an eigenvector: max_k ||U u - lambda u|| < 1e-13 on every grid used.
 E1' norm conserved to 1e-12, band-+ weight of psi_0 equal to 1 to 1e-12, and margin to the cut >= 40 sites at every t,
     for every (k0, N, sigma) run.
 E2' for sigma_k = 0.1, k0 in {0, 0.7, 1.5, 2.5}, N in {320, 640, 1280, 2560}, T = t Phi <= 2:
     m(N) = max_t |r_t| has m(2N)/m(N) <= 0.6 at each of the three halvings (basis as in run 1: 0.5 for order Phi,
     0.707 for order sqrt(Phi), 1 for order 1).
 E4 (reported) m(N)/Phi at N = 2560 for sigma_k in {0.05, 0.1, 0.2}, k0 = 0.7: the coefficient of the first-order
     term and how it depends on the width.
 E5 (reported) at k0 = 0 and 0.7 the difference of max|r_t| between the numpy gauge (run 1) and the smooth gauge.
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def Uk(k):
    return np.array([[np.exp(-1j * k), np.exp(-1j * k)], [np.exp(1j * k), -np.exp(1j * k)]]) / np.sqrt(2)
lam = lambda k: np.exp(-1j * np.arcsin(np.sin(k) / np.sqrt(2)))
def u_smooth(k):
    u = np.array([np.exp(-1j * k), np.sqrt(2) * lam(k) - np.exp(-1j * k)]); return u / np.linalg.norm(u)
def u_numpy(k):
    w, V = np.linalg.eig(Uk(k)); i = int(np.argmin(abs(w - lam(k)))); return V[:, i] / np.linalg.norm(V[:, i])
v_plus = lambda k: np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)
def run(k0, N, sig, band):
    Phi = 2 * np.pi / N; kg = 2 * np.pi * np.arange(N) / N
    Us = np.array([Uk(k) for k in kg]); B = np.array([band(k) for k in kg])
    e0 = max(np.linalg.norm(Us[j] @ B[j] - lam(kg[j]) * B[j]) for j in range(N))
    dk = (kg - k0 + np.pi) % (2 * np.pi) - np.pi
    phi = np.exp(-dk ** 2 / (4 * sig ** 2))
    psi = phi[:, None] * B; psi /= np.sqrt((abs(psi) ** 2).sum())
    bw = (abs((B.conj() * psi).sum(axis=1)) ** 2).sum()
    xs = np.arange(-N // 2, N // 2)
    def pos(ps):
        xr = np.roll(np.fft.ifft(ps, axis=0, norm='ortho'), N // 2, axis=0)
        w = (abs(xr) ** 2).sum(axis=1); return (w * xs).sum(), w
    x0, w0 = pos(psi); weights = (abs(psi) ** 2).sum(axis=1)
    cur = psi.copy(); S = np.zeros(N); rs = []; margin = N; nerr = 0.0
    for t in range(1, int(2 / Phi) + 1):
        cur = np.einsum('kab,kb->ka', Us, np.roll(cur, -1, axis=0))
        S += v_plus(kg - t * Phi)
        xt, wt = pos(cur); nerr = max(nerr, abs((abs(cur) ** 2).sum() - 1))
        occ = xs[wt > 1e-12 * wt.max()]
        margin = min(margin, int(min(occ.min() + N // 2, N // 2 - 1 - occ.max())))
        rs.append(xt - x0 - (weights * S).sum())
    rs = np.array(rs)
    return {'Phi': Phi, 'E0 max eig residual': float(e0), 'band weight - 1': float(bw - 1), 'norm error': float(nerr),
            'margin': margin, 'max |r_t|': float(abs(rs).max()), 'argmax t Phi': float((int(abs(rs).argmax()) + 1) * Phi),
            'r at T': float(rs[-1])}
R = {}; e0ok = True; e1ok = True; table = {}
for k0 in (0.0, 0.7, 1.5, 2.5):
    table[str(k0)] = {}
    for N in (320, 640, 1280, 2560):
        r = run(k0, N, 0.1, u_smooth); table[str(k0)][N] = r
        e0ok &= r['E0 max eig residual'] < 1e-13
        e1ok &= abs(r['band weight - 1']) < 1e-12 and r['norm error'] < 1e-12 and r['margin'] >= 40
ratios = {k0: [row[2 * N]['max |r_t|'] / row[N]['max |r_t|'] for N in (320, 640, 1280)] for k0, row in table.items()}
widths = {}
for sig in (0.05, 0.1, 0.2):
    r = run(0.7, 2560, sig, u_smooth); widths[sig] = {'m/Phi': r['max |r_t|'] / r['Phi'], 'margin': r['margin'],
                                                     'band weight - 1': r['band weight - 1']}
    e1ok &= abs(r['band weight - 1']) < 1e-12 and r['norm error'] < 1e-12 and r['margin'] >= 40
gauge = {}
for k0 in (0.0, 0.7):
    gauge[str(k0)] = {N: run(k0, N, 0.1, u_numpy)['max |r_t|'] - table[str(k0)][N]['max |r_t|'] for N in (320, 640, 1280)}
R['E0'] = {'pass': bool(e0ok)}
R['E1prime'] = {'pass': bool(e1ok), 'value': {k0: {N: (v['margin'], v['band weight - 1'], v['norm error']) for N, v in row.items()} for k0, row in table.items()}}
R['E2prime'] = {'pass': bool(all(x <= 0.6 for rr in ratios.values() for x in rr)), 'value': {'table': table, 'ratios': ratios}}
R['E4'] = {'pass': None, 'value': widths}
R['E5'] = {'pass': None, 'value': gauge}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k: R[k]['pass'] for k in R}))
print('ratios', json.dumps(ratios))
for k0, row in table.items():
    for N, v in row.items(): print(k0, N, '%.3e' % v['max |r_t|'], 'm/Phi=%.4f' % (v['max |r_t|'] / v['Phi']), 'at tPhi=%.3f' % v['argmax t Phi'], 'margin', v['margin'])
print('widths', json.dumps(widths)); print('gauge', json.dumps(gauge))
