"""Exact checks for the G6 candidate ontology — givens and stipulations (partial v0.1)."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb


EDGES = [(1, 2), (2, 0), (0, 1)]  # BC, CA, AB
VERTICES = tuple(v for v in product([1, -1], repeat=3) if v[0] * v[1] * v[2] == 1)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sign_edges(signs):
    return tuple(signs[i] * signs[j] for i, j in EDGES)


def check_three_routes():
    cases = 0
    for labels in product(range(3), repeat=3):
        for signs in product([1, -1], repeat=3):
            observed = tuple(signs[i] * signs[j] * (labels[i] == labels[j]) for i, j in EDGES)
            # Count scalar sign completions without measuring a register.
            completed = Counter(sign_edges([s * random[c] for s, c in zip(signs, labels)])
                                for random in product([1, -1], repeat=3))
            p = [Fraction(1 + dot(vertex, observed), 4) for vertex in VERTICES]
            require(all(q == Fraction(completed[v], 8) for q, v in zip(p, VERTICES)),
                    "Barycentric and sign-completion counts disagree")
            for j in range(3):
                require(sum(q * v[j] for q, v in zip(p, VERTICES)) == observed[j],
                        "Mixture fails to reconstruct a pair contrast")
            cases += 1
    rival = [(1, -1, 0), (0, 1, -1), (-1, 0, 1)]
    terms = [Fraction(dot(rival[i], rival[j]), 2) for i, j in EDGES]
    require(terms == [Fraction(-1, 2)] * 3 and 1 + sum(terms) == Fraction(-1, 2),
            "Coarse three-arm control was accepted")
    return cases


def check_eraser(atoms, expected):
    # Each atom contains weight, accessible A/B labels, inaccessible A/B labels, relative sign.
    size = 1 + max(max(left, right) for _, left, right, _, _, _ in atoms)
    matrix = Counter()
    for p, a, b, e, f, sign in atoms:
        if e == f:
            matrix[a, b] += p * sign
    require(sum(atom[0] for atom in atoms) == 1, "Unnormalized ensemble")
    scores = []
    for perm in permutations(range(size)):
        assignment = sum(matrix[a, perm[a]] for a in range(size))
        # Enumerate the two output tallies directly, then difference their intensities.
        powers = [0, 0]
        for p, a, b, e, f, sign in atoms:
            for port, reversal in enumerate([1, -1]):
                tally = Counter({(perm[a], e): 1})
                tally[b, f] += reversal * sign
                powers[port] += p * sum(v*v for v in tally.values()) / 4
        require(sum(powers) == 1 and powers[0] - powers[1] == assignment,
                "Direct output powers disagree with assignment")
        scores.append(abs(assignment))
    require(max(scores) == expected, "Unexpected optimal recoverable contrast")


def binomial_tail(n, k, p):
    a, d = p.numerator, p.denominator
    b = d - a
    term = comb(n, k) * a ** k * b ** (n - k)
    tail = term
    for j in range(k, n):
        term = term * (n - j) * a // ((j + 1) * b)
        tail += term
    return Fraction(tail, d ** n)


def main():
    n = check_three_routes()
    one, half = Fraction(1), Fraction(1, 2)
    check_eraser([(one, 0, 1, 0, 0, 1)], one)
    check_eraser([(one, 0, 1, 0, 1, 1)], 0)
    check_eraser([(half, 0, 0, 0, 0, s) for s in (1, -1)], 0)
    check_eraser([(Fraction(1, 4), a, b, 0, 0, 1) for a, b in product(range(2), repeat=2)], half)
    # Keep every negative click and only two thirds of positive clicks in a saturating ensemble.
    minus, plus = Fraction(2, 3), Fraction(1, 3) * Fraction(2, 3)
    require(minus + plus == Fraction(8, 9) and (plus-minus)/(plus+minus) == -half,
            "Postselection control failed")
    null = Fraction(2, 3) + Fraction(1, 100)
    size = binomial_tail(2400, 1695, null)
    require(size < Fraction(1, 1000) <= binomial_tail(2400, 1694, null),
            "Claimed first fixed-sample cutoff failed")
    power = binomial_tail(2400, 1695, Fraction(18, 25))
    require(Fraction(9355, 10000) < power < Fraction(9356, 10000), "Power check failed")
    print(f"{n} deterministic three-route presentations, all four faces and their inverses checked")
    print("Three coarse integer arms violate the all-plus face by 1/2")
    print("Four erasure controls match direct normalized output tallies; 8/9 selection control passed")
    print(f"Proposed 2400-launch cutoff 1695: size <= {float(size):.9f}; iid power {float(power):.9f}")


if __name__ == "__main__":
    main()
