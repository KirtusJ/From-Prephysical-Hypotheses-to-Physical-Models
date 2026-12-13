"""Exact operational memory costs and tests of a pairwise-fresh counterexample."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def shell_masses(t, p=F(9,16)):
    if not F(1,2) <= p <= 1:
        raise ValueError("Call with the more likely sign first")
    return [(comb(t,k),p**(t-k)*(1-p)**k) for k in range(t+1)]


def retained_mass(t, capacity, p=F(9,16)):
    result = F(0)
    for count,prob in shell_masses(t,p):
        keep = min(capacity,count)
        result += keep*prob
        capacity -= keep
    return result


def required(t, epsilon, p=F(9,16)):
    if not 0 <= epsilon < 1:
        raise ValueError("Use a trace-distance tolerance in [0,1)")
    mass, states = F(0), 0
    for count,prob in shell_masses(t,p):
        if mass+count*prob >= 1-epsilon:
            needed = (1-epsilon-mass)/prob
            take = -(-needed.numerator//needed.denominator)
            return states+take
        states += count
        mass += count*prob
    raise ArithmeticError("Incomplete spectrum")


def multiply16(x,y):
    """Polynomial coordinates modulo X^4 + X + 1."""
    result=0
    while y:
        if y&1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 16:
            x ^= 19
    return result


def sign_stream():
    words=Counter()
    for a,b in product(range(16),repeat=2):
        bits=sum(int((multiply16(a,j)^b)<7)<<j for j in range(16))
        words[bits]+=1
    return words


def panel():
    p,q=F(9,16),F(7,16)
    streams=sign_stream()
    assert sum(streams.values())==256
    for i,j in combinations(range(16),2):
        hist=Counter()
        for w,counts in streams.items():
            hist[(w>>i)&1,(w>>j)&1]+=counts
        assert hist=={(0,0):81,(0,1):63,(1,0):63,(1,1):49}
    histogram=Counter()
    for w,f in streams.items():
        histogram[w.bit_count()]+=f
    assert histogram=={0:9,7:240,16:7}
    # A particularly cheap three-slot X-parity statistic.
    parity=F(sum(c*(-1)**((w&7).bit_count()) for w,c in streams.items()),256)
    all_fresh=sum(comb(16,k)*q**k*p**(16-k) for k in histogram)
    overlap=sum(min(F(c,256),q**w.bit_count()*p**(16-w.bit_count())) for w,c in streams.items())
    print("Affine sign words",len(streams),"three-slot parity",parity,"fresh",(p-q)**3)
    print("Weight-only event fresh",float(all_fresh),"full sign-law distance",float(1-overlap))
    return parity,all_fresh,1-overlap


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for t in range(1,9):
        probs=sorted((F(9,16)**(t-w.bit_count())*F(7,16)**w.bit_count() for w in range(1<<t)),reverse=True)
        for i in range(1,1<<t):
            assert sum(probs[:i]) == retained_mass(t,i)
        for eps in (F(0),F(1,100),F(1,10),F(3,4)):
            d=required(t,eps)
            assert 1-retained_mass(t,d)<=eps<1-retained_mass(t,d-1)
    for t in (4,8,16,32,64,128,1024):
        costs=[required(t,e) for e in (F(1,100),F(1,10))]
        print(t, "minimum dimensions (1%,10%):",costs if t<128 else [f"{(k-1).bit_length()} bits" for k in costs])
    print("T=16 cap=256 missing mass",float(1-retained_mass(16,256)))
    print("T=8 inside-rank-128 missing mass",1-retained_mass(8,128))
    panel()
