"""Exact support and opposite-phase-pair certificate before the final two walker-only ticks."""
from collections import defaultdict
from fractions import Fraction
from itertools import accumulate, product

from sympy import Matrix, symbols

from character_seed import histories
from check_parity import flux


def phase_pairs():
    labels = defaultdict(list)
    layers = flux(11, [[1], [2, 2], [1, 0, 1]])
    for rails in product((-1, 1), repeat=9):
        sites = (0, *accumulate(rails))
        tag = 0
        for t, layer in enumerate(layers, 1):
            for value in layer[:(sites[t] + t)//2]:
                tag ^= value
        sign = (-1)**sum(a == b == -1 for a, b in zip((1, *rails), rails))
        labels[tag].append(((sites[-1], rails[-1]), sites[:-1], sign))
    assert set(labels) == set(range(256)) and all(len(v) == 2 for v in labels.values())
    groups = defaultdict(dict)
    columns = {}
    for tag, paths in labels.items():
        (a, p, s), (b, q, t) = sorted(paths)
        if a != b:
            # Equal sites cancel even for independent phases at each time.
            phase = tuple(None if x == y else (x, y) for x, y in zip(p, q))
            groups[a, b, phase][s*t] = tag
            columns[tag] = (a, b)
    covered = set()
    chosen = set()
    for (a, b, _), tags in groups.items():
        if len(tags) == 2:
            covered.update((a, b))
            assert chosen.isdisjoint(tags.values())
            chosen.update(tags.values())
    endpoints = {e for v in labels.values() for e, _, _ in v}
    leaves = endpoints - covered
    partners = set()
    for tag in (0, 128, 41, 169):
        pair = set(columns[tag])
        assert tag not in chosen and len(pair & leaves) == len(pair & covered) == 1
        partners.update(pair & covered)
    assert len(covered) == 14 and len(leaves) == len(partners) == 4
    assert leaves <= {e for t in (0, 128, 41, 169) for e in columns[t]}
    print("14 covered rows, four distinct leaf/partner pairs, 18 endpoints.")


def zero_field():
    rows = []
    for paths in histories().values():
        row = [0]*256
        for _, tag, sign in paths:
            row[tag] += sign
        rows.append(row)
    a = Matrix(rows)
    g = a*a.T
    z = symbols("z")
    polynomial = (z**4 * (z*z-256*z+6912)**4 * (z*z-116*z+432)**2
                  * (z**3-396*z*z+32112*z-117760)**2)
    assert g.charpoly(z).as_expr().expand() == polynomial.expand()
    purity = Fraction(int((g*g).trace()), 2048**2)
    assert g.trace() == 2048 and 10 < 1/purity < 11
    print("Zero-field walker purity:", purity, "inverse:", 1/purity)


if __name__ == "__main__":
    phase_pairs()
    zero_field()
