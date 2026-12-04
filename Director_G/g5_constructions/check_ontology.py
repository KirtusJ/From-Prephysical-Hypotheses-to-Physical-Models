"""Exact coefficients in Q[z]/(1+z+z^2+z^3+z^4), z = exp(2 pi i/5)."""
from fractions import Fraction
from itertools import product

N = 5
FIELD = range(N)
POINTS = list(product(FIELD, repeat=2))
HALF = pow(2, -1, N)


def element(terms):
    """Sum coefficient * z**exponent in the power basis 1,z,z^2,z^3."""
    counts = [Fraction(0) for _ in FIELD]
    for exponent, coefficient in terms:
        counts[exponent % N] += coefficient
    return tuple(x - counts[-1] for x in counts[:-1])


def scalar(value):
    return element([(0, value)])


def wigner_of_matrix_unit(a, b, phase, q, p):
    if (a + b - 2 * q) % N:
        return scalar(0)
    return element([(phase(a) - phase(b) - p * (a - b), Fraction(1, N))])


def fourier_of_unit(a, b, q, p):
    # F[x,a]=z^(-xa)/sqrt(N). The density kernel has denominator N.
    return element([(-((q + HALF*y)*a) + (q - HALF*y)*b - p*y,
                     Fraction(1, N**2)) for y in FIELD])


def main():
    for a, b in POINTS:
        for q, p in POINTS:
            base = lambda x: 0
            for k in FIELD:
                shear = lambda x: HALF * k * x*x
                if not (wigner_of_matrix_unit(a,b,shear,q,p) == (
                    wigner_of_matrix_unit(a,b,base,q,p-k*q))):
                    raise ValueError("quadratic shear mismatch")
            if not (fourier_of_unit(a,b,q,p) == wigner_of_matrix_unit(
                a,b,base,-p,q)):
                raise ValueError("Fourier covariance mismatch")
    # |p=0> goes through a cubic kick, then the momentum detector.
    quantum = [element([(x**3-y**3-p*(x-y), Fraction(1,N**2))
                        for x,y in POINTS]) for p in FIELD]
    classical = [Fraction(sum((3*x*x-p) % N == 0 for x in FIELD),N)
                 for p in FIELD]
    if not (quantum[0] == scalar(0) and classical[0] == Fraction(1,5)):
        raise ValueError("zero-momentum record mismatch")
    if not (quantum[1] == element([(a-b, Fraction(1, N**2))
                                  for a in (0,0,0,1,4) for b in (0,0,0,1,4)])):
        raise ValueError("cubic character sum mismatch")
    if not (quantum[1] not in [scalar(Fraction(k, N)) for k in range(N + 1)]):
        raise ValueError("five-address deterministic kick mismatch")
    if not (tuple(map(sum,zip(*quantum))) == scalar(1) and sum(classical)==1):
        raise ValueError("total momentum probability mismatch")
    print("PASS: 3125 shear and 625 Fourier identities on all matrix units.")
    print("PASS: cubic momentum-zero detector: quantum 0; derivative kick 1/5.")

if __name__ == "__main__":
    main()
