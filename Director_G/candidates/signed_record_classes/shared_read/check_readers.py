"""Exact operator checks for the two-qubit square and two noisy readers (SymPy)."""
from itertools import combinations, product
from sympy import I, Matrix, Rational, diag, eye, kronecker_product as kron, sqrt, zeros

H = Matrix([[1, 1], [1, -1]]) / sqrt(2)
X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = diag(1, -1)
ID = eye(4)
SIGNS = (1, -1)
SQUARE = (
    (kron(Z, eye(2)), kron(eye(2), Z), kron(Z, Z)),
    (kron(eye(2), X), kron(X, eye(2)), kron(X, X)),
    (kron(Z, X), kron(X, Z), kron(Y, Y)),
)


def refinements(shared, other, sign):
    return [(ID + sign*shared)*(ID + t*other)/4 for t in SIGNS]


def tagged_read(observable):
    conditional = diag(ID, observable)
    assert all(v in (-1, 0, 1) for v in conditional)
    assert conditional.T*conditional == eye(8)
    basis_change = kron(H, ID)
    return basis_change*conditional*basis_change


def square_checks():
    contexts = list(SQUARE) + list(zip(*SQUARE))
    for n, context in enumerate(contexts):
        assert all(a*b == b*a for a, b in combinations(context, 2))
        assert context[0]*context[1]*context[2] == (-1 if n == 5 else 1)*ID
        for op in context:
            read = tagged_read(op)
            assert read[:4,:4] == (ID+op)/2 and read[4:,:4] == (ID-op)/2
    crossed = 0
    for row, col, s in product(range(3), range(3), SIGNS):
        common = SQUARE[row][col]
        p = SQUARE[row][(col+1)%3]
        q = SQUARE[(row+1)%3][col]
        assert p*q == -q*p
        rhos = refinements(common, p, s)
        sigmas = refinements(common, q, s)
        assert sum(rhos, zeros(4)) == sum(sigmas, zeros(4)) == (ID+s*common)/2
        for rho, sigma in product(rhos, sigmas):
            assert rho == rho.H and rho*rho == rho and rho.trace() == 1
            assert sigma == sigma.H and sigma*sigma == sigma and sigma.trace() == 1
            assert (rho*sigma).trace() == Rational(1, 2)
            crossed += 1
    print(f"Six context parities, nine controlled reads, {crossed} unbiased overlaps")


def channel(axis, flip, delta, eps, state):
    retained = zeros(2)
    rates = []
    for sign in SIGNS:
        right = (eye(2) + sign*axis)/2
        wrong = eye(2) - right
        meter = sqrt(1-delta)*right + sqrt(delta)*wrong
        out = meter*state*meter
        rates.append(out.trace())
        retained += (1-eps)*out + eps*flip*out*flip
    return retained, rates


def noisy_checks():
    for delta, epsilon in product([0, Rational(1,50), Rational(1,10), Rational(1,2)],
                                  [0, Rational(1,20), Rational(1,4), Rational(1,2)]):
        k = 2*sqrt(delta*(1-delta))
        r = max(1-2*epsilon, k)
        flip_rate = (1-r)/2
        for axis, flip in ((Z,X), (X,Z)):
            for index, sign in enumerate(SIGNS):
                state = (eye(2) + sign*axis)/2
                out, rates = channel(axis, flip, delta, flip_rate, state)
                assert rates[index] == 1-delta
                assert (out*state).trace().simplify() == (1+r)/2
        for op in (eye(2), X, Y, Z):
            z_out, _ = channel(Z, X, delta, flip_rate, op)
            x_out, _ = channel(X, Z, delta, flip_rate, op)
            target = (r-k)*(Z*op*Z-X*op*X)/2
            assert (z_out - x_out - target).applyfunc(lambda v: v.simplify()) == zeros(2)
    print("Sixteen exact noisy-meter settings, both sign inputs and full Pauli channel basis")


if __name__ == "__main__":
    square_checks()
    noisy_checks()
