"""Representation counts used in the bounded two-setting comparison.

No third-party package. Highest weights are weakly decreasing integer
five-tuples ending in zero. Pattern recursion records the projected signed
multiplicities without listing the matrices representing each generator.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def weight(labels):
    return tuple(sum(labels[j:]) for j in range(5))


def dimension(t):
    return prod(Fraction(t[i]-t[j]+j-i, j-i)
                for i in range(5) for j in range(i+1,5))


def branch(t, generator):
    """Interlacing U(n) to U(n-1) with the last U(1) character."""
    if len(t) == 1:
        return Counter([generator[0]*t[0]])
    choices = [range(b,a+1) for a,b in zip(t,t[1:])]
    counts = Counter()
    for row in product(*choices):
        offset = generator[-1]*(sum(t)-sum(row))
        for q,n in branch(row, generator[:-1]).items():
            counts[q+offset] += n
    return counts


def verify():
    # A positive label multiplies exactly those factors spanning it.
    # If any label >=4, monotonicity already gives dimension >=70.
    cut = [dimension(weight([4*int(i==j) for i in range(4)])) for j in range(4)]
    need(cut == [70,490,490,70], "cutoff")
    x = (1,1,1,-3,0)
    y = (1,1,0,-3,1)
    expected = {
        1:  (1,),
        5:  (1,3,0,1),
        10: (0,3,6,1),
        15: (1,3,9,1,0,0,1),
        24: (10,6,0,2,6),
        35: (1,9,9,11,0,3,1,0,0,1),
        40: (0,12,15,9,0,3,1),
        45: (9,12,6,9,6,3)
    }
    out = Counter()
    for labels in product(range(4), repeat=4):
        t = weight(labels)
        d = dimension(t)
        need(d.denominator == 1, "dimension")
        if d > 49:
            continue
        d = int(d)
        counts = branch(t,x)
        need(counts == branch(t,y) and sum(counts.values()) == d, "projection")
        freq = [counts[0]]
        freq.extend(counts[j]+counts[-j] for j in range(1,max(map(abs,counts))+1))
        need(d in expected and tuple(freq)==expected[d], "absolute counts")
        need(sum(q*n for q,n in counts.items())==0 and len(freq)<=10, "charge limits")
        if d != 1 and d != 5:
            need(d-freq[0]>=10, "charged count")
        out[d] += 1
    need(sorted(out)==sorted(expected) and sum(out.values())==14, "representations")
    # At least two fives give sixteen nonzero signed entries in V+V*.
    # One higher irrep already gives twenty. A single five gives eight.
    return expected

def low_moments(table):
    # For a complete list S5 symmetry leaves one quadratic invariant
    # and two quartic invariants on the trace-free torus. X and a root
    # evaluate the latter in independent proportions.
    dims = sorted(table)
    def even(freq,k):
        return 2*sum((j**k)*n for j,n in enumerate(freq))
    def root_moment(d):
        return 2*sum(n*q**4 for q,n in branch(weight(labels_by_dim[d]),(1,-1,0,0,0)).items())
    labels_by_dim = {int(dimension(weight(t))):t for t in product(range(4), repeat=4)
                     if dimension(weight(t))<=45}
    features = [(even(table[d],2), even(table[d],4), root_moment(d)) for d in dims]
    alternatives = {}
    trials = 0
    for row in product(*(range(45//d+1) for d in dims[1:])):
        extra = 45 - sum(d*n for d,n in zip(dims[1:],row,strict=True))
        if extra < 0:
            continue
        trials += 1
        r = (extra,)+row
        a,b,c = [sum(x[i]*n for x,n in zip(features,r,strict=True)) for i in range(3)]
        if a == 384:
            alternatives[r] = (b,c)
    need(alternatives == {(1,0,2,0,1,0,0,0):(4128,112),
                          (0,0,3,1,0,0,0,0):(4128,112),
                          (5,2,0,2,0,0,0,0):(6432,160)}, "matched traces")
    print("At dimension 45,",trials,"direct sums modulo individual conjugation.")
    print("Multiplicity order",dims)
    for row,moments in sorted(alternatives.items()):
        print(row,"quadratic 384 and quartics",moments)


def determinant(N,r):
    # Virtual Laurent polynomial on delta = det_3. Its dimension and
    # all moments below 2r vanish without cancellation of every term.
    need(0 < r < N,"order")
    D = Counter()
    for sign,j in product((-N,N),range(-r,r+1)):
        D[sign+j] += (-1 if j%2 else 1)*comb(2*r,r+j)
    need(sum(abs(v) for v in D.values()) == 2*4**r,"stencil norm")
    for degree in range(2*r+1):
        value = sum(i**degree*n for i,n in D.items())
        if degree < 2*r:
            need(value == 0,"vanishing moment")
        else:
            need((-1)**r * value > 0,"nonvanishing moment")
    # The summand with highest weight |j| omega_3, or its dual, contains
    # the corresponding determinant line in its highest-weight orbit.
    return sum(-n*dimension(weight((0,0,abs(j),0))) for j,n in D.items() if n<0)


if __name__ == "__main__":
    table = verify()
    print("Absolute charge multiplicities before symmetrization")
    for d,row in sorted(table.items()):
        print(d,*row)
    low_moments(table)
    for n,r in [(4,3),(7,4),(25,7),(71,18)]:
        print("N =",n,"r =",r,"carrier dimension",determinant(n,r))
