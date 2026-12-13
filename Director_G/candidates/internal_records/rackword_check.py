"""Recompute the small-group check and crossing tables, optionally against a PCP-OS log."""
from itertools import combinations, product
from collections import Counter
from math import factorial, prod
from pathlib import Path
import sys


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def parts(n, smallest=2):
    if n == 0:
        yield ()
    for r in range(smallest, n+1):
        for tail in parts(n-r, r):
            yield (r,)+tail


def small():
    exceptions = []
    for n in range(5, 10):
        for p in parts(n-1):
            d = n * prod(r**c*factorial(c) for r, c in Counter(p).items())
            if sum(d % q == 0 for q in (2, 3, 5, 7)) > 2:
                exceptions.append((n,p,d))
    require(set(exceptions) == {(6,(5,),30), (7,(3,3),126), (7,(6,),42), (7,(2,2,2),336)}, exceptions)


def mul(g, h):
    return tuple(g[i] for i in h)


def tables(m):
    # Work with complete permutations, including fixed points.
    perms = []
    for i, j in combinations(range(m), 2):
        f = list(range(m))
        f[i], f[j] = j, i
        perms.append(tuple(f))
    t = [[perms.index(mul(k, mul(v, k))) for v in perms] for k in perms]
    n = len(t)
    for i, j, k in product(range(n), repeat=3):
        require(t[k][t[j][i]] == t[t[k][j]][t[k][i]], (i,j,k))
    return perms, t


def frontier(t, b, full):
    n = len(t)
    moves = [(0,0,b,b),(0,b,0,b)]
    diag = {(k,)*4 for k in range(n)}
    if full:
        moves.extend(diag)
    dist = dict.fromkeys(diag, 0)
    layer = diag
    depth = 0
    while layer:
        depth += 1
        layer = {tuple(t[i][j] for i,j in zip(letters, z))
                 for z in layer for letters in moves}.difference(dist)
        dist.update(dict.fromkeys(layer, depth))
    h = 1
    for z in product(range(n), repeat=4):
        h = (131*h + 1 + dist.get(z[::-1], -1)) % 65521
    return len(dist), dist.get((0,0,0,b),-1), dist.get((b,b,b,0),-1), depth-1, h


def examples():
    ps, t = tables(5)
    edges = list(combinations(range(5),2))
    a, b = 0, edges.index((1,2))
    ids = [ps.index(k) for k in sorted(ps)]
    require([ids[i] for i in (6,3,1)] == [a,b,edges.index((2,3))], "alphabet order")
    def read(start, tokens, x, y):
        p = edges.index(start)
        for token in tokens:
            k = x if token == 'x' else y if token == 'y' else edges.index(token)
            p = t[k][p]
        return p
    def run(start, words):
        return [read(start, words, x, y) for x,y in product([a,b], repeat=2)]
    six = ['x',(1,4),'y',(2,4),'x',(1,3)]
    seven = [(0,3),'x',(1,3),'y',(2,3),'x',(1,4)]
    bad = seven[:4] + [(2,4)] + seven[5:]
    require([edges[k] for k in run((3,4), bad)] == [(2,3),(2,3),(2,4),(0,4)], "transcription")
    for w, starts in [(six, [(0,3)]), (seven, [(3,4)]), (bad, [])]:
        require([z for z in edges if run(z, w) == [b,b,b,a]] == starts, (w, starts))
    require(run((0,3), six[:-1]+[(0,2),(1,3)]) == [a,a,a,b], "AND")
    for x,y,z in product([a,b], repeat=3):
        v = read((0,3), six, x, y)
        w = read((0,3), six, v, z)
        require((w == b) == (not ((not (x==b and y==b)) and z==b)) and w in (a,b), "depth two")


def main():
    small()
    examples()
    results = []
    for m in (3,4,5):
        _, t = tables(m)
        edges = list(combinations(range(m),2))
        for pair in range(1 + int(m >= 4)):
            b = edges.index((1,2) if pair == 0 else (2,3))
            for full in (0,1):
                r = frontier(t, b, full)
                expected = ((9,9) if pair else (7,6)) if full and m==5 else (-1,-1)
                require(r[1:3] == expected, r)
                results.append((m,pair,full,*r))
    for row in results:
        print("GATE", *row)
    if len(sys.argv)>1:
        lines = Path(sys.argv[1]).read_text(encoding="utf8", errors="replace").splitlines()
        rows = [tuple(map(int,s.split()[1:])) for s in lines if s.startswith("GATE ")]
        require(results == rows, "serial table mismatch")
        require(sum("Research ended DONE: exit 0" in s for s in lines)==1 and
                not any(s.startswith("FAIL ") or "Research ended FAILED" in s or
                        "Research ended FAULT" in s for s in lines), "guest did not pass")
        print("PASS 10 guest rows including the negative controls")
    print("PASS permutations, seven, six, adverse, depth two and cycle partitions")


if __name__ == "__main__":
    main()
