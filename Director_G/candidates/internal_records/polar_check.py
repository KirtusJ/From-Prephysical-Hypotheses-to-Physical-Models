"""Replay via explicit tuples and orbit sizes. No integer shift implementation."""
import sys
from functools import cache
from itertools import product
from pathlib import Path


def need(test, text):
    if not test:
        raise ValueError(text)


def orbit(s):
    return {u[i:]+u[:i] for u in (s, s[::-1]) for i in range(len(u))}


def sparse(s):
    return all(not (x and y) for x,y in zip(s,s[1:]+s[:1]))


def step(q,a,b):
    def table(x,y,z):
        if q==54:
            return y ^ int(x+z>0)
        if q==22:
            return int(x+y+z==1)
        return (x+z)%2
    return tuple((v+table(x,y,z))%2 for v,x,y,z in zip(a,b[-1:]+b[:-1],b,b[1:]+b[:1]))


def census(q,n):
    seen = set()
    counts = [0]*5
    gaps = []
    for s in product(range(2),repeat=n):
        if s in seen:
            continue
        family = orbit(s)
        seen.update(family)
        a,b = (0,)*n,s
        for d in range(2,65):
            a,b = b,step(q,a,b)
            if any(b):
                continue
            if q==90:
                need(a==s[d%n:]+s[:d%n], 'transport')
            marked = a not in family
            ok = sparse(s) and sparse(a)
            for j,flag in enumerate((True,marked,ok,ok and marked,
                                      ok and marked and sum(a)==sum(s))):
                counts[j] += len(family)*flag
            if ok and marked:
                gaps.append(d)
            break
    need(len(seen)==2**n,'coverage')
    return [q,n,*counts,min(gaps,default=0)]


@cache
def pair_key(a,b):
    # Simultaneous spatial relabeling only. No preferred spatial site.
    return min(orbit(tuple(zip(a,b))))


def readers(k):
    L,R = 29*(2*k+1),29*k+1
    x = [(0,)*13,tuple(int(i in (0,4)) for i in range(13))]
    for t in range(2,L+1):
        x.append(step(54,x[-2],x[-1]))
    need([j for j,b in enumerate(x) if not any(b)]==list(range(0,L+1,29)),'blank')
    need(x[-2]==tuple(int(i in (5,12)) for i in range(13)), 'second seed')
    need(x[:R]==x[2*R-2:R-2:-1], 'whole reflected window')
    # The signed input classes must be disjoint at R. We do not use
    # the guest's extrapolator here. The classifier is built from views.
    def keys(radius):
        sides = [set(),set()]
        for j in range(1,L):
            left,right = min(j,radius),min(L-j,radius)
            sides[0].add((pair_key(x[j],x[j+1]),right,left))
            sides[1].add((pair_key(x[j],x[j-1]),left,right))
        return sides[0] & sides[1]
    need(keys(R-1) and not keys(R), 'reader separation')
    encode = lambda s:sum(2**i for i,b in enumerate(s) if b)
    return [-1,k,L,R,52*(L-1),52*(L-2*R+1),encode(x[1]),encode(x[-2])]


@cache
def raw():
    rows = [census(q,n) for n in range(5,14) for q in (90,54,22)]
    rows += [readers(k) for k in range(1,9)]
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('POLAR ')]
    need(rows==list(raw()) and len(rows)==35,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['POLAR '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 35 exact rows')


if __name__ == '__main__':
    replay()
    print('PASS',raw()[25],sum(t[4] for t in raw()[-8:]),'reader tests, four corruptions rejected')
