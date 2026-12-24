"""Uniform bound for the direct gate-mean test. All reported ceilings rounded up."""
import sys
from pathlib import Path
from math import isqrt, factorial
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import F,PI,H,W,I,roots,best,require
from law import act
from readout import C,apply

def upper(x):
    den=10**9
    return F(isqrt(int(x*den**2))+1,den)
def minimum(p,line):
    a,b=line
    pts=[F(0),F(1)]
    if b and 0<-a/(2*b)<1:
        pts.append(-a/(2*b))
    return min(p+a*z+b*z*z for z in pts)
def bound(h,w,ref,ns):
    alpha=F(1,20)
    floor=F(15,100)
    low=min(minimum(p,line) for arm in (h,w) for p,line in zip(ref,arm))
    print("component floor before adjustment",float(low))
    rs=roots(h,w)
    peaks=best(h,w)
    require(len(rs)==2*len(ns),"bounded negative intervals")
    coeff=F(0)
    for j,k in enumerate(ns):
        t=F(k,4)
        ratio=rs[2*j]/rs[2*j+1]
        require(ratio<sum(t**i/factorial(i) for i in range(30)),"gate count")
        G=-peaks[2*j+1][1]
        require(G>0 and low-G/2>floor,"floor on each joining segment")
        coeff+=2*k*(G*G)/(4*floor)
        print("at most",k,"negative gates with abs gap at most",float(G))
    for n in [1000,50000,1000000]:
        b=coeff*n
        p=alpha+b+upper(b*b+2*alpha*b)
        require((p-alpha)**2>2*b*p,"ceiling")
        print(n,"KL upper",f"{float(b):.10g}","power below",f"{float(p):.9f}")
    print("for 90 percent power, shots per arm per gate must exceed",int(F('2.37')/coeff))
if __name__=="__main__":
    print("underlying pooled states")
    bound(H,W,PI,[3,5])
    print("reported pooled labels, order 012")
    bound(apply(H,I),apply(W,I),act(C,PI),[12])
    print("PASS")
