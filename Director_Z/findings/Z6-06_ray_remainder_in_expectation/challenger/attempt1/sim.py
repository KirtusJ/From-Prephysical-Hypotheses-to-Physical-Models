"""Direct position-space check of the 'Consequence' sentence for the example U(k) = S(k) H.
Step W = U M: multiply by e^{-i Phi x}; Hadamard on C^2; component 0 moves x -> x+1, component 1 moves x -> x-1
(this is multiplication by diag(e^{-ik}, e^{ik}) under psi^(k) = sum_x e^{-ikx} psi(x)); no k-space formula used.
Initial: psi^(k) = phi(k) u_+(k), phi = c exp(4 cos(k - 0.4)), int |phi|^2 dk/2pi = 1, u_+ the statement's '+'
eigenvector (eigenvalue e^{-i arcsin(sin k/sqrt2)}), smooth periodic gauge by discrete parallel transport with the
holonomy spread evenly. Lattice x in [-L/2, L/2), L = 32768, zero outside (support never reaches the ends: checked).
Prediction: int |phi|^2 S^+_t dk/2pi, S^+_t(k) = sum_{s<=t} v_+(k - s Phi), v_+ = cos k / sqrt(1+cos^2 k), grid 4096.
Predicates fixed before run:
 Q0: norm of psi stays 1 within 1e-10 and the mass within 50 sites of either end is < 1e-20 at the final t.
 Q1: D(Phi) = max_{t Phi <= T} |<X_t> - <X_0> - prediction_t| satisfies D(2pi/4096)/D(2pi/2048) <= 0.6, T = 2 and 10.
 Q2: D(Phi) <= sup|rho| as computed in conj_result_0_4.txt for the example (N=2048: 3.577e-3 at T=2, 4.568e-3 at T=10)
     at N=2048 (the bound |int |phi|^2 rho| <= sup|rho| when int |phi|^2 = 1).
Command: python3 sim.py sim_result.txt
"""
import numpy as np, sys
out = open(sys.argv[1], 'x')
def p(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()
Nk = 4096
k = 2 * np.pi * np.arange(Nk) / Nk
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
Uk = np.zeros((Nk, 2, 2), complex)
Uk[:, 0, :] = np.exp(-1j * k)[:, None] * H[0]; Uk[:, 1, :] = np.exp(1j * k)[:, None] * H[1]
w, vec = np.linalg.eig(Uk)
target = np.exp(-1j * np.arcsin(np.sin(k) / np.sqrt(2)))
i = np.argmin(abs(w - target[:, None]), 1)
u = vec[np.arange(Nk), :, i]; u /= np.linalg.norm(u, axis=1)[:, None]
for j in range(1, Nk):
    ph = np.vdot(u[j], u[j - 1]); u[j] *= ph / abs(ph)
hol = np.vdot(u[0], u[-1] * 0 + u[Nk - 1])  # overlap of last with first, for closure
ph = np.vdot(u[Nk - 1], u[0]); gam = np.angle(ph)  # transport mismatch over the loop (one step short of closing)
u *= np.exp(1j * gam * np.arange(Nk) / Nk)[:, None]
p('gauge closure |u(2pi-dk) - u(0)| = %.3e (should be O(dk))' % np.linalg.norm(u[-1] - u[0]))
phi = np.exp(4 * np.cos(k - 0.4)); phi /= np.sqrt(np.mean(abs(phi) ** 2))
psihat = phi[:, None] * u
L = 32768
x = np.arange(-L // 2, L // 2)
# psi(x) = int e^{ikx} psihat dk/2pi = (1/Nk) sum_j e^{i k_j x} psihat_j
c = np.fft.ifft(psihat, axis=0)  # c[m] = (1/Nk) sum_j psihat_j e^{2 pi i j m/Nk}, x = m mod Nk
psi0 = np.zeros((L, 2), complex)
for m in range(-Nk // 2, Nk // 2):
    psi0[m + L // 2] = c[m % Nk]
p('initial norm %.15f, tail |psi(x)|^2 for |x|>200: %.2e' % (np.sum(abs(psi0) ** 2), np.sum(abs(psi0[np.abs(x) > 200]) ** 2)))
vp = np.cos(k) / np.sqrt(1 + np.cos(k) ** 2)
def vplus(kk):
    return np.cos(kk) / np.sqrt(1 + np.cos(kk) ** 2)
sup_rho = {2: 3.577e-3, 10: 4.568e-3}
D = {}
for T in (2, 10):
    for N in (256, 512, 1024, 2048, 4096):
        Phi = 2 * np.pi / N
        psi = psi0.copy(); X0 = np.sum(x * np.sum(abs(psi) ** 2, 1))
        S = np.zeros(Nk); dmax = 0
        tmax = int(np.floor(T / Phi + 1e-9))
        Mph = np.exp(-1j * Phi * x)
        for t in range(1, tmax + 1):
            psi = psi * Mph[:, None]
            psi = psi @ H.T
            a = np.zeros_like(psi)
            a[1:, 0] = psi[:-1, 0]; a[:-1, 1] = psi[1:, 1]
            psi = a
            S += vplus(k - t * Phi)
            Xt = np.sum(x * np.sum(abs(psi) ** 2, 1))
            pred = np.mean(abs(phi) ** 2 * S)
            dmax = max(dmax, abs(Xt - X0 - pred))
        nrm = np.sum(abs(psi) ** 2); edge = np.sum(abs(psi[:50]) ** 2) + np.sum(abs(psi[-50:]) ** 2)
        D[(T, N)] = dmax
        p('T=%d N=%d Phi=%.5f t_max=%d  D=%.6e  D/Phi=%.4f  norm-1=%.1e edge=%.1e Q0 %s' % (T, N, Phi, tmax, dmax, dmax / Phi,
          nrm - 1, edge, 'PASS' if abs(nrm - 1) < 1e-10 and edge < 1e-20 else 'FAIL'))
    r = D[(T, 4096)] / D[(T, 2048)]
    p('Q1 T=%d ratio %.4f %s' % (T, r, 'PASS' if r <= 0.6 else 'FAIL'))
    p('Q2 T=%d D(2048)=%.4e sup|rho|=%.4e %s' % (T, D[(T, 2048)], sup_rho[T], 'PASS' if D[(T, 2048)] <= sup_rho[T] else 'FAIL'))
out.close()
