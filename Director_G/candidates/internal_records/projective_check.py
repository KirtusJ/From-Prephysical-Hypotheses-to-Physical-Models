"""Binary masks for F4 dots and a separate family of projective lines."""
from functools import cache
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def shift(x, m):
    # Multiplication by w on all coordinates. (a,b) becomes (b,a+b).
    even = (4**m - 1)//3
    a, b = x & even, (x >> 1) & even
    return b | ((a ^ b) << 1)


def representatives(m):
    # Each triple of nonzero multiples has one least integer, normalized.
    reps = {}
    for v in range(1, 4**m):
        b = shift(v, m)
        reps[v] = min(v, b, b^v)
    return reps


def bits(v, m):
    # Binary dot masks for the two coefficients of 1 and w.
    lo = v
    hi = shift(v, m)
    return sum((int((i&lo).bit_count() % 2 or (i&hi).bit_count() % 2)) << i
               for i in range(4**m))


@cache
def raw():
    rows = []
    for m in range(2, 6):
        M = 4**m
        rep = representatives(m)
        dirs = sorted(set(rep.values()))
        n = len(dirs)
        hit = {v:bits(v,m) for v in dirs}
        need(n*3+1 == M, 'count')
        lines = set()
        for i,v in enumerate(dirs):
            need(hit[v].bit_count() == 3*M//4, 'single')
            for u in dirs[:i]:
                need((hit[v]&hit[u]).bit_count() == 9*M//16, 'two')
                w = shift(u, m)
                lines.add(tuple(sorted([u,v,rep[v^u],rep[v^w],rep[v^w^u]])))
        need(20*len(lines) == n*(n-1), 'line count')
        for line in lines:
            acc = 0
            for v in line:
                acc ^= hit[v]
            need(not acc, 'parity failure')
        # Every 4-query tree has an all-one transcript compatible with both
        # launches. Check all distinct four-sets through m=3.
        if m <= 3:
            from itertools import combinations
            for a,b,c,d in combinations(hit.values(), 4):
                need(a&b&c&d != 0, 'four-set cover')
        for x in range(M):
            where = [t for t,v in enumerate(dirs,1) if (hit[v]>>x)&1]
            need(len(where)==(M//4 if x else 0),'nonzero weight')
            rows.append([m,x,n,len(where),sum(t<=5 for t in where),
                         sum(where),2*M*(n+1)])
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('PROJ ')]
    need(rows==list(raw()) and len(rows)==1360,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['PROJ '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 1360 exact rows')


if __name__ == '__main__':
    replay()
    print('PASS 1360 seeds, 6176 lines, 4 corruptions rejected')
