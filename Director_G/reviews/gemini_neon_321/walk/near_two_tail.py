"""Symbolically cross-check both clock-four limiting tail identities and bounds.

Run python -IB check_tail.py with SymPy. The constant x is v^2, where
v=min(u,1/u). The residual is unnormalized; its divisor (1+x)^4 is positive.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

import sympy as sp


if not __debug__:
    raise SystemExit("Enable assertions to check the certificate.")


def profiles(start):
    groups = {}
    for word in product((0, 1), repeat=4):
        prev = start
        counts = [0] * 4
        for rail in word:
            counts[2*rail + prev] += 1
            prev = rail
        groups.setdefault((sum(word), prev), []).append(counts)
    result = []
    for paths in groups.values():
        if len(paths) == 1:
            continue
        base = min(paths, key=lambda h: h[3])
        mult = Counter()
        for h in paths:
            d = h[3] - base[3]
            assert [a - b for a, b in zip(h, base)] == [d, -d, -d, d]
            mult[d] += 1
        result.append((base[0] + base[3], tuple(mult[j] for j in range(1 + max(mult)))))
    return sorted(result)


def reverse(items):
    return sorted((4 - e - 2*(len(cs) - 1), cs[::-1]) for e, cs in items)


def symbolic():
    x, lx, l2, l3 = sp.symbols("x log_x log_2 log_3")
    l1, lh, ld = sp.symbols("log_1_minus_x log_1_minus_x_over_2 log_1_minus_2x")
    # d(delta)/dp following exact tick three at p=2.
    D = x*(x - 1)*lx - 4*x*l2 - (1-x)**2*l1
    direct_items = sorted([(2, (3,)), (0, (1, 2)), (1, (2, 1)), (1, (2, 1))])
    assert profiles(0) == profiles(1) == direct_items
    log_base = {(3,): l3, (1,2): ld, (2,1): l2+lh}
    def slope(items):
        total = 0
        for e, cs in items:
            j = cs[0]
            b = 0 if len(cs) == 1 else cs[1]
            g = (j - b*x)**2
            total += x**e*(sp.Rational(e,2)*lx*(g-j-b*x**2)
                            + g*log_base[cs] + j*b*D - b*x**2*lx)
        return total
    phi1, phih, phid = (1-x)**2*l1, (1-x/2)**2*lh, (1-2*x)**2*ld
    direct = (9*l3 + (-24+2*x)*l2 - 2*(1-x)*lx
              + (phid+8*x*phih-(2+4*x)*phi1)/x**2)
    reciprocal = (9*l3 + (-12-12*x+x**2)*l2 + x*(x-4)*lx
                  + 4*phih + (2*phid-(4+2*x)*phi1)/x)
    assert sp.expand(slope(direct_items) - x**2*direct) == 0
    assert sp.expand(slope(reverse(direct_items)) - x**2*reciprocal) == 0
    quadratic = lambda k: -k + 3*k**2/2
    trunc = {ld: quadratic(2*x)/(1-2*x)**2,
             l1: quadratic(x)/(1-x)**2,
             lh: quadratic(x/2)/(1-x/2)**2}
    assert sp.simplify(((phid+8*x*phih-(2+4*x)*phi1)/x**2).subs(trunc) - (3-3*x)) == 0
    assert sp.simplify((4*phih+(2*phid-(4+2*x)*phi1)/x).subs(trunc)
                       - (6*x-3*x**2/2)) == 0
    n = sp.symbols("n", integer=True, positive=True)
    # Taylor coefficient for y^n, n>=3.
    assert sp.simplify(-1/n + 2/(n-1) - 1/(n-2) + 2/(n*(n-1)*(n-2))) == 0


def rational_bounds():
    h = Q(1, 1024)
    # After truncation |phi(y) + y - 3y²/2| <= y³/[3(1-y)].
    # Direct error ≤ 4x and reciprocal error ≤ 7x², 0<x≤h.
    assert (8 + h + (2+4*h))/(3*(1-2*h)) < 4
    assert (h/2 + 16 + 4+2*h)/(3*(1-2*h)) < 7
    # log2 = 2 atanh(1/3) in (2/3, 25/36), log3=2 atanh(1/2)>1.
    lo2 = Q(2,3)
    upper2 = lo2 + 2*Q(1,3)**3/(3*(1-Q(1,3)**2))
    assert upper2 < Q(7,10)
    direct_lower = 9 - 24*upper2 + 20*(1-h)*lo2 + 3-7*h
    reciprocal_lower = 9 - (12+12*h)*upper2 - 7*h*h
    assert direct_lower > 8 and reciprocal_lower > Q(1,2)
    print("Both sharp starts, both orientations and both Taylor expansions checked.")
    print("For 0<v<=1/32: direct dF4/dp /v^4 > 8; reciprocal > 1/2.")


if __name__ == "__main__":
    symbolic()
    rational_bounds()
