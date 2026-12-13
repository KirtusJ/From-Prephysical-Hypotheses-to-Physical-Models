"""Exact ring replay, including adverse launches and delay tests. Standard library."""
from functools import cache
from pathlib import Path
from itertools import product
import sys

N = 1200
C = 600
FULL = (1 << N)-1
UNIT = ((1 << N)-1)//63
BG = (38*UNIT,11*UNIT)
M = [(2,15,0),(3,0,15),(5,30,15)]


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def pair(*marks):
    x,y = BG
    for j,u,v in marks:
        x ^= u << (j+C)
        y ^= v << (j+C)
    return (x,y)


def launch(w,a,b,k):
    pos = [157,157-3*a,160-3*a,166,157][k]
    marks = [M[0]]
    if w:
        marks.append((13,1,1))
    if a:
        marks.append((49,1,1))
        if k!=4:
            marks.append((-168,3,6))
    if b:
        marks.extend([(pos,1,1),(-420,3,6)])
    return pair(*marks)


def evolve(xy,n):
    x,y = xy
    for t in range(n):
        u = (y>>1)|((y&1)<<(N-1))
        v = ((y<<1)&FULL)|(y>>(N-1))
        x,y = y,x^y^(u|v)
    return x,y


def part(p,j,n):
    return tuple((row>>(C+j)) % (1<<n) for row in p)


def reading(p):
    def bit(j):
        return (p[0]>>(C+j))&1
    return (int((bit(-5),bit(-2),bit(1)) != (1,0,1)),bit(9))


def shrink(p):
    # Only the indicated two-row neighborhood is retained, with no wraparound.
    a,b = [[(n>>i)&1 for i in range(61)] for n in p]
    for _ in range(30):
        a,b = b[1:-1],[a[j]^b[j]^max(b[j-1],b[j+1]) for j in range(1,len(b)-1)]
    return a[0]


def mechanism():
    for mark in M:
        need(evolve(pair(mark),6)==pair(mark),'period')
    for j in range(1,130,3):
        need(evolve(pair((j,1,1)),6)==pair((j-3,1,1)),'slow speed')
    for w in (0,1):
        for j in (13,16):
            need(evolve(pair(M[w],(j,1,1)),30)==pair(M[w+1],(j-18,1,1)),'raise')
        need(evolve(pair(M[w+1],(-12,3,6)),30)==pair(M[w],(12,3,6)),'lower')
        for delay in range(0,31):
            need(evolve(pair(M[w],(13+6*delay,1,1)),30+12*delay)==
                 pair(M[w+1],(-5,1,1)),'delayed hit')


@cache
def raw():
    mechanism()
    rows = []
    cuts = []
    for k in range(5):
        for w,a,b in product(range(2),repeat=3):
            states = {}
            p = launch(w,a,b,k)
            last = 0
            for t in [0,48,72,102,216,288,318,480]:
                p = evolve(p,t-last)
                last = t
                states[t] = p
                words = [part(p,j,21)[u] for u in (0,1) for j in (-21,0,21)]
                rows.append([k,4*w+2*a+b,t,*words,*reading(p)])
            if k<3:
                need(part(states[0],-6,18)==part(pair(M[0]),-6,18),'initial equality')
                for t in (48,216,480):
                    need(part(states[t],-11,31)==part(pair(M[w]),-11,31),'storage')
                for t,q,d in ((72,a,13),(288,b,[13+3*a,13,16][k])):
                    cut = part(states[t],-21,61)
                    need(cut==part(pair(M[w],(d,q,q)),-21,61),'cut')
                    need(reading(states[t+30])==(q,w*q),'query')
                    need(shrink(cut)==w*q,'reduced cone')
                    cuts.append((w,q,d,cut))
            if k==3 and w and b:
                need(reading(states[318])[1]==1-a,'late')
            if k==4 and a:
                need(part(states[216],-11,31)!=part(pair(M[w]),-11,31),'missing reset')
    # All swaps between the first and second reads, including same and opposite writes.
    mask = 31 << 23
    pool = set(cut for w,q,d,cut in cuts)
    for w,_,_,source in cuts:
        for _,q,d,host in cuts:
            joined = tuple((x&mask)|(y&~mask) for x,y in zip(source,host))
            need(joined in pool and joined==part(pair(M[w],(d,q,q)),-21,61),'physical cut')
            need(shrink(joined)==w*q,'bypass')
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ACQUIRE ')]
    need(rows==list(raw()) and len(rows)==320,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ACQUIRE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 320 exact rows')

if __name__ == '__main__':
    replay()
    print("PASS exact pulses, two compensated queries, timing crossover and all 2304 cut swaps")
