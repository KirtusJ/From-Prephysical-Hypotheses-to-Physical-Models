"""Check an exact field-independent mixture by integer state propagation."""
from collections import Counter
from itertools import product
from math import comb
from pathlib import Path

edges = [(t,x) for t in range(2,7) for x in range(2-t,t,2)]
mixture = []
for line in Path(__file__).with_name('w7_binary_mixture.txt').read_text().splitlines():
    weight, *row = map(int, line.split())
    assert weight > 0 and len(row) == 15 and all(0 <= h < 8 for h in row)
    mixture.append((weight, dict(zip(edges, row))))
total = sum(w for w, _ in mixture)

def law(field, masks):
    state = {(0, 1, 0): 1}
    for t in range(1,8):
        updated = Counter()
        for (x, rail, tag), value in state.items():
            value *= -1 if x in field else 1
            updated[x+1, 1, tag] += value
            updated[x-1, -1, tag ^ masks.get((t,x-1),0)] += rail*value
        state = updated
    counts = Counter()
    for (x, rail, tag), value in state.items():
        counts[x] += value*value
    return counts

for bits in product((0,1), repeat=4):
    field = {x for x, b in zip((-2,-1,0,1), bits) if b}
    observed = Counter()
    for w, masks in mixture:
        for x, n in law(field, masks).items():
            observed[x] += w*n
    assert all(observed[2*k-7] == total*comb(7,k) for k in range(8))
print(len(mixture), 'schedules, weight sum', total, 'all 128 marginals exact')
