"""Find every maximal-size candidate for a single-subspace width obstruction.

Run python -B subspace_census.py 10 or 11. Uses only the standard library.
The fast "11 --outer-only" replay proves the seven-bit lower bound directly
from raw integer rows and a small collection of exhaustive coset branch trees.
A mask outside the nonzero row columns is killable by quotienting by its line.
Within the columns we enumerate every flat, without restricting basis geometry.
"""
import argparse
from collections import defaultdict
from contextlib import redirect_stdout
import gzip
from io import StringIO
import json
from pathlib import Path

from marginal_rows import system, verify as verify_marginal
from verify_kernels import check_tree, initial_rows, span, verify


def flats(masks, dimension):
    """Enumerate bases in unique echelon form, ordered by increasing highest bit."""
    found = []

    def visit(prefix, candidates):
        remaining = dimension - len(prefix)
        if len(candidates) < (1 << remaining) - 1:
            return
        if remaining == 1:
            found.extend(prefix + (v,) for v in candidates)
            return
        levels = defaultdict(set)
        for x in candidates:
            levels[x.bit_length()].add(x)
        threshold = (1 << (remaining - 1)) - 1
        for length, choices in levels.items():
            pivot = 1 << (length - 1)
            # A larger row w must be zero at this pivot. Its partner w XOR v
            # for the new basis element v must also extend the current flat.
            # Both have the same high bits, so only compare inside a bucket.
            buckets = defaultdict(lambda: ([], []))
            for higher, vectors in levels.items():
                if higher > length:
                    for w in vectors:
                        buckets[w >> length][bool(w & pivot)].append(w)
            pairs = [(low, high) for low, high in buckets.values() if low and high]
            if sum(min(len(low), len(high)) for low, high in pairs) < threshold:
                continue
            children = defaultdict(list)
            for low, high in pairs:
                if max(len(low), len(high)) <= len(choices):
                    for a in low:
                        for b in high:
                            if (a ^ b) in choices:
                                children[a ^ b].append(a)
                elif len(low) <= len(high):
                    for v in choices:
                        children[v].extend(a for a in low if (a ^ v) in candidates)
                else:
                    for v in choices:
                        children[v].extend(b ^ v for b in high if (b ^ v) in candidates)
            for v, child in children.items():
                if len(child) >= threshold:
                    visit(prefix + (v,), set(child))

    visit((), set(masks) - {0})
    return sorted(found)


def sites(steps, lower):
    plaquettes = [(s, y) for s in range(1, steps - 1) for y in range(1-s, s, 2)]
    return [1 << i for i, (_, y) in enumerate(plaquettes) if y in (lower, lower + 1)]


def outer_eleven():
    # The extra T=10 position rows are linear combinations of T=11 vertex rows.
    verify_marginal(10)
    _, signed_rows, forbidden = initial_rows(11)
    assert len(forbidden) == 7960
    path = Path(__file__).with_name("t11_outer_trees.json.gz")
    chain = json.loads(gzip.decompress(path.read_bytes()))
    nodes = 0
    for mask, tree in chain:
        assert mask not in forbidden
        nodes += check_tree(tree, {0, mask}, signed_rows, forbidden)
        forbidden.add(mask)
    assert (len(chain), nodes) == (376, 1334)
    for lower in (-3, 2):
        nonzero = span(sites(11, lower)) - {0}
        assert len(nonzero) == 127 and nonzero <= forbidden
    print("T=11 vertex: both outer seven-flats are forbidden. "
          "Raw sign peeling plus 376 exclusion trees (1334 nodes). Every passing register needs at least seven bits.")


def check(steps):
    # The position rows at T-1 are necessary by the last-tick marginal identity.
    vertex = system(steps, True, steps).values()
    earlier = system(steps - 1, False, steps).values()
    active = set().union(*(row.keys() for row in vertex))
    assert set().union(*(row.keys() for row in earlier)) <= active
    assert len(active) == {10: 7540, 11: 26450}[steps]
    dimension = steps - 3
    candidates = flats(active, dimension)
    expected = []
    for lower in (-2, 1):
        staircase = sites(steps, lower)
        for tilt in (0, 1):
            expected.append((staircase[0] ^ tilt, *staircase[1:]))
    assert candidates == sorted(expected)

    # Each three-generator kernel defines a passing quotient at both horizons.
    # Check its coefficients in every original row before intersecting the flats.
    kernels = [span(b) for b in ((0x20080, 0x80008a, 0x1000092),
                                  (0x40100, 0x1000114, 0x2000124))]
    passed = set.union(*kernels) - {0}
    for kernel in kernels:
        for row in (*vertex, *earlier):
            assert sum(row.get(v, 0) for v in kernel) == 0
    assert all((span(b) - {0}) & passed for b in candidates)
    print(f"T={steps} vertex: {len(active)} active columns, {len(candidates)} "
          f"{dimension}-flats in the columns, all four hit by passing kernels.")

    if steps == 10:
        # This width-free archive is independently checked before using its masks.
        with redirect_stdout(StringIO()):
            _, forbidden, _ = verify(Path(__file__).with_name("t10.json.gz"))
        smaller = flats(forbidden, dimension - 1)
        assert len(forbidden) == 5994 and len(smaller) == 13
        print("Exactly 13 universally forbidden six-flats. Maximum dimension 6.")
    else:
        outer_eleven()
        print("Maximum universally forbidden subspace dimension 7.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O or -OO.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("steps", choices=(10, 11), type=int)
    parser.add_argument("--outer-only", action="store_true", help="Only check the independent T=11 lower bound")
    args = parser.parse_args()
    # Exact Gaussian binomials for F_2^5 guard against omissions and repeats.
    for d, count in ((2, 155), (3, 155), (4, 31), (5, 1), (6, 0)):
        assert len(flats(range(1, 32), d)) == count
    if args.outer_only:
        if args.steps != 11:
            parser.error("--outer-only requires horizon 11")
        outer_eleven()
    else:
        check(args.steps)
