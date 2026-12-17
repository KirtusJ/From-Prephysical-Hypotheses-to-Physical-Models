"""Minimax coefficients in the family of nonnegative linear contrasts.

This check uses dyadic.py's outward 112-bit arithmetic. For charges at
least two we use t=1/q including the limit t=0, differentiate the
nondecaying factor, and remove the exact cancellation in the limiting
support condition before bounding the residual. All boxes are closed.
"""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dyadic import (I, Jet, Series, D, frac, check, ZERO, ONE, PI, cells,
                    sample, panels, integrate, variables, configurations,
                    squared, summed, signs, W_C, W_I)

UP = (995,1010,495,195)
LOW = (1005,990,505,205)


def params(a):
    return tuple(frac(v,1000) for v in a)


def transported(s,z,d,physical):
    if physical:
        factor=(1+d)*5/6
        return s*factor*factor,z*factor
    return s,z


def geometry(s,z,t,m,A,tau,d,physical):
    s,z=transported(s,z,d,physical)
    k=PI*tau
    V=s+squared(m*(1-d))
    y=(s+z*z+squared(m*(1+d))).sqroot()
    w=2*A+t*z
    X=(w*w+t*t*V).sqroot()
    R=(A*A+squared(t*m*d)).sqroot()
    g=V/(X+w)-2*squared(m*d)/(R+A)
    return k,z,y,g


def large_charge_signs(physical):
    # A monotonicity is analytic. For m,tau,d check strict negativity
    # of the log partials after allowing a 1/100 tail error.
    grid,boxes=configurations((2,4,1,1,1,1))
    check(len(boxes)==1, "domain")
    leading=[-100*D]*3
    for s,z in grid:
        for t in cells(0,500,4):
            k,Z,y,g=geometry(s,z,t,*variables(boxes[0]),physical)
            check(g.v.l>0,"offset")
            c=Z+t*g
            num=1-(-k*(y-c)).exp()
            den=1-(-2*k*y).exp()
            for j,i in enumerate((0,2,3)):
                part=(-k*(y+c)).g[i]+num.g[i]/num.v-den.g[i]/den.v
                leading[j]=max(leading[j],part.h)
    print("Log partial maxima m,tau,d units .001",*[ -((-1000*x)//D) for x in leading])
    check(100*max(leading)<-D, "maxima for q>=2")



def infinite(s,z,p,physical):
    m,A,tau,d=p
    s,z=transported(s,z,d,physical)
    y=(s+z*z+squared(m*(1+d))).sqroot()
    k=PI*tau
    return ((-k*z).exp()-(-k*y).exp())/((k*y).exp()-(-k*y).exp())


def end_value(p,physical,n=8):
    # Average at t=0 by tensor Gauss rule as in dyadic.integrate.
    total=ZERO
    for (s,X,H),(z,Y,K) in product(panels(50,150,n),panels(-100,100,n)):
        mean=sum(infinite(x,y,p,physical) for x,y in product(X,Y))/4
        def bound(x,y):
            a=infinite(x,y,p,physical).c[4].size()
            return I(-a,a)
        error=H*bound(Series.axis(s),z)+K*bound(s,Series.axis(z))
        total+=mean+frac(14,45)*error
    return total/(n*n)


def mean_exp(v):
    # J(v) = integral_0^1 exp(-xv) dx. Derivative from the integral.
    # With nonnegative input <=1, the alternating series is enclosed
    # between successive partial sums. Use powers through 9 and 10.
    if isinstance(v, Jet):
        check(0<=v.v.l<=v.v.h<=D,"J domain")
        # -1/2 <= J'(v) <= -1/2 + v/3
        d=I(-D//2,(-frac(1,2)+v.v/3).h)
        return Jet(mean_exp(v.v),tuple(d*w for w in v.g))
    check(0<=v.l<=v.h<=D,"J value")
    u=term=ONE
    for j in range(1,10):
        term=-term*v/(j+1)
        u+=term
    return I(u.l,(u-term*v/11).h)


def loss(s,z,t,p,physical):
    k,Z,y,g=geometry(s,z,t,*p,physical)
    return k*g*mean_exp(k*t*g)*(-k*Z).exp()/((k*y).exp()-(-k*y).exp())


def midpoint(v):
    n=(v.l+v.h)//2
    return I(n,n)


def compare(s,z,t,p,h,a,physical):
    # a here is a fixed upper bound for the desired exact coefficient.
    def diff(S,Z,T):
        return loss(S,Z,T,h,physical)-a*loss(S,Z,T,p,physical)
    point=(s,z,t)
    mid=tuple(map(midpoint,point))
    value=diff(*mid)
    ds=diff(*variables([s,z,t,ZERO])[:3]).g
    return value+sum((x-y)*v for x,y,v in zip(point,mid,ds[:3],strict=True))


def unit(physical,a,b,l0):
    grid,boxes=configurations((10,20,1,1,1,1))
    def gradient(p):
        v=variables(p)
        row=sum(sample(s,z,1,*v,physical=physical) for s,z in grid)
        return [x/len(grid) for x in row.g]
    check(len(boxes)==1,"parameter cell")
    g=gradient(boxes[0])
    check(g[0].h<0 and g[1].l>0 and g[2].h<0, "unit partials")
    extremes=[]
    for p,endpoint in [(UP,205),(LOW,195)]:
        gd=gradient((*params(p)[:3],boxes[0][3]))[3]
        if physical:
            check(1000*gd.size()<15*D, "physical unit d")
            y=integrate((*p[:3],200),7,7,2,physical=True)[1]
            eps=frac(15,200000)
            extremes.append(y+I(-eps.h,eps.h))
        else:
            check(gd.l>0,"comoving unit d")
            extremes.append(integrate((*p[:3],endpoint),7,7,2)[1])
    h,l=extremes
    margin=a*l+b*l0-h
    print("Unit gap",margin.decimals())
    check(margin.l>0,"unit comparison")


def compact(physical,a):
    kmin,kmax=PI*frac(495,1000),PI*frac(505,1000)
    # x>=1.98/t-.101, 2r>=1.98/t, y<1.30 on the whole domain.
    check(3960*2-101-1300 >= 6500, "lower exponent")
    v=frac(65,10)
    check((12*kmax/((v*kmin).exp()-1)*100).h<D, "log m,d tail")
    check((2*PI*v/((v*kmin).exp()-1)*100).h<D, "log tau tail")
    check((2*a*(-kmin*v).exp()*10000).h<D, "value tail")
    p,h=params(LOW),params(UP)
    n=7
    lows=[]
    for t in cells(0,500,n):
        total=sum(compare(s,z,t,p,h,a,physical).l
                  for s,z in product(cells(50,150,n),cells(-100,100,n*2)))
        lows.append(total//(2*n*n))
    print("Lower integrated difference quotient before tail",min(lows)*10**9//D,
          "in units 1e-9",flush=True)
    check(min(lows)*10000>D,"remaining charges")


def score(L,U,V,a,b):
    hinge=a*U+b*V
    m=frac(49,50)*L-frac(51*51,49*50)*hinge
    cap=(L.sqroot()-hinge.sqroot())/(L.sqroot()+hinge.sqroot())
    n0=90*(frac(49,50)-frac(51*51,49*50)*(a+b))
    check(n0.h<0 and m.l>0,"positive margin")
    return m,cap,m/(2*m-n0)


def main(physical):
    print("Physical" if physical else "Comoving", "in units 1e-10",flush=True)
    signs((10,20,1,1,1,1),physical=physical)
    large_charge_signs(physical)
    h0=integrate((*UP[:3],205),7,7,1,physical=physical)[0]
    l0=integrate((*LOW[:3],195),7,7,1,physical=physical)[0]
    h=end_value(params(UP),physical)
    l=end_value(params(LOW),physical)
    upper=integrate(UP,7,7,physical=physical)
    lower=integrate(LOW,7,7,physical=physical)
    L,U,V=summed(lower,W_I),summed(upper,W_C),90*h0
    a=(h-h0)/(l-l0)
    b=h0/l0-a
    check(l.l>l0.h>0 and (U-V).l>0 and (V*l-U*l0).l>0, "cone")
    aa,bb=(frac(1064633,10**6),frac(132798,10**6)) if physical else (
           frac(1063859,10**6),frac(119520,10**6))
    for label,value in zip(("h0","l0","h","l","a","b","L","U","V"),
                           (h0,l0,h,l,a,b,L,U,V),strict=True):
        print(label,value.decimals(),flush=True)
    check(0<a.l<=a.h<aa.l and 0<b.l<=b.h<bb.l, "rounding")
    unit(physical,a,b,l0)
    compact(physical,aa)
    for name,x,y in [("optimum",a,b),("upwards",aa,bb)]:
        m,cap,budget=score(L,U,V,x,y)
        print(name,"margin, gain error cutoff, population cutoff",
              m.decimals(),cap.decimals(),budget.decimals())
        check(m.l*1000>D*(75 if physical else 95),"reported margin")
        check(cap.l*10000>D*(222 if physical else 227),"gain tolerance")
        check(budget.l*100000>D*(286 if physical else 379),"population tolerance")


if __name__=="__main__":
    for protocol in (False,True):
        main(protocol)
    print("Coefficient checks passed")
