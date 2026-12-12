"""Exact polynomial exclusion and real-root isolation at p=4,6,8."""
from fractions import Fraction

import sympy as sp

from interval_walk import Interval, ROWS, certify_row, path_profiles

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Rerun without -O or -OO.")

k, t = sp.symbols("k t")


def clock_polynomial(ticks, p):
    m = p//2
    total = 0
    profiles = path_profiles(ticks,0)
    assert profiles == path_profiles(ticks,1)
    for stays, j, b, c in profiles:
        norm = j*j + b*b*k**2 + c*c*k**4 + 2*j*b*t + 2*b*c*k**2*t + 2*j*c*(2*t**2-k**2)
        independent = j + b*k**(2*m) + c*k**(4*m)
        total += k**(m*stays) * (norm**m-independent)
    return sp.Poly(total,t,k).as_expr()


def fraction(rational):
    return Fraction(int(rational.p),int(rational.q))


def certify_even(row):
    p = int(row[0])
    m = p//2
    assert p in (4,6,8)
    f3,f4,f5 = (clock_polynomial(n,p) for n in (3,4,5))
    r4 = sp.Poly(sp.resultant(f3,f4,t),k)
    r5 = sp.Poly(sp.resultant(f3,f5,t),k)
    common = r4.gcd(r5).monic()
    expected = k**2*(k+1)**2 if p==6 else k**2
    assert common.as_expr() == sp.expand(expected)
    # k>0 since the coin is fully populated. Remove the origin only.
    order = min(monomial[0] for monomial, _ in r4.terms())
    off_origin = r4.exquo(sp.Poly(k**order,k))
    isolators = sp.polys.polytools.intervals(off_origin, eps=sp.Rational(1,10**13))
    positives = [(bounds,mult) for bounds,mult in isolators if bounds[1]>0]
    assert len(positives)==2 and all(mult==1 for _,mult in positives)

    _, _, physical_k, _, _ = certify_row(row)
    print(f"p={p}: resultant degrees {r4.degree()},{r5.degree()}; gcd={sp.factor(common.as_expr())}")
    for index,(bounds,_) in enumerate(positives):
        lo, hi = map(fraction,bounds)
        assert lo>0
        K = Interval(lo,hi)
        S = K**m
        B = (1+S)**2 - (2**p)*S
        if B.hi < 0:
            assert p==6 and index==1
            print(f"  k={K.display()} excluded by B={B.display()}")
            continue
        assert B.lo>0
        cosine = (B**Fraction(1,m) - 1 - K**2)/(2*K)
        if index==0:
            assert physical_k.inside(lo,hi) and cosine.inside(-1,1)
            print(f"  k={K.display()} admitted; cos={cosine.display()}")
        else:
            assert (cosine+1).hi<0
            print(f"  k={K.display()} excluded by cos={cosine.display()}")


if __name__=="__main__":
    for row in ROWS:
        if Fraction(row[0]) in (4,6,8):
            certify_even(row)
