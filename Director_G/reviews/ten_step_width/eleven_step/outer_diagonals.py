"""Rebuild the diagonal-mask and layer-fold controls from B5 path equations."""
from itertools import combinations
from math import comb

from row_probe import build, plaquette_bit


def intervals(bits):
    result = set()
    for start in range(len(bits)):
        word = 0
        for end in range(start, len(bits)):
            word ^= bits[end]
            result.add(word)
    return result


def earliest_layer(mask, layer_masks):
    return next(mask & layer for layer in layer_masks if mask & layer)


def check(ticks):
    n = ticks - 2
    rows, raw_count, _ = build(ticks, "vertex")
    active = set().union(*rows)
    singletons = {next(iter(row)) for row in rows if len(row) == 1}
    layers = [sum(plaquette_bit(s, y) for y in range(1-s, s, 2))
              for s in range(1, n+1)]
    assert all(earliest_layer(h, layers).bit_count() == 1 for h in active)
    for sign in (-1, 1):
        bits = [plaquette_bit(s, sign*(s-1)) for s in range(1, n+1)]
        border = sum(bits)
        expected = intervals(bits)
        assert {h for h in active if h & border == h} == expected
        assert expected <= singletons and len(expected) == comb(n+1, 2)
        # The boundary of an interval has its two endpoints. Enumerate all
        # planes through zero and check every candidate three-flat extension.
        boundary = [((1 << i) | (1 << j)) for i, j in combinations(range(n+1), 2)]
        edge_set = set(boundary)
        planes = {tuple(sorted((a, b, a ^ b))) for a, b in combinations(boundary, 2)
                  if a ^ b in edge_set}
        assert len(planes) == comb(n+1, 3)
        for plane in planes:
            assert not any(all((edge ^ old) in edge_set for old in plane)
                           for edge in edge_set.difference(plane))
        # Assign the prefix ending at j the binary label j. Every interval
        # then has nonzero image under the map on these n border generators.
        labels = [i ^ (i+1) for i in range(n)]
        assert 0 not in intervals(labels) and max(labels).bit_length() == n.bit_length()
    print(ticks, "active", len(active), "raw", raw_count, "per side", len(expected),
          "planes", len(planes), "bits for side constraints", n.bit_length())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for t in range(3, 12):
        check(t)
