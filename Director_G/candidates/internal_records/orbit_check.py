"""No nonstandard packages needed. Optional input is the native serial log."""
from functools import cache
from itertools import product
from math import comb
from pathlib import Path
import sys


def need(condition, what):
    if not condition:
        raise ValueError(what)


def form(k,r,transfer):
    mask=(1<<k)-1
    pairs=[]
    for z in range(1<<(k+r)):
        word,aux=z&mask,z>>k
        if transfer:
            old,word=divmod(word,1<<(k-1))
            word=min((word,word^mask),key=lambda x:(x.bit_count(),x))
        shows=tuple((old if transfer else s,word^(mask*s),aux) for s in (0,1))
        pairs.append((word.bit_count(),z,shows))
    pairs.sort()
    return pairs


def threshold(k,r,transfer,budget):
    n=d=0
    for j in range(k+1):
        b=comb(k,j)<<r
        if transfer:
            b*=int(j<=k-j)+int(j<k-j)
        if 100*(d+j*b)>budget*k*(n+b):
            extra=(budget*k*n-100*d)//(100*j-budget*k)
            need(0<=extra<b,'floor')
            return n+extra,d+j*extra
        n+=b
        d+=j*b
    need(n==1<<(k+r),'all shells')
    return n,d


def check(k,r,transfer,budget):
    mask=(1<<k)-1
    pairs=form(k,r,transfer)
    n,d=threshold(k,r,transfer,budget)
    # Independent converse from every possible display state, ignoring pairing.
    w=[]
    for s,x,a in product(range(2),range(mask+1),range(1<<r)):
        j=(x^(mask*s)).bit_count()
        w.append(min(j,k-j) if transfer else j)
    w.sort()
    need(sum(w[:2*n])==2*d and 100*d<=budget*k*n,'minimum')
    need(n==len(pairs) or 100*sum(w[:2*n+2])>budget*k*(2*n+2),'maximality')
    # Build each slice including off-orbit states. Phase 0 launches,
    # phases 1,2 display, phase 3 restores before the context advances.
    gates=[{} for _ in range(4)]
    cert=0
    for j,(weight,z,shows) in enumerate(pairs):
        need(shows[0][1]^shows[1][1]==mask,'matched effect')
        if j<n:
            for u,v,a in shows:
                cert=(257*cert+((a<<k|v)<<1|u))%(1<<30)
        for s in range(2):
            ready=(s,z&mask,z>>k)
            m=shows[s]
            gates[0][ready]=m
            gates[1][m]=m
            gates[2][m]=ready
            if j<n:
                nxt=pairs[(j+s)%n][1]
                after=(1-s,nxt&mask,nxt>>k)
            else:
                after=ready
            gates[3][ready]=after
    space=set(gates[0])
    need(len(space)==len(w) and all(set(g)==space==set(g.values()) for g in gates),'permutation')
    start=(0,(0,0,0))
    p,seen=start,set()
    loss=0
    while p not in seen:
        seen.add(p)
        t,x=p
        if t==0:
            launched=x[0]
        if t==2:
            loss+=(x[1]^(mask*launched)).bit_count()
            if not transfer:
                need(x[0]==launched,'retained source')
        p=((t+1)%4,gates[t][x])
    need(p==start and len(seen)==8*n and loss==2*d,'cycle')
    for t,(s,b,a) in seen:
        if t==0:
            need((0,(1-s,b,a)) in seen,'missing matched launch')
    return n,d,cert


@cache
def raw():
    return [[k,r,m,b,*check(k,r,m,b)] for k,r,m,b in
            product(range(1,10),range(3),range(2),(0,10,25,38,49))]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ORBIT ')]
    need(rows==list(raw()) and len(rows)==270,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ORBIT '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 270 exact rows')


if __name__=='__main__':
    replay()
    for k in (1,2,3,4,8):
        print(k,[threshold(k,0,m,b) for m in range(2) for b in (0,10,25)])
    print('PASS 270 finite optima, full phase permutations, matched launches, four damaged logs')
