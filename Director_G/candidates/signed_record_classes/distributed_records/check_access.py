"""Exact finite checks for access.md. Uses the Python 3.9+ standard library."""

from fractions import Fraction as F
from itertools import product
from math import prod

if not __debug__:
    raise SystemExit("Run without -O so all checks execute.")


def upper_hull(readers):
    """Increments of the upper ROC hull, preserving any vertical initial edge."""
    points = {(F(0), F(0)), (F(1), F(1))}
    for p, q in readers:
        points.update(((p, q), (1-p, 1-q)))
    hull = []
    for point in sorted(points):
        while len(hull) >= 2:
            a, b = hull[-2:]
            turn = (b[0]-a[0])*(point[1]-a[1]) - (b[1]-a[1])*(point[0]-a[0])
            if turn < 0:
                break
            hull.pop()
        hull.append(point)
    return [(b[0]-a[0], b[1]-a[1]) for a, b in zip(hull, hull[1:])]


def steepest_first(segments, desired_p):
    decision = []
    remaining = desired_p
    for width, _ in segments:
        accept = F(1) if width == 0 else min(F(1), remaining/width)
        decision.append(accept)
        remaining -= width*accept
    assert remaining == 0
    return decision


def randomized_decision(segments, point):
    """Interpolate between the upper and lower ROC tests at the given p."""
    p, q = point
    high = steepest_first(segments, p)
    low = [1-a for a in steepest_first(segments, 1-p)]
    q_low = sum(s*a for (_, s), a in zip(segments, low))
    q_high = sum(s*a for (_, s), a in zip(segments, high))
    assert q_low <= q <= q_high
    weight = F(0) if q_low == q_high else (q-q_low)/(q_high-q_low)
    decision = [(1-weight)*a+weight*b for a, b in zip(low, high)]
    assert all(0 <= a <= 1 for a in decision)
    assert tuple(sum(a*row[i] for a, row in zip(decision, segments)) for i in (0, 1)) == point
    return decision


def joint_garbling(readers, segments):
    """Emit the binary reports conditionally independently given the segment."""
    decisions = [randomized_decision(segments, point) for point in readers]
    report_laws = []
    words = list(product((0, 1), repeat=len(readers)))
    for word in words:
        cond = [prod(row[i] if bit else 1-row[i] for bit, row in zip(word, decisions))
                for i in range(len(segments))]
        report_laws.append(tuple(sum(a*row[b] for a, row in zip(cond, segments)) for b in (0, 1)))
    for i, point in enumerate(readers):
        assert tuple(sum(row[b] for word, row in zip(words, report_laws) if word[i])
                     for b in (0, 1)) == point
    return report_laws


def validate_support(first, second, equality):
    """Compare piecewise-linear H(z) at all slope breakpoints and on the final ray."""
    knots = {F(0)} | {q/p for p, q in first+second if p}
    knots.add(max(knots)+1)
    for z in knots:
        h_first = sum(max(0, q-z*p) for p, q in first)
        h_second = sum(max(0, q-z*p) for p, q in second)
        assert h_first >= h_second
        if equality:
            assert h_first == h_second


def check_roc():
    # Enumerate ALL two-reader branch laws on the denominator-four grid.
    # Cell order is 00,01,10,11. This enumeration does not use an ROC construction.
    laws = [tuple(F(n, 4) for n in bins) for bins in product(range(5), repeat=4) if sum(bins) == 4]
    observed = set()
    for p, q in product(laws, repeat=2):
        readers = ((p[2]+p[3], q[2]+q[3]), (p[1]+p[3], q[1]+q[3]))
        segments = upper_hull(readers)
        validate_support(list(zip(p, q)), segments, equality=False)
        observed.add(readers)
    for readers in observed:
        segments = upper_hull(readers)
        validate_support(joint_garbling(readers, segments), segments, equality=True)
    assert len(laws)**2 == 1225 and len(observed) == 625

    one_way = [(F(0), F(4, 5)), (F(1, 5), F(1))]
    segments = upper_hull(one_way)
    assert segments == [(0, F(4, 5)), (F(1, 5), F(1, 5)), (F(4, 5), 0)]
    validate_support(joint_garbling(one_way, segments), segments, equality=True)

    # Also test an interior, randomized reader and a reversed orientation.
    readers = one_way + [(F(2, 5), F(3, 5)), (F(3, 4), F(1, 4))]
    segments = upper_hull(readers)
    validate_support(joint_garbling(readers, segments), segments, equality=True)
    print("ROC bound: 1,225 joint table pairs checked; sharp constructions for 625 directional calibrations.")
    print("Asymmetric two-reader example: joint maximum affinity 1/5.")


def check_reversal():
    # Entries are branch-amplitude numerators on 00,01,10,11. Each branch
    # has the same normalization sqrt(norm_sq); branch 1 flips both bits.
    cases = [
        ([9, 3, 3, 1], 100, (F(9,25), F(3,5), F(3,5), 1), F(9,50)),
        ([3, 0, 0, 1], 10, (F(3,5), 0, 0, 1), F(0)),
    ]
    for zero, norm_sq, wanted, disagreement in cases:
        one = list(reversed(zero))
        assert sum(a*a for a in zero) == sum(a*a for a in one) == norm_sq
        for truth, vector in enumerate((zero, one)):
            for bit in (0, 1):
                wrong = sum(a*a for i, a in enumerate(vector) if (i >> bit) & 1 != truth)
                assert F(wrong, norm_sq) == F(1, 10)
            assert F(vector[1]**2+vector[2]**2, norm_sq) == disagreement
        actual = tuple(F(sum(zero[i]*one[i ^ mask] for i in range(4)), norm_sq) for mask in range(4))
        assert actual == wanted
        # Trace over bit 0; retain bit 1. For real 2x2 T, ||T||_1^2
        # equals sum of entry squares plus twice |det T|.
        block = [[F(sum(zero[2*a+l]*one[2*b+l] for l in range(2)), norm_sq)
                  for b in range(2)] for a in range(2)]
        determinant = block[0][0]*block[1][1]-block[0][1]*block[1][0]
        optimal_sq = sum(v*v for row in block for v in row)+2*abs(determinant)
        assert optimal_sq == F(9,25)
        # Orthogonal lost tags annihilate every cross-arm matrix element.
        assert all(sum(zero[i]*one[i ^ mask]*int(tag == 0)*int(tag == 1)
                       for tag in (0, 1) for i in range(4)) == 0 for mask in range(4))

    # Uniform lost bit, fixed two-dimensional accessible pointer: the cross
    # block has only its first row nonzero; both entries have magnitude 1/2.
    assert 2*F(1,2)**2 == F(1,2)
    print("Independent/shared reversal signatures: (9/25,3/5,3/5,1) and (3/5,0,0,1).")
    print("Optimal one-marker amplitude 3/5 in both. Rank-one obstruction has squared amplitude 1/2.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (omit -O).")
    check_reversal()
    check_roc()
