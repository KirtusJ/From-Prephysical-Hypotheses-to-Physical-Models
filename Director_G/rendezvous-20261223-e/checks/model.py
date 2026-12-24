"""Exact signal geometry, independent of any sample simulation."""
import sys
from pathlib import Path
from math import log
sys.path.insert(0, str(Path(__file__).resolve().parent))
from law import F, ONE, ZERO, I, X, Y, PI, H, W, Q, at, grid, strict_roots, require, check_chain

def swap(a,q):
    return (a[0]+q*(a[1]-a[0]), a[1]+q*(a[0]-a[1]), a[2])

def sense(lines,q):
    a,b=zip(*lines)
    return tuple(zip(swap(a,q),swap(b,q)))

def ivals(h=H,w=W):
    return sorted({ZERO,ONE}|{-a/b for a,b in h+w if b and 0 < -a/b < 1})

def diff(z,h=H,w=W):
    return max(abs(at(t,z)) for t in h)-max(abs(at(t,z)) for t in w)

def prob(lines,z):
    return tuple(u+z*at(t,z) for u,t in zip(PI,lines))

def roots(h=H,w=W):
    g=lambda z: diff(z,h,w)
    pts=ivals(h,w)
    require(all(g(z)!=0 for z in pts),"touch or endpoint requires separate analysis")
    return list(reversed(strict_roots(g,pts)))

def best(h=H,w=W):
    """Find all local candidates for the maximum absolute margin in each sign lobe."""
    points=ivals(h,w)
    candidates=set(points)
    for l,r in grid(points):
        b=(diff(r,h,w)-diff(l,h,w))/(r-l)
        a=diff(l,h,w)-l*b
        if b and l< -a/(2*b) <r:
            candidates.add(-a/(2*b))
    edges=[ONE]+roots(h,w)+[ZERO]
    out=[]
    for r,l in grid(edges):
        z=max((x for x in candidates if l<=x<=r),key=lambda x:abs(x*diff(x,h,w)))
        out.append((z,z*diff(z,h,w)))
    return out

def check():
    check_chain(Q)
    for q,n in zip(map(F,('0','.001','.004','.005','.01','.05','.1')),(4,4,4,2,2,2,0)):
        h,w=sense(H,q),sense(W,q)
        rs=roots(h,w)
        require(len(rs)==n,"reversal count")
        for z in rs:
            require(diff(z,h,w)==0,"exact tie")
        print("q",float(q),"times",*[f"{-log(float(z)):.9f}" for z in rs])
        for j,(z,y) in enumerate(best(h,w)):
            require((-1)**j*y>0,"sign")
            print("  peak",j,f"t={-log(float(z)):.9f} gap={float(y):+.12g}")
    for z,y in best():
        p,r=[prob(lines,z) for lines in (H,W)]
        tv=lambda x: sum(abs(a-b) for a,b in zip(x,PI))/2
        require(tv(p)-tv(r)==y and min(p+r)>0,"independent TV")
        print("best z",z,"exact gap",y)
    print("PASS")

if __name__=="__main__":
    check()
