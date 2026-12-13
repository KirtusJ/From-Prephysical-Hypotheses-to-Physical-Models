"""Exact Walsh-moment constraints for the published eleven-tick flux table."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations, product
from math import comb

from check_parity import flux


def histories():
    writes = {}
    for t, layer in enumerate(flux(11, [[1], [2, 2], [1, 0, 1]]), 1):
        tag = 0
        for j in range(t + 1):
            writes[t, 2 * j - t] = tag
            if j < t:
                tag ^= layer[j]
    ends = defaultdict(list)
    for rails in product((-1, 1), repeat=11):
        sites = (0, *accumulate(rails))
        tag = 0
        for t, site in enumerate(sites[1:], 1):
            tag ^= writes.get((t, site), 0)
        visits = sum(23 ** (site + 10) for site in sites[:-1])
        sign = (-1) ** sum(a == b == -1 for a, b in zip((1, *rails), rails))
        ends[sites[-1], rails[-1]].append((visits, tag, sign))
    return ends


def forced_moments(ends):
    supports = set()
    for paths in ends.values():
        bins = defaultdict(Counter)
        for (p, r, s), (q, u, v) in combinations(paths, 2):
            bins[abs(p - q)][r ^ u] += s * v
        for coefficients in bins.values():
            assert coefficients[0] == 0
            support = frozenset(k for k, a in coefficients.items() if a)
            if support:
                supports.add(support)
    known = set()
    while True:
        added = set()
        for support in supports:
            rest = support - known
            if len(rest) == 1:
                added.update(rest)
        if not added:
            return known
        known.update(added)


def scaled_probability(paths, seed):
    return sum(s * (-1) ** ((r & seed).bit_count() % 2) for _, r, s in paths) ** 2


if __name__ == "__main__":
    ends = histories()
    assert forced_moments(ends) == set(range(1, 256))
    for (site, rail), paths in ends.items():
        total = sum(scaled_probability(paths, seed) for seed in range(256))
        assert total == 256 * comb(10, (10 + site - rail) // 2)
    print("255 nontrivial Walsh means forced to zero. Uniform seed passes all 22 zero-field counts.")
    # Exact nonuniform mixture for the zero-field adverse control.
    weights = {
        0: 4144090224946128,
        32: 12491363798268082,
        37: 7303861625357078,
        62: 12037043044548324,
        79: 13524113116361765,
        92: 13222569500010632,
        93: 10899149255024590,
        103: 10822815168296079,
        130: 3822742694749795,
        137: 3190977553211830,
        138: 437326811462616,
        158: 4551899847983302,
        162: 14707121170072658,
        176: 1511620960311396,
        191: 27881288638720,
        231: 11221307389809463,
        232: 8983442907963975,
        243: 18983960312104751,
    }
    assert all(w > 0 for w in weights.values())
    for paths in ends.values():
        numerator = sum(w * scaled_probability(paths, k) for k, w in weights.items())
        assert numerator == sum(weights.values()) * len(paths)
    print("18 positive rational seed weights reproduce every zero-field probability.")
