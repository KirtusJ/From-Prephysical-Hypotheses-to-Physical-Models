"""Exact sign certificate for a convex mixture at the order-512 field."""
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import isqrt

SCALE = 10**16
MASKS = (
    (3,2,5,6,2,7,5,2,7,0,4,2,0,6,5),
    (5,4,5,4,4,1,1,5,6,2,4,5,5,5,3),
    (3,0,6,7,6,5,3,1,2,4,2,7,3,5,2),
    (6,4,1,3,5,6,0,4,7,0,7,5,3,2,1),
    (5,4,5,6,0,0,5,5,6,3,4,1,7,2,3),
    (3,4,5,0,0,1,4,1,1,5,6,5,6,3,0),
)
edges = [(t,x) for t in range(2,7) for x in range(2-t,t,2)]


@cache
def cosine(n, k):
    """Integer enclosure of SCALE*cos(2*pi*k/n) using half angles."""
    k %= n
    k = min(k, n-k)
    if k == 0:
        return SCALE, SCALE
    if 2*k == n:
        return -SCALE, -SCALE
    if 4*k == n:
        return 0, 0
    if 4*k > n:
        lo, hi = cosine(n, n//2-k)
        return -hi, -lo
    lo, hi = cosine(n//2, k)
    return isqrt((SCALE+lo)*SCALE//2), isqrt((SCALE+hi)*SCALE//2)+1


def column(row):
    masks = dict(zip(edges, row))
    phases = {-2:1, -1:190, 0:254, 1:179}
    cells = defaultdict(list)
    for word in product((-1,1), repeat=7):
        x, rail, tag, phase, sign = 0, 1, 0, 0, 1
        for t, move in enumerate(word,1):
            phase += phases.get(x,0)
            x += move
            if move == -1:
                sign *= rail
                tag ^= masks.get((t,x),0)
            rail = move
        cells[x,rail,tag].append((phase,sign))
    discrepancy = defaultdict(lambda: [0,0])
    for (x,rail,tag), paths in cells.items():
        for (a,s),(b,t) in combinations(paths,2):
            lo, hi = cosine(512,a-b)
            if s*t == -1:
                lo, hi = -hi, -lo
            discrepancy[x][0] += 2*lo
            discrepancy[x][1] += 2*hi
    return [discrepancy[x] for x in (-5,-3,-1,1,3)] + [(SCALE,SCALE)]


def determinant(columns):
    lo = hi = 0
    for order in permutations(range(6)):
        a = b = 1
        for i,j in enumerate(order):
            c,d = columns[j][i]
            endpoints = (a*c,a*d,b*c,b*d)
            a,b = min(endpoints),max(endpoints)
        if sum(i>j for i,j in combinations(order,2)) % 2:
            a,b = -b,-a
        lo += a
        hi += b
    return lo,hi


columns = [column(row) for row in MASKS]
lo,hi = determinant(columns)
assert lo*hi > 0
rhs = [(0,0)]*5 + [(SCALE,SCALE)]
for j in range(6):
    numer = determinant(columns[:j]+[rhs]+columns[j+1:])
    assert all(v*lo > 0 for v in numer)
    # Six-place outward rounding of the determinant quotient.
    from fractions import Fraction
    bounds = [10**6*Fraction(v,w) for v in numer for w in (lo,hi)]
    lower, upper = min(bounds), max(bounds)
    print(j+1, lower//1, -((-upper)//1), 'millionths')
