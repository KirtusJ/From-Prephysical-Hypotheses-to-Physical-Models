"""Exact zero-field minimax distance for mixtures of rank-three tag projections."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

sites = tuple(range(-7, 8, 2))
target = [comb(7, k) for k in range(8)]
score = [0, 0, 7, 4, 5, 10, 35, 0]
deviations = {}
for kernel in range(1, 16):
    amplitudes = Counter()
    for word in product((-1, 1), repeat=7):
        mixed = word[0] != word[1]
        second = (mixed and word[1] == 1) ^ (not mixed and word[2] == -1)
        tag = 2*mixed + second + 4*(word[4] == -1) + 8*(word[5] == -1)
        quotient = min(tag, tag ^ kernel)
        sign = (-1)**sum(a == b == -1 for a, b in zip(word, word[1:]))
        amplitudes[sum(word), word[-1], quotient] += sign
    counts = Counter()
    for (site, rail, tag), value in amplitudes.items():
        counts[site] += value**2
    row = [counts[x]-q for x, q in zip(sites, target)]
    assert sum(row) == 0
    deviations[kernel] = row

# A bounded position score certifies a lower bound for the whole convex hull.
assert min(sum(s*d for s, d in zip(score, row)) for row in deviations.values()) == 20
lower_bound = Fraction(20, 35*128)
# Independently evaluate the law of a mixture that attains that bound.
multiplicities = {7: 4, 13: 2, 14: 5, 15: 3}
average = [Fraction(sum(w*deviations[k][i] for k, w in multiplicities.items()),
                    128*sum(multiplicities.values())) for i in range(8)]
assert sum(map(abs, average))/2 == lower_bound == Fraction(1, 224)
print('Position discrepancies:', ' '.join(map(str, average)))
print('Exact minimum total variation:', lower_bound)
