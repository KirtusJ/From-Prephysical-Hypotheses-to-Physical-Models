"""Verify the last-tick marginal identity as an equality of integer rows.

Both walks use the same balanced radix for site visits. The parent and its
two children are compared at every Fourier frequency and every kernel mask,
before any register is chosen.
"""
from collections import Counter, defaultdict
from functools import reduce
from itertools import accumulate, combinations, product
from operator import xor
from pathlib import Path
import sys


def system(steps, vertex, horizon):
    plaquettes = [(s, y) for s in range(1, steps - 1) for y in range(1 - s, s, 2)]
    weights = {x: (2*horizon + 1)**(x + horizon - 1)
               for x in range(1 - horizon, horizon)}
    terminals = defaultdict(list)
    for walk in product((-1, 1), repeat=steps):
        sites = (0, *accumulate(walk))
        phase = sum(weights[x] for x in sites[:-1])
        sign = (-1)**sum(a == b == -1 for a, b in zip((1, *walk), walk))
        mask = sum(1 << i for i, (s, y) in enumerate(plaquettes) if sites[s] > y)
        terminals[sites[-1], walk[-1]].append((phase, mask, sign))
    rows = defaultdict(Counter)
    for (x, a), paths in terminals.items():
        for (p, k, u), (q, m, v) in combinations(paths, 2):
            rows[(x, a) if vertex else x, abs(p - q)][k ^ m] += u*v
    return {key: {k: v for k, v in row.items() if v}
            for key, row in rows.items() if any(row.values())}


def verify(t):
    parent = system(t, False, t + 1)
    child = system(t + 1, True, t + 1)
    doubled = defaultdict(Counter)
    for ((y, a), frequency), row in child.items():
        doubled[y-a, frequency].update(row)
    result = {key: {k: v for k, v in row.items() if v}
              for key, row in doubled.items() if any(row.values())}
    assert result == {key: {k: 2*v for k, v in row.items()} for key, row in parent.items()}
    parent_masks = {k for row in parent.values() for k in row}
    child_masks = {k for row in child.values() for k in row}
    assert parent_masks <= child_masks
    return len(parent), len(child), len(parent_masks), len(child_masks)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for t in (8, 9, 10):
        print(t, "to", t + 1, "nonzero parent/child rows and masks:", verify(t))
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from check_witness import FLUX
    prefix = [col for layer in FLUX[:7] for col in layer]
    rows = system(9, False, 9)
    assert len(prefix) == 28 and len(rows) == 1988
    masks = {k for row in rows.values() for k in row}
    merged = {k for k in masks if reduce(xor, (v for i, v in enumerate(prefix) if k >> i & 1), 0) == 0}
    assert all(sum(a for k, a in row.items() if k in merged) == 0 for row in rows.values())
    print("The given ten-step witness restricted to 28 columns passes all 1988 nine-step position rows.")
