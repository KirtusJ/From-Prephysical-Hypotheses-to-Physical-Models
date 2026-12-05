"""Exact check of a single potential setting for the five-step basis start."""
from collections import defaultdict
from itertools import product

sites = tuple(range(-4, 5))
weights = (55, 55, 51, 14, 32, 45, 26, 15, 39)
visits = defaultdict(set)
for word in product((-1, 1), repeat=5):
    x = 0
    counts = [0] * len(sites)
    for step in word:
        counts[x+4] += 1
        x += step
    visits[x, word[-1]].add(tuple(counts))

differences = {tuple(i-j for i,j in zip(a,b))
               for group in visits.values() for a in group for b in group}
residues = {sum(w*d for w,d in zip(weights, vector)) % 64
            for vector in differences}
assert len(differences) == len(residues) == 31
print("All 31 within-vertex visit differences have distinct residues modulo 64.")
