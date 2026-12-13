"""Direct evolution, raw cylinder isomorphisms for small cases and an orbit count."""
from pathlib import Path
from functools import cache
from math import gcd
from itertools import product
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def histories(word):
    m = len(word)
    width = 4*m
    a = (0,)*width
    b = tuple(x for i,r in enumerate(word) for x in (0,r,1,1-word[(i+1)%m]))
    need(any(x and y for x,y in zip(b,b[1:]+b[:1])), 'sparse row')
    rows = [a,b]
    for _ in range(1,3*m+1):
        a,b = b,tuple(x^y^(l|r) for x,y,l,r in zip(a,b,b[-1:]+b[:-1],b[1:]+b[:1]))
        rows.append(b)
    for t,row in enumerate(rows):
        if t%3:
            need(any(row),'unexpected blank')
        else:
            n = t//3
            for j in range(m):
                need(row[(4*j+2*n)%width] == word[j]^word[(j+n)%m], 'read')
    return tuple(rows)


def raw_orbit(rows):
    # All rotations/reflections of the actual spatial labels and both time orders.
    # Sorting the first two rows first is exact by two-row determinism.
    w = len(rows[0])
    def forms():
        for v in (rows,rows[::-1]):
            for rev in (False,True):
                b = bytes(v[1][::-1] if rev else v[1])
                yield min(b[j:]+b[:j] for j in range(w))
    return min(forms())


def schedule_orbit(y):
    z = tuple(1-i for i in reversed(y))
    return min(w[j:]+w[:j] for w in (y,z) for j in range(len(y)))


def burnside(g):
    k = sum(1<<gcd(g,a) for a in range(g))
    k += 0 if g%2 else (g//2)*(1<<(g//2))
    need(k%(2*g)==0,'nonintegral')
    return k//(2*g)


@cache
def raw():
    data = []
    for m in range(1,12):
        entries = [dict() for _ in range(m)]
        size = [0]*m
        for y in product((0,1),repeat=m):
            v = histories(y)
            for n in range(1,m+1):
                g = gcd(m,n)
                allowed = y == y[:g]*(m//g)
                need(allowed == (not any(v[3*n])), 'period')
                if allowed:
                    need(v[3*n-1]==v[3*n+1], 'turning point')
                    need(v[3*n-1]==v[1][-2*n:]+v[1][:-2*n], 'time reversal')
                    size[n-1]+=1
                    a = raw_orbit(v[:3*n+1])
                    b = schedule_orbit(y[:g])
                    need(entries[n-1].setdefault(a,b)==b,'inconsistent orbit')
        for n,table in enumerate(entries,1):
            g = gcd(m,n)
            need(size[n-1]==1<<g and len(table)==len(set(table.values()))==burnside(g),'class count')
            data.append([m,n,size[n-1],len(table),0,0])
    return data


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('RIMS ')]
    need(rows==list(raw()) and len(rows)==66,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['RIMS '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 66 exact rows')

if __name__ == '__main__':
    replay()
    need([r[2:] for r in raw() if r[0]==8 and r[1] in (7,8)]==[[2,1,0,0],[256,22,0,0]],'contrast')
    print('PASS 4094 initial words, 66 size/time pairs and exact orbit classes')
