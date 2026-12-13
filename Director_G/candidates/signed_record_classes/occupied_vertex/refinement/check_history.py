"""Rational certificate for the five-step cut and the continuous two-frequency construction."""

from fractions import Fraction as F
from itertools import product
from math import factorial


def atan_bounds(x, n=8):
    terms = [(-1)**k * x**(2*k+1)/(2*k+1) for k in range(2*n+1)]
    return sum(terms[:-1]), sum(terms)


a0, a1 = atan_bounds(F(1,5))
b0, b1 = atan_bounds(F(1,239))
# Machin identity: tan(4 atan(1/5))=120/119, hence
# tan(4 atan(1/5)-atan(1/239))=1, and the angle belongs to (0,pi/2).
pi0, pi1 = 16*a0-4*b1, 16*a1-4*b0


def taylor(x, parity):
    # x is in [0,1.1] at every call below. Consecutive alternating
    # Maclaurin sums give outward lower and upper bounds.
    terms = [(-1)**k * x**(2*k+parity)/factorial(2*k+parity) for k in range(13)]
    return sum(terms[:-1]), sum(terms)


def target(x):
    # (1-cos(pi x))/2. Cosine decreases on the interval used here.
    return (1-taylor(pi0*x,0)[1])/2, (1-taylor(pi1*x,0)[0])/2


def slope(x):
    # (pi/2) sin(pi x). All queried arguments lie below pi/2.
    return pi0*taylor(pi0*x,1)[0]/2, pi1*taylor(pi1*x,1)[1]/2


def triangle(x):
    return 1 - abs(x % 2 - 1)


def grid():
    profiles = []
    for first in product((0,1), repeat=5):
        path = first + tuple(1-x for x in first)
        profile = tuple(sum(path[i] != path[(i+k)%10] for i in range(10)) for k in range(6))
        assert profile[1] >= 2  # Two arcs joining opposing labels
        if profile[1] == 2:
            profiles.append(profile)
    assert len(profiles) == 10 and set(profiles) == {(0,2,4,6,8,10)}
    for k in range(11):
        x = F(k,5)
        assert triangle(9*x) == triangle(x)
    print("32 histories, 10 saturated cuts with the same triangle profile.")


def uniform_bound():
    x0 = F(1,5)
    f0, f1 = target(x0)
    delta0, delta1 = x0-f1, x0-f0
    s0, s1 = slope(x0)
    w0, w1 = (1-s1)/10, (1-s0)/10
    a0, a1 = 1+8*w0, 1+8*w1
    assert 0 < w0 < w1 < 1

    def error(x):
        f0, f1 = target(x)
        diff = triangle(9*x) - x
        lo, hi = sorted((w0*diff,w1*diff))
        return x+lo-f1, x+hi-f0

    # Concave on each affine piece. Checks of the inner knots needed for
    # the lower bound. On [1/3,1/2] the error decreases to exactly zero.
    assert all(error(x)[0] > 0 for x in [F(1,9),F(2,9),F(1,3)])
    assert slope(F(1,9))[1] < a0  # First piece increases into second
    assert slope(F(1,3))[0] > a1  # Last two pieces both decrease
    # On [1/9,2/9] affine slope = 1-10*w = f'(1/5), so maximum is delta.
    # On [2/9,1/3] use the tangent lower bound on convex f at c.
    c = F(17,72)
    d0, d1 = slope(c)
    spread = max(abs(a0-d1),abs(a1-d0))
    certified_upper = error(c)[1] + spread*max(c-F(2,9), F(1,3)-c)
    assert certified_upper < F(104,1000) < delta0
    assert F(10450849,10**8) < delta0 < delta1 < F(10450850,10**8)
    print(f"Uniform mismatch {float(delta0):.12f}; ninth-frequency weight {float(w0):.12f}.")
    print(f"Other interior piece has certified upper {float(certified_upper):.9f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    grid()
    uniform_bound()
