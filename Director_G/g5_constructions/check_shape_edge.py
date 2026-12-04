"""Exact rational controls for the annular shape-moment obstruction."""

from fractions import Fraction as F
from math import comb, factorial


def check(condition, name):
    if not condition:
        raise ArithmeticError(name)


def beta_integral(power):
    # integral on [0,1] of u^power (1-u)^4
    return sum(F((-1)**j * comb(4, j), power+j+1) for j in range(5))


def main():
    for order in range(2, 9):
        inverse = beta_integral(order-2)/beta_integral(order)
        check(inverse == F((order+5)*(order+4), order*(order-1)),
              "inverse fourth moment")
    # On shells 2^(-j-1) <= u <= 2^(-j), j>=1, (1-u)^4>=1/16.
    # The lower bounds on the inverse moments of the constant and linear
    # profiles are respectively geometric and constant per shell.
    for j in range(1, 32):
        lo, hi = F(1, 2**(j+1)), F(1, 2**j)
        for order in (0, 1):
            mass = (hi-lo)*lo**order/(16*beta_integral(order))
            lower = mass/hi**2
            check(lower == 2**(j*(1-order))*F(1, 2**(order+5))/beta_integral(order),
                  "shell contribution")
    # Exploit the sum and a geometric majorant on the remainder for e.
    e_lo = sum(F(1, factorial(n)) for n in range(7))
    e_hi = e_lo + F(1, factorial(7))*F(8, 7)
    inner = 1-F(63, 64)**5
    source_survival = inner/e_hi
    allowed_survival = F(10, 16)/e_lo**4
    check(source_survival-allowed_survival > F(16,1000), "survival gap")
    check(16*e_lo**3*inner > 24, "moment lower bound")
    # Odd-degree Maclaurin polynomial is a pointwise lower bound on exp(-8r).
    flat_lower = sum(F((-8)**n, factorial(n)) *
                     sum(F(10*(-1)**j*comb(4,j), n+2*j+2) for j in range(5))
                     for n in range(36))
    check(flat_lower-allowed_survival > F(1048, 10000), "integrated survival gap")
    check(16*e_lo**4*flat_lower > 101, "integrated moment lower bound")
    # Normalized flat profile sqrt(5/pi)(1-r²)^2 for r<1.
    derivative_integral = 5*16*(F(1,2)-F(2,3)+F(1,4))
    check(derivative_integral == F(20,3), "flat second moment")
    for m in (F(1,3), F(1), F(5,2)):
        for t in (F(1,100), F(1,2), F(2)):
            radius = m+t
            check((radius+m)**2-4*m*radius == t**2, "Hardy weight comparison")
    print("Inverse-moment formula verified for orders 2 through 8.")
    print("31 dyadic shells checked for both divergent profiles.")
    print("Flat shape second moment = 20/3; one limiting setting forces > 24.")
    print("Full-profile integration certifies a limiting gap > 0.1048 and moment > 101.")


if __name__ == "__main__":
    main()
