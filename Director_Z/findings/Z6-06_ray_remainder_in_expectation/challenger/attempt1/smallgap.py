"""Follow-up to P1 FAIL on smallgap_rot0.03 (gap 0.06): is the growth pre-asymptotic (Landau-Zener, Phi not << gap^2)
or does sup|rho| fail to shrink as Phi -> 0 at fixed T?  T=2, rat family Phi=2pi/N, N=2^11..2^17.
k: conj.py's 75 points plus 41 points k in [-0.2,0.2] and 41 in pi+[-0.2,0.2] (avoided crossings at 0 and pi).
Predicates fixed before run:
 P1b: ratio sup|rho|(2^17)/sup|rho|(2^16) <= 0.6  (O(Phi) predicts 0.5).
 P1c: sup|rho|(2^17) * 2^17... reported as C_est = sup|rho|/Phi; no threshold (C may grow with 1/gap: not a break).
Also for smallgap_rot0.10 (gap 0.20), N = 2^11..2^14.
Command: python3 smallgap.py smallgap_result.txt"""
import numpy as np, sys

from sym import Symbol, rot, U as Uf
out = open(sys.argv[1], 'x')
def p(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n'); out.flush()
rng = np.random.default_rng(7)
kgrid = 2 * np.pi * np.arange(64) / 64
kev = np.concatenate([kgrid, np.pi / 2 + 1e-3 * np.arange(3), rng.uniform(0, 2 * np.pi, 8),
                      np.linspace(-0.2, 0.2, 41), np.pi + np.linspace(-0.2, 0.2, 41)])
def run(S, Phi, T):
    k = kev; n = len(k)
    lp, lm, up, um, Pp, Pm = S.eig(k)
    Pi = np.broadcast_to(np.eye(2, dtype=complex), (n, 2, 2)).copy()
    G = np.zeros_like(Pi); Sp = np.zeros(n); Sm = np.zeros(n); rmax = np.zeros(n)
    for s in range(1, int(np.floor(T / Phi + 1e-9)) + 1):
        ks = k - s * Phi
        Vs = S.V(ks); e = S.eig(ks)
        G += np.conj(np.swapaxes(Pi, 1, 2)) @ Vs @ Pi
        Sp += np.real(np.trace(e[4] @ Vs, axis1=1, axis2=2))
        Pi = Uf(S.factors, ks) @ Pi
        rmax = np.maximum(rmax, np.abs(np.real(np.trace(Pp @ G, axis1=1, axis2=2)) - Sp))
    return rmax
for th, Ns in ((0.03, [2**j for j in range(11, 18)]), (0.10, [2**j for j in range(11, 15)])):
    S = Symbol('smallgap_rot%.2f' % th, [('S', 1), ('C', rot(th))])
    p('# symbol', S.name, 'gap=%.4f returns=%s maxstep=%.2e' % (S.gap, S.returns, S.maxstep))
    prev = None
    for N in Ns:
        Phi = 2 * np.pi / N
        r = run(S, Phi, 2.0); m = r.max()
        p(S.name, N, '%.3e' % Phi, 'sup|rho|=%.6e' % m, 'C_est=%.3f' % (m / Phi), 'argmax k=%.4f' % kev[np.argmax(r)],
          'ratio=%s' % ('%.4f' % (m / prev) if prev else '-'))
        last_ratio = m / prev if prev else None; prev = m
    p('P1b', S.name, 'final ratio %.4f' % last_ratio, 'PASS' if last_ratio <= 0.6 else 'FAIL')
out.close()
