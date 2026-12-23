"""Distribution-free direct detection limits. Natural logarithms. Rational inequalities."""
import sys
from pathlib import Path
from math import log, sqrt
sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import F, X, Y, H, W, PI, roots, best, prob, require, I, at

def log_bounds(r):
    # For positive r, log r=2 atanh((r-1)/(r+1)); bound the geometric remainder.
    if r<1:
        l,h=log_bounds(1/r)
        return -h,-l
    v=(r-1)/(r+1)
    l=2*sum(v**k/k for k in range(1,181,2))
    return l,l+2*v**181/(181*(1-v*v))


def decision():
    p=F(9,10)
    a=F(1,20)
    l,h=log_bounds(p/a)
    x,y=log_bounds((1-p)/(1-a))
    lo,hi=p*l+(1-p)*x,p*h+(1-p)*y
    require(lo>F("2.376") and hi-lo<F(1,10**8),"binary information")
    return lo


def tv(x):
    return max(abs(u-v) for u,v in zip(x,PI))


def radial(x,t):
    return tuple(p+t*(u-p)/tv(x) for u,p in zip(x,PI))


def shift(x,g):
    return (x[0]+g/2,)+tuple(u*(1-g/(2*(1-x[0]))) for u in x[1:])


def main():
    info=decision()
    print("binary KL lower bound",f"{float(info):.10f}")
    peaks=best()
    rs=roots()
    # Entire late portion after the first crossing.
    move=max(abs(y) for _,y in peaks[1:])/2
    for lines in H,W:
        for pi,t in zip(PI,lines):
            require(pi-rs[0]*(abs(t[0])+rs[0]*abs(t[1]))-move>F('.18'),"probability floor")
    # Tail shift is nonnegative and <= z*c/2. Remove at most that from either surplus.
    c=-H[0][0]-W[0][0]
    d=H[0][1]+W[0][1]
    require(c>0 and d>0 and c/d==rs[-1] and c*c/(4*d)==peaks[-1][1],"late polynomial")
    for z in [0,rs[-1]]:
        require(at(H[0],z)<-c/2 and min(at(t,z) for t in H[1:])>c/2,"hot signs")
        require(at(W[0],z)>0 and max(at(t,z) for t in W[1:])<0,"warm signs")
    for line in (H[0],W[0]):
        bound=rs[-1]*(abs(line[0])+rs[-1]*abs(line[1])+c/2)
        require(F('.28')<PI[0]-bound and PI[0]+bound<F('.30'),"Bernoulli curvature")
    charges=[]
    for j,(z,y) in enumerate(peaks[1:],1):
        # Empirical witness for each map. Uniformity follows from the interval bounds.
        x,w=prob(H,z),prob(W,z)
        if j==4:
            a,b=shift(x,y),shift(w,y)
            cap=y*y/(8*F(".20"))
        else:
            m=(tv(x)+tv(w))/2
            a,b=radial(x,m),radial(w,m)
            cap=y*y/(4*F(".18"))
        require(min(a+b)>F(".18") and sum(a)==sum(b)==1 and tv(a)==tv(b),"equalizing null")
        require(all(max(abs(u-v) for u,v in zip(p,q))==abs(y)/2 for p,q in ((x,a),(w,b))),"move")
        charges.append(info/cap)
        print(f"lobe {j} KL cap {float(cap):.11g} required mean draws > {int(charges[-1])}")
    print("mean draws for >=1 or >=2 >",int(min(charges[0],charges[2])))
    print("mean draws for >=3 >",int(sum(charges[:3])))
    print("mean draws for >=4 >",int(sum(charges)))
    # Sufficient, integer, simultaneous. Hoeffding 60 exp(-2 n e^2) <= .05.
    # With probability >= .95 gap estimate errs by at most 2e.
    # Choose 4e < |gap| for guaranteed detection on that same event.
    hi=10*log_bounds(F(2))[1]+log_bounds(F(1200,1024))[1]
    ns=[int(8*hi/(y*y))+1 for z,y in peaks]
    print("sufficient n per arm, five independent cohorts",*ns)
    print("sufficient total, known bath",2*sum(ns))
    # Common reference independently estimated. Allocate radius e per hot/warm arm
    # and e0 for reference using the worst gap, with e_i < |y_i|/8.
    hu=10*log_bounds(F(2))[1]+log_bounds(F(1320,1024))[1]
    nu=[int(32*hu/(y*y))+1 for z,y in peaks]
    print("sufficient total, separate measured bath",2*sum(nu)+max(nu))
    for n in [1000,10**6,10**9,10**12,10**13,10**14,10**15]:
        radius=2*sqrt(log(1200)/(2*n))
        # Number of alternating signed peaks guaranteed on the good event.
        signs=[y>0 for z,y in peaks if abs(float(y))>2*radius]
        k=sum(a!=b for a,b in zip(signs,signs[1:]))
        print("n",n,"radius",f"{radius:.8g}","guaranteed on 95% event",k)
    print("PASS")


if __name__=="__main__":
    main()
