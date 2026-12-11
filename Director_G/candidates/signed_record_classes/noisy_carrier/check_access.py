"""Check translated GF(4) access menus by exact matrix enumeration. Requires SymPy."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import product
from operator import xor

import sympy as sp


def multiply(x, y):
    """Multiply two-bit polynomial coordinates modulo alpha**2 + alpha + 1."""
    alpha_x = (x << 1) ^ (7 if x & 2 else 0)
    return (x if y & 1 else 0) ^ (alpha_x if y & 2 else 0)


def field_dot(left, right):
    return reduce(xor, (multiply(x, y) for x, y in zip(left, right)), 0)


def describe(word_map, word, descriptor):
    # Identical word bits must name the same block even if another seed writes them.
    assert word_map.setdefault(word, descriptor) == descriptor


def check_dimension(dimension):
    labels = list(product(range(4), repeat=dimension))
    n = len(labels)
    all_ones = (1 << n)-1
    words = [{}, {}]
    seeds_by_word = [defaultdict(list), defaultdict(list)]
    lost_old_offset = [set(), set()]
    common_seed_counts = Counter()

    for slope in labels:
        leading = next((x for x in slope if x), 0)
        if leading:
            inverse = next(x for x in range(1, 4) if multiply(leading, x) == 1)
            direction = tuple(multiply(x, inverse) for x in slope)
        for final_offset in range(4):
            outputs = []
            for branch in (0, 1):
                old_offset = final_offset ^ branch
                word = sum(1 << j for j, i in enumerate(labels)
                           if branch ^ int(old_offset == field_dot(slope, i)))
                seeds_by_word[branch][word].append((final_offset, slope))
                lost_old_offset[branch].add((old_offset, word))
                descriptor = ((direction, multiply(old_offset, inverse)) if leading
                              else (None, word == all_ones))
                describe(words[branch], word, descriptor)
                outputs.append(word)
            common_seed_counts[tuple(outputs)] += 1
    assert lost_old_offset[0].isdisjoint(lost_old_offset[1])

    # Count matrix with word labels from separate row/column supports.
    # Division by 4n gives the actual reduced cross block.
    rows, columns = (sorted(branch_words) for branch_words in words)
    count = sp.Matrix([[common_seed_counts[a,b] for b in columns] for a in rows])
    z = sp.Symbol("z")
    directions = (n-1)//3
    expected = (z**2-6*z+1)*(z-9)**directions*(z-1)**(3*directions)
    assert (count*count.T).charpoly(z).as_poly() == sp.Poly(expected, z)
    raw = sum(multiplicity for (a,b), multiplicity in common_seed_counts.items() if a == b)
    assert raw == 2

    def relative_operation(row, column):
        row_dir, i = words[0][row]
        col_dir, j = words[1][column]
        if row_dir != col_dir:
            return 0
        if row_dir is None:
            return int(i == j)
        return sp.Rational(1, 2)-int(i == j)

    recovery = sp.Matrix([[relative_operation(a,b) for b in columns] for a in rows])
    assert recovery.T*recovery == sp.eye(len(rows))
    assert (count*recovery.T).trace() == 2*n

    # Build the complementary seed block by pairing all equal written words.
    # The only slopes on either side in a nonzero entry must be zero.
    seed_block = sp.zeros(4)
    shared_words = seeds_by_word[0].keys() & seeds_by_word[1].keys()
    assert shared_words == {0, all_ones}
    for word in shared_words:
        for (u, v), (other_u, other_v) in product(seeds_by_word[0][word], seeds_by_word[1][word]):
            assert not any(v) and not any(other_v)
            seed_block[u, other_u] += 1
    assert seed_block == sp.Matrix([[1,0,1,1], [0,1,0,0], [0,1,0,0], [0,1,0,0]])
    assert (seed_block*seed_block.T).charpoly(z).as_poly() == sp.Poly(z**2*(z-3)**2, z)
    walsh = sp.Matrix([[sp.Rational((-1)**((u & v).bit_count()), 2)
                        for v in range(4)] for u in range(4)])
    shift = sp.Matrix([[int((u ^ 1) == v) for v in range(4)] for u in range(4)])
    assert (seed_block*walsh.T).trace() == 1
    assert (seed_block*(walsh*shift).T).trace() == 3
    print(f"d={dimension}, n={n}, word block {count.rows}x{count.cols}: "
          f"direct {sp.Rational(raw,4*n)}, finite word recovery 1/2, "
          f"word optimum {(n-1+sp.sqrt(2))/(2*n)}, seed optimum {sp.sqrt(3)/(2*n)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (omit -O).")
    for dimension in range(4):
        check_dimension(dimension)
