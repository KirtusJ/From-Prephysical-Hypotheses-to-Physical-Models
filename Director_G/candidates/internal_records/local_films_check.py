"""Finite identities used on the infinite line. Exact arithmetic, optional guest transcript."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from collections import Counter
from pathlib import Path
from math import prod
import sys


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


W = (1,1)
Z = list(product((0,1),repeat=2))


def c(z):
    x,y = z
    return 2*x-1,2*y-1,(2*x-1)*(2*y-1)


def B(a,b):
    return sum(u*v for i,u in enumerate(c(a)) for j,v in enumerate(c(b)) if i!=j)//2


def test(m):
    n = 4*m+2
    free = [i for i in range(n) if i%4>=2]
    data = {}
    for u in product(Z,repeat=2*m):
        v = [W]*n
        for j,z in zip(free,u):
            v[j] = z
        data[tuple(v)] = prod(B(a,b) for a,b in zip(u[::2],u[1::2]))
    need(len(data)==4**(2*m) and sum(data.values())==0,'support')
    for i in free:
        totals = Counter()
        for v,t in data.items():
            totals[v[:i]+v[i+1:]] += t
        need(all(z==0 for z in totals.values()),'hidden site')
    snapshots,events = Counter(),Counter()
    for v,t in data.items():
        snapshots[tuple(x for x,y in v)] += t
        need(data[v[::-1]]==data[tuple((y,x) for x,y in v)]==t,'reflection')
        for a,b in product((0,1),repeat=2):
            y = [a]+[j for i,j in v]+[b]
            z = tuple((j,i^j^(y[k]|y[k+2])) for k,(i,j) in enumerate(v))
            need(data[z]==t,'arbitrary boundary')
        ones = sum(1<<k for k,z in enumerate(v) if z==W)
        s = ones
        while s:
            events[s] += t
            s = (s-1)&ones
    need(not any(snapshots.values()),'whole rows')
    visible = {s for s in events if events[s]}
    mask = sum(1<<i for i in free)
    need(visible=={i for i in range(1<<n) if i&mask==mask},'visibility')
    need(all(events[i]==3**m for i in visible),'separating event')
    # Origins whose free sites all lie inside the full tile observation.
    origins = [j for j in range(1-n,n) if all(0<=j+i<n for i in free)]
    need(origins==[-2,-1,0,1,2] and n>max(origins)-min(origins),'disjoint alternatives')
    ratio = F(1,2)*sum(F(1,4**abs(j)) for j in origins)
    need(ratio==F(13,16),'whole block contrast')
    p = F((n-1)**(n-1),n**n)
    tv = p*sum(map(abs,data.values()))/(2*3**m*4**n)
    need(tv==p*F(3,128)**m/32,'minimal TV')
    print('m',m,'rate',p,'P(free all W)',F(1,4**(2*m)),'+/-',p/(2*4**n),
          'full interval',F(1,4**n),'+/-',ratio*p/(4**n))
    # Distinct 0/1 proposal strings of length 2n-1 with a start covering the center.
    # Each compatible position fixes n bits and leaves n-1 arbitrary.
    return [m,n,len(data),len(visible),min(i.bit_count() for i in visible),
            n*(1<<(n-1)),(n-1)**(n-1),0]


def proposals(n):
    # Direct chain calculation at a rational proposal rate, including touching tiles.
    words = Counter()
    for seed in product((0,1),repeat=3*n-1):
        selected = tuple(i for i in range(2*n)
                         if seed[i] and sum(seed[i:i+n])==1)
        mass = (n-1)**seed.count(0)
        words[selected] += mass
    den = n**(3*n-1)
    need(sum(words.values())==den,'proposal law')
    p = F((n-1)**(n-1),n**n)
    need(F(words[0,n],den)==p*p,'adjacent tiles')
    need(all(words[tuple(2*n-1-i for i in s[::-1])]==t for s,t in words.items()),'start reflection')
    need(all(len(s)<2 or s[1]-s[0]>=n for s in words),'overlap')

    # m=1. All all-W tests on 10 sites. Accepted start k corresponds to site k-2.
    # Conditional ratio for one placement, tabulated by visible columns of the tile.
    cells = Counter()
    for a,b in product(Z,repeat=2):
        tile = [W,W,a,b,W,W]
        for mask in range(1<<n):
            if all(z==W or not (mask>>i)&1 for i,z in enumerate(tile)):
                cells[mask] += B(a,b)
    delta = [F(cells[i],6*4**(n-i.bit_count())) for i in range(1<<n)]
    for s in range(1024):
        diff = F()
        for starts,weight in words.items():
            u = [delta[((s<<2)>>k)&63] for k in starts]
            diff += weight*(prod(1+v for v in u)-prod(1-v for v in u))
        need((diff>0)==bool(s&(s>>1)) and diff>=0,'shape')
        if s==63:
            need(diff/den==2*F(13,16)*p,'all-W interval')
        if s==3:
            need(diff/den==p/256,'two-site contrast')
    print('checked all 1024 test masks for length-six tiles on ten sites')


@cache
def raw():
    proposals(6)
    return [test(m) for m in (1,2)]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('LOCAL ')]
    need(rows==list(raw()) and len(rows)==2,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['LOCAL '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 2 exact rows')

if __name__=='__main__':
    replay()
    print('PASS',raw())
