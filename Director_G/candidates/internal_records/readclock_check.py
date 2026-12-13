"""Terminal recovery and clock discrimination. Requires NumPy and SciPy."""
from functools import cache
from math import ceil
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import least_squares


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def nuclear(A, p):
    return np.linalg.svd(A*p, compute_uv=False).sum()


def check(A, K, p):
    # K is a feasible time-guessing amplitude map. The dual is any prior p.
    n = A.shape[1]
    need(np.min(p) >= 0 and abs(sum(p)-1) < 1e-10, 'prior')
    need(np.linalg.norm(K, 2) < 1+1e-11, 'contraction')
    v = np.diag(K@A)
    need(max(abs(v.imag)) < 1e-10 and min(v.real) >= -1e-11, 'relative phases')
    return min(v.real), nuclear(A, p)


@cache
def raw():
    rows = []
    for n in range(2, 25):
        for b in range(1, n+1):
            j = np.arange(b)
            tag = np.arange(n) % b
            basis = np.eye(b)[tag].T
            K = basis.T / np.sqrt(basis.sum(axis=1))
            p = (tag == 0)/sum(tag == 0)
            lo, hi = check(basis, K, p)
            need(abs(lo-hi) < 1e-10 and abs(lo**2-1/ceil(n/b)) < 1e-10, 'period')
            need(abs(np.mean(abs(np.diag(K@basis))**2)-b/n) < 1e-10, 'average')
            F = np.exp(2j*np.pi*np.outer(j, np.arange(n))/n)
            A = (j+1)[:, None]*F / np.linalg.norm(j+1)
            K = F.conj().T/np.sqrt(n)
            lo, hi = check(A, K, np.ones(n)/n)
            S, H = b*(b+1)//2, b*(b+1)*(2*b+1)//6
            need(abs(lo-hi) < 1e-10 and abs(lo**2-S*S/(n*H)) < 1e-10, 'Fourier')
            rows.append([n, b, ceil(n/b), b, S*S, n*H])
    return rows


def off_grid():
    # Six clock vectors with no cyclic closing relation.
    A = np.exp(1j*np.outer([0., .2, 1.35], np.arange(6)))
    A *= np.array([1., 2., 3.])[:, None]/np.sqrt(14)
    uniform = np.ones(6)/6
    def fg(p):
        L, s, R = np.linalg.svd(A*p, full_matrices=False)
        K = (L@R).conj().T
        return s.sum(), np.diag(K@A).real
    # Seek a feasible certificate with equal scores. Check it directly below.
    def prior(y):
        ex = np.exp(np.r_[y, 0.])
        return ex/ex.sum()
    def gap(y):
        _, g = fg(prior(y))
        return g[:-1]-g[-1]
    sol = least_squares(gap, np.zeros(5), gtol=1e-13, ftol=1e-13, xtol=1e-13)
    p = prior(sol.x)
    need(sol.success and min(p)>0, 'full rank dual')
    L, _, R = np.linalg.svd(A*p, full_matrices=False)
    K = (L@R).conj().T
    lo, hi = check(A, K, p)
    need(abs(hi-lo) < 2e-7 and nuclear(A, uniform) > hi+1e-4, 'dual gap')
    # Decoder tags b_t go to coordinate t and a_t to K a_t.
    ket = np.array([1., 0., 0., 1.])/np.sqrt(2)
    ideal = np.outer(ket, ket)
    for t in range(6):
        joint = np.zeros((4, 6), complex)
        joint[0] = K@A[:,t]/np.sqrt(2)
        joint[3, t] = 1/np.sqrt(2)
        dist = np.linalg.norm(joint@joint.conj().T-ideal, 'nuc')/2
        need(abs(dist-(1-np.diag(K@A)[t])/2) < 1e-12, 'Bell')
    print('off-grid amplitude', lo, hi, 'uniform dual', nuclear(A, uniform))


def adverse():
    X = np.array([[0, 1], [1, 0]])
    Z = np.diag([1, -1])
    B = np.array([[0, 1], [0, 0]])
    op = lambda a: X@a@X
    need(np.array_equal(op(Z@B@Z), Z@op(B)@Z) and np.array_equal(op(B), B.T), 'twirl')
    # A partial polar map on an incomplete support need not realize the dual.
    # Columns are e0, e0 and e1. Uniform amplitude on the first two is insufficient.
    A = np.array([[1., 1., 0.], [0., 0., 1.]])
    p = np.array([.5, .5, 0.])
    M = np.array([[1/np.sqrt(2), 0], [1/np.sqrt(2), 0], [0, 0.]])
    need(check(A, M, p)[0] == 0, 'partial map')
    M[-1, -1] = 1.
    lo, hi = check(A, M, p)
    need(abs(hi-lo) < 1e-12, 'extension')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('CLOCK ')]
    need(rows==list(raw()) and len(rows)==299,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['CLOCK '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 299 exact rows')


if __name__ == '__main__':
    replay()
    off_grid()
    adverse()
    print('PASS 299 pairs of clocks, 2 adverse controls and 4 damaged logs')
