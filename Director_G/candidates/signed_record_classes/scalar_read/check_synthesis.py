"""Reduce the specific six-real and four-complex test preparations to a basis."""
from check_scalar import walsh4
from itertools import product


def real_reduce(values, exponent):
    values = list(values)
    assert len(values) == 6 and sum(x*x for x in values) == 1 << exponent
    if exponent % 2:
        values = [y for a,b in zip(values[::2],values[1::2]) for y in (a+b,a-b)]
        exponent += 1
    steps = 0
    while exponent:
        odds = [i for i, v in enumerate(values) if v % 2]
        if odds:
            assert len(odds) == 4
            aligned = [x if x % 4 == 1 else -x for x in (values[i] for i in odds)]
            for i, v in zip(odds, walsh4(aligned)):
                assert v.denominator == 1
                values[i] = v.numerator
            steps += 1
        assert not any(x % 2 for x in values)
        values = [x//2 for x in values]
        exponent -= 2
    assert sum(x*x for x in values) == 1
    return steps


def div_pi(v):
    a, b = v
    assert (a-b) % 2 == 0
    return (a+b)//2, (b-a)//2


def gaussian_reduce(values, k):
    """Denominator is (1+i)^k. Arithmetic uses pairs of integers."""
    values = list(values)
    while k:
        assert sum(a*a+b*b for a,b in values) == 2**k
        odd = [j for j,(a,b) in enumerate(values) if (a+b) % 2]
        assert len(odd) % 2 == 0
        for j, h in zip(odd[::2], odd[1::2]):
            a,b = values[j]
            c,d = values[h]
            if (a-c) % 2:
                c,d = -d,c
            assert (a-c) % 2 == (b-d) % 2 == 0
            values[j] = div_pi((a+c,b+d))
            values[h] = div_pi((a-c,b-d))
        values = [div_pi(v) for v in values]
        k -= 1
    assert sum(a*a+b*b for a,b in values) == 1


def check_pair_gate():
    # Two H layers introduce the denominator 2. S on the second port acts by i.
    # Test both complex input basis vectors to determine the complete matrix.
    for a,b in ((1+0j,0j),(0j,1+0j)):
        u,v = a,1j*b
        u,v = u+v,u-v
        v *= 1j
        u,v = u+v,u-v
        v *= 1j
        assert (u/2,v/2) == ((1+1j)*(a+b)/2,(1+1j)*(a-b)/2)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for values, t in [((7,3,1,1,2,0),6), ((5,3,3,1,2,4),6),
                      ((1,6,3,3,3,0),6), ((1,7,3,2,1,0),6),
                      ((5,1,1,1,2,0),5), ((3,1,1,1,2,4),5)]:
        real_reduce(values,t)
    # All 4-complex Gaussian-integer numerator tuples through pi^3.
    count = 0
    for k in range(4):
        vals = [(a,b) for a,b in product(range(-3,4), repeat=2) if a*a+b*b <= 2**k]
        for v in product(vals, repeat=4):
            if sum(a*a+b*b for a,b in v) == 2**k:
                gaussian_reduce(v,k)
                count += 1
    # (3+i,1+i,2,0)/4 has pi^4 = -4, so negate numerators.
    gaussian_reduce([(-3,-1),(-1,-1),(-2,0),(0,0)],4)
    check_pair_gate()
    print("Six real panels synthesized, both pair-gate columns verified,",
          count, "four-mode Gaussian test vectors reduced; counterexample synthesized in four modes.")
