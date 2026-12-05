"""Exact cell integrations for the linear rendezvous packet family.

Report the commutator sum divided by c, where c=4*pi/(eps**2*s).
Gram determinants have rational coefficients. Outward root bounds give
rational enclosures; the final decimal display alone is rounded.
"""
from fractions import Fraction as F
from math import comb, isqrt


def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x*y
    return c


def derivative(a):
    return [i*x for i, x in enumerate(a) if i]


def integral(a):
    return sum(2*x/(i+1) for i, x in enumerate(a) if i % 2 == 0)


def product_integral(*polys):
    result = [F(1)]
    for poly in polys:
        result = mul(result, poly)
    return integral(result)


def sqrt_bounds(x):
    scale = 10**15
    lo = isqrt(x.numerator*scale**2 // x.denominator)
    return F(lo, scale), F(lo+1, scale)


def cell_sum(h):
    eps, a, start = F(1, 10), F(9, 10), F(1, 5)
    bump = [F((-1)**(i//2)*comb(5, i//2)) if i % 2 == 0 else F(0)
            for i in range(11)]
    phi = derivative(bump)
    psi = derivative(phi)
    lower = upper = F(0)
    count = 0
    center = start+h
    while center < a-h:
        d = [1+eps-center, -h]
        f, g = mul(d, phi), mul(d, psi)
        def inner(u, v):
            return 4*h*product_integral(d, u, v)
        det = inner(f,f)*inner(g,g)-inner(f,g)**2
        if det <= 0:
            raise ValueError("Gram control")
        first = 2*product_integral(f, derivative(g))
        remainder = h*h*(product_integral(phi,phi)-product_integral(psi,bump))
        coefficient = abs(eps**2*(first-remainder))
        lo, hi = sqrt_bounds(det)
        lower += coefficient/hi
        upper += coefficient/lo
        count += 1
        center += 2*h
    return count, lower, upper


if __name__ == "__main__":
    # 4*pi/(eps^2*s) = pi/25. Rational bracketing uses 333/106 < pi < 355/113.
    for denom, expected in [(25, 8), (50,17), (100,34), (200,69)]:
        cells, lower, upper = cell_sum(F(1,denom))
        if cells != expected or not 0 < lower <= upper:
            raise ValueError((denom,cells,lower,upper))
        lo, hi = lower*F(333,2650), upper*F(355,2825)
        print(f"h=1/{denom}, {cells} cells, lower-floor={int(lo*10000)/10000:.4f}, "
              f"upper-ceiling={-(-hi*10000//1)/10000:.4f}")
