"""Check the 56-partition sweep at each position after summing both rails."""
from collections import Counter
from itertools import combinations, product
from math import cos, pi
from w5_single_setting import weights

paths = []
for word in product((1, -1), repeat=5):
    site, rail, sign, frequency, tag = 0, 1, 1, 0, 0
    for tick, step in enumerate(word, 1):
        frequency += weights[site+4]
        if rail == step == -1:
            sign = -sign
        site, rail = site+step, step
        if rail == -1 and (tick <= 2 or (tick == 3 and site != -1)):
            tag |= 1 << (tick-1)
    paths.append(((site,rail),sign,frequency,tag))

def interference(labels):
    # Diagonal histories give the classical position law for every partition.
    # Accumulate both conjugate terms in the same site histogram, after
    # excluding cross-rail pairs as required by the final measurement.
    coefficients = Counter()
    for i,j in combinations(range(len(paths)),2):
        (site,rail), sign, freq, _ = paths[i]
        end, other_sign, other_freq, _ = paths[j]
        if end == (site,rail) and labels[i] == labels[j]:
            delta = freq-other_freq
            for d in (delta,-delta):
                coefficients[site,d % 64] += sign*other_sign
    return coefficients

separate = list(range(32))
partitions = [separate, [p[3] for p in paths]]
for i,j in combinations(range(32),2):
    if paths[i][0] == paths[j][0]:
        merged = separate.copy()
        merged[j] = merged[i]
        partitions.append(merged)
assert len(partitions)==56
for name, target in [('binomial', Counter()), ('unrecorded',interference([0]*32))]:
    failing = 0
    minimum_gap = 1.
    for labels in partitions:
        diff = interference(labels)
        diff.subtract(target)
        failed_sites = {x for (x,d),a in diff.items() if a}
        if failed_sites:
            failing += 1
        for site in failed_sites:
            terms = [(d,a) for (x,d),a in diff.items() if x==site and a]
            gap = max(abs(sum(a*cos(2*pi*k*d/64) for d,a in terms))/32 for k in range(33))
            assert gap >= 1/32-1e-12
            minimum_gap = min(minimum_gap,gap)
    print(f'{name}: {failing}/56 partitions differ somewhere; minimum over failing sites {minimum_gap:.9f}')
