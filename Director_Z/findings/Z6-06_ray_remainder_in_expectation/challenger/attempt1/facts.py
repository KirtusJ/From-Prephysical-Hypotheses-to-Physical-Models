"""Check of the control and exact facts (i)-(iii) of Z6-06 STATEMENT.md.  Predicates fixed before first run:
 H  : per symbol, hypotheses: gap>0 on a 2^15 grid, labels return to themselves at 2pi, max label step < gap/4
      (so continuity tracking is unambiguous). Count qualifiers.
 C0 : example: v_+(0) = 1/sqrt2 to 1e-9 (tr(P_+V) at k=0) and |lam_+-lam_-|(0) = 2 (> sqrt2 + 0.5), so the gap
      is not attained at k=0; the grid minimum of |lam_+-lam_-| is sqrt2 within 1e-6, attained near k=pi/2.
 F1 : (i) max_k |tr(P_a V) - d omega_a/dk| < 1e-6, derivative by central difference h=1e-5 on unwrapped phases
      (truncation ~h^2, roundoff ~1e-16/h; 1e-6 is >1e4 times both).
 F2 : (ii) max |rho^+_t + rho^-_t| < 1e-9, t=1..60, Phi=0.05 and Phi=2pi/97 (sum of 60 terms of size O(1); rounding ~1e-13).
 F3 : (iii) max |<u|G_t u> - (<w|i w'> - A)| < 1e-5 for t=1..30, Phi=0.07, derivatives by central difference h=1e-6
      in a gauge fixed by u[0]>0 (truncation ~h^2 t^3, roundoff ~1e-16/h).
Command: python3 facts.py ; output facts_result.txt (mode 'x').
"""
import numpy as np, sys
sys.path.insert(0, '.')
from sym import family

out = open('facts_result.txt', 'x')
def p(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')

syms = family()
q = 0
for S in syms:
    ok = S.gap > 0 and S.returns and S.maxstep < S.gap / 4
    q += ok
    p('H', S.name, 'gap=%.4f returns=%s maxstep=%.2e qualifies=%s' % (S.gap, S.returns, S.maxstep, ok))
p('H qualifying symbols: %d of %d' % (q, len(syms)))

ex = syms[0]
lp, lm, up, um, Pp, Pm = ex.eig(np.array([0.0]))
V0 = ex.V(np.array([0.0]))
vp0 = np.real(np.trace(Pp @ V0, axis1=1, axis2=2))[0]
p('C0 v_+(0)=%.12f 1/sqrt2=%.12f sep(0)=%.12f gridmin=%.10f at k=%.6f' % (vp0, 2**-0.5, abs(lp - lm)[0], ex.gap,
  ex.kref[np.argmin(abs(ex.lref - (np.linalg.eigvals(__import__('sym').U(ex.factors, ex.kref)).sum(1) - ex.lref)))]))
p('C0', 'PASS' if abs(vp0 - 2**-0.5) < 1e-9 and abs(lp - lm)[0] > 2**0.5 + 0.5 and abs(ex.gap - 2**0.5) < 1e-6 else 'FAIL')

rng = np.random.default_rng(1)
f1max = 0; f2max = 0; f3max = 0
for S in syms:
    k = rng.uniform(0, 2 * np.pi, 200); h = 1e-5
    lp, lm, up, um, Pp, Pm = S.eig(k)
    V = S.V(k)
    for sgn, P in ((0, Pp), (1, Pm)):
        tv = np.real(np.trace(P @ V, axis1=1, axis2=2))
        e1 = S.eig(k + h); e2 = S.eig(k - h)
        om1 = -np.angle(e1[sgn]); om2 = -np.angle(e2[sgn])
        d = np.angle(np.exp(1j * (om1 - om2))) / (2 * h)
        f1max = max(f1max, np.max(abs(tv - d)))
    # (ii)
    for Phi in (0.05, 2 * np.pi / 97):
        lp, lm, up, um, Pp, Pm = S.eig(k)
        Pi = np.broadcast_to(np.eye(2, dtype=complex), (len(k), 2, 2)).copy()
        G = np.zeros_like(Pi); Sp = np.zeros(len(k)); Sm = np.zeros(len(k))
        for s in range(1, 61):
            ks = k - s * Phi
            Vs = S.V(ks); G += np.conj(np.swapaxes(Pi, 1, 2)) @ Vs @ Pi
            e = S.eig(ks)
            Sp += np.real(np.trace(e[4] @ Vs, axis1=1, axis2=2)); Sm += np.real(np.trace(e[5] @ Vs, axis1=1, axis2=2))
            Pi = __import__("sym").U(S.factors, ks) @ Pi
            rp = np.real(np.trace(Pp @ G, axis1=1, axis2=2)) - Sp
            rm = np.real(np.trace(Pm @ G, axis1=1, axis2=2)) - Sm
            f2max = max(f2max, np.max(abs(rp + rm)))
    # (iii)
    from sym import U as Uf
    Phi = 0.07; h = 1e-6
    def gauge(u):
        return u * (np.conj(u[:, 0]) / abs(u[:, 0]))[:, None]
    def wvec(kk, t, a):
        e = S.eig(kk); u = gauge(e[2 + a])
        Pi = np.broadcast_to(np.eye(2, dtype=complex), (len(kk), 2, 2)).copy()
        for s in range(1, t + 1):
            Pi = Uf(S.factors, kk - s * Phi) @ Pi
        return u, (Pi @ u[:, :, None])[:, :, 0], Pi
    kk = k[:40]
    for a in (0, 1):
        for t in range(1, 31):
            u0, w0, Pi0 = wvec(kk, t, a); u1, w1, _ = wvec(kk + h, t, a); u2, w2, _ = wvec(kk - h, t, a)
            dw = (w1 - w2) / (2 * h); du = (u1 - u2) / (2 * h)
            A = np.real(np.sum(u0.conj() * 1j * du, 1))
            rhs = np.real(np.sum(w0.conj() * 1j * dw, 1)) - A
            G = np.zeros((len(kk), 2, 2), complex); Pi = np.broadcast_to(np.eye(2, dtype=complex), (len(kk), 2, 2)).copy()
            for s in range(1, t + 1):
                ks = kk - s * Phi
                G += np.conj(np.swapaxes(Pi, 1, 2)) @ S.V(ks) @ Pi
                Pi = Uf(S.factors, ks) @ Pi
            lhs = np.real(np.sum(u0.conj() * (G @ u0[:, :, None])[:, :, 0], 1))
            f3max = max(f3max, np.max(abs(lhs - rhs)))
p('F1 max|tr(P_a V) - omega_a\'| = %.3e  %s' % (f1max, 'PASS' if f1max < 1e-6 else 'FAIL'))
p('F2 max|rho+ + rho-| = %.3e  %s' % (f2max, 'PASS' if f2max < 1e-9 else 'FAIL'))
p('F3 max|<u|G u> - (<w|iw\'> - A)| = %.3e  %s' % (f3max, 'PASS' if f3max < 1e-5 else 'FAIL'))
out.close()
