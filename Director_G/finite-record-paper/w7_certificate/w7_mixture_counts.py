"""Evaluate the position-count score and reproduce its prospective shot budgets."""
from fractions import Fraction
import sys
from math import ceil, comb, cos, log, pi, sqrt
from pathlib import Path

sites = tuple(range(-7,8,2))
weights = {}
score_file = 'w7_subspace_score.txt' if '--subspace' in sys.argv[1:] else 'w7_mixture_sweep_score.txt'
for line in Path(__file__).with_name(score_file).read_text().splitlines():
    site, frequency, value = line.split()
    weights[int(site), int(frequency)] = Fraction(value)


def score(j, x):
    return sum(float(y)*(1 if f in (0,23) else 2)*cos(2*pi*(j*f % 46)/46)
               for (site,f),y in weights.items() if site == x)


def observed_excess(counts):
    """counts[j][k] gives the number of outcomes at site 2*k-7 at field j."""
    if len(counts) != 46 or any(len(row) != 8 for row in counts):
        raise ValueError('Expected 46 rows and 8 final positions')
    n = sum(counts[0])
    if n <= 0 or any(sum(row) != n or any(type(v) is not int or v < 0 for v in row)
                     for row in counts):
        raise ValueError('Use equal positive sample sizes with nonnegative integer counts')
    return sum(score(j,x)*(row[k]/n - comb(7,k)/128)
               for j,row in enumerate(counts) for k,x in enumerate(sites))/46


def energy_bound():
    total = Fraction(0)
    for f in range(24):
        column = [weights.get((x,f), Fraction(0)) for x in sites]
        total += (1 if f in (0,23) else 2)*(sum(v*v for v in column)-sum(column)**2/8)
    assert total == (Fraction(1097,16) if score_file == 'w7_subspace_score.txt' else Fraction(10283,32))
    return 2*total


if __name__ == '__main__':
    squared_range = energy_bound()
    direct = sum((max(score(j,x) for x in sites)-min(score(j,x) for x in sites))**2
                 for j in range(46))/46
    assert direct <= squared_range
    assert observed_excess([[comb(7,k) for k in range(8)] for j in range(46)]) == 0
    for epsilon in (0, .002):
        margin = 1/64 - 25*epsilon**2*sqrt(squared_range)
        n = ceil(2*float(squared_range)*log(20)/(46*margin**2))
        print(f'error {epsilon:g}, threshold {margin/2:.10f}, {n} per field, total {46*n}')
