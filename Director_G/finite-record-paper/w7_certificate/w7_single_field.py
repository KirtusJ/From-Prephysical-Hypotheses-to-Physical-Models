"""Check that one specified field resolves every needed binary parity class."""
from collections import defaultdict
from itertools import combinations, product

sites = (-2, -1, 0, 1)
weights = (1, 190, 254, 179)
order = 512
cells = defaultdict(list)
for path in product((-1, 1), repeat=7):
    position = 0
    visits = [0] * len(sites)
    for step in path:
        if position in sites:
            visits[sites.index(position)] += 1
        position += step
    cells[position, path[-1]].append(visits)

seen = {}
pairs = 0
for (position, rail), paths in cells.items():
    for first, second in combinations(paths, 2):
        pairs += 1
        difference = [a-b for a, b in zip(first, second)]
        residue = sum(w*d for w, d in zip(weights, difference)) % order
        index = min(residue, order-residue)
        if index == order//4:
            raise ValueError("A path pair has zero cosine")
        negative = index > order//4
        folded = min(index, order//2-index)
        key = (position, folded)
        signature = (negative, tuple(d % 2 for d in difference))
        if seen.setdefault(key, signature) != signature:
            raise ValueError(f"Incompatible pair signatures at {key}")
print(f"{pairs} same-rail pairs checked across {len(seen)} site/cosine classes")
