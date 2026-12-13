"""Rational enclosure of the largest memoryless return factor on the pure Bloch sphere."""
from fractions import Fraction as Q
from math import isqrt


def sqrt_bounds(x):
    scale = 1 << 40
    n = isqrt((x.numerator * scale**2) // x.denominator)
    return Q(n, scale), Q(n+1, scale)


def weight_bounds(s0, s1, t0, t1):
    # Coordinates before normalization are z=s and (u,v,w)=(1-s)*(t,1,1+t).
    def norm_sq(s, rest, t):
        return s*s + Q(4, 3)*rest**2*(1+t+t*t)

    low, _ = sqrt_bounds(norm_sq(s0, 1-s1, t0))
    _, high = sqrt_bounds(norm_sq(s1, 1-s0, t1))
    if low == 0:
        return None

    def bounds(lo, hi):
        return lo/high, min(Q(1), hi/low)

    return (bounds(s0, s1), bounds((1-s1)*t0, (1-s0)*t1),
            bounds(1-s1, 1-s0), bounds((1-s1)*(1+t0), (1-s0)*(1+t1)))


def upper_factor(a, b):
    # If intervals overlap, the sharp one-echo bound can be one. Otherwise use
    # the closest endpoints, where the difference of the log odds is smallest.
    if a[0] > b[1]:
        large, small = a[0], b[1]
    elif b[0] > a[1]:
        large, small = b[0], a[1]
    else:
        return Q(1)
    return (1-large)*(1+small) / ((1+large)*(1-small))


def certify(cap):
    todo = [(Q(0), Q(1), Q(0), Q(1), 0)]
    leaves = depth = 0
    while todo:
        s0, s1, t0, t1, level = todo.pop()
        intervals = weight_bounds(s0, s1, t0, t1)
        upper = Q(1)
        if intervals is not None:
            for b in intervals[1:]:
                upper *= upper_factor(intervals[0], b)
        if upper <= cap:
            leaves += 1
            depth = max(depth, level)
            continue
        if level == 32:
            raise ArithmeticError(f"Unresolved box at {(s0, s1, t0, t1)}")
        sm, tm = (s0+s1)/2, (t0+t1)/2
        for a, b in ((s0, sm), (sm, s1)):
            for c, d in ((t0, tm), (tm, t1)):
                todo.append((a, b, c, d, level+1))
    return leaves, depth


if __name__ == "__main__":
    cap = Q(209, 1000)
    leaves, depth = certify(cap)
    # For z=v=w=sqrt(3/7) and u=0 the exact factor is (5-sqrt(21))/2.
    assert (5-2*Q(20871, 100000))**2 > 21
    assert (5-2*cap)**2 < 21
    print(f"all boxes certified at {cap}; {leaves} leaves; max depth {depth}")
