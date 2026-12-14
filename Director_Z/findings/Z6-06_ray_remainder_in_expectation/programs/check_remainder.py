r"""check_remainder.py OUT -- Director Z6, 11 December 2026. Map cell: the classical limit ("no bound beyond first order").
Z5-07 proves, as operators, W^{-t} X W^t - X = S_t^+(K) P_+(K) + S_t^-(K) P_-(K) + R_t(K) with ||R_t|| <= C(T) for
t Phi <= T (O(1) sites against a ray of length O(T/Phi)). Question: for a packet that starts in band +, is the
expectation r_t = <psi_0 | R_t | psi_0> = <X_t> - <X_0> - sum_k |psi_0(k)|^2 S_t^+(k) still O(1), or does it vanish
as Phi -> 0? (In one dimension there is no Berry curvature, so the semiclassical centre has no anomalous velocity;
that is the reason to expect a smaller term, not a proof.)

Model: the step of G9, U(k) = 2^{-1/2} [[e^{-ik}, e^{-ik}], [e^{ik}, -e^{ik}]], W = U M, M = e^{-i Phi x}, on a ring
of N sites with Phi = 2 pi / N, so that (W f)^(k_j) = U(k_j) f^(k_{j+1}) exactly on the grid k_j = 2 pi j / N.
Band +: eigenvalue e^{-i omega(k)}, omega = arcsin(sin k / sqrt 2), v_+ = cos k / sqrt(1 + cos^2 k).
Packet: psi_0^(k) = phi(k) u_+(k), phi Gaussian of fixed width sigma_k = 0.1 about k0, u_+ a unit eigenvector (any
gauge: r_t does not depend on it). Position from the unitary DFT on x in [-N/2, N/2).

Predicates, fixed before the first run:
 E1 (control, exactness) norm conserved to 1e-12 and the band-+ weight of psi_0 is 1 to 1e-12; the packet stays at
    least 40 sites from the ring's cut at every t (reported margin).
 E2 for N = 320, 640, 1280 (Phi halved twice), T = t Phi <= 2, k0 in {0, 0.7, 1.5}: m(N) = max_t |r_t|. Predicate:
    m(1280)/m(640) <= 0.6 and m(640)/m(320) <= 0.6 for every k0 (basis: a term of order Phi gives ratio 0.5, order
    sqrt(Phi) gives 0.707, order 1 gives 1; 0.6 separates the first from the other two).
 E3 (reported only) the same with S_t^+(k0) in place of the packet average, to show the size of the width term.
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def Uk(k):
    return np.array([[np.exp(-1j * k), np.exp(-1j * k)], [np.exp(1j * k), -np.exp(1j * k)]]) / np.sqrt(2)
def band_plus(k):
    w, V = np.linalg.eig(Uk(k)); target = np.exp(-1j * np.arcsin(np.sin(k) / np.sqrt(2)))
    i = int(np.argmin(abs(w - target))); u = V[:, i]; return u / np.linalg.norm(u)
v_plus = lambda k: np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)
R = {}; ok1 = True; e1 = {}; table = {}
for k0 in (0.0, 0.7, 1.5):
    row = {}
    for N in (320, 640, 1280):
        Phi = 2 * np.pi / N; kg = 2 * np.pi * np.arange(N) / N
        Us = np.array([Uk(k) for k in kg])
        dk = (kg - k0 + np.pi) % (2 * np.pi) - np.pi
        phi = np.exp(-dk ** 2 / (4 * 0.1 ** 2))
        psi = np.array([phi[j] * band_plus(kg[j]) for j in range(N)]); psi /= np.sqrt((abs(psi) ** 2).sum())
        P = np.array([np.outer(band_plus(k), band_plus(k).conj()) for k in kg])
        bw = sum((abs(P[j] @ psi[j]) ** 2).sum() for j in range(N)).real
        xs = np.arange(-N // 2, N // 2)
        def pos(ps):
            xr = np.fft.ifft(ps, axis=0, norm='ortho')        # x = 0..N-1 for e^{+ikx}
            xr = np.roll(xr, N // 2, axis=0)                 # now index i <-> x = i - N/2
            w = (abs(xr) ** 2).sum(axis=1); return (w * xs).sum(), w
        x0, w0 = pos(psi); weights = (abs(psi) ** 2).sum(axis=1)
        tmax = int(2 / Phi); rs, rs0, margin = [], [], N
        cur = psi.copy(); S = np.zeros(N)
        for t in range(1, tmax + 1):
            cur = np.einsum('kab,kb->ka', Us, np.roll(cur, -1, axis=0))
            S += v_plus((kg - t * Phi))
            xt, wt = pos(cur)
            nrm = (abs(cur) ** 2).sum(); ok1 &= abs(nrm - 1) < 1e-12
            occ = xs[wt > 1e-12 * wt.max()]
            margin = min(margin, int(min(occ.min() + N // 2, N // 2 - 1 - occ.max())))
            rs.append(xt - x0 - (weights * S).sum())
            rs0.append(xt - x0 - sum(v_plus(k0 - s * Phi) for s in range(1, t + 1)))
        ok1 &= abs(bw - 1) < 1e-12 and margin >= 40
        row[N] = {'Phi': Phi, 'max |r_t|': float(max(abs(np.array(rs)))), 'max |r_t| with S(k0)': float(max(abs(np.array(rs0)))),
                  'r at t = T/Phi': float(rs[-1]), 'margin (sites)': margin, 'band weight - 1': float(bw - 1)}
    table[str(k0)] = row
ratios = {k0: [row[640]['max |r_t|'] / row[320]['max |r_t|'], row[1280]['max |r_t|'] / row[640]['max |r_t|']] for k0, row in table.items()}
ok2 = all(r <= 0.6 for rr in ratios.values() for r in rr)
R['E1'] = {'pass': bool(ok1), 'value': {k0: {N: (v['margin (sites)'], v['band weight - 1']) for N, v in row.items()} for k0, row in table.items()}}
R['E2'] = {'pass': bool(ok2), 'value': {'table': table, 'ratios': ratios}}
R['E3'] = {'pass': None, 'value': 'reported in the table as "max |r_t| with S(k0)"'}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({'E1': R['E1']['pass'], 'E2': R['E2']['pass'], 'ratios': ratios}))
for k0, row in table.items():
    for N, v in row.items(): print(k0, N, round(v['Phi'], 5), '%.3e' % v['max |r_t|'], '%.3e' % v['max |r_t| with S(k0)'], v['margin (sites)'])
