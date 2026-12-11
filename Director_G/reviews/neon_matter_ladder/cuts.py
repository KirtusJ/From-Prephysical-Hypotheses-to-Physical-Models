"""Exhaust electric-read fragments and known erasures on the three-by-two ladder."""
from collections import Counter
from fractions import Fraction
from itertools import product

# Vertices in row-major order. Sources are bottom left vs bottom right or top right.
EDGES = ((0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5))


def div(field):
    q=[0]*6
    for (u,v), e in zip(EDGES, field):
        q[u] += e
        q[v] -= e
    return tuple(j%3 for j in q)


def separates(mask, target):
    visited = {0}
    for _ in range(6):
        for i,(u,v) in enumerate(EDGES):
            if not (mask >> i) & 1 and (u in visited or v in visited):
                visited.update((u,v))
    return target not in visited


def audit(target, distance):
    delta = tuple(1 if i==0 else 2 if i==target else 0 for i in range(6))
    sectors = {q:[e for e in product(range(3), repeat=len(EDGES)) if div(e)==q]
               for q in ((0,)*6, delta)}
    assert all(len(s)==9 for s in sectors.values())
    histogram = [0]*8
    retained = []
    for mask in range(128):
        marginals=[Counter(tuple(e[i] for i in range(7) if (mask>>i)&1) for e in s)
                   for s in sectors.values()]
        a,b = marginals
        cut = separates(mask, target)
        assert (not (a.keys() & b.keys())) if cut else a==b
        if cut:
            histogram[mask.bit_count()] += 1
            retained.append(mask)
    packing=[0]*128
    for mask in retained:
        for available in range(127,-1,-1):
            if available & mask == mask:
                packing[available]=max(packing[available],1+packing[available^mask])
    assert packing[-1]==distance
    print("target",target,"readable masks by number of read links:",histogram)
    print("maximum disjoint readers",packing[-1],
          "success with independent 50% read probability", Fraction(1,2)+Fraction(sum(histogram),256))


if __name__=="__main__":
    audit(2,2)
    audit(5,3)
    # Diagonal sources (- on even, + on odd) with a matter particle at the first
    # site and a hole at the second exactly cancel the external divergence.
    background = (0,1,0,1,0,1)
    screened = (1,1,0,1,0,0)
    external=(-1,0,0,0,0,1)
    assert sum(background)==sum(screened)==3
    assert all(n-b+q==0 for n,b,q in zip(screened,background,external))
    print("All seven links can be zero in both the no-source and matter-screened states.")
