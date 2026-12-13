"""Independent replay of the exclusion trees and passing quotient registers.

Usage: python -B verify_kernels.py t10.json.gz
Only the Python standard library and marginal_rows.py are required.
"""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys

from marginal_rows import system


def span(basis):
    elements = {0}
    for v in basis:
        assert v not in elements
        elements |= {v ^ x for x in elements}
    return elements


def initial_rows(t, law="vertex"):
    systems = [system(t, law == "vertex", t)]
    if law == "vertex":
        systems.append(system(t - 1, False, t))
    rows = [dict(coefficients) for coefficients in sorted(
        {tuple(sorted(row.items())) for equations in systems for row in equations.values()})]
    forbidden = set()
    pending = rows
    while True:
        units = {k for row in pending
                 if all(a > 0 for a in row.values()) or all(a < 0 for a in row.values())
                 for k in row}
        if not units:
            break
        forbidden.update(units)
        pending = [{k: a for k, a in row.items() if k not in units} for row in pending]
    return rows, [row for row in pending if row], forbidden


def check_tree(tree, kernel, rows, forbidden):
    assert len(tree) in (1, 2) and 0 <= tree[0] < len(rows)
    row = rows[tree[0]]
    cosets = defaultdict(int)
    for mask, weight in row.items():
        cosets[min(mask ^ u for u in kernel)] += weight
    excess = cosets.pop(0, 0)
    assert excess != 0 and kernel.isdisjoint(forbidden)
    choices = {m: a for m, a in cosets.items()
               if a*excess < 0 and not any((u ^ m) in forbidden for u in kernel)}
    if len(tree) == 1:
        assert abs(excess) > sum(abs(a) for a in choices.values())
        return 1
    branches = tree[1]
    assert sorted(choices) == sorted(m for m, _ in branches)
    return 1 + sum(check_tree(child, kernel | {m ^ u for u in kernel}, rows, forbidden)
                   for m, child in branches)


def verify(path):
    data = json.loads(gzip.decompress(path.read_bytes()))
    t = data["steps"]
    law = data.get("law", "vertex")
    rows, reduced, forbidden = initial_rows(t, law)
    active = {k for row in rows for k in row}
    indices = defaultdict(list)
    for i, row in enumerate(rows):
        for k, v in row.items():
            indices[k].append((i, v))
    nodes = 0
    for mask, tree in data["exclusions"]:
        assert mask in active and mask not in forbidden
        nodes += check_tree(tree, {0, mask}, reduced, forbidden)
        forbidden.add(mask)
    passed = set()
    dim = (t - 1)*(t - 2)//2
    for basis in data["kernels"]:
        assert all(0 < v < 1 << dim for v in basis)
        kernel = span(basis)
        assert kernel.isdisjoint(forbidden)
        residuals = defaultdict(int)
        for v in kernel:
            for i, weight in indices.get(v, ()):
                residuals[i] += weight
        assert not any(residuals.values())
        passed.update(kernel)
    remaining = active - forbidden - passed
    plaquettes = [(s, y) for s in range(1, t - 1) for y in range(1 - s, s, 2)]
    if data["scope"] == "all":
        assert not remaining
    else:
        assert data["scope"] == "stairs"
        for y in range(-5, 5):
            target = span([1 << i for i, (_, p) in enumerate(plaquettes) if p in (y, y + 1)])
            assert target.isdisjoint(remaining)
    print(f"T={t} {law} active columns {len(active)}; certified forbidden {len(forbidden)}; "
          f"certified permitted {len(active & passed)}; other active {len(remaining)}; "
          f"tree nodes {nodes}; quotient witnesses {len(data['kernels'])}")
    for y in range(-4, 4):
        group = span([1 << i for i, (_, p) in enumerate(plaquettes) if p in (y, y + 1)]) - {0}
        # Every absent column can be killed by taking its one-dimensional kernel.
        print((y, y + 1), "size", len(group), "forbidden", len(group & forbidden),
              "permitted", len(group & (passed | (group - active))), "open", len(group & remaining))
    return active, forbidden, active & passed


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    verify(Path(sys.argv[1]))
