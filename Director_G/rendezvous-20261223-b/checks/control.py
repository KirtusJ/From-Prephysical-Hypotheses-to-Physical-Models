"""Alternate thermal calculation from Q. No eigenvectors or mode reductions in use."""
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thermal import Q as given_rates

R = range(3)
EVENTS = list(product((0, 1), repeat=3))


def require(test, reason):
    if not test:
        raise ValueError(reason)


def matrix(f):
    return [[f(i, j) for j in R] for i in R]


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k]*b[k][j] for k in R))


def apply(a, b):
    return [sum(r*s for r, s in zip(row, b)) for row in a]


def distance(p, pi):
    # Direct optimization over events, including the empty and full event.
    return max(sum(w*(u-v) for w, u, v in zip(event, p, pi)) for event in EVENTS)


def certify(q, weights, first=1, second=2):
    def gibbs(n):
        z = [i**n for i in weights]
        return [F(i, sum(z)) for i in z]

    pi = gibbs(5)
    X, Y = gibbs(first), gibbs(second)
    require(all(sum(q[i][j] for i in R) == 0 for j in R), "column sums")
    require(all(q[i][j] > 0 for i in R for j in R if i != j), "rates")
    ident = matrix(lambda i, j: int(i == j))
    square = mul(q, q)
    coeff = [
        matrix(lambda i, j: ident[i][j]+(3*q[i][j]+square[i][j])/2),
        matrix(lambda i, j: -2*q[i][j]-square[i][j]),
        matrix(lambda i, j: (q[i][j]+square[i][j])/2),
    ]
    # For T = sum C_j z^j, z=exp(-t), these are the exact IVP identities.
    require(matrix(lambda i, j: sum(c[i][j] for c in coeff)) == ident, "initial")
    for k, c in enumerate(coeff):
        require(mul(q, c) == matrix(lambda i, j: -k*c[i][j]), "evolution")
    require(coeff[0] == matrix(lambda i, j: pi[i]), "bath law")
    # All powers of the Pearson chi-squared difference, without orthogonality.
    def chi(p):
        rows = [apply(c, p) for c in coeff]
        rows[0] = [a-b for a, b in zip(rows[0], pi)]
        return [sum(rows[i][j]*rows[k][j]/pi[j] for i in R for k in R for j in R
                    if i+k == degree) for degree in range(5)]
    diff = [a-b for a, b in zip(chi(X), chi(Y))]
    require([s > 0 if k in (2, 4) else s == 0 for k, s in enumerate(diff)]
            == [True]*5, "Pearson coefficients")
    for pos, n in enumerate((2, 20, 96, 144, 400)):
        T = matrix(lambda i, j: sum(c[i][j]/n**k for k, c in enumerate(coeff)))
        require(min(min(row) for row in T) > 0, "strict positivity")
        gap = distance(apply(T, X), pi)-distance(apply(T, Y), pi)
        require((-1)**pos * gap > F(1, 10**7), "event comparison")


def main():
    w = (23, 26, 21)
    for order in permutations(R):
        certify(matrix(lambda i, j: given_rates[order[i]][order[j]]),
                [w[i] for i in order])
    print("PASS 6 relabelings, exact evolution identities, 5 event maxima each")
    print("Pearson gap polynomial signs at degrees 0 to 4: 0 0 + 0 +")
    for args, expected in [
        ((matrix(lambda i, j: given_rates[j][i]), w), "column sums"),
        ((matrix(lambda i, j: 2*given_rates[i][j]), w), "evolution"),
        ((given_rates, (24, 26, 21)), "bath law"),
        ((given_rates, w, 2, 1), "Pearson coefficients"),
        ((given_rates, w, 1, 1), "Pearson coefficients"),
    ]:
        try:
            certify(*args)
        except ValueError as error:
            require(str(error) == expected, "unexpected rejection")
            print("Control rejected at", expected)
        else:
            raise ValueError("control accepted")
    print("PASS 5 invalid inputs for this specific certificate rejected")


if __name__ == "__main__":
    main()
