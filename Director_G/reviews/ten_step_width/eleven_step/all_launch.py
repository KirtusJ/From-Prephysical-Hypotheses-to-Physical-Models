"""Finite one-way verification of the known rank-18 W5 zero-field target."""
from fractions import Fraction
from itertools import product

import numpy as np
from sympy import Poly, Rational, symbols

from character_seed import histories


def replay():
    d, prime = 18, 19
    pairs = {(i, j) for i, j in product(range(d), repeat=2) if i != j}
    keys = {((i-j) % prime, (i*i-j*j) % prime) for i, j in pairs}
    assert len(keys) == len(pairs) == 306 and (0, 0) not in keys

    a = np.zeros((22, 256), dtype=np.int64)
    for i, paths in enumerate(histories().values()):
        for _, tag, sign in paths:
            a[i, tag] += sign
    svals = np.linalg.svd(a/np.sqrt(2048), compute_uv=False)[:d]
    target = np.diag(svals)
    truncated = target.copy()
    truncated[-1, -1] = 0
    truncated /= np.linalg.norm(truncated)
    omega = np.exp(2j*np.pi/prime)
    ix = np.arange(d)
    for source in (target, truncated):
        acceptance = np.linalg.norm(source.diagonal())**2 / 8
        for s in range(prime):
            basis = omega ** ((s*ix[:, None]**2 + ix[:, None]*np.arange(prime)) % prime)
            assert np.allclose(basis @ basis.conj().T / prime, np.eye(d))
            # The conditional record vectors have norm one; walker POVM scale 1/19.
            record = svals[:, None] * basis.conj()
            response = np.einsum("it,ij,jt->t",basis.conj(),source,record.conj())
            acceptance += (7/8)*sum(abs(response)**2)/prime**2
        expected = 1 if source is target else 1-(7/8)*svals[-1]**2
        assert abs(acceptance-expected) < 1e-12
        print("Direct acceptance:", acceptance)

    z = symbols("z")
    factors = [Poly(z*z-256*z+6912,z), Poly(z*z-116*z+432,z),
               Poly(z**3-396*z*z+32112*z-117760,z)]
    for f in factors:
        assert f.count_roots(Rational(2048,7), 2048) == 0
    lo, hi = (Rational(n,10**6) for n in (3847988,3847989))
    assert all(f.count_roots(0,lo) == 0 for f in factors)
    assert sum(f.count_roots(lo,hi) for f in factors) == 1
    c_lo, c_hi = [1-Fraction(7,8)*Fraction(v)/2048 for v in (hi,lo)]
    assert c_hi**1821 < Fraction(1,20) < c_lo**1820


if __name__ == "__main__":
    replay()
