"""Reproduce the finite power-law exclusions from sharp starts. Requires SymPy.

The real-family reduction is proved in Four_ticks_test_three_power_laws.md.
Here the path sums, elimination polynomials and interval bounds are exact.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt

import sympy as sp


t = sp.Symbol("t", positive=True)
s = sp.Symbol("s", positive=True)
C = ((t, -1), (1, t))


def paths(steps, start, coin):
    endpoints = defaultdict(lambda: sp.S.Zero)
    for word in product((0, 1), repeat=steps):
        rail = start
        amplitude = sp.S.One
        for outgoing in word:
            amplitude *= coin[outgoing][rail]
            rail = outgoing
        endpoints[steps - 2 * sum(word), rail] += amplitude
    return [sp.factor(endpoints[key]) for key in sorted(endpoints)]


raw4 = paths(4, 0, C)
expected = [t**3, -t**2, t**3-2*t, 1-2*t**2, t**3-2*t, -3*t**2, t**3, t**4]
assert all(sp.expand(a-b) == 0 for a,b in zip(raw4, expected, strict=True))

# Signs in a real 2-by-2 matrix can be changed by row and column factors.
# At fixed endpoint all path signs acquire the same factor.
for n in (3, 4):
    for start in (0, 1):
        baseline = paths(n, start, C)
        for r, v in product((-1, 1), repeat=2):
            changed = paths(n, start, ((r*t, -r*v), (1, v*t)))
            assert all(sp.expand(a*a - b*b) == 0 for a,b in zip(baseline, changed, strict=True))


def signed_weights(p, signs):
    """The sign of each real amplitude remains fixed in an open t chamber."""
    return sp.expand(sum(sign * amp**p for amp,sign in zip(raw4, signs, strict=True))
                     - (1+t**p)**4)


# Check the sign boundary from both sharp starts on every normalized support
# and sign pattern with entries originally -1, 0, or 1.
for a,b,c,d in product((-1, 0, 1), repeat=4):
    first, second = abs(a)+abs(b), abs(c)+abs(d)
    if not first or not second:
        continue
    coin = ((sp.Rational(a,first), sp.Rational(c,second)),
            (sp.Rational(b,first), sp.Rational(d,second)))
    for n in (3, 5):
        conserved = all(sum(abs(x) for x in paths(n,start,coin)) == 1 for start in (0,1))
        assert conserved == (a*b*c*d >= 0)
print("p=1: all ternary support/sign patterns agree from both sharp starts")

# p=4, eliminate t^2=q. Normalization removes the common fourth-root scale.
q = sp.Symbol("q")
g = q*q - 5*q + 1
f = 4*q**4 - 35*q**3 + 24*q*q - 13*q + 2
assert sp.expand(1+t**8 - (1-t*t)**4 - 14*t**4 - 4*t**2*g.subs(q,t*t)) == 0
assert sp.expand(signed_weights(4, [1]*8) + 4*t*t*f.subs(q, t*t)) == 0
assert sp.rem(f, g, q) == 57 - 273*q
assert g.subs(q, sp.Rational(19, 91)) == -sp.Rational(3, 8281)
for root in sp.solve(g, q):
    delta = sp.simplify((-4*q*f/(1+q*q)**4).subs(q,root))
    assert sp.simplify((625*delta-18)**2 - 36*21) == 0
print("p=4: exact fourth-tick excesses (18 +/- 6 sqrt(21))/625")

# p=3, third-tick scalar split below/above t=1, then clear powers of t.
for side, third in ((1, 2*t**4 - 3*t**2 - 6*t + 3),
                    (-1, 3*t**4 - 6*t**3 - 3*t*t + 2)):
    eq = 1+t**6 - side*(1-t*t)**3 - 6*t**3
    assert sp.expand(eq-third*(t*t if side==1 else 1)) == 0
for sample,third in ((sp.Rational(1,2), 2*t**4-3*t*t-6*t+3),
                     (sp.Rational(4,5), 2*t**4-3*t*t-6*t+3),
                     (sp.Rational(6,5), 3*t**4-6*t**3-3*t*t+2),
                     (2, 3*t**4-6*t**3-3*t*t+2)):
    signs = [sp.sign(amp.subs(t,sample)) for amp in raw4]
    fourth = signed_weights(3, signs)
    assert sp.gcd(third, fourth) == 1
# Zeros at chamber endpoints belong to the closure on either side.
print("p=3: third- and fourth-tick equations coprime in all four sign chambers")

# p=3/2. Let t=s^2. Square twice, retaining both possible signs of 1-s^4.
# This may introduce extraneous roots; test the full positive superset.
boxes = ((1, 483571058, 483571060), (-1, 2067948402, 2067948405))
precision = 10**14


def poly_bounds(poly, lo, hi):
    lower,upper = Fraction(0),Fraction(0)
    for (degree,), coefficient in sp.Poly(poly, t).terms():
        a,b = int(coefficient)*lo**degree,int(coefficient)*hi**degree
        lower += min(a,b)
        upper += max(a,b)
    return lower,upper


def sqrt_floor(value):
    return Fraction(isqrt(value.numerator*precision**2//value.denominator),precision)


def abs_three_halves(lo, hi):
    a = Fraction(0) if lo <= 0 <= hi else min(abs(lo),abs(hi))
    b = max(abs(lo),abs(hi))
    return a*sqrt_floor(a), b*(sqrt_floor(b)+Fraction(1,precision))


for sign, left, right in boxes:
    h = 1+s**6+2*s**3
    v = 2*s**3
    elim = sp.Poly((h*h+2*v*v-sign*(1-s**4)**3)**2-8*h*h*v*v,s)
    while elim.eval(0) == 0:
        elim = elim.exquo(sp.Poly(s,s))
    sl,sr = Fraction(left,10**9),Fraction(right,10**9)
    assert elim.count_roots(0,sp.oo) == elim.count_roots(sl,sr) == 1
    lo,hi = sl*sl,sr*sr
    bounds = [abs_three_halves(*poly_bounds(amp,lo,hi)) for amp in raw4]
    lower = sum(pair[0] for pair in bounds)/(1+sr**3)**4-1
    upper = sum(pair[1] for pair in bounds)/(1+sl**3)**4-1
    assert lower > 0 or upper < 0
    print("p=3/2: s in",str(sl),str(sr),"fourth-tick excess",float(lower),float(upper))
