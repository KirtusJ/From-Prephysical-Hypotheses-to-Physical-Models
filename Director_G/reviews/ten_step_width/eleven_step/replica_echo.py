"""Exact adverse replica and inverse-readout checks for the eleven-tick W5 walk."""
from fractions import Fraction

import numpy as np
from sympy import Poly, Rational, symbols

from character_seed import histories


def check():
    states = np.zeros((22, 256), dtype=np.int64)
    for row, paths in enumerate(histories().values()):
        for _, tag, sign in paths:
            states[row, tag] += sign

    gram = states @ states.T
    purity = Fraction(int(np.sum(gram**2)), 2048**2)
    assert purity == Fraction(6519, 65536)
    labels = np.arange(256)
    for r in labels:
        shifted = states[:, labels ^ r]
        assert int(np.sum(states*shifted)) == 2048 * int(r == 0)
        assert np.array_equal(shifted @ shifted.T, gram)
    # Fourier transformation on the register displays the classical decomposition.
    chars = np.array([[(-1)**((k&r).bit_count()%2) for r in range(256)] for k in range(256)])
    branch = states @ chars
    assert np.all(np.sum(branch**2, axis=0) == 2048)

    z = symbols("z")
    factors = [Poly(z*z-256*z+6912,z), Poly(z*z-116*z+432,z),
               Poly(z**3-396*z*z+32112*z-117760,z)]
    lo, hi = (Rational(k,10**6) for k in (3847988,3847989))
    for poly in factors:
        assert poly.count_roots(0,lo) == 0
    assert [poly.count_roots(lo,hi) for poly in factors] == [0,0,1]
    f_lo, f_hi = (1-Fraction(v)/2048 for v in (hi,lo))
    assert f_hi**1593 < Fraction(1,20) < f_lo**1592
    d = 18
    u, singular, vh = np.linalg.svd(states / np.sqrt(2048), full_matrices=False)
    schmidt = u[:, :d].T @ states @ vh[:d, :].T / np.sqrt(2048)
    filtered = (singular[d-1] / singular[:d])[:, None] * schmidt
    p_pass = np.linalg.norm(filtered)**2
    assert np.allclose(filtered, np.eye(d)*singular[d-1], rtol=0, atol=1e-12)
    fourier = np.exp(2j*np.pi*np.outer(np.arange(d),np.arange(d))/d)/np.sqrt(d)
    for amplitudes, expected in [(filtered / np.sqrt(p_pass), 1.0),
                                 (np.diag([1/np.sqrt(17)]*17 + [0]), 17/18)]:
        assert np.isclose(np.sum(abs(amplitudes.diagonal())**2), 1)
        conjugate_read = fourier.conj().T @ amplitudes @ fourier
        assert np.isclose(np.sum(abs(conjugate_read.diagonal())**2), expected)
    assert Fraction(35,36)**107 < Fraction(1,20) < Fraction(35,36)**106
    print("Filter pass probability:", p_pass, "all matched heralds at 95%: 107")
    print("256 tag translations orthogonal, identical walker Gram; zero-field ceiling in",
          (float(f_lo),float(f_hi)))
    print("95% all-success threshold: 1593 launches under the conditional rank-17 null.")


if __name__ == "__main__":
    check()
