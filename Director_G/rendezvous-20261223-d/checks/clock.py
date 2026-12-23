"""Time averaging and systematic phase. All printed phase lengths are numerical."""
import sys
from pathlib import Path
from math import exp, expm1, log, ceil, isclose
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import F, ONE, H, W, at, sense, roots, best, require


def box(width):
    if width == 0:
        return 1., 1.
    a=-expm1(-width)/width
    b=-expm1(-2*width)/(2*width)
    # observed gap(t) = scale * original gap(t - log(ratio))
    return b/a, a*a/b


def direct(t, width, lines):
    z=exp(-t)
    a=-expm1(-width)/width if width else 1.
    b=-expm1(-2*width)/(2*width) if width else 1.
    return 0.5*sum(abs(a*z*float(x)+b*z*z*float(y)) for x,y in lines)


def schedule(q,step,width,end=8.):
    x,y=sense(H,q),sense(W,q)
    r,k=box(width)
    rt=[-log(float(z))+log(r) for z in roots(x,y)]
    require(all(0<t<end for t in rt),"missed exposure edge")
    # Each root and the end of the observation window can change the sequence.
    edges=sorted({0.,step,float(F(str(end))%F(str(step)))}|{t%step for t in rt})
    freq=defaultdict(float)
    for lo,hi in zip(edges,edges[1:]):
        phase=(lo+hi)/2
        stamps=[phase+i*step for i in range(1+ceil(end/step)) if phase+i*step<=end]
        signs=[]
        for t in stamps:
            diff=direct(t,width,x)-direct(t,width,y)
            z=exp(-t)*r
            b=k*z*(max(abs(float(a)+z*float(c)) for a,c in x)
                 -max(abs(float(a)+z*float(c)) for a,c in y))
            require(abs(diff-b)<1e-15 and abs(diff)>1e-14,"factorization or numerical tie")
            require((diff<0)==(sum(t>u for u in rt)%2==1),"time ordering")
            signs.append(diff>0)
        n=sum(l!=u for l,u in zip(signs,signs[1:]))
        require(n<=len(rt),"grid inversion")
        freq[n]+=(hi-lo)/step
    require(abs(sum(freq.values())-1)<1e-12,"phase coverage")
    return rt,dict(freq)


def main():
    for d in (.01,.1,.25,.5,1.,2.):
        r,k=box(d)
        require(abs(r-(1+exp(-d))/2)<1e-13 and k<=1,"box moments")
        print(f"start-time width {d:g} shift {log(r):+.9f} amplitude {k:.9f}")
    for q in map(F,("0",".001",".004",".005",".1")):
        x,y=sense(H,q),sense(W,q)
        rt=[-log(float(z)) for z in roots(x,y)]
        if rt: print(f"q={float(q):g} shortest internal interval {min(b-a for a,b in zip(rt,rt[1:])):.9f}")
        for d in (.05,.10,.25,.5,.75,1.,1.5,2.):
            rt,f=schedule(q,d,d)
            if q==0 and d<=.5:
                require(f.get(4,0)>.999999,"phase robust")
            if q==F('.004') and d==.25:
                require(isclose(f[4],(rt[1]-rt[0])/d),"single threatened interval")
            print(f"q={float(q):g} step=width={d:g} " + " ".join(
                f"P{j}={f.get(j,0.):.7f}" for j in range(5)))
    print("PASS")

if __name__=="__main__":
    main()
