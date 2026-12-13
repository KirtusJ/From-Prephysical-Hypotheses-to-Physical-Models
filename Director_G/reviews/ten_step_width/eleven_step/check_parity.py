"""Replay exact parity-symmetric B5 terminal-vertex bounds with Python's standard library."""
from collections import Counter, defaultdict
from itertools import product
import json
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from marginal_rows import system
from row_probe import fixed_point
from verify_kernels import check_tree, span


def plaquettes(ticks):
    return [(s, y) for s in range(1, ticks - 1) for y in range(1 - s, s, 2)]


def linear_value(mask, images):
    value = 0
    while mask:
        bit = mask & -mask
        value ^= images[bit.bit_length() - 1]
        mask ^= bit
    return value


def flux(ticks, base):
    # Each extension uses a new high bit uniformly over the newly visible row.
    return [*base, *[[1 << (s - 2)] * s for s in range(4, ticks - 1)]]


def direct_terminal(ticks, layers):
    """Propagate physical arrival writes and full departure-site visit frequencies."""
    assert len(layers) == ticks - 2
    writes = {}
    for s, layer in enumerate(layers, 1):
        assert len(layer) == s and layer == layer[::-1]
        tag = 0
        for j in range(s + 1):
            writes[s, 2 * j - s] = tag
            if j < s:
                tag ^= layer[j]
    # Radix exceeds twice the largest possible difference at any site.
    power = {x: (2 * ticks + 1) ** (x + ticks - 1) for x in range(1 - ticks, ticks)}
    state = {(0, 1, 0, 0): 1}
    for s in range(1, ticks + 1):
        new = Counter()
        for (x, rail, tag, visits), coefficient in state.items():
            for out in (-1, 1):
                dest = x + out
                sign = -1 if out == rail == -1 else 1
                key = dest, out, tag ^ writes.get((s, dest), 0), visits + power[x]
                new[key] += coefficient * sign
        state = new
    groups = defaultdict(list)
    for (x, rail, tag, visits), coefficient in state.items():
        groups[x, rail, tag].append((visits, coefficient))
    probabilities = defaultdict(Counter)
    for (x, rail, _), terms in groups.items():
        for p, a in terms:
            for q, b in terms:
                probabilities[x, rail][p - q] += a * b
    assert len(probabilities) == 2 * ticks
    bad = {}
    for (x, rail), poly in probabilities.items():
        poly[0] -= comb(ticks - 1, (ticks - 1 + x - rail) // 2)
        if any(poly.values()):
            bad[x, rail] = {d: a for d, a in poly.items() if a}
    return bad


def check_upper(base):
    five = system(5, True, 5).values()
    passing = []
    for a, b, c, d in product(range(4), repeat=4):
        labels = (a, b, b, c, d, c)
        if all(sum(k for m, k in row.items() if linear_value(m, labels) == 0) == 0
               for row in five):
            passing.append((a, b, c, d))
    assert passing == sorted((a, b, a, 0) for a in (1, 2, 3) for b in (1, 2, 3) if a != b)
    assert base == [[1], [2, 2], [1, 0, 1]]
    print("T=5: exactly six of 256 symmetric two-bit assignments pass.")
    for ticks in range(5, 12):
        layers = flux(ticks, base)
        images = [v for layer in layers for v in layer]
        assert max(images).bit_length() == ticks - 3
        assert not direct_terminal(ticks, layers)
        rows = system(ticks, True, ticks)
        active = set().union(*rows.values())
        merged = {m for m in active if linear_value(m, images) == 0}
        assert all(sum(a for m, a in row.items() if m in merged) == 0 for row in rows.values())
        print(f"T={ticks}: {ticks - 3} bits, {2 * ticks} physical vertices, {len(rows)} vertex rows pass.")
    bad = [list(row) for row in flux(11, base)]
    bad[-1] = [0] * len(bad[-1])
    assert direct_terminal(11, bad)
    print("Deleting the final uniform bit spoils the eleven-tick vertex law.")


def physical_system():
    child = system(11, True, 11)
    parent = system(10, False, 11)
    doubled = defaultdict(Counter)
    for ((x, rail), freq), row in child.items():
        doubled[x - rail, freq].update(row)
    doubled = {key: {m: a for m, a in row.items() if a}
               for key, row in doubled.items() if any(row.values())}
    assert doubled == {key: {m: 2 * a for m, a in row.items()} for key, row in parent.items()}
    assert (len(child), len(parent)) == (16690, 5144)
    return [*child.values(), *parent.values()]


def fold_system(physical, classes):
    coords = sorted(set(classes))
    assert len(classes) == 45
    images = [1 << coords.index(key) for key in classes]
    raw_masks = set().union(*physical)
    folded = {m: linear_value(m, images) for m in raw_masks}
    assert len(folded) == 26450 and 0 not in folded.values()
    rows = []
    for original in physical:
        row = Counter()
        for m, a in original.items():
            row[folded[m]] += a
        if any(row.values()):
            rows.append({m: a for m, a in row.items() if a})
    masks = set().union(*rows)
    return rows, masks, len(set(folded.values()))


def check_lower(data):
    classes = [(s, abs(y)) for s, y in plaquettes(11)]
    assert len(set(classes)) == 25
    rows, masks, image_count = fold_system(physical_system(), classes)
    assert image_count == len(masks) == 8922 and len(rows) == 21806
    print("26,450 active masks fold to 8,922 nonzero masks and 21,806 nonempty rows.")
    forbidden, stages = fixed_point(rows, masks)
    assert stages == [4609, 5680, 6364, 6760, 6883, 6919, 6923, 6934, 6935]
    reduced = [dict(r) for r in sorted({tuple(sorted((m, a) for m, a in row.items()
                                                      if m not in forbidden))
                                          for row in rows} - {()})]
    basis = data["eight_dimensional_basis"]
    target = span(basis) - {0}
    assert len(basis) == 8 and len(target) == 255
    cases = data["exclusion_trees"]
    assert len(cases) == 9 and {m for m, _ in cases} == target - forbidden
    nodes = 0
    for m, tree in cases:
        assert m not in forbidden
        nodes += check_tree(tree, {0, m}, reduced, forbidden)
        forbidden.add(m)
    assert nodes == 22 and target <= forbidden
    print("Eight independent folded masks: 246 exclusions by integer closure and 9 by 22 tree nodes.")
    print("Exact T=11 parity-symmetric terminal-vertex width: 8.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    data = json.loads((HERE / "parity_witnesses.json").read_text(encoding="utf-8"))
    check_upper(data["base_flux"])
    check_lower(data)
