"""Symbols U(k) as products of factors ('S', n) = diag(e^{-ink}, e^{ink}) and ('C', 2x2 unitary).
Product order: factors[0] @ factors[1] @ ...  U and U' are computed analytically (product rule).
Labels: lambda_a = e^{-i omega_a}; '+' is tracked by continuity from the eigenvalue with the smaller
omega in (-pi, pi] at k = 0; hypothesis 'labels return to themselves' is checked on a reference grid.
"""
import numpy as np

def haar(rng):
    z = (rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / abs(d))

def Smat(n, k):
    k = np.atleast_1d(k)
    out = np.zeros((len(k), 2, 2), complex)
    out[:, 0, 0] = np.exp(-1j * n * k); out[:, 1, 1] = np.exp(1j * n * k)
    return out

def dSmat(n, k):
    k = np.atleast_1d(k)
    out = np.zeros((len(k), 2, 2), complex)
    out[:, 0, 0] = -1j * n * np.exp(-1j * n * k); out[:, 1, 1] = 1j * n * np.exp(1j * n * k)
    return out

def fac(f, k, d):
    k = np.atleast_1d(k)
    if f[0] == 'S':
        return dSmat(f[1], k) if d else Smat(f[1], k)
    return np.zeros((len(k), 2, 2), complex) if d else np.broadcast_to(f[1], (len(k), 2, 2)).copy()

def U(factors, k):
    k = np.atleast_1d(k)
    M = np.broadcast_to(np.eye(2, dtype=complex), (len(k), 2, 2)).copy()
    for f in factors:
        M = M @ fac(f, k, False)
    return M

def dU(factors, k):
    k = np.atleast_1d(k)
    tot = np.zeros((len(k), 2, 2), complex)
    for j in range(len(factors)):
        M = np.broadcast_to(np.eye(2, dtype=complex), (len(k), 2, 2)).copy()
        for i, f in enumerate(factors):
            M = M @ fac(f, k, i == j)
        tot += M
    return tot

class Symbol:
    def __init__(self, name, factors, nref=1 << 15):
        self.name, self.factors = name, factors
        kr = np.linspace(0, 2 * np.pi, nref + 1)
        ev = np.linalg.eigvals(U(factors, kr))
        lab = np.zeros(nref + 1, complex)
        e0 = ev[0]; om = -np.angle(e0)
        lab[0] = e0[np.argmin(om)]
        for j in range(1, nref + 1):
            c = ev[j]; lab[j] = c[np.argmin(abs(c - lab[j - 1]))]
        other = ev.sum(1) - lab
        self.kref, self.lref = kr, lab
        self.gap = float(np.min(abs(lab - other)))
        self.returns = bool(abs(lab[-1] - lab[0]) < 1e-9)
        self.maxstep = float(np.max(abs(np.diff(lab))))
        self.nref = nref

    def eig(self, k):
        """returns lam_plus, lam_minus, u_plus, u_minus (unit), P_plus, P_minus at array k"""
        k = np.atleast_1d(k)
        w, vec = np.linalg.eig(U(self.factors, k))
        j = np.rint((np.mod(k, 2 * np.pi)) / (2 * np.pi) * self.nref).astype(int)
        ref = self.lref[j]
        ip = np.argmin(abs(w - ref[:, None]), axis=1)
        idx = np.arange(len(k))
        lp, lm = w[idx, ip], w[idx, 1 - ip]
        up, um = vec[idx, :, ip], vec[idx, :, 1 - ip]
        # U is normal; eig vectors orthonormal up to rounding when nondegenerate; renormalise
        up = up / np.linalg.norm(up, axis=1)[:, None]; um = um / np.linalg.norm(um, axis=1)[:, None]
        Pp = up[:, :, None] * up.conj()[:, None, :]; Pm = um[:, :, None] * um.conj()[:, None, :]
        return lp, lm, up, um, Pp, Pm

    def V(self, k):
        return 1j * np.conj(np.swapaxes(U(self.factors, k), 1, 2)) @ dU(self.factors, k)

H = np.array([[1, 1], [1, -1]], complex) / np.sqrt(2)

def rot(th):
    return np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]], complex)

def family(seed=20261211):
    rng = np.random.default_rng(seed)
    out = [Symbol('example', [('S', 1), ('C', H)])]
    for th in [0.3, 0.1, 0.03]:
        out.append(Symbol('smallgap_rot%.2f' % th, [('S', 1), ('C', rot(th))]))
    for i in range(4):
        out.append(Symbol('SC_haar%d' % i, [('S', 1), ('C', haar(rng))]))
    for i in range(4):
        out.append(Symbol('S1C S2C_%d' % i, [('S', 1), ('C', haar(rng)), ('S', 2), ('C', haar(rng))]))
    for i in range(4):
        out.append(Symbol('SCSCSC_%d' % i, [('S', 1), ('C', haar(rng)), ('S', 1), ('C', haar(rng)), ('S', 1), ('C', haar(rng))]))
    return out
