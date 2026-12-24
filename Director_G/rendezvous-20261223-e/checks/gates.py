"""Finite gate effects and calibration alias. Rational tests, logs for display only."""
import sys
from pathlib import Path
from math import log
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import PI,H,W,F,I,best,prob,diff,ivals,roots,strict_roots,require,check_chain,Q
from law import act
from readout import C,apply

def timing(h,w):
    # A common two-impulse exposure with a rational decay between impulses.
    s=F('0.40657')
    d=lambda z:diff(z,h,w)
    f=lambda z:(3*d(z)+s*d(z*s))/4
    knots=ivals(h,w)
    pts=sorted(set(knots+[x/s for x in knots if x<s]))
    require(all(f(x) for x in pts),"endpoint or kink tie")
    rr=strict_roots(f,pts)
    require(all(f(x)==0 for x in rr),"averaged distance tie")
    print("impulse delay",f"{-log(s):.9f}")
    print("average after TV",len(rr),*[f"{-log(x):.9f}" for x in reversed(rr)])
    r=(3+s*s)/(3+s)
    pooled=[x/r for x in roots(h,w) if x<r]
    require(all(d(r*x)==0 for x in pooled),"pooled tie")
    print("pool before TV",len(pooled),*[f"{-log(x):.9f}" for x in pooled])
    return len(rr),len(pooled)

def gap(x,y):
    return sum(abs(a-p)-abs(b-p) for a,b,p in zip(x,y,PI))/2

def alias():
    z,g=best()[-1]
    x,y=prob(H,z),prob(W,z)
    print("tail t",f"{-log(z):.9f}","gap",float(g))
    print("signed offsets",*[tuple(float(v-p) for v,p in zip(a,PI)) for a in [x,y]])
    # Ask for a sign at a single time with a known bath law and unknown detector.
    u=(g,-g,F(0))
    v=act(C,u)
    alt=tuple(tuple(c-t for c in row) for row,t in zip(C,v))
    require(min(min(row) for row in alt)>0 and all(sum(row[i] for row in alt)==1 for i in I),"channel")
    def shift(p):
        a=tuple(m+t for m,t in zip(p,u))
        require(min(a)>0 and sum(a)==1 and act(alt,a)==act(C,p),"indistinguishable arms")
        return a
    other=gap(shift(x),shift(y))
    print("alternative gap",float(other))
    require(gap(x,y)==g and other==-g,"opposite tail")
    require(act(alt,PI)!=act(C,PI) and act(alt,u)==v,"bath distinguishes")
    cost=sum(v[i]**2/alt[i][j] for i in I for j in I)
    # kl(.9,.05)=.9 log 18 - .1 log 9.5 > 2.37.
    def bounds(q):
        t=(q-1)/(q+1)
        a=sum(2*t**(2*k+1)/(2*k+1) for k in range(150))
        return a,a+2*t**301/(301*(1-t*t))
    lo=(9*bounds(F(18))[0]-bounds(F(19,2))[1])/10
    require(lo>F('2.37'),"log bound")
    print("max column change",float(max(map(abs,v))))
    print("sum chi-square",float(cost),"required M per column at least",int(lo/cost)+1)
if __name__=='__main__':
    check_chain(Q)
    print("ideal")
    require(timing(H,W)==(6,4),"ideal count")
    print("reported")
    require(timing(apply(H,I),apply(W,I))==(2,2),"reported count")
    alias()
    print("PASS")
