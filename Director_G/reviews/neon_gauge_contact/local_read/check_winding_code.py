"""Exact two-trit test of a three-level winding. No numeric dependencies."""

from fractions import Fraction
from itertools import permutations, product

# Integers a+b*omega in Z[omega], omega^2=-1-omega.
ONE, ZERO = (1, 0), (0, 0)
ROOT = (ONE, (0, 1), (-1, -1))


def mul(x, y):
    a, b = x
    c, d = y
    return a*c - b*d, a*d + b*c - b*d


def norm(x):
    a, b = x
    return a*a - a*b + b*b


def total(terms):
    a = b = 0
    for x, y in terms:
        a += x
        b += y
    return a, b


def fourier(column, sign=1):
    """Unnormalized transform. Squared norm grows by three."""
    return tuple(total(mul(value, ROOT[sign*k*x % 3]) for x, value in enumerate(column))
                 for k in range(3))


def flip_flag(columns):
    # Each column belongs to one value of a neutral flag.
    first, second = columns
    return ((second[0], *first[1:]), (first[0], *second[1:]))


def seed(with_phase=True, with_flips=True):
    columns = ((ONE, ZERO, ZERO), (ZERO, ZERO, ZERO))
    for _ in range(2):
        columns = tuple(fourier(col) for col in columns)
        if with_flips:
            columns = flip_flag(columns)
    first, second = columns
    if with_phase:
        first = (mul(ROOT[1], first[0]), *first[1:])
    return first, second


def score(columns):
    assert sum(norm(v) for col in columns for v in col) == 9
    scores = set()
    for j, k in product(range(3), repeat=2):
        sent = []
        for col in columns:
            # Apply phase Z^k then cyclic shift X^j.
            shifted = [ZERO] * 3
            for x, value in enumerate(col):
                shifted[(x+j) % 3] = mul(value, ROOT[k*x % 3])
            sent.append(shifted)
        electric = [Fraction(sum(norm(col[i]) for col in sent), 9) for i in range(3)]
        decoded = [fourier(col, -1) for col in sent]
        conjugate = [Fraction(sum(norm(col[i]) for col in decoded), 27) for i in range(3)]
        assert sum(electric) == sum(conjugate) == 1
        p_z, p_f = electric[j], conjugate[k]
        if columns == seed():
            assert electric == [Fraction(5 if i == j else 2, 9) for i in range(3)]
            assert conjugate == [Fraction(23 if i == k else 2, 27) for i in range(3)]
        scores.add((p_z, p_f))
    assert len(scores) == 1
    return scores.pop()


def same_ray(left, right):
    pivot = next(i for i in range(3) if norm(right[i]))
    return bool(norm(left[pivot])) and all(mul(a, right[pivot]) == mul(b, left[pivot])
                                           for a, b in zip(left, right))


def bare_winding():
    # Three sharp rays and the nine equal-amplitude quadratic phase rays.
    rays = [tuple(ONE if x == j else ZERO for x in range(3)) for j in range(3)]
    rays += [tuple(ROOT[(a*x*x+b*x) % 3] for x in range(3))
             for a, b in product(range(3), repeat=2)]
    assert sum(same_ray(u, v) for u in rays for v in rays) == 12
    for v in rays:
        images = [fourier(v)]
        images.extend(tuple(mul(ROOT[e], x) for e, x in zip(phases, v))
                      for phases in product(range(3), repeat=3))
        images.extend(tuple(v[i] for i in order) for order in permutations(range(3)))
        assert all(any(same_ray(out, w) for w in rays) for out in images)
        denom = sum(norm(x) for x in v)
        p_z = Fraction(max(map(norm, v)), denom)
        p_f = Fraction(max(map(norm, fourier(v, -1))), 3*denom)
        assert (p_z+p_f)/2 <= Fraction(2, 3)


def classical():
    # For each of the 9^3 response tables optimize the encoder at each input.
    pairs = list(product(range(3), repeat=2))
    best = max(sum(max((j == a) + (k == b) for a, b in table) for j, k in pairs)
               for table in product(pairs, repeat=3))
    assert best == 12
    return Fraction(best, 18)


def four_message_rival():
    """Independently permute both alphabets, then undo each permutation on read."""
    relabelings = list(permutations(range(3)))
    for j, k in product(range(3), repeat=2):
        counts = [[0]*3, [0]*3]
        for p, q in product(relabelings, repeat=2):
            a, b = p[j], q[k]
            # Each output pair belongs to the selected scheme's decoder table.
            # The integer weights represent independent shared randomness.
            for mass, prediction in [(5, (0, b)), (6, (int(b == 0 and a == 1), b)),
                                     (4, (a, int(a == 0 and b == 1)))]:
                counts[0][p.index(prediction[0])] += mass
                counts[1][q.index(prediction[1])] += mass
        for answer in range(3):
            assert Fraction(counts[0][answer], 540) == Fraction(5 if answer == j else 2, 9)
            assert Fraction(counts[1][answer], 540) == Fraction(23 if answer == k else 2, 27)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    assert seed() == (((0, 1), (-1, 0), (-1, 0)), ((2, 0), ONE, ONE))
    p_z, p_f = score(seed())
    assert (p_z, p_f) == (Fraction(5, 9), Fraction(23, 27))
    assert sum(score(seed(with_phase=False)))/2 == Fraction(16, 27)
    assert sum(score(seed(with_flips=False)))/2 == Fraction(2, 3)
    assert (p_z+Fraction(1, 3))/2 == Fraction(4, 9)
    bare_winding()
    four_message_rival()
    print(f"electric {p_z}; Fourier {p_f}; average {(p_z+p_f)/2}; classical {classical()}")
    print("all nine input pairs checked; isolated three-state native orbit has 12 rays")
    print("four classical messages and shared randomness reproduce all 54 conditional bins")
