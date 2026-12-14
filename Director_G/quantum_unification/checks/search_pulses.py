"""Rediscover trial functions in Q7, section 16. Requires NumPy.

Writes a candidate table as JSON to stdout only after exact checks.
Floating arithmetic is used to find a vector, never to certify it. The
matrix solve can be ill conditioned. Rounded fits differ across platforms.
The replay uses frontier.py on a fixed table and does not call this file.
"""
from pathlib import Path
from math import atanh, exp, pi, sqrt
import json
import sys
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from frontier import D, verify

def search(b):
    k = 72
    z = np.r_[-1., 1j*2.**(np.arange(-k, k+1)*np.log2(1.5))]
    m = len(z)-1
    # Partial fractions for B(t)/(1+t). The first pole is at -1.
    d = z.conj()[:, None]-z[None, :]
    d[0, 0] = 1
    l = np.log(-z)
    G = (l[None, :]-l.conj()[:, None])/d
    G[0, 0] = 1
    E = (z*l - (z*l).conj()[:, None])/d/2
    H = -2j*pi/d
    # Adjacent differences guarantee sum s_j = 0 before quantization.
    q = np.eye(m)[:, :m-1]-np.eye(m)[:, 1:]
    T = (z[1:]/(1+z[1:]))[:, None]*q
    U = np.r_[-T.sum(0)[None, :], T]
    h0 = U[0]
    a = U.conj().T@G@U
    e = q.T@E[1:, 1:]@q
    c = T.conj().T@H[1:, 1:]@T
    t = sqrt(b/(b+2))
    beta = 2*exp(-2*(atanh(t)/t if t else 1))
    # Minimize the positive quadratic deficit subject to B(-1) = 1.
    A = c-a+beta*(b*a+e)
    x = np.linalg.solve(A, h0.conj())
    x = x/(h0@x)
    vals = np.r_[x[0], x[1:]-x[:-1], -x[-1]]
    ps = [[int(round(v.real*D)), int(round(v.imag*D))] for v in vals]
    ps[k] = [-sum(v[j] for i, v in enumerate(ps) if i != k) for j in (0, 1)]
    verify(ps, b)
    return ps

if __name__ == '__main__':
    print(json.dumps({str(b):search(b) for b in (0, 1, 100)}))
