"""Uniform real-exponent certificate for the fully populated sharp-start walk.

Uses Arb outward enclosures. Midpoint bisection chooses where to try a
bracket. Only closed-box inequalities decide whether a slab is certified.
"""
from fractions import Fraction as Q
from functools import lru_cache

from flint import acb, arb, ctx, fmpq
from interval_walk import path_profiles


def point(x):
    return arb(fmpq(x.numerator, x.denominator))


def ball(lo, hi):
    return point(lo).union(point(hi))


def positive_power(value, exponent):
    """Enclose x**p for the physically admissible nonnegative x in value."""
    if value > 0:
        return value**exponent
    if value <= 0:
        return arb(0)
    return arb(0).union(value.upper()**exponent)


@lru_cache(maxsize=None)
def profiles(ticks, reciprocal):
    assert path_profiles(ticks, 0) == path_profiles(ticks, 1)
    result = []
    for stays, a, b, c in path_profiles(ticks, 0):
        coeff = [a, b, c]
        while len(coeff) > 1 and coeff[-1] == 0:
            coeff.pop()
        if reciprocal:
            stays = ticks - stays - 2*(len(coeff)-1)
            coeff.reverse()
        assert stays >= 0
        result.append((stays, *(coeff + [0]*(3-len(coeff)))))
    return result


class Slab:
    def __init__(self, lo, hi):
        self.p = ball(lo, hi)
        self.m = self.p/2
        self.alpha = 2/self.p
        self.d = arb(2)**self.p - 2
        self.c = arb(3)**self.p - 3

    def terms(self, v):
        k, s = v*v, v**self.p
        r = k*k
        base = 1+s*(s-self.d)
        if base < 0:
            return None
        t = (positive_power(base, self.alpha)-1-r)/2
        if t > k or t < -k:
            return None
        return k, s, r, base, t

    def fourth(self, v, reciprocal, derivative=False):
        data = self.terms(v)
        if data is None:
            return None
        k, s, r, base, t = data
        norm_a, norm_b = 1+4*t+4*r, 4+4*t+r
        a = positive_power(norm_a, self.m)-1-2*s*s
        b = positive_power(norm_b, self.m)-2-s*s
        if not derivative:
            return self.c*s*s + (s*s*b+2*s*a if reciprocal else a+2*s*b)
        if not (base > 0 and -k < t and t < k and norm_a > 0 and norm_b > 0):
            return None
        ds, dr = self.p*v**(self.p-1), 4*v**3
        dt = (self.alpha*base**(self.alpha-1)*(2*s-self.d)*ds-dr)/2
        da = self.m*norm_a**(self.m-1)*(4*dt+4*dr)-4*s*ds
        db = self.m*norm_b**(self.m-1)*(4*dt+dr)-2*s*ds
        if reciprocal:
            return 2*self.c*s*ds+2*s*ds*b+s*s*db+2*ds*a+2*s*da
        return 2*self.c*s*ds+da+2*ds*b+2*s*db

    def fifth(self, v):
        _, s, r, _, t = self.terms(v)
        total = arb(0)
        for stays, a, b, c in profiles(5, True):
            norm = a*a+b*b*r+c*c*r*r+2*a*b*t+2*b*c*r*t+2*a*c*(2*t*t-r)
            total += s**stays*(positive_power(norm,self.m)-a-b*s*s-c*s**4)
        return total/(1+s)**5


def sign(value):
    if value is None:
        return 0
    return 1 if value > 0 else -1 if value < 0 else 0


def cover(left, right, accepts, max_depth=17):
    pending = [(left, right, 0)]
    count = 0
    while pending:
        lo, hi, depth = pending.pop()
        count += 1
        if accepts(ball(lo,hi)):
            continue
        if depth == max_depth:
            return 0
        mid = (lo+hi)/2
        pending.extend(((lo,mid,depth+1),(mid,hi,depth+1)))
    return count


def bracket_hint(midpoint):
    sample = Slab(midpoint,midpoint)
    left, right = Q(47,100), Q(66,100)
    direction = sign(sample.fourth(point(left),True))
    for _ in range(12):
        middle = (left+right)/2
        if sign(sample.fourth(point(middle),True)) == direction:
            left = middle
        else:
            right = middle
    return (left+right)/2


def certify_slab(lo, hi):
    a = Slab(lo,hi)
    cutoff = Q(1,32)
    vcut = point(cutoff)
    if not a.d-vcut**a.p-a.p*vcut**(2-a.p) > 0:
        return 0
    middle = bracket_hint((lo+hi)/2)
    left, right = middle-Q(1,80), middle+Q(1,80)
    if not (cutoff < left < right < 1):
        return 0
    s_left = sign(a.fourth(point(left),True))
    if s_left == 0 or sign(a.fourth(point(right),True)) != -s_left:
        return 0

    def monotone(v):
        return sign(a.fourth(v,True,True)) == -s_left

    def passes_fifth(v):
        f = a.fourth(v,True)
        return f is None or sign(f) != 0 or a.fifth(v) > arb(1)/256

    def excluded(v, reciprocal):
        value = a.fourth(v,reciprocal)
        return value is None or sign(value) != 0

    panels = ((left,right,monotone), (left,right,passes_fifth),
              (cutoff,Q(1),lambda v: excluded(v,False)),
              (cutoff,left,lambda v: excluded(v,True)),
              (right,Q(1),lambda v: excluded(v,True)))
    total = 0
    for lbound, rbound, test in panels:
        result = cover(lbound,rbound,test)
        if not result:
            return 0
        total += result
    return total


def certify_range(lo,hi):
    pending = [(lo,hi,0)]
    boxes = slabs = 0
    while pending:
        left,right,depth = pending.pop()
        result = certify_slab(left,right)
        if result:
            boxes += result
            slabs += 1
            continue
        if depth >= 18:
            raise ArithmeticError(f"Uncertified exponent slab {left} to {right}")
        mid = (left+right)/2
        pending.extend(((mid,right,depth+1),(left,mid,depth+1)))
    return slabs,boxes


def walk_control(p, v, reciprocal):
    """Compare reduced formulas with all physical amplitudes from both starts."""
    slab = Slab(p,p)
    variable = point(v)
    k, s, _, _, t = slab.terms(variable)
    cosine = t/k
    assert -1 < cosine and cosine < 1
    phase = acb(cosine, (1-cosine*cosine).sqrt())
    ratio = 1/variable if reciprocal else variable
    scale = (1+ratio**slab.p)**(-1/slab.p)
    coin = ((scale*ratio, scale), (scale, scale*ratio*phase))
    reduced4 = slab.fourth(variable,reciprocal)/(1+s)**4
    for start in (0,1):
        state = {(0,start): acb(1)}
        for tick in range(1,6):
            later = {}
            for (site,rail), amp in state.items():
                for dest, step in enumerate((1,-1)):
                    key = (site+step,dest)
                    later[key] = later.get(key,acb(0)) + coin[dest][rail]*amp
            state = later
            norm = sum(abs(amp)**slab.p for amp in state.values())
            if tick <= 3:
                difference = norm-1
            elif tick == 4:
                difference = norm-1-reduced4
            elif reciprocal:
                difference = norm-1-slab.fifth(variable)
            else:
                continue
            assert difference.contains(0) and abs(difference) < arb(2)**-85


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    ctx.prec = 128
    # Compare the explicit fourth residuals with the enumerated multiplicities.
    assert sorted(profiles(4,False)) == [(0,1,2,0),(1,2,1,0),(1,2,1,0),(2,3,0,0)]
    assert sorted(profiles(4,True)) == [(1,1,2,0),(1,1,2,0),(2,2,1,0),(2,3,0,0)]
    for exponent in (Q(5,4), Q(37,25), Q(3,2), Q(7,4)):
        for reciprocal in (False, True):
            walk_control(exponent,Q(61,100),reciprocal)
    assert certify_slab(Q(2),Q(2)) == 0
    lo, hi = Q(5,4), Q(7,4)
    slabs, boxes = certify_range(lo,hi)
    print(f"All real p in [{lo},{hi}]: exactly one reduced fourth-tick root, N5-1 > 1/256.")
    print(f"{slabs} exponent slabs, {boxes} checked or subdivided magnitude boxes.")
