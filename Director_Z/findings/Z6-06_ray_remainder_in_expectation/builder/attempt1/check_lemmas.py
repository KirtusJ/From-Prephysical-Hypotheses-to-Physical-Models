"""Builder check for Z6-06: lemmas of a proof that sup_k |rho^a_t(k)| <= C(T,U) Phi for t Phi <= T.

Predicates (fixed before the first run; each is a sentence that can fail):
 P0 (control)  For U(k) = diag(e^{-ik}, e^{ik}) H: |tr(P_+(0)V(0)) - 1/sqrt2| < 1e-12 and
               |omega_+(pi/2) - pi/4| < 1e-12, where P_+ is the eigenprojection for lambda = e^{-i omega_+},
               omega_+ = arcsin(sin k / sqrt2), and omega_+(pi/2) is read off as -arg of that eigenvalue.
 P1 (facts)    (i) |v_a - tr(P_a V)| (v_a from the closed form for the example; for other symbols v_a is
               DEFINED by (i), so (i) is checked only on the example), (ii) |rho^+ + rho^-|, and
               (iii) |<u_a|G_t u_a> - (<w_t|i w_t'> - A)| are each < 1e-8 on every case and sample
               (tolerance basis: double roundoff in products of <= 700 2x2 unitaries, about 700*1e-16*|G|, |G|<~700).
 P2 (exact rewriting) |rho_t - sum_s tr((R_{s-1} - P_a(k_s)) V(k_s))| < 1e-8, and
               |rho_t - sum_s [ |beta_s|^2 (v_b - v_a)(k_s) + 2 Re f(k_s) alpha_s conj(beta_s) ]| < 1e-8.
 P3 (cancellation) |f conj(c) + i |M_ba|^2| < 1e-12 at every k_s used (f = i(1-conj(l_a) l_b) M_ba,
               c = l_b M_ba/(l_a - l_b)); hence Re(f conj c) = 0.
 P4 (adiabatic lemma) max_{s<=t} |beta_s| <= B Phi with B = 2K1/g + C1 T (constants of the proof, K1, K2
               estimated on a grid of 8192 points by finite differences of P; see note below).
 P5 (one-step lemma) |gamma_s - l_b(k_s) O_bb,s gamma_{s-1}| <= C1 Phi^2 for every s.
 P6 (theorem bound) max_{t: t Phi <= T} |rho_t(k)| <= Cbound(T) Phi for every sampled k, when Phi <= g/(4 K1).
 Report only (no predicate): sup|rho|/Phi per case and Phi; its growth with T for the example.
Hypothesis tested per case before any predicate: gap g = min_k |l_+ - l_-| over 8192 grid points > 0.25
 (the statement's 11 symbols had gap >= 0.3); cases failing it are discarded and counted.
Note: K1 = sup||P'||, K2 = sup||P''|| + K1^2 are finite-difference estimates, so P4 to P6 test the proved
 inequalities with estimated constants; they are numerical checks, not proofs.
Seed 20261113. Result file opened with mode 'x'.
"""
import sys, json, numpy as np

OUT = sys.argv[1]
T = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
rng = np.random.default_rng(20261113)
fout = open(OUT, 'x')
def log(*a):
    s = ' '.join(str(x) for x in a); print(s); fout.write(s + '\n'); fout.flush()

H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
def S(k): return np.diag([np.exp(-1j * k), np.exp(1j * k)])
def dS(k): return np.diag([-1j * np.exp(-1j * k), 1j * np.exp(1j * k)])
def haar():
    z = (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) / np.sqrt(2)
    q, r = np.linalg.qr(z); d = np.diag(r); return q * (d / abs(d))

cases = [('example', lambda k: S(k) @ H, lambda k: dS(k) @ H)]
for j in range(2):
    C = haar(); cases.append((f'diagC{j}', (lambda C: lambda k: S(k) @ C)(C), (lambda C: lambda k: dS(k) @ C)(C)))
for j in range(2):
    C1, C2 = haar(), haar()
    cases.append((f'SCSC{j}', (lambda a, b: lambda k: S(k) @ a @ S(k) @ b)(C1, C2),
                  (lambda a, b: lambda k: dS(k) @ a @ S(k) @ b + S(k) @ a @ dS(k) @ b)(C1, C2)))

def eig(Uk, ref=None):
    lam, vec = np.linalg.eig(Uk)
    vec = vec / np.linalg.norm(vec, axis=0)
    if ref is not None and abs(np.vdot(vec[:, 0], ref)) < abs(np.vdot(vec[:, 1], ref)):
        lam, vec = lam[::-1], vec[:, ::-1]
    return lam, vec

fails = {p: 0 for p in ['P0', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6']}
# P0 control
U0 = S(0) @ H; V0 = U0.conj().T @ (1j * (dS(0) @ H))
lam, vec = np.linalg.eig(U0); ip = np.argmin(abs(lam - 1.0))
Pp = np.outer(vec[:, ip], vec[:, ip].conj()); trPV = np.trace(Pp @ V0)
lam2, _ = np.linalg.eig(S(np.pi / 2) @ H)
wp = np.arcsin(np.sin(np.pi / 2) / np.sqrt(2))
om = -np.angle(lam2[np.argmin(abs(lam2 - np.exp(-1j * wp)))])
ok0 = abs(trPV - 1 / np.sqrt(2)) < 1e-12 and abs(om - np.pi / 4) < 1e-12
log('P0 control: tr(P_+(0)V(0)) =', trPV, ' omega_+(pi/2) =', om, ' pi/4 =', np.pi / 4, ' pass =', ok0)
if not ok0: fails['P0'] += 1

ngrid = 8192; kg = 2 * np.pi * np.arange(ngrid) / ngrid
n_ok = 0
for name, Uf, dUf in cases:
    # hypothesis: gap; constants
    def proj(k, ref):
        lam, vec = eig(Uf(k), ref); u = vec[:, 0]; return np.outer(u, u.conj()), lam, u
    gaps = []; K1 = 0; P2n = 0; vmax = 0; dv = 0
    ref = None
    for k in kg:
        lam, vec = eig(Uf(k), ref); ref = vec[:, 0]
        gaps.append(abs(lam[0] - lam[1]))
        h = 1e-4; Pm = proj(k - h, ref)[0]; P0_ = proj(k, ref)[0]; Pp_ = proj(k + h, ref)[0]
        K1 = max(K1, np.linalg.norm((Pp_ - Pm) / (2 * h), 2))
        h2 = 1e-3; Pm2 = proj(k - h2, ref)[0]; Pp2 = proj(k + h2, ref)[0]
        P2n = max(P2n, np.linalg.norm((Pp2 - 2 * P0_ + Pm2) / h2 ** 2, 2))
        Vk = Uf(k).conj().T @ (1j * dUf(k))
        va = np.real(np.vdot(vec[:, 0], Vk @ vec[:, 0])); vb = np.real(np.vdot(vec[:, 1], Vk @ vec[:, 1]))
        vmax = max(vmax, abs(va), abs(vb)); dv = max(dv, abs(va - vb))
    g = min(gaps)
    log(f'case {name}: gap g = {g:.6f}  K1 = {K1:.6f}  ||P\'\'|| = {P2n:.6f}  vmax = {vmax:.6f}  dv = {dv:.6f}')
    if not g > 0.25:
        log('  hypothesis fails (gap <= 0.25): discarded'); continue
    n_ok += 1
    K2 = P2n + K1 ** 2
    Lc = (vmax * K1 + K1 ** 2 + K2) / g + 2 * vmax * K1 / g ** 2
    C1 = K2 / 2 + 3 * K1 ** 2 / g + Lc
    Gam = K1 / g + C1 * T; B = 2 * K1 / g + C1 * T
    Lf = dv * K1 + 2 * (K1 ** 2 + K2); Lm = dv + 4 * K1; LH = 2 * Lf / g + 8 * K1 * Lm / g ** 2
    Cb = T * B ** 2 * dv + 2 * (8 * K1 * Gam / g + T * LH * Gam + 4 * T * K1 * (C1 + K1 * Gam) / g + 4 * K1 * Gam)
    log(f'  constants: C1 = {C1:.4f}  B = {B:.4f}  Cbound(T={T}) = {Cb:.4f}  Phi0 = g/(4K1) = {g / (4 * K1):.5f}')
    for N in [256, 512, 1024, 2048]:
        Phi = 2 * np.pi / N; tmax = int(np.floor(T / Phi + 1e-12))
        e1 = e2 = e3 = e3b = e4 = 0.0; supr = 0.0; worst4 = 0.0; worst5 = 0.0; worst6 = 0.0
        for k in 2 * np.pi * (np.arange(64) + 0.5) / 64:
            lam, vec = eig(Uf(k)); ua, ub = vec[:, 0], vec[:, 1]
            Pa = np.outer(ua, ua.conj()); Pb = np.eye(2) - Pa
            # gauge-fixed derivative of u_a (A = 0): u_a' = u_b <u_b|U' u_a>/(l_a - l_b)
            dUk = dUf(k); dua = ub * np.vdot(ub, dUk @ ua) / (lam[0] - lam[1])
            Pi = np.eye(2, dtype=complex); dPi = np.zeros((2, 2), complex)
            G = np.zeros((2, 2), complex); Sa = Sb = 0.0; alt = 0.0; alt2 = 0.0
            w = ua.copy(); ref = ua.copy(); alpha, beta = 1.0 + 0j, 0j; gam = beta - Phi * 0  # set below
            # gamma_0 = beta_0 - Phi c(k) alpha_0 at k_0 = k
            Mba0 = np.vdot(ub, dUk @ ua) / (lam[0] - lam[1]); c0 = lam[1] * Mba0 / (lam[0] - lam[1])
            gam = -Phi * c0; ref_b = ub.copy()
            maxbeta = 0.0
            for s in range(1, tmax + 1):
                ks = k - s * Phi; Us = Uf(ks); dUs = dUf(ks); Vs = Us.conj().T @ (1j * dUs)
                ls, vs = eig(Us, ref); usa, usb = vs[:, 0], vs[:, 1]
                # discrete gauge: keep phases continuous with previous vectors
                usa = usa * np.exp(-1j * np.angle(np.vdot(ref, usa))); usb = usb * np.exp(-1j * np.angle(np.vdot(ref_b, usb)))
                Pas = np.outer(usa, usa.conj())
                va = np.real(np.trace(Pas @ Vs)); vb = np.real(np.trace(Vs)) - va
                Rprev = np.outer(w, w.conj())
                alt += np.real(np.trace((Rprev - Pas) @ Vs))
                # O_s and alpha_s, beta_s
                Obb = np.vdot(usb, ref_b)
                wnew = Us @ w
                alpha_n = np.vdot(usa, wnew); beta_n = np.vdot(usb, wnew)
                Mba = np.vdot(usb, dUs @ usa) / (ls[0] - ls[1])
                f = 1j * (1 - np.conj(ls[0]) * ls[1]) * Mba
                c = ls[1] * Mba / (ls[0] - ls[1])
                e3 = max(e3, abs(f * np.conj(c) + 1j * abs(Mba) ** 2))
                alt2 += abs(beta_n) ** 2 * (vb - va) + 2 * np.real(f * alpha_n * np.conj(beta_n))
                gam_n = beta_n - Phi * c * alpha_n
                worst5 = max(worst5, abs(gam_n - ls[1] * Obb * gam) / (C1 * Phi ** 2))
                gam = gam_n
                maxbeta = max(maxbeta, abs(beta_n))
                # G and derivative of Pi
                G += Pi.conj().T @ Vs @ Pi
                dPi = dUs @ Pi + Us @ dPi; Pi = Us @ Pi
                Sa += va; Sb += vb
                w = wnew; ref = usa; ref_b = usb
                rho_p = np.real(np.vdot(ua, G @ ua)) - Sa
                rho_m = np.real(np.vdot(ub, G @ ub)) - Sb
                supr = max(supr, abs(rho_p))
                e1 = max(e1, abs(rho_p + rho_m))
                e4 = max(e4, abs(rho_p - alt), abs(rho_p - alt2))
                if Phi <= g / (4 * K1): worst6 = max(worst6, abs(rho_p) / (Cb * Phi))
            # fact (iii) at t = tmax, A = 0 in this gauge
            wt = Pi @ ua; dwt = dPi @ ua + Pi @ dua
            lhs = np.vdot(ua, G @ ua); rhs = np.vdot(wt, 1j * dwt)
            e2 = max(e2, abs(lhs - rhs))
            # fact (i) on example vs closed form
            if name == 'example':
                Vk = Uf(k).conj().T @ (1j * dUk)
                # identify + branch: eigenvalue nearest e^{-i arcsin(sin k/sqrt2)}
                wp = np.arcsin(np.sin(k) / np.sqrt(2)); lamk, veck = np.linalg.eig(Uf(k))
                i_ = np.argmin(abs(lamk - np.exp(-1j * wp))); u_ = veck[:, i_] / np.linalg.norm(veck[:, i_])
                e3b = max(e3b, abs(np.vdot(u_, Vk @ u_) - np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)))
            worst4 = max(worst4, maxbeta / (B * Phi))
        p1 = e1 < 1e-8 and e2 < 1e-8 and e3b < 1e-8
        p2 = e4 < 1e-8; p3 = e3 < 1e-12; p4 = worst4 <= 1; p5 = worst5 <= 1
        p6 = (Phi > g / (4 * K1)) or worst6 <= 1
        for p, v in zip(['P1', 'P2', 'P3', 'P4', 'P5', 'P6'], [p1, p2, p3, p4, p5, p6]):
            if not v: fails[p] += 1
        log(f'  Phi=2pi/{N} t<={tmax}: sup|rho|/Phi={supr / Phi:.5f}  (ii)err={e1:.1e} (iii)err={e2:.1e} (i)err={e3b:.1e}'
            f'  rewrite err={e4:.1e}  cancel err={e3:.1e}  max|beta|/(B Phi)={worst4:.4f}'
            f'  max onestep/(C1 Phi^2)={worst5:.4f}  max|rho|/(Cbound Phi)={worst6:.5f}'
            f'  [P1 {p1} P2 {p2} P3 {p3} P4 {p4} P5 {p5} P6 {p6}]')
log('cases qualifying under the gap hypothesis:', n_ok, 'of', len(cases))
log('failure counts (per case x Phi):', json.dumps(fails))
fout.close()
