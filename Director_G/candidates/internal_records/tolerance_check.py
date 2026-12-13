"""Fourier prefix checks and complex matrix tests. Requires NumPy."""
from functools import cache
from pathlib import Path
import sys
import numpy as np


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def prefix(q, m):
    # Correlate two histograms as polynomials, then reduce by x^(N/2)+1.
    N = q*m
    coeff = np.zeros((q, N), dtype=np.int64)
    j = np.arange(q)
    for t in range(m):
        left = np.bincount((-t*j) % N, minlength=N)
        for y in range(q):
            right = np.bincount(((t-m*y)*j) % N, minlength=N)
            # Short sparse circular convolution, including repeated powers.
            for i in np.flatnonzero(left):
                coeff[y] += left[i]*np.roll(right, i)
    small = coeff[:, :N//2] - coeff[:, N//2:]
    return int(abs(small).sum()), int((small**2).sum())


@cache
def raw():
    rows = []
    for q in (2, 4, 8, 16):
        for m in (1, 2, 4, 8, 16, 32, 64, 128):
            N = m*q
            l, p = prefix(q, m)
            for r in range(1, q):
                rows.append([q, r, m, N, q*q*m*r, l, p, int(7*N >= 220*(q-1))])
    return rows


def dense():
    # Both phases, full reader space, including non-power-of-two dimensions.
    worst = 0
    count = 0
    peak = 0
    for q in (*range(2, 12), 16):
        j = np.arange(q)
        basis = np.exp(2j*np.pi*np.outer(j, j)/q)/np.sqrt(q)
        eye = np.eye(q)
        for m in (7, 64):
            N = q*m
            W = (basis*np.exp(1j*np.pi*(2*j-q+1)/N)) @ basis.conj().T
            h = np.pi*(q-1)/N
            shift = np.roll(eye, -1, axis=0)*np.exp(-1j*np.pi*(q-1)/q)
            need(np.linalg.norm(np.linalg.matrix_power(W, m)-shift) < 1e-11, 'shift')
            for r in range(1, q):
                eps = .01 if m == 64 else .25
                beta = (eps-h*h)/(1-h*h)
                need(0 <= beta <= eps, 'floor')
                D = np.diag(np.where(j < r, 1., -1.))
                U = [D, W @ D]
                effects = np.diag(np.where(j < r, beta, 1.))
                V = eye
                for t in range(1, 34):
                    V = U[1] @ V
                    leak = np.linalg.norm(V[r:, :r], 2)
                    peak = max(peak, leak/h)
                    need(leak <= h+1e-12, 'constant drive')
                for phase in (0, 1):
                    V = eye
                    score = np.zeros_like(W)
                    for t in range(2*N):
                        score += V.conj().T @ effects @ V
                        V = U[(t+phase) % 2] @ V
                    err = np.linalg.norm(score/(2*N) - eye*(1-(1-beta)*r/q), 2)
                    need(err < 1e-10, 'contact average')
                    worst = max(worst, err)
                    count += 1
    print('both phases', count, 'max operator error %.3g, max leakage amplitude / h %.6g'
          % (worst, peak))


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('TOL ')]
    need(rows==list(raw()) and len(rows)==208,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['TOL '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 208 exact rows')


if __name__ == '__main__':
    replay()
    dense()
    print('PASS 208 exact rows, 4 corruptions rejected, 280 matrix trajectories')
