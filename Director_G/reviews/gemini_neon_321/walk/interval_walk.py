"""Rational enclosures from physical paths for the eight Gemini Neon rows.

Run with ordinary Python and SymPy. The integer interval operations and the
intermediate-value theorem certify an exact root; the printed decimals only
display the enclosures. No NumPy, root-finder or floating-point calculation
enters the checks.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product

from sympy import integer_nthroot

if not __debug__:
    raise RuntimeError("Assertions must be enabled. Rerun without -O or -OO.")

SCALE = 10**44


def ceil_div(a, b):
    return -((-a) // b)


class Interval:
    """Closed interval whose integer endpoints have common denominator SCALE."""

    def __init__(self, lo, hi=None):
        lo = Fraction(lo) * SCALE
        hi = lo if hi is None else Fraction(hi) * SCALE
        assert lo <= hi
        self.lo = lo.numerator // lo.denominator
        self.hi = ceil_div(hi.numerator, hi.denominator)

    @classmethod
    def from_units(cls, lo, hi):
        assert lo <= hi
        value = object.__new__(cls)
        value.lo, value.hi = lo, hi
        return value

    def __add__(self, other):
        other = enclose(other)
        return Interval.from_units(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval.from_units(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-enclose(other))

    def __rsub__(self, other):
        return enclose(other) + (-self)

    def __mul__(self, other):
        other = enclose(other)
        values = [x*y for x in (self.lo, self.hi) for y in (other.lo, other.hi)]
        return Interval.from_units(min(values) // SCALE, ceil_div(max(values), SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = enclose(other)
        assert other.lo > 0, "The denominator must be positive throughout."
        reciprocal = Interval.from_units(SCALE**2 // other.hi, ceil_div(SCALE**2, other.lo))
        return self * reciprocal

    def __pow__(self, exponent):
        exponent = Fraction(exponent)
        if exponent == 0:
            return Interval(1)
        if exponent < 0:
            return Interval(1) / (self ** (-exponent))
        assert self.lo >= 0
        m, n = exponent.numerator, exponent.denominator

        def floor_power(endpoint):
            # Floor before the integer nth root preserves the outer floor.
            scaled_power = (endpoint**m * SCALE**n) // SCALE**m
            return int(integer_nthroot(scaled_power, n)[0])

        return Interval.from_units(floor_power(self.lo), floor_power(self.hi) + 1)

    def sign(self):
        if self.lo > 0:
            return 1
        if self.hi < 0:
            return -1
        return 0

    def inside(self, lo, hi):
        return Fraction(lo)*SCALE < self.lo and self.hi < Fraction(hi)*SCALE

    def display(self, digits=12):
        unit = 10**digits

        def fixed(n):
            integer, fraction = divmod(abs(n), unit)
            return f"{'-' if n < 0 else ''}{integer}.{fraction:0{digits}d}"

        left = self.lo*unit // SCALE
        right = ceil_div(self.hi*unit, SCALE)
        return f"[{fixed(left)}, {fixed(right)}]"


def enclose(value):
    return value if isinstance(value, Interval) else Interval(value)


def nonnegative_part(value):
    """Enclose max(0,x); used where the physical squared magnitude is ≥ 0."""
    return Interval.from_units(max(0, value.lo), max(0, value.hi))


def hull(a, b):
    a, b = enclose(a), enclose(b)
    return Interval.from_units(min(a.lo, b.lo), max(a.hi, b.hi))


@lru_cache(maxsize=None)
def path_profiles(ticks, start):
    """Group direction words by final position and final rail.

    The four exponents count a,b,c,d in the column-input convention. Inside a
    bin, every additional d multiplies its monomial by ad/(bc). Return
    (base stays, multiplicity at degree 0, at degree 1, at degree 2).
    Singletons have zero residual.
    """
    groups = defaultdict(list)
    for word in product((0, 1), repeat=ticks):
        previous = start
        counts = [0, 0, 0, 0]
        for direction in word:
            counts[2*direction + previous] += 1
            previous = direction
        # At a fixed clock, the number of left steps determines the position.
        groups[sum(word), previous].append(counts)

    profiles = []
    for paths in groups.values():
        if len(paths) == 1:
            continue
        base = min(paths, key=lambda count: count[3])
        multiplicity = Counter()
        for path in paths:
            degree = path[3] - base[3]
            assert [v-w for v, w in zip(path, base)] == [degree, -degree, -degree, degree]
            multiplicity[degree] += 1
        assert max(multiplicity) <= 2
        profiles.append((base[0]+base[3], multiplicity[0], multiplicity[1], multiplicity[2]))
    return sorted(profiles)


@lru_cache(maxsize=None)
def d_constant(p):
    return Interval(2)**p - 2


def variables(u, p):
    k = u**2
    r = k**2
    s = u**p
    B = 1 + s*(s - d_constant(p))
    assert B.lo > 0
    t = (B**(2/p) - 1 - r) / 2
    return k, r, s, t


def residual(u, p, ticks, start):
    _, r, s, t = variables(u, p)
    total = Interval(0)
    for stays, j, b, c in path_profiles(ticks, start):
        norm = j*j + b*b*r + c*c*(r**2) + 2*j*b*t + 2*b*c*r*t + 2*j*c*(2*t*t-r)
        assert norm.lo > 0
        coherent = norm**(p/2)
        independent = j + b*(s**2) + c*(s**4)
        total += (s**stays) * (coherent-independent)
    return total / ((1+s)**ticks)


# p, magnitude ratio u, k=u², cosine of relative phase, fifth-clock excess.
ROWS = [
    ("1.25", "1.9655516", "3.8633930", "-0.0608905", "0.00712965"),
    ("1.5", "1.7356567", "3.0125041", "-0.4992847", "0.01723103"),
    ("1.75", "1.5887126", "2.5240078", "-0.7678123", "0.02206586"),
    ("2.5", "0.3826782", "0.1464426", "-0.9886957", "0.09447620"),
    ("3", "0.4162303", "0.1732477", "-0.9827392", "0.23849389"),
    ("4", "0.4422116", "0.1955511", "-0.9090355", "0.62799372"),
    ("6", "0.4585972", "0.2103114", "-0.6974416", "2.18153000"),
    ("8", "0.4687547", "0.2197310", "-0.5668592", "5.69048412"),
]


def certify_row(row):
    p, printed_u, printed_k, printed_c, printed_e = map(Fraction, row)
    lo, hi = printed_u-Fraction(1,10**7), printed_u+Fraction(1,10**7)

    def at(value):
        return residual(Interval(value), p, 4, 0).sign()

    left_sign = at(lo)
    assert left_sign and at(hi) == -left_sign
    for _ in range(44):
        middle = (lo+hi)/2
        sign = at(middle)
        assert sign != 0
        if sign == left_sign:
            lo = middle
        else:
            hi = middle

    u = Interval(lo, hi)
    k, _, _, t = variables(u, p)
    cosine = t/k
    assert cosine.inside(-1, 1)
    assert at(lo) == left_sign and at(hi) == -left_sign
    # Both starts have the same reduced physical bins at each clock.
    for ticks in (3,4,5):
        assert path_profiles(ticks,0) == path_profiles(ticks,1)
    excess = residual(u,p,5,0)
    assert excess.lo > 0
    for actual, printed, places in ((u,printed_u,7), (k,printed_k,7),
                                     (cosine,printed_c,7), (excess,printed_e,8)):
        half_unit = Fraction(1, 2*10**places)
        assert actual.inside(printed - half_unit, printed + half_unit)
    return p, u, k, cosine, excess


if __name__ == "__main__":
    for row in ROWS:
        p, u, k, cosine, excess = certify_row(row)
        print(f"p={p}  u={u.display()}  k={k.display()}  "
              f"cos={cosine.display()}  N5-1={excess.display()}")
