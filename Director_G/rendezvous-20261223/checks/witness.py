"""Exact certificates for two preparations of one autonomous, unital qubit.

Run with Python 3.10+. All decisions use integers or fractions, even under -O.
No floating-point eigensolver, rate fit or root finder enters the certificate.
"""
from fractions import Fraction as Q
from math import prod

RATES = (0, 1, 3)
GAMMA = 3
SIZE = 2400
G = ((1, Q(-840, 1679), Q(-2800, 12799)),
     (Q(-840, 1679), 1, Q(168, 2479)),
     (Q(-2800, 12799), Q(168, 2479), 1))
U = (2, 48, 1152)
V = (-900, Q(-9303, 4), Q(81, 2))
SAMPLES = tuple(Q(k, 12) for k in (11, 9, 7, 5, 3, 1))
I = range(3)


def check(condition, description):
    if not condition:
        raise ValueError(description)


def minors(A):
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    check((b, c, f) == (d, g, h), "matrix symmetry")
    return a, a*e-b*d, a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def positive(A):
    return all(x > 0 for x in minors(A))


def physical_gram(gamma):
    # Four times the Kossakowski matrix in congruence coordinates, S^T (4 K) S.
    return tuple(tuple((gamma + sum(RATES) - RATES[i] - RATES[j]) * G[i][j]
                       for j in I) for i in I)


def dot(a, b):
    return sum(a[i]*G[i][j]*b[j] for i in I for j in I)


def state(sign):
    return tuple(Q(U[i] + sign*V[i], SIZE) for i in I)


def advance(x, z):
    return tuple(x[i]*z**(GAMMA + RATES[i]) for i in I)


def squared_gap(z, x, y):
    a, b = advance(x, z), advance(y, z)
    return dot(a, a)-dot(b, b)


def product_coeffs():
    c = [1]
    for r in (-15, 1, 2, 3, 4, 5):
        c = [6*a-r*b for a, b in zip([0]+c, c+[0])]
    return c


def certificate():
    check(positive(G), "Gram matrix")
    check(positive(physical_gram(GAMMA)), "positive K")
    x, y = state(1), state(-1)
    check(0 < dot(y, y) < dot(x, x) < 1, "admissible and strictly ordered states")
    # Construct the polynomial directly from two squared norms, including both
    # off-diagonal entries. No use of polarization in this direction.
    c = [Q(0)]*7
    for i in I:
        for j in I:
            c[RATES[i]+RATES[j]] += G[i][j]*(x[i]*x[j]-y[i]*y[j])*Q(SIZE**2, 4)
    check(c == product_coeffs(), "exact factorization")
    roots = [Q(j, 6) for j in range(5, 0, -1)]
    check(all(squared_gap(z, x, y) == 0 for z in roots), "five ties")
    gaps = [squared_gap(z, x, y) for z in SAMPLES]
    check(all((-1)**i * g > 0 for i, g in enumerate(gaps)), "alternating order")
    # Controls are intentionally out of scope or tied. The damped spectrum
    # is strictly negative even at gamma=1, yet 4K has a negative direction.
    check(physical_gram(1)[2][2] == -1, "reject stable but inadmissible generator")
    anti = tuple(-a for a in x)
    check(all(squared_gap(z, x, anti) == 0 for z in SAMPLES), "antipodal ties")
    check(not positive(((1, 2, 0), (2, 1, 0), (0, 0, 1))), "reject bad Gram")
    return x, y, c, gaps


if __name__ == "__main__":
    x, y, c, gaps = certificate()
    print("Gram leading minors", *minors(G))
    print("4K congruence leading minors", *minors(physical_gram(GAMMA)))
    print("Squared initial radii", dot(x, x), dot(y, y))
    print("Coefficients, ascending", *c)
    print("z = exp(-t), signed difference of squared Bloch radii")
    for z, gap in zip(SAMPLES, gaps):
        print(z, gap)
    print("PASS  five simple positive-time crossings, six strict orders, three controls")
