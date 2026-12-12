"""Unconditioned two-wing record probabilities from the four branch operators."""
from itertools import product

from sympy import Matrix, Rational, diag, eye, kronecker_product as tensor, simplify, sqrt


Z = diag(1, -1)
X = Matrix([[0, 1], [1, 0]])
identity = eye(2)
signs = (-1, 1)
bell = Matrix([1, 0, 0, 1]) / sqrt(2)


def projector(axis, outcome):
    return (identity + outcome * axis) / 2


def branches(first, last, d):
    result = {}
    for s, t in product(signs, repeat=2):
        weak = sum((sqrt((1 + s*j*d) / 2) * projector(first, j) for j in signs),
                   Matrix.zeros(2))
        final = projector(last, t)
        branch = final * weak
        effect = (identity + s*d*first + t*sqrt(1-d**2)*last)/4
        assert (branch.H*branch - effect).applyfunc(simplify) == Matrix.zeros(2)
        result[s, t] = branch
    return result


def verify(d_a, d_b):
    a_branches = branches(Z, X, d_a)
    b_branches = branches((Z+X)/sqrt(2), (Z-X)/sqrt(2), d_b)
    a_strengths = (d_a, sqrt(1-d_a**2))
    b_strengths = (d_b, sqrt(1-d_b**2))
    probabilities = {}
    for a, a_branch in a_branches.items():
        for b, b_branch in b_branches.items():
            gate_a = tensor(a_branch, identity)
            gate_b = tensor(identity, b_branch)
            amplitude = gate_b*gate_a*bell
            assert (gate_a*gate_b*bell - amplitude).applyfunc(simplify) == Matrix.zeros(4, 1)
            probability = simplify((amplitude.H*amplitude)[0])
            pair_sum = sum((-1)**(x*y)*a[x]*b[y]*a_strengths[x]*b_strengths[y]
                           for x, y in product(range(2), repeat=2))
            assert simplify(probability - (1 + pair_sum/sqrt(2))/16) == 0
            probabilities[a, b] = probability
    assert simplify(sum(probabilities.values()) - 1) == 0
    for x, y in product(range(2), repeat=2):
        error = 0
        for s, t in product(signs, repeat=2):
            actual = sum(p for (a, b), p in probabilities.items() if a[x] == s and b[y] == t)
            ideal = (1 + (-1)**(x*y)*s*t/sqrt(2))/4
            error += abs(simplify(actual-ideal))/2
        assert simplify(error - (1-a_strengths[x]*b_strengths[y])/(2*sqrt(2))) == 0
    print('Exact four-record and all pair probabilities verified at strengths', d_a, d_b)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    verify(Rational(3, 5), Rational(4, 5))
    verify(1/sqrt(2), 1/sqrt(2))
