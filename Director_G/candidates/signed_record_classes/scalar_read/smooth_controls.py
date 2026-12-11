"""Check exact polynomial rivals on fixed banks of five real or three complex modes."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial, prod
import json
from pathlib import Path

from sympy import Poly, symbols

if not __debug__:
    raise RuntimeError("Enable assertions")


def real_controls():
    s = symbols("s:5")
    radius = sum(s)
    weights = [Q(595,144),-Q(1505,72),Q(147,4),-Q(1951,72),Q(1025,144),
               -Q(77,27),Q(287,54),1]

    def orbit(q, y):
        half = sum(Q(factorial(2*q),prod(factorial(2*a) for a in powers)) *
                   prod(v**a for v,a in zip(y,powers))
                   for powers in product(range(q+1),repeat=4) if sum(powers)==q)
        return 2*sum(v**q for v in y)+Q(16,2**(2*q))*half

    ports = []
    for i, v in enumerate(s):
        y = s[:i]+s[i+1:]
        a = orbit(3,y)
        terms = [v**j*radius**(5-j) for j in range(1,6)]+[v*radius*a,v*v*a,v*orbit(4,y)]
        ports.append(Poly(sum(w*t for w,t in zip(weights,terms)),*s))
    assert sum(ports).is_zero and all(p.eval(s[i],0).is_zero for i,p in enumerate(ports))
    assert sum(map(abs,weights[:5]))+24*sum(map(abs,weights[5:])) < 1024
    state = [Q(x,4) for x in (1,3,1,1,2)]
    values = [p.eval(dict(zip(s,[x*x for x in state]))) for p in ports]
    assert values[0] != 0 and sum(values)==0
    def value_at(nums):
        assert sum(n*n for n in nums)==64
        return ports[0].eval(dict(zip(s,[Q(x,8)**2 for x in nums])))
    a,b = value_at((1,1,1,5,6)),value_at((1,1,2,3,7))
    assert (a,b) == (Q(20462680,3*8**10),Q(3477880,3*8**10))
    print("Five real, common 1/8 amplitude, corrections:",a,b)


@cache
def expansion(a,b):
    """Coefficients of (x+y)^a(x-y)^b, by degree of y."""
    return [sum(comb(a,j)*comb(b,k-j)*(-1)**(k-j)
                for j in range(max(0,k-b),min(a,k)+1)) for k in range(a+b+1)]


def gaussian_controls():
    data = json.loads(Path(__file__).with_name("three_mode_polynomial.json").read_text())
    terms = {}
    for key, coefficient in data:
        z,u,v = map(tuple,key)
        for term in {(z,u,v),(z,v,u)}:
            assert term not in terms
            terms[term] = coefficient
    assert all(c == terms[tuple((b,a) for a,b in term)] for term,c in terms.items())
    assert all(all((a-b)%4 == 0 for a,b in term) and sum(term[0])>=2 for term in terms)
    assert all(tuple(map(sum,zip(*term))) == (13,13) for term in terms)
    # Sum over the three choices of protected port; the other two are symmetric.
    zero_sum, transformed = Counter(), Counter()
    for term,c in terms.items():
        z,(a,b),(d,e) = term
        for i in range(3):
            zero_sum[term[i:]+term[:i]] += c
        # (1+i) H_int / 2 on the other two complex variables.
        h,k = a+d,b+e
        scale = Q((-1)**(abs(h-k)//4),2**((h+k)//2))
        for j,numerator in enumerate(expansion(a,d)):
            for l,bar_coefficient in enumerate(expansion(b,e)):
                transformed[z,(h-j,k-l),(j,l)] += c*scale*numerator*bar_coefficient
    assert not any(zero_sum.values())
    assert {k:v for k,v in transformed.items() if v} == terms
    bound = sum(map(abs,terms.values()))
    assert bound == 394336544538704
    # Use exact integer arithmetic for both quadratures.
    from sympy import I, expand
    def value(spectators):
        zs = [1,*spectators]
        assert sum(expand(z*z.conjugate()) for z in zs) == 16
        table = [{pair:expand(z**pair[0]*z.conjugate()**pair[1])
                  for pair in {t[i] for t in terms}} for i,z in enumerate(zs)]
        return expand(sum(c*prod(v[p] for v,p in zip(table,t)) for t,c in terms.items()))
    a = value((1+I,3+2*I))
    b = value((2+I,3+I))
    assert (a,b)==(-3132653401093823308800,-37862347371572505600)
    print("Three Gaussian, common 1/4 amplitude, correction numerators over 16^13:",a,b)


if __name__ == "__main__":
    real_controls()
    gaussian_controls()
