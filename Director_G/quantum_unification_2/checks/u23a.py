"""Finite checks only. See FilteredFields.md for the analytic hypotheses."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, payload, formal


def wt(n, ix):
    a = tuple(n*(j in ix)-len(ix) for j in range(n))
    need(sum(a) == 0, 'weight')
    return a


def roots():
    # Scaled weight coordinates on A5, A2, A1. Use all the weights in
    # the branching, including the conjugate sectors and adjoint roots.
    frames = (6, 3, 2)
    v = set()
    for i, d in enumerate(frames):
        off = sum(frames[:i])
        for a, b in permutations(range(d), 2):
            row = [0] * 11
            row[a+off], row[b+off] = d, -d
            v.add(tuple(row))
    for indices, tri, dbl in product(combinations(range(6), 1), range(3), range(2)):
        v.add(wt(6, indices)+wt(3, [tri])+wt(2, [dbl]))
    for indices, tri in product(combinations(range(6), 2), range(3)):
        v.add(wt(6, indices)+tuple(-z for z in wt(3, [tri]))+(0, 0))
    for indices, dbl in product(combinations(range(6), 3), range(2)):
        v.add(wt(6, indices)+(0, 0, 0)+wt(2, [dbl]))
    v |= {tuple(-b for b in row) for row in v}
    need(len(v) == 240, 'root count')

    def pair(x, y):
        a = sum(i*j*t for i, j, t in zip(x, y, (1,)*6+(4,)*3+(9,)*2))
        need(a % 36 == 0, 'integral product')
        return a//36

    def g(x): return x[5]
    def y6(x): return -x[4]
    h = Counter()
    for x in v:
        need(-6 <= g(x) <= 6 and pair(x, x) == 2, 'grading')
        h[g(x), y6(x)] += 1
        if g(x) == 6:
            need(not any(x[6:]), 'singlet')
    out = []
    for n in range(7):
        nc = sum(any(x[6:9]) for x in v if g(x) == n)
        nw = sum(any(x[9:]) for x in v if g(x) == n)
        out.append([n, *(h[n, q] for q in range(-6, 7)), nc, nw])
    count, high, control, forbidden = 0, 0, 0, 0
    end = Counter()
    for x, y in product(v, repeat=2):
        m = pair(x, y)
        need(tuple(i-m*j for i, j in zip(x, y)) in v, 'reflection')
        if m != -1:
            continue
        count += 1
        if min(g(x), g(y)) >= 3:
            high += 1
            z = tuple(i+j for i, j in zip(x, y))
            need(g(z) == 6, 'truncation')
            end[z] += 1
        forbidden += g(x) >= 4 and g(y) >= 3
        control += g(x) == 4 and g(y) == 2
    need(len(end) == 5 and set(end.values()) == {12}, 'bracket fiber')
    need(control > 0 and forbidden == 0, 'cutoff control')
    out.append([7, count, high, forbidden, control, *sorted(end.values())])
    return out


def eliminate(mat):
    work = [[F(t) for t in row] for row in mat]
    n = len(work)
    rank = 0
    det = F(1)
    for c in range(n):
        p = next((j for j in range(rank, n) if work[j][c]), None)
        if p is None:
            det = F(0)
            continue
        if p != rank:
            work[p], work[rank] = work[rank], work[p]
            det *= -1
        a = work[rank][c]
        det *= a
        for i in range(rank+1, n):
            q = work[i][c]/a
            work[i] = [x-q*y for x, y in zip(work[i], work[rank])]
        rank += 1
    need(det.denominator == 1, 'det integrality')
    return rank, int(det)


def samples():
    # Three weak fields in distinct multiplets, one singlet, three
    # independent color anti-triplets. Occupy one vector in each.
    weights = [(0, 0, -1, 3), (0, 0, 1, -3), (0, 0, -1, -3), (0, 0, 0, 6),
               (1, 0, 0, -4), (-1, 1, 0, 2), (0, -1, 0, 2)]
    out, flat = [], {}
    for mask in range(128):
        s = [(mask >> i) & 1 for i in range(7)]
        v = [w for w, bit in zip(weights, s) if bit]
        diag = [[sum(w[i]*w[j] for w in v) for j in range(4)] for i in range(4)]
        rank, det = eliminate(diag)
        # Two off-diagonal generators for every pair of internal components.
        off = [sum(s[:3]), *(x+y for x, y in combinations(s[4:], 2))]*2
        rank += sum(bool(x) for x in off)
        det *= prod(off)
        tr = sum(diag[i][i] for i in range(4))+sum(off)
        sq = sum(a*a for row in diag for a in row)+sum(x*x for x in off)
        mu2 = sum(sum(w[i] for w in v)**2 for i in range(4))
        if mu2 == 0:
            flat[mask] = rank
        need((rank == 12) == (det > 0), 'determinant sign')
        out.append([8, mask, mu2, tr, sq, rank, det % 1009])
    return out, flat


def check_lines():
    # At the wall all lines have zero degree. A nontrivial degree-zero
    # line on this compact Kähler manifold cannot have a section.
    D = [(1,0,0,-3), (0,-1,2,1), (0,0,-1,1), (1,-1,-3,3),
         (-1,0,3,0), (-1,2,-1,-2)]
    h = (3,3,1,1)
    need(len(set(D)) == 6 and all(sum(x*y for x,y in zip(d,h)) == 0 for d in D), 'wall')
    need(not any(map(sum,zip(*D))), 'determinant')
    for p in range(1, 6):
        for s in combinations(D,p):
            need(any(map(sum,zip(*s))), 'unexpected trivial degree')


def main():
    check_lines()
    out = roots()
    m, balanced = samples()
    need(balanced.get(3) == 3 and balanced.get(126) == 12 and
         m[1][-2] == 3 and 1 not in balanced, 'balanced directions')
    count = len(formal('FilteredFields','U23A'))
    rows = out + m
    need(payload('U23A_Fields') == [' '.join(map(str,row)) for row in rows], 'fields evidence')
    print('Balanced support masks and action ranks',balanced)
    print('PASS U23A.',len(rows),'guest rows and',count,'recorded Lean declarations.')


if __name__ == '__main__':
    main()
