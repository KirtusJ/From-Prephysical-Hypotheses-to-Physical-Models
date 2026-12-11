r"""check_pointwise.py OUT -- Director Z6, 11 December 2026. Map cell: classical limit ("no bound beyond first order").
Written after check_remainder_followup.py, whose ring results suggested that the band-+ expectation of Z5-07's
remainder is O(Phi). Observation used here (from Z5-07 Step 0): W^{-t} X W^t - X is multiplication by the 2x2 matrix
G_t(k) = sum_{s=1}^t Pi_{s-1}^* V(k_s) Pi_{s-1}, V = U^* i U', k_s = k - s Phi, Pi_s = U(k_s)...U(k_1), Pi_0 = 1.
So for psi^(k) = phi(k) u_+(k), r_t = int |phi|^2 rho_t(k) dk/2pi with the pointwise, gauge-free quantity
    rho_t(k) = tr(P_+(k) G_t(k)) - S_t^+(k),   S_t^+(k) = sum_s v_+(k_s),   v_+ = tr(P_+ V)  (= omega_+', shown below).
(tr(P_+ V) = omega_+': with U u = lambda u, <u|U^* U' u> = conj(lambda) <u|U' u> = conj(lambda) lambda', and
lambda = e^{-i omega} gives i conj(lambda) lambda' = omega'.)
Families: A, the step of G9, U = S(k) H, S(k) = diag(e^{-ik}, e^{ik}); B, U = S(k) C with C random in U(2); C,
U = S(k) C1 S(k) C2. Hypotheses of Z5-07 checked per symbol: gap g = min_k |lambda_+ - lambda_-| >= 0.3 on a
4096-point grid (0.3 is a cut for admission, not a tolerance), and the + label returns to itself around the circle.

Predicates, fixed before the first run:
 P0 (control) family A: max_k |tr(P_+ V) - cos k / sqrt(1 + cos^2 k)| < 1e-12 on the grid.
 P1 (control) family A, N = 640, k0 = 0.7, sigma = 0.1: the ring values r_t of check_remainder_followup.py (recomputed
    here by the same method) equal sum_j w_j rho_t(k_j), w_j the ring's momentum weights, to 1e-8 for every t <= 2/Phi.
 P2 family A: m(n) = sup over 64 k and t Phi <= 2 of |rho_t(k)|, Phi = 2pi/n, n = 256, 512, 1024, 2048:
    m(2n)/m(n) <= 0.6 at each halving (0.5: order Phi; 0.707: order sqrt Phi; 1: order 1).
 P3 the same for every admitted symbol of families B (draws until 6 admitted, seed 20261211) and C (until 4 admitted).
 P4 family A: the operator remainder sup ||R_t(k)||, R_t = G_t - S_t^+ P_+ - S_t^- P_-, does NOT shrink: its ratio at
    each halving is >= 0.9 (Z5-07 reports sup ||R_t|| near 2 sqrt 2 at every period).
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
def projs(Uf, k, prev):
    w, V = np.linalg.eig(Uf(k)); Ps = [np.outer(V[:, i], V[:, i].conj()) / np.vdot(V[:, i], V[:, i]).real for i in (0, 1)]
    if prev is None: i = 0 if np.angle(w[0]) >= np.angle(w[1]) else 1
    else: i = int(np.argmax([np.trace(prev @ P).real for P in Ps]))
    return Ps[i], Ps[1 - i], abs(w[0] - w[1])
def hypotheses(Uf):
    P, g, gmin = None, None, 9.0
    ks = 2 * np.pi * np.arange(4097) / 4096
    for k in ks:
        P, Q, g = projs(Uf, k, P); gmin = min(gmin, g)
        if k == 0: P0 = P
    return gmin, bool(np.linalg.norm(P - P0) < 1e-8)
def sweep(Uf, dUf, n, nk=64, T=2.0, want_op=False):
    Phi = 2 * np.pi / n; tmax = int(T / Phi); m = 0.0; mop = 0.0; rho_all = {}
    for k in 2 * np.pi * np.arange(nk) / nk + 0.013:
        Pk, Qk, _ = projs(Uf, k, None)
        Pi = np.eye(2, dtype=complex); G = np.zeros((2, 2), complex); Sp = Sm = 0.0; Pprev = Pk; rows = []
        for s in range(1, tmax + 1):
            ks = k - s * Phi; U = Uf(ks); V = U.conj().T @ (1j * dUf(ks)); Ps, Qs, _ = projs(Uf, ks, Pprev); Pprev = Ps
            G += Pi.conj().T @ V @ Pi; Sp += np.trace(Ps @ V).real; Sm += np.trace(Qs @ V).real
            rho = np.trace(Pk @ G).real - Sp; m = max(m, abs(rho)); rows.append(rho)
            if want_op: mop = max(mop, np.linalg.norm(G - Sp * Pk - Sm * Qk, 2))
            Pi = U @ Pi
        rho_all[round(k, 6)] = rows
    return m, mop, rho_all
R = {}; ns = (256, 512, 1024, 2048)
# P0
ks = 2 * np.pi * np.arange(4096) / 4096; Uf, dUf = famA(); P = None; e = 0
for k in ks:
    P, Q, _ = projs(Uf, k, P); V = Uf(k).conj().T @ (1j * dUf(k)); e = max(e, abs(np.trace(P @ V).real - np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)))
R['P0'] = {'pass': bool(e < 1e-12), 'value': e}
# P1: ring against pointwise
def ring(k0, N, sig):
    lam = lambda k: np.exp(-1j * np.arcsin(np.sin(k) / np.sqrt(2)))
    def u(k): v = np.array([np.exp(-1j * k), np.sqrt(2) * lam(k) - np.exp(-1j * k)]); return v / np.linalg.norm(v)
    Phi = 2 * np.pi / N; kg = 2 * np.pi * np.arange(N) / N; Us = np.array([Uf(k) for k in kg]); B = np.array([u(k) for k in kg])
    dk = (kg - k0 + np.pi) % (2 * np.pi) - np.pi; psi = np.exp(-dk ** 2 / (4 * sig ** 2))[:, None] * B; psi /= np.sqrt((abs(psi) ** 2).sum())
    xs = np.arange(-N // 2, N // 2)
    pos = lambda ps: ((abs(np.roll(np.fft.ifft(ps, axis=0, norm='ortho'), N // 2, axis=0)) ** 2).sum(axis=1) * xs).sum()
    x0 = pos(psi); wts = (abs(psi) ** 2).sum(axis=1); cur = psi.copy(); Sv = np.zeros(N); rs = []
    vp = lambda k: np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)
    for t in range(1, int(2 / Phi) + 1):
        cur = np.einsum('kab,kb->ka', Us, np.roll(cur, -1, axis=0)); Sv += vp(kg - t * Phi); rs.append(pos(cur) - x0 - (wts * Sv).sum())
    return np.array(rs), wts, kg, Phi
rs, wts, kg, Phi = ring(0.7, 640, 0.1)
tmax = len(rs); acc = np.zeros(tmax)
for j in np.nonzero(wts > 1e-18)[0]:
    k = kg[j]; Pk, _, _ = projs(Uf, k, None); Pi = np.eye(2, dtype=complex); G = np.zeros((2, 2), complex); Sp = 0.0; Pprev = Pk
    for s in range(1, tmax + 1):
        kss = k - s * Phi; U = Uf(kss); V = U.conj().T @ (1j * dUf(kss)); Ps, _, _ = projs(Uf, kss, Pprev); Pprev = Ps
        G += Pi.conj().T @ V @ Pi; Sp += np.trace(Ps @ V).real; acc[s - 1] += wts[j] * (np.trace(Pk @ G).real - Sp); Pi = U @ Pi
R['P1'] = {'pass': bool(abs(rs - acc).max() < 1e-8), 'value': float(abs(rs - acc).max()), 'max |r_t|': float(abs(rs).max())}
# P2, P4
mA = {}; opA = {}
for n in ns:
    m, mop, _ = sweep(Uf, dUf, n, want_op=True); mA[n] = m; opA[n] = mop
rA = [mA[2 * n] / mA[n] for n in ns[:-1]]; rop = [opA[2 * n] / opA[n] for n in ns[:-1]]
R['P2'] = {'pass': bool(max(rA) <= 0.6), 'value': {'m': mA, 'ratios': rA, 'm/Phi': {n: mA[n] * n / (2 * np.pi) for n in ns}}}
R['P4'] = {'pass': bool(min(rop) >= 0.9), 'value': {'sup op norm': opA, 'ratios': rop}}
# P3
fams = {}; drawn = {'B': 0, 'C': 0}; ok3 = True
for fam, want in (('B', 6), ('C', 4)):
    got = 0
    while got < want:
        drawn[fam] += 1
        Uf2, dUf2 = famB(haar()) if fam == 'B' else famC(haar(), haar())
        gmin, closes = hypotheses(Uf2)
        if gmin < 0.3 or not closes: continue
        got += 1; ms = {n: sweep(Uf2, dUf2, n)[0] for n in ns}; rr = [ms[2 * n] / ms[n] for n in ns[:-1]]
        ok3 &= max(rr) <= 0.6
        fams[f'{fam}{got}'] = {'gap': gmin, 'm': ms, 'ratios': rr, 'm/Phi at 2048': ms[2048] * 2048 / (2 * np.pi)}
R['P3'] = {'pass': bool(ok3), 'value': {'drawn': drawn, 'admitted': {'B': 6, 'C': 4}, 'symbols': fams}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k: R[k]['pass'] for k in R}))
print('P0', R['P0']['value'], 'P1', R['P1']['value'], R['P1']['max |r_t|'])
print('A ratios', rA, 'm/Phi', R['P2']['value']['m/Phi']); print('op', opA, rop); print('drawn', drawn)
for name, v in fams.items(): print(name, round(v['gap'], 3), [round(x, 4) for x in v['ratios']], round(v['m/Phi at 2048'], 4))
