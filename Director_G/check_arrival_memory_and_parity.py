"""All-launch tests for memory and local phase queries on the finite arrival walk."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb

from check_finite_tree_arrivals import finite_completion, tree


def measure(columns, source, phase_bits=(0, 0), *, tag_departure=False, horizon=5):
    state = {(source, 0): 1}
    history = []
    phase_at = dict(zip((tree("0"), tree("100")), phase_bits))
    for tick in range(1, horizon + 1):
        updated = defaultdict(int)
        for (vertex, label), weight in state.items():
            sign = -1 if tick == 5 and phase_at.get(vertex, 0) else 1
            for end, gain in columns[vertex]:
                exit_tag = tag_departure and vertex[0] == "line" and end[0] == "tree"
                key = (end, tick if exit_tag else label)
                updated[key] += sign * gain * weight
        state = updated
        law = defaultdict(Fraction)
        for (end, _), value in state.items():
            law[end] += Fraction(value**2, 2**tick)
        assert sum(law.values()) == 1
        history.append(law)
    return history


def distance(left, right):
    return sum(abs(left.get(v, 0) - right.get(v, 0)) for v in left.keys() | right.keys()) / 2


def power(launches):
    return 1 - sum(Fraction(comb(launches, k)*7**(launches-k), 8**launches) for k in range(5))


def run():
    right = ("line", 1, "+")
    left = ("line", 1, "-")
    for fixed_sign in (1, -1):
        columns = finite_completion(fixed_sign)
        plus = measure(columns, right)
        minus = measure(columns, left)
        assert all(distance(p, q) == 0 for p, q in zip(plus[:4], minus[:4]))
        assert distance(plus[4], minus[4]) == Fraction(1, 8)
        for cloud in (plus, measure(columns, right, tag_departure=True)):
            first, second, third, fourth, _ = cloud
            assert all(third[v] >= first[v]/4 for v in columns)
            assert second[left] == Fraction(1, 4) and fourth[left] == 0
        assert measure(columns, tree(""), horizon=2)[1][tree("00")] == Fraction(1, 4)
        assert plus[2][tree("")] == Fraction(1, 8)
        for bits in product((0, 1), repeat=2):
            law = measure(columns, right, bits)[4]
            parity = bits[0] ^ bits[1] ^ int(fixed_sign == -1)
            assert law[tree("00")] == Fraction(parity, 8)
            assert law[tree("01")] == Fraction(1-parity, 8)
            assert all(law.get(v, 0) == plus[4].get(v, 0) for v in columns
                       if v not in (tree("00"), tree("01")))

    for site in (0, 1):
        for response in product((0, 1), repeat=2):
            wins = sum(response[bits[site]] == (bits[0] ^ bits[1])
                       for bits in product((0, 1), repeat=2))
            assert wins == 2
    assert power(70) < Fraction(95, 100) <= power(71)
    print("Equal one-tick laws; five-tick TV = 1/8; one-source lower bound = 1/16.")
    print("Local phase parity, 71-launch power:", float(power(71)))


if __name__ == "__main__":
    run()
