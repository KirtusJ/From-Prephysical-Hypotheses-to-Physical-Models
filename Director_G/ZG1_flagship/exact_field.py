"""Localized Stepped Line on the infinite line at Phi=2*pi/8, ticks 0..32.

An amplitude at tick t is a polynomial in zeta=exp(i*pi/4), divided
by sqrt(2)**t. Each real probability numerator lies in Z[sqrt(2)].
"""
from math import comb, sqrt

ZERO = (0, 0, 0, 0)


def phase(coeffs, exponent):
    """Multiply by zeta**exponent using zeta**4 = -1."""
    out = [0] * 4
    for k, value in enumerate(coeffs):
        turns, remainder = divmod(k + exponent, 4)
        out[remainder] = -value if turns % 2 else value
    return tuple(out)


def norm_squared(coeffs):
    a, b, c, d = coeffs
    # 2 cos((j-k) pi/4) is sqrt(2), 0 or -sqrt(2) off the diagonal.
    return (a*a+b*b+c*c+d*d, a*b+b*c+c*d-a*d)


def sign(a, b):
    """Exact sign of a + b*sqrt(2), including opposite-sign coefficients."""
    if not b:
        return (a > 0) - (a < 0)
    if not a or (a > 0) == (b > 0):
        return 1 if b > 0 else -1
    difference = a*a - 2*b*b
    return ((difference > 0) - (difference < 0)) * (1 if a > 0 else -1)


def advance(state):
    target = {}
    for x, (first, second) in state.items():
        for rail, direction in ((0, 1), (1, -1)):
            y = x + direction
            combined = tuple(a + direction*b for a, b in zip(first, second))
            target.setdefault(y, [ZERO, ZERO])[rail] = phase(combined, -x)
    return target


def run():
    """Return exact full-position rows, TV, and the first separating site."""
    state = {0: [(1, 0, 0, 0), ZERO]}
    rows = []
    first = None
    for t in range(33):
        denominator = 1 << t
        l1_a = l1_b = sum_a = sum_b = 0
        sites = []
        for x in range(-t, t+1, 2):
            rails = state[x]
            (a0, b0), (a1, b1) = map(norm_squared, rails)
            a, b = a0+a1, b0+b1
            count = comb(t, (x+t)//2)
            da, db = a-count, b
            orientation = sign(da, db)
            l1_a += orientation*da
            l1_b += orientation*db
            sum_a += a
            sum_b += b
            site = dict(x=x, square=[a,b], count=count)
            sites.append(site)
            if first is None and orientation:
                first = dict(tick=t, x=x, square=[a,b], count=count,
                             difference=[da,db], denominator=denominator,
                             rails=[list(u) for u in rails])
        if (sum_a,sum_b) != (denominator,0) or sign(l1_a,l1_b) < 0:
            raise ArithmeticError(f"normalization or TV at tick {t}")
        tv_denom = 2*denominator
        rows.append(dict(tick=t, denominator=denominator, sites=sites,
                         tv=dict(a=l1_a,b=l1_b,denominator=tv_denom),
                         tv_float=(l1_a+l1_b*sqrt(2))/tv_denom))
        if t < 32:
            state = advance(state)
    return dict(phase="exp(-i*pi*x/4) before Hadamard and shift",
                first_rail_shift=1, probability_format="(a+b*sqrt(2))/denominator",
                tv_format="(a+b*sqrt(2))/tv.denominator",
                first_witness=first, rows=rows)
