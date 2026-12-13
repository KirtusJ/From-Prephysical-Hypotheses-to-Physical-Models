"""Mixed reference clocks. Independent Gram, polar, and decoder checks."""
from functools import cache
from math import sqrt
from pathlib import Path
import sys
import numpy as np


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


@cache
def raw():
    rows = []
    for n in range(2, 17):
        for a in range(1, 7):
            H = a*a+n-1
            for m in range(5):
                # Row sums of one matrix are a(4a+(n-1)m) and 4+(n-2+a)m.
                plus = a*a*(4*a+(n-1)*m)**2 + (n-1)*(4+(n-2+a)*m)**2
                trace = 16*(a**4+n-1) + (n-1)*(2*a*a+n-2)*m*m
                minus, rem = divmod(n*trace-plus, n-1)
                need(rem == 0 and minus >= 0, 'spectrum')
                rows.append([n, a, m, a*a, H, plus, minus, 4*n*H])
    return rows


def matrix_check():
    peak = 0
    for n, a, m, top, H, big, small, den in raw():
        p = top/H
        G = (sqrt(big)+(n-1)*sqrt(small))/den
        need(sqrt(p*p+(1-p)**2/(n-1))-1e-13 <= G <= sqrt(p)+1e-13, 'envelope')
        # Explicitly build every time-conditioned density matrix.
        clocks = []
        for i in range(n):
            v = np.ones(n)
            v[i] = a
            v /= np.linalg.norm(v)
            rho = (m*np.outer(v, v)+(4-m)*np.diag(v**2))/4
            need(abs(rho[i,i]-p) < 1e-13, 'display')
            clocks.append(rho)
        # A feasible contracted decoder and a dual bound at the uniform prior.
        X = np.hstack(clocks)/n
        U, s, V = np.linalg.svd(X, full_matrices=False)
        K = V.T @ U.T
        peak = max(peak, abs(s.sum()-G), np.linalg.norm(K.T@K-np.eye(n)))
        for i, rho in enumerate(clocks):
            block = K[i*n:(i+1)*n]
            peak = max(peak, abs(np.trace(block @ rho)-G))
        if n == 4 and a == 3:
            print('weight %.2f success %.3f coherence %.10f error %.10f' % (m/4,p,G,(1-G)/2))
            # Explicit Stinespring map on the blank and 4 tagged sectors.
            # Output label factors out, overlap on each matrix unit gives dephasing.
            for i, rho in enumerate(clocks):
                B = np.eye(n*n)[:, i*n:(i+1)*n]
                E = (K, B)
                for j in range(2):
                    for l in range(2):
                        w = np.trace(E[j] @ rho @ E[l].T)
                        peak = max(peak, abs(w - (1 if j == l else G)))
    need(peak < 1e-11, 'primal/dual')
    print('largest error %.3g' % peak)


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('MIX ')]
    need(rows==list(raw()) and len(rows)==450,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['MIX '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 450 exact rows')


if __name__ == '__main__':
    replay()
    matrix_check()
    print('PASS 450 clocks and 4 damaged logs')
