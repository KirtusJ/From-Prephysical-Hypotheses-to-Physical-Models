"""Prove global uniqueness of the reduced T4 root at five non-even exponents.

The adjacent README develops the compactification and the cancellation-free
tail bounds. All decisions use outward rational intervals.
"""
from fractions import Fraction
from functools import lru_cache

from interval_walk import (
    Interval, ROWS, certify_row, d_constant, hull, nonnegative_part, path_profiles,
)

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Rerun without -O or -OO.")


@lru_cache(maxsize=None)
def fourth_profiles(reciprocal):
    profiles = []
    for stays, j, b, c in path_profiles(4, 0):
        assert c == 0
        coefficients = [j, b] if b else [j]
        if reciprocal:
            degree = len(coefficients)-1
            stays = 4-stays-2*degree
            coefficients.reverse()
        assert stays >= 0
        profiles.append((stays, coefficients[0], coefficients[1] if len(coefficients)>1 else 0))
    return profiles


def compact_residual(v, p, reciprocal, derivative=False):
    """Unnormalized fourth residual or its derivative on the compact variable.

    None means a whole box is unphysical, or (in derivative mode) strict
    physicality has yet to be proved throughout the box.
    """
    k, r, s = v**2, v**4, v**p
    B = 1 + s*(s-d_constant(p))
    if B.hi < 0:
        return None
    t = (nonnegative_part(B)**(2/p) - 1 - r)/2
    if (t-k).lo > 0 or (t+k).hi < 0:
        return None

    if derivative:
        if B.lo <= 0 or (t-k).hi >= 0 or (t+k).lo <= 0:
            return None
        s_prime = p*(v**(p-1))
        r_prime = 4*(v**3)
        B_prime = (2*s - d_constant(p))*s_prime
        t_prime = ((2/p)*(B**(2/p-1))*B_prime-r_prime)/2

    total = Interval(0)
    for stays, j, b in fourth_profiles(reciprocal):
        norm = j*j + b*b*r + 2*j*b*t
        residual = nonnegative_part(norm)**(p/2) - j - b*(s**2)
        if derivative:
            if norm.lo <= 0:
                return None
            norm_prime = b*b*r_prime + 2*j*b*t_prime
            residual_prime = (p/2)*(norm**(p/2-1))*norm_prime - 2*b*s*s_prime
            total += (s**stays)*residual_prime
            if stays:
                total += stays*(s**(stays-1))*s_prime*residual
        else:
            total += (s**stays)*residual
    return total


def tail_residual(v, p, reciprocal):
    """Scaled fourth residual, continuous at zero, for p=5/2 or 3."""
    m = p/2
    alpha = 1/m
    s, q = v**p, v**(4-p)
    d = d_constant(p)

    def remainder(exponent, center, endpoint):
        domain = hull(center, endpoint)
        assert domain.lo > 0
        return (exponent*(exponent-1)/2) * (domain**(exponent-2))

    B = 1+s*(s-d)
    h_B = remainder(alpha, 1, B)
    H = alpha*(s-d) + s*h_B*(s-d)*(s-d)
    X, Y = 2*H+2*q, 2*H-q
    h1 = remainder(m, 1, 1+s*X)
    h2 = remainder(m, 4, 4+s*Y)
    constant = Interval(3)**p - 3
    K = m*(Interval(4)**(m-1))
    if reciprocal:
        return (constant + d + s*K*Y + s*s*(h2*Y*Y-1)
                + 2*m*X + 2*s*(h1*X*X-2))
    return 2*m + (v**(2*p-4))*(constant + 2*m*h_B*(s-d)*(s-d) +
                                 h1*X*X + 2*K*Y + 2*s*(h2*Y*Y-1))


def cover(intervals, accepts, depth_limit):
    """Every box must be explicitly accepted or split into its two halves."""
    pending = [(left,right,0) for left,right in intervals]
    boxes = 0
    while pending:
        left, right, depth = pending.pop()
        boxes += 1
        if accepts(Interval(left, right)):
            continue
        assert depth < depth_limit, (left, right, "uncertified region")
        middle = (left+right)/2
        pending.extend(((left,middle,depth+1),(middle,right,depth+1)))
    return boxes


def certify_global(row):
    p, root, _, _, _ = certify_row(row)
    printed_u = Fraction(row[1])
    large = printed_u>1
    center = 1/printed_u if large else printed_u
    radius = Fraction(1,200)
    basin = (center-radius,center+radius)
    known_root = Interval(1)/root if large else root
    assert known_root.inside(*basin)

    derivative = compact_residual(Interval(center),p,large,True)
    assert derivative is not None and derivative.sign()
    expected_sign = derivative.sign()

    def derivative_passes(v):
        deriv = compact_residual(v,p,large,True)
        return deriv is not None and deriv.sign() == expected_sign

    derivative_boxes = cover([basin], derivative_passes, 24)
    cutoff = Fraction(1,32)
    tail_counts, interior_counts = [], []
    for reciprocal in (False, True):
        if p < 2:
            # Bernoulli lower bound for the physical |1-v²|^p; see README.
            upper = Interval(cutoff)
            assert (d_constant(p)-upper**p-p*upper**(2-p)).sign()==1
            tail_counts.append(0)
        else:
            assert p in (Fraction(5,2),Fraction(3))
            tail_counts.append(cover([(0,cutoff)],
                                    lambda v: tail_residual(v,p,reciprocal).sign()!=0, 25))

        segments = [(cutoff,Fraction(1))]
        if reciprocal == large:
            segments = [(cutoff,basin[0]),(basin[1],Fraction(1))]

        def excluded(v):
            value = compact_residual(v,p,reciprocal)
            return value is None or value.sign()!=0

        interior_counts.append(cover(segments, excluded, 39))

    print(f"p={p}: one physical reduced root, positive T5 excess; "
          f"derivative boxes {derivative_boxes}, tails {tail_counts}, interiors {interior_counts}")


if __name__=="__main__":
    for row in ROWS:
        if Fraction(row[0]) not in (4,6,8):
            certify_global(row)
