"""Exact named-port and phase-control checks for the finite-bank comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from check_scalar import walsh4

if not __debug__:
    raise RuntimeError("Enable assertions")


def mapped_quartet(state, indices, signs):
    values = list(state)
    quartet = [state[i]*s for i,s in zip(indices,signs)]
    for i,x in zip(indices,walsh4(quartet)):
        values[i] = x
    assert sum(x*x for x in values) == sum(x*x for x in state)
    return tuple(values)


def calibration():
    state = (1,1,1,1,2,2,2,0)
    assert sum(x*x for x in state) == 16
    concentrated = mapped_quartet(state,range(4),(1,1,1,1))
    assert sorted(concentrated) == [0]*4+[2]*4
    assert concentrated[4:] == state[4:]
    five = mapped_quartet(state,(2,3,4,5),(1,1,-1,-1))
    assert tuple(five[i] for i in (0,1,6)) == (1,1,2)
    assert sorted(map(abs,five)) == [0,0,0,1,1,1,2,3]
    big = Q(1,4)
    small = (1-3*big)/4
    largest = 1-big-3*small
    assert (small,big,largest) == (Q(1,16),Q(1,4),Q(9,16))
    assert sum(x % 3 != 0 for x in five) == 4
    print("Five-slot projection at |numerator| 1,2,3:",small,big,largest)

    # Relate two preparations at the identical protected child 1/16.
    a = sorted((1,1,1,6,6,6,12))
    for signed in ((1,-1,-6,12),(4,-6,-9,-9)):
        keep = list(a)
        for entry in signed:
            keep.remove(abs(entry))
        reflected = [abs(x-Q(sum(signed),2)) for x in signed]
        a = sorted(keep+reflected)
    assert a == [1,1,1,2,4,6,14]
    print("Two spectator reflections preserve the 1/16 child.")


def phase_cycle():
    # Eisenstein integers. At Fourier row 1 the three gains are 1,w,-1-w.
    settings = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    square = []
    for a,b,c in settings:
        x,y = a-c,b-c
        square.append(Q(x*x-x*y+y*y,9))
    assert square == [0,Q(4,9),Q(4,9),Q(4,9)]
    count = [Q(1,3)]*4
    pairs = [(0,1),(1,2),(2,0)]
    def recovered(rates):
        return [Q(9,8)*sum(s[i]*s[j]*p for s,p in zip(settings,rates)) for i,j in pairs]
    assert recovered(square) == [Q(-1,2)]*3 and recovered(count) == [0]*3
    # Every definite sign / mark assignment at equal strengths, even when its
    # individual rate is later mixed over a preparation ensemble.
    floor = []
    for signs in product((-1,1),repeat=3):
        for marks in product(range(3),repeat=3):
            amplitudes = Counter()
            for mark,z in zip(marks,signs):
                amplitudes[mark] += z
            floor.append(Q(sum(x*x for x in amplitudes.values()),9))
    assert min(floor) == Q(1,9)
    print("Four phase settings, square:",square,"count:",count,"elementary (+++) floor:",min(floor))


def unequal_pair_control():
    def contrast(x,y):
        return Q(2*x*y,x*x+y*y)
    pairs = [contrast(1,-2),contrast(-2,4),contrast(4,1)]
    assert pairs == [Q(-4,5),Q(-4,5),Q(8,17)] and sum(pairs) == Q(-96,85)
    # The stationary point is the unique positive zero of h^3+2h^2-2.
    lo,hi = Q(0),Q(1)
    for _ in range(80):
        mid = (lo+hi)/2
        if mid**3+2*mid**2 < 2:
            lo = mid
        else:
            hi = mid
    assert lo**3+2*lo**2 < 2 < hi**3+2*hi**2
    # h^2/(2-h^2) increases on [0,1]. Enclose the two terms independently.
    lower = 2*lo-hi**2/(2-hi**2)
    upper = 2*hi-lo**2/(2-lo**2)
    assert Q("1.13488449773624590353") < lower <= upper < Q("1.13488449773624590354")
    print("Unequal fixed strengths, exact example",sum(pairs),"sharp maximum of minus sum",float(lower))
    # A source can keep its law independent of the setting while violating the
    # fixed-ratio premise. All three *mean* single-arm intensities still agree.
    source = [(-2,1,1),(1,-2,1),(1,1,-2)]
    mean = lambda values: sum(values,Q(0))/3
    strength = [mean(row[i]**2 for row in source) for i in range(3)]
    assert strength == [2,2,2]
    for i,j in ((0,1),(0,2),(1,2)):
        cross = mean(row[i]*row[j] for row in source)
        assert 2*cross/(strength[i]+strength[j]) == Q(-1,2)
    settings = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    rates = [mean(Q(sum(v*b for v,b in zip(row,signs))**2,18) for row in source) for signs in settings]
    assert rates == [0,Q(4,9),Q(4,9),Q(4,9)]
    print("Varying source ratios, equal mean intensities: all pair and named Fourier rates reproduced.")


if __name__ == "__main__":
    calibration()
    phase_cycle()
    unequal_pair_control()
