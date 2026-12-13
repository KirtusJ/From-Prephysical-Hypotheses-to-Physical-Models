"""Six-state generator. Exact conditional probabilities on every report path."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from math import comb, sqrt
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


states = [(r,k) for r in range(3) for k in range(r+1)]


def mass(a,r,k):
    w = (a,8-a,16+a,56-a)
    return sum(comb(3-r,b)*w[k+b] for b in range(4-r))


def step(a,r,k):
    for b in (0,1):
        u, v = (r+1,k+b) if r < 2 else (0,0)
        yield u,v,b,F(mass(a,r+1,k+b),mass(a,r,k))


def calibrate(a):
    for i in range(12):
        for j in range(i+1,12):
            cur = {(0,0):F(1)}
            for t in range(j+1):
                nxt = defaultdict(F)
                for (r,k),wt in cur.items():
                    for u,v,b,p in step(a,r,k):
                        if t not in (i,j) or b == 1:
                            nxt[u,v] += wt*p
                cur = nxt
                if t == i:
                    need(sum(cur.values()) == F(3,4),'mean')
            need(sum(cur.values()) == F(9,16),'pair')


@cache
def raw():
    rows = []
    for a in range(9):
        calibrate(a)
        for r,k in states:
            cur = {(r,k,0):F(1)}
            for t in range(1,20):
                nxt = defaultdict(F)
                for (i,j,l),wt in cur.items():
                    for u,v,b,p in step(a,i,j):
                        nxt[u,v,l+b] += wt*p
                cur = nxt
                if t%2:
                    prob = sum((wt for (_,_,l),wt in cur.items() if 2*l<t), F(0))
                    denom = mass(a,r,k)*128**((t+r-1)//3)
                    num = prob*denom
                    need(num.denominator == 1,'normalization')
                    rows.append([a,t,r,k,int(num),denom,int(4*prob<=1)])
    return sorted(rows)


def checks():
    for a in range(9):
        first = None
        for L in range(1,20,2):
            e = max(F(x[4],x[5]) for x in raw() if x[:2] == [a,L])
            if e <= F(1,4) and first is None:
                first = L
                print('profile',a,'first',L,'max miss',e)
        need(first is not None,'short block')
    # Identical single and pair distributions can mask different full histories.
    need(F(mass(6,3,1),mass(6,2,0))==F(1,4),'conditional reversal')
    need(F(mass(2,3,1),mass(2,2,0))==F(3,4),'product')
    need(F(mass(3,3,3),128)!=F(3,4)**3,'third moment')
    need(min(F(comb(r,k)*mass(3,r,k),3*128) for r,k in states)==F(1,48),'support')
    print('triple affinity',[(a, sum(comb(3,k)*sqrt(mass(a,3,k)*mass(a,3,3-k))
              for k in range(4))/128) for a in (2,3,6)])


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('FACTORY ')]
    need(rows==list(raw()) and len(rows)==540,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['FACTORY '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 540 exact rows')


if __name__ == '__main__':
    replay()
    checks()
    print('PASS 540 exact rows, 9 finite calibrations, 4 corruptions rejected')
