"""Exact finite checks of electric-flow readout with fixed charges. Python 3.10+."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def divergence(flow, edges, vertices, modulus):
    charge = [0] * vertices
    for amount, (start, end) in zip(flow, edges):
        charge[start] += amount
        charge[end] -= amount
    return tuple(value % modulus for value in charge)


def check_blocks(name, edges, modulus, charge, supports, expected):
    """Connect physical configurations that can be changed on a single support."""
    flows = [flow for flow in product(range(modulus), repeat=len(edges))
             if divergence(flow, edges, len(charge), modulus) == charge]
    parent = list(range(len(flows)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for support in supports:
        outside = sorted(set(range(len(edges))) - set(support))
        first = {}
        for i, flow in enumerate(flows):
            key = tuple(flow[j] for j in outside)
            representative = first.setdefault(key, i)
            parent[root(i)] = root(representative)

    blocks = defaultdict(list)
    for i, flow in enumerate(flows):
        blocks[root(i)].append(flow)
    sizes = {len(block) for block in blocks.values()}
    assert sizes == {expected[1]} and len(blocks) == expected[0], (name, sizes)
    gap = 1 - Fraction(1, expected[1])
    print(f"{name}: {len(flows)} flows, {len(blocks)} blocks of {sizes.pop()}, "
          f"optimal uniform/dephased probability gap {gap}")


def examples():
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    arcs = list(combinations(range(4), 3))
    check_blocks("four-link ring, proper arcs", square, 3, (0, 0, 0, 0), arcs, (3, 1))
    check_blocks("four-link ring, whole loop", square, 3, (0, 0, 0, 0), [range(4)], (1, 3))
    check_blocks("ring, fixed charge dipole", square, 4, (1, 0, 3, 0), arcs, (4, 1))

    # Two neighboring squares: top rails 0,1, bottom rails 2,3, rungs 4,5,6.
    ladder = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    left, right = (0, 2, 4, 5), (1, 3, 5, 6)
    check_blocks("two-square ladder, one face", ladder, 3, (0,)*6, [left], (3, 3))
    check_blocks("two-square ladder, both faces", ladder, 3, (0,)*6, [left, right], (1, 9))

    # On K4 the three length-four cycles omit the three perfect matchings.
    tetra = list(combinations(range(4), 2))
    squares = [sorted(set(range(6)) - {i, j}) for i, j in combinations(range(6), 2)
               if set(tetra[i]).isdisjoint(tetra[j])]
    check_blocks("K4 square loops, odd modulus", tetra, 3, (0,)*4, squares, (1, 27))
    check_blocks("K4 square loops, composite modulus", tetra, 4, (0,)*4, squares, (2, 32))


def check_three_level_reader():
    """Integer powers of omega; 1+omega+omega**2=0, entries scaled by sqrt(3)."""
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    balanced = (1, 1, 1)
    for flow in product(range(3), repeat=4):
        anchor = tuple((x - flow[0]) % 3 for x in flow)
        orbit = [tuple((x + s) % 3 for x in anchor) for s in range(3)]
        for target in orbit:
            assert divergence(target, square, 4, 3) == divergence(flow, square, 4, 3)
        for label in range(3):
            # Overlap of +k input with output r of the inverse Fourier reader.
            for output in range(3):
                counts = tuple(sum((label-output)*s % 3 == a for s in range(3))
                               for a in range(3))
                assert counts == ((3, 0, 0) if output == label else balanced)
    # A sharp flux input has one term at every output, hence probability 1/3 each.
    print("third-root reader: Fourier input reports its label with certainty; "
          "every sharp input gives (1/3,1/3,1/3)")


def check_intermediate_constraint():
    """A ring-cat read that respects Gauss only as a completed circuit."""
    length = 4
    edges = [(j, (j+1) % length) for j in range(length)]

    def ladder(bits, reverse):
        data = list(bits)
        order = range(length-2, -1, -1) if reverse else range(length-1)
        for j in order:
            data[j+1] ^= data[j]
        return tuple(data)

    for flow in product(range(2), repeat=length):
        decoded = ladder(flow, reverse=True)
        opposite = (decoded[0] ^ 1, *decoded[1:])
        assert ladder(decoded, reverse=False) == flow and decoded[0] == flow[0]
        other = ladder(opposite, reverse=False)
        assert other == tuple(bit ^ 1 for bit in flow)
        assert divergence(flow, edges, length, 2) == divergence(other, edges, length, 2)
    assert divergence((1, 1, 0, 0), edges, length, 2) == (1, 0, 1, 0)

    # The real Hadamard on decoded bit 0 has terms Z and X.
    # Interference after re-encoding, in units of one half.
    for cat_sign in (1, -1):
        port0, port1 = 1 + cat_sign, 1 - cat_sign
        assert (Fraction(port0**2, 4), Fraction(port1**2, 4)) == (
            (1, 0) if cat_sign == 1 else (0, 1))
    print("completed binary circuit preserves all syndromes; intermediate gates can "
          "leave the sector; the final electric read distinguishes both cat signs")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    examples()
    check_three_level_reader()
    check_intermediate_constraint()
