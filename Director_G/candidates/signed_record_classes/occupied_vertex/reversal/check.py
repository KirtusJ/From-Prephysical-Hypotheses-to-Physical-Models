"""Exact four-history dark ports, classical phase controls and double-null success."""
from itertools import product
from math import ceil, log, log1p

import numpy as np
import sympy as sp

H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
X = sp.Matrix([[0, 1], [1, 0]])
S = sp.diag(1, sp.I)
start = sp.eye(2)[:, 0]


def check_null_instrument():
    a, b = sp.symbols("a b", nonzero=True)
    t = sp.symbols("t", nonnegative=True)
    M1, M2 = sp.diag(1, sp.sqrt(t)*a), sp.diag(1, sp.sqrt(t)*b)
    assert X*M2*X*M1 == sp.sqrt(t)*sp.diag(b, a)
    # Each branch phase has unit modulus. The first sign is fair in all cases.
    for phases, expected in (([(1, 1), (-1, -1)], 1),
                             (list(product((1, -1), repeat=2)), 0),
                             ([(1, -1), (-1, 1)], -1)):
        assert all(sum(pair[k] for pair in phases) == 0 for k in (0, 1))
        assert sum(x*y for x, y in phases) == len(phases)*expected


def dark_read():
    # Address order 0,A,B,C: no exposure, latest, middle, earliest.
    marks = []
    for exposed in (None, 2, 1, 0):
        wave = start
        for tick in range(3):
            wave = (S*H if tick == exposed else S)*wave
        marks.append(sp.simplify(S.H*wave))
    u, a, b, c = marks
    assert u == start and a == H*start and b == S*H*start and c == H*X*start
    s = sp.sqrt(2)
    # These are read bras. Each squared amplitude has the initial four-arm 1/4.
    dark = sp.Matrix([[1, -1/s, 0, -1/s],
                      [0, -(1+sp.I)/2, 1, -(1-sp.I)/2]]) / s
    columns = sp.Matrix.hstack(*marks).T
    assert (dark*columns).applyfunc(sp.simplify) == sp.zeros(2)
    for row in range(2):
        assert sp.simplify((dark[row,:]*dark[row,:].H)[0]) == 1
    dark_rates = (dark*sp.ones(4, 1)/2).applyfunc(lambda a: sp.simplify(a*sp.conjugate(a)))
    classical_floor = (3-2*s)/16
    assert sp.simplify(sum(dark_rates)/2-classical_floor) == 0
    pair_settings = [(0,1,0), (0,3,0), (2,1,1), (2,3,-1), (1,3,3)]
    gram = sp.Matrix.hstack(*marks).H * sp.Matrix.hstack(*marks)
    scores = [sp.re(sp.expand_complex(sp.exp(sp.I*sp.pi*k/4)*gram[i,j]))
              for i, j, k in pair_settings]
    assert sp.simplify(sum(scores)/10+sp.Rational(1,2)-(sp.Rational(1,2)+s/5)) == 0
    # Opposite phases or an input-independent loss cannot improve the pass statistic
    # when no-clicks count as failures. Check the expanded observable independently.
    num = np.array(dark).astype(complex)
    rng = np.random.default_rng(321)
    ph = np.exp(2j*np.pi*rng.random((4096, 4)))
    d = (abs(ph@num.T/2)**2).mean(axis=1)
    _, A, B, C = ph.T
    O = ph[:,0]
    prod = np.conjugate(A)*C
    expanded = 4 + prod.real + prod.imag - np.sqrt(2)*(np.conjugate(O)*(A+C)).real
    expanded -= (np.conjugate(B)*((1+1j)*A+(1-1j)*C)).real
    assert np.max(abs(expanded-16*d)) < 1e-13
    assert d.min() >= float(classical_floor)
    required = ceil(log(.01)/log1p(-float(classical_floor)))
    assert (1-float(classical_floor))**required <= .01 < (1-float(classical_floor))**(required-1)
    print(f"Both coherent dark rates zero. Sharp classical mean {float(classical_floor):.12f}.")
    print(f"At zero systematic allowance, {required} consecutive registered passes have null probability <= .01.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use normal assertion-enabled Python.")
    check_null_instrument()
    dark_read()
