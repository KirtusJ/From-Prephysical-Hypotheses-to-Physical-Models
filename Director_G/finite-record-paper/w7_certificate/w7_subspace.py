"""Exact seven-step mixture witness; requires only the Python standard library."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

weights = {}
for line in Path(__file__).with_name('w7_subspace_score.txt').read_text().splitlines():
    x, f, y = line.split()
    weights[int(x),int(f)] = Fraction(y)

site_weights = {-2:13, -1:3, 0:14, 1:42}
edges = [(t,x) for t in range(2,7) for x in range(2-t,t,2)]
cells = defaultdict(list)
for path in product((-1,1),repeat=7):
    site, phase, tag, sign, rail = 0, 0, 0, 1, 1
    for t, move in enumerate(path,1):
        phase += site_weights.get(site,0)
        site += move
        if move == -1:
            sign *= rail
            if (t,site) in edges:
                tag ^= 1 << edges.index((t,site))
        rail = move
    cells[site,rail].append((phase, tag, sign))

coefficient = defaultdict(Fraction)
for (site,rail), paths in cells.items():
    for (a,h,s),(b,k,t) in combinations(paths,2):
        residue = (a-b) % 46
        coefficient[h^k] += s*t*weights.get((site,min(residue,46-residue)),0)

space = {0}
for basis_vector in (1,4,272,8208):
    space |= {k^basis_vector for k in space}
assert len(space) == 16
assert all(coefficient[k] >= 1 for k in space if k)
assert all(value >= 0 for value in coefficient.values())
print('Verified all', len(coefficient), 'difference coefficients; all 15 required terms dominate one.')
