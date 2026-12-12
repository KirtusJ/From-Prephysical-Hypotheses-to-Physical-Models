"""Necessary seven-bit clauses with a checked seven-dimensional output basis."""
from collections import defaultdict
from functools import cache
from itertools import product


ANCHORS = {
    (3,4,5,6,7): (3,16,4096,131072,16777216,134217728,268435456),
    (3,4,5,7,8): (2,16,128,4096,16384,524288,1073741824),
}


def coordinates(basis, dimension):
    pivots = {}
    count = 0
    for vector in (*basis, *(1 << i for i in range(dimension))):
        x, value = vector, 0
        while x and x.bit_length() in pivots:
            source, image = pivots[x.bit_length()]
            x ^= source
            value ^= image
        if x:
            pivots[x.bit_length()] = (x, value ^ (1 << count))
            count += 1
    assert count == dimension

    def convert(x):
        value = 0
        while x:
            source, image = pivots[x.bit_length()]
            x ^= source
            value ^= image
        return value

    assert [convert(x) for x in basis] == [1 << i for i in range(7)]
    return convert


def encode(dimension, forbidden, rows, basis, *, long_rows=False):
    span = {0}
    for vector in basis:
        assert vector not in span
        span |= {v ^ vector for v in span}
    assert len(span) == 128 and span-{0} <= forbidden
    convert = coordinates(basis, dimension)
    columns = {m: convert(m) for m in set().union(*(r.keys() for r in rows)) | forbidden}
    blocked = {columns[m] for m in forbidden}
    remaining = sorted({tuple(sorted((columns[m],a) for m,a in row.items() if m not in forbidden))
                        for row in rows} - {()})
    last = 0
    clauses = []

    def allocate(k):
        nonlocal last
        last += k
        return tuple(range(last-k+1, last+1))

    @cache
    def word(u):
        # The low seven source bits have fixed output images. The remaining
        # input signature u has an unknown seven-bit image, linear in u.
        assert u
        bits = allocate(7)
        if u & (u-1):
            for a,b,c in zip(word(u & -u), word(u & (u-1)), bits):
                clauses.extend(((a,b,-c), (-a,-b,-c), (-a,b,c), (a,-b,c)))
        return bits

    def mismatch(m):
        upper, value = divmod(m, 128)
        return tuple(-x if value >> j & 1 else x for j,x in enumerate(word(upper)))

    domains = defaultdict(int)
    for m in blocked:
        upper, value = divmod(m, 128)
        if upper:
            domains[upper] |= 1 << value
        else:
            assert value

    @cache
    def pattern(mask, value):
        return sum(1 << i for i in range(128) if i & mask == value)

    for upper, absent in sorted(domains.items()):
        exclusions = set()
        for value in range(128):
            if not (absent >> value & 1):
                continue
            # Drop an output bit only if all assignments covered by the new
            # partial pattern are certified absent for this input signature.
            mask = 127
            for j in range(7):
                trial = mask ^ (1 << j)
                if not (pattern(trial, value & trial) & ~absent):
                    mask = trial
            assert not (pattern(mask, value & mask) & ~absent)
            signs = mismatch((upper << 7) | value)
            exclusions.add(tuple(x for j,x in enumerate(signs) if mask >> j & 1))
        clauses.extend(sorted(exclusions))

    @cache
    def merged(m):
        indicator, = allocate(1)
        if m < 128:
            clauses.append((indicator,) if m == 0 else (-indicator,))
        else:
            signs = mismatch(m)
            clauses.append((indicator, *signs))
            clauses.extend((-indicator,-x) for x in signs)
        return indicator

    for row in remaining:
        if long_rows and len(row) > 7:
            # A nonzero summand of either sign requires an active summand of
            # the opposite sign in the same zero-sum row.
            positive = [merged(m) for m,a in row if a > 0]
            negative = [merged(m) for m,a in row if a < 0]
            clauses.extend((-i,*negative) for i in positive)
            clauses.extend((-i,*positive) for i in negative)
            continue
        if len(row) > (7 if long_rows else 5):
            continue
        indicators = [merged(m) for m,_ in row]
        for bits in product((0,1), repeat=len(row)):
            if sum(a*b for (_,a),b in zip(row,bits)):
                clauses.append(tuple(-i if b else i for i,b in zip(indicators,bits)))
    return last, clauses
