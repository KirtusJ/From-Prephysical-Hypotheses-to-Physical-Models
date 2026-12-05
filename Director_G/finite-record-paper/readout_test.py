"""Check the three-outcome readout using two XOR bits and exact binomial tails."""
from collections import Counter
from cmath import exp
from fractions import Fraction
from math import comb, cos, pi, sqrt


def label(x, a, u, v):
    if u != 1 or abs(x) != 1 or x != a:
        return "other"
    return "bright" if (x == 1) == (v == 1) else "dark"


def check_readout(p, theta):
    # First shift has already occurred; both compressed record bits are clean.
    state = {(1,1,0,0): (sqrt(p),p), (-1,-1,0,0): (sqrt(1-p),1-p)}
    for tick in range(2,6):
        following = {}
        for (x, old, u, v), (amp, weight) in state.items():
            phase = exp(-1j*theta) if x == 1 else 1
            for a in (-1,1):
                y = x+a
                bit_u = u ^ int(tick == 2 and y == 0)
                bit_v = v ^ int((tick == 2 and y == 0 and a == 1)
                                or (tick == 3 and a == -1 and y != -1))
                key = y,a,bit_u,bit_v
                z,w = following.get(key,(0j,0))
                following[key] = (z + amp*phase*(-1 if a == old == -1 else 1)/sqrt(2),
                                  w + weight/2)
        state = following
    factors = {"bright":1+cos(theta), "dark":1-cos(theta), "other":1}
    totals = Counter()
    for key,(amp,weight) in state.items():
        category = label(*key)
        assert abs(abs(amp)**2 - factors[category]*weight) < 1e-14
        totals[category] += weight
    assert totals == {"bright":1/8,"dark":1/8,"other":3/4}


def lower_tails(n, probability):
    a,b = probability.as_integer_ratio()
    total = 0
    for k in range(1,n+1):
        j = k-1
        total += comb(n,j) * a**j * (b-a)**(n-j)
        yield Fraction(total,b**n)


def first_threshold():
    for n in range(1,100):
        cdf_c = lower_tails(n,Fraction(23,200))
        cdf_q = lower_tails(n,Fraction(9,400))
        for k,(c,q) in enumerate(zip(cdf_c,cdf_q),1):
            if max(c,1-q) <= Fraction(1,20):
                return n,k,c,1-q
    raise AssertionError("No eligible threshold in range")


if __name__ == "__main__":
    for p in (0,0.125,0.25,0.5,0.75,1):
        for theta in (0,pi/6,pi/2,2.1,pi):
            check_readout(p,theta)
    n,k,c,q = first_threshold()
    assert (n,k) == (77,5)
    assert Fraction(7,8)**22 > Fraction(1,20) >= Fraction(7,8)**23
    print("30 compressed-register controls passed")
    print("N, threshold, classical and quantum errors:", n,k,float(c),float(q))
