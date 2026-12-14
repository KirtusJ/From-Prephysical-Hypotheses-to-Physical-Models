"""Traverse the rational three-label frames using integer arithmetic.
Check every pair of rays inside the ball of radius four from the standard frame.
Check the two-setting contrast, and a bounded-memory modular decoder."""
from itertools import product, combinations
from math import isqrt
from collections import defaultdict, Counter, deque
from fractions import Fraction as Q
import sys,json
from pathlib import Path

def need(x,msg):
    if not x:raise RuntimeError(msg)

def g(a):return tuple(z for r,s in zip(a[::2],a[1::2]) for z in (r-s,r+s))
def unit(a):return tuple(z for r,s in zip(a[::2],a[1::2]) for z in (-s,r))
def divide(a):return tuple(z for r,s in zip(a[::2],a[1::2]) for z in ((r+s)//2,(s-r)//2))
def sq(a):return sum(x*x for x in a)
def canon(h,v):
    need(sq(v)==1<<h,'norm')
    while h>0 and all((x-y)%2==0 for x,y in zip(v[::2],v[1::2])):
        v=divide(v);h-=1
    return h,min(v,unit(v),unit(unit(v)),unit(unit(unit(v))))
def frame(*rr):return tuple(sorted(rr))
def rotation(x,y,s):
    hx,v=x;hy,u=y
    while hx<hy:hx+=1;v=g(v)
    while hy<hx:hy+=1;u=g(u)
    if s:u=unit(u)
    return [canon(hx+1,tuple(a+j*b for a,b in zip(v,u))) for j in (-1,1)]
def neighbors(b):
    for p in range(3):
        a=b[p-2];c=b[p-1]
        for s in (0,1):yield frame(b[p],*rotation(a,c,s))
def ip(x,y):
    h,v=x;l,w=y
    re=sum(i*j for i,j in zip(v,w))
    im=sum(i*j for i,j in zip(unit(v),w))
    return Q(re*re+im*im,2**(h+l))
def graph(K):
    root=frame(*(canon(0,tuple(int(i==2*j) for i in range(6))) for j in range(3)))
    frames={root:0}
    edges=defaultdict(set)
    for x in root:edges[x].add(root)
    q=deque([root])
    while q:
        b=q.popleft()
        if frames[b]==K:continue
        for t in neighbors(b):
            if t in frames:continue
            need(sum(r in edges for r in t)==1,'incidence cycle')
            for x in t:edges[x].add(t)
            frames[t]=frames[b]+1
            q.append(t)
    need(all(ip(x,y)==0 for t in frames for x,y in combinations(t,2)),'frames')
    need(all(len(t) in [1,3] for t in edges.values()),'degree')
    need(max(h for h,v in edges)==K,'boundary')
    return frames,edges
def testpairs(edges):
    arcs={x:{y for t in edges[x] for y in t if y!=x} for x in edges}
    idx={x:i for i,x in enumerate(edges)}
    hist=Counter()
    largest=1
    for x in edges:
        dist={x:0};q=deque([x])
        while q:
            a=q.popleft()
            for b in arcs[a]:
                if b not in dist:
                    dist[b]=dist[a]+1
                    q.append(b)
        need(len(dist)==len(edges),'connectivity')
        for y,d in dist.items():
            if idx[y]<=idx[x]:continue
            p=ip(x,y)
            need(p<1 and p.denominator==1<<(d-1),'valuation path')
            need((p==0)==(d==1),'orthogonality')
            hist[d]+=1
            largest=max(d,largest)
    hits=[1];r=[Q(0)]
    for j in range(1,largest+1):
        hits.append(2**(j-1)-hits[-1])
        need(Q(hits[-1],1<<j)==r[-1],'color transition')
        r.append((1-r[-1])/2)
    return dict(distance_counts=dict(hist),hits=hits,num=sum(hist.values()))

def dyad(m,x):
    h,v=x
    for j in range(h):v=tuple(b*pow(2,-1,m)%m for b in
                           (a-c for a,c in zip(v,unit(v))))
    return tuple(a%m for a in v)
def modid(m,x):
    v=dyad(m,x)
    return min(tuple(a%m for a in z) for z in [v,unit(v),unit(unit(v)),unit(unit(unit(v)))])
def alt(h,v):
    if v==0:return Q(0)
    while h and v%2==0:v//=2;h-=1
    return Q(1) if h==0 else (1-Q(-1,2)**h)/3
def cal(x):
    h,v=x
    return [alt(h,sq(v[i:i+2])) for i in (0,2,4)]
def modular(edges,H=2):
    # odd modulus with powers of g invertible
    m=2**(H+1)+1
    known={modid(m,r):cal(r) for r in edges if r[0]<=H}
    need(len(known)==sum(r[0]<=H for r in edges),'residue alias on short rays')
    worst=Q(0);uni=Q(1,3)
    for r in edges:
        p=cal(r)
        q=known.get(modid(m,r),[uni]*3)
        need(sum(p)==1,'three-label normal')
        err=sum(abs((w+uni)/2-t) for w,t in zip(q,p))/2
        worst=max(worst,err)
        need(err<=uni+Q(1,3*2**H),'modular error')
    return dict(level=H,mod=m,checked=len(edges),largest=str(worst))

def contrast(edges):
    y=canon(2,(1,1,-1,0,-1,0));z=canon(2,(1,0,-1,0,-1,1))
    e=canon(0,(1,0,0,0,0,0))
    need(all(x in edges for x in (y,z,e)),'example absent')
    need([ip(e,y),ip(y,z),ip(z,e)]==[Q(1,2),Q(13,16),Q(1,4)],'example')
    best=0;f=0
    for m in product(range(3),repeat=4):
        for A in product(range(3),repeat=3):
            t=sum(A[m[i]]==i for i in range(3))+(A[m[3]]==0)
            for B in product(range(2),repeat=3):
                f+=1
                best=max(best,t+B[m[3]]-B[m[0]])
    need(best==4,'trit')
    return dict(ternary_tables=f,max=best,score='65/16')

def main():
    frames,edges=graph(4)
    need(len(frames)==511 and len(edges)==1023,'ball size')
    a=testpairs(edges)
    b=contrast(edges)
    c=modular(edges)
    out=dict(frames=len(frames),rays=len(edges),pairs=a,contrast=b,modular=c)
    print(out)
    if '--save' in sys.argv:
        Path(sys.argv[sys.argv.index('--save')+1]).write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
    print('PASS incidence, denominator distance, color transition, trit and residue checks')
if __name__=='__main__':main()
