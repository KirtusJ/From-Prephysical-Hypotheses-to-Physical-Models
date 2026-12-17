"""Direction errors for the three-exposure inequality.

Run with Python 3.11+ and -IBO. Only integer and rational arithmetic.
The density is per spin and the reference bin is as in Multiplets.
The proof for arbitrary charges uses the large h estimate and a finite
cover with h <= 2.  The pattern enumeration is a separate small-case test.
"""
import sys
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dyadic import D, I, frac, PI, check, integrate


def seg(a,b):
    check(a<b, "endpoints")
    return I(a.numerator*D//a.denominator, -((-b.numerator*D)//b.denominator))


def der(h,z,V,y,b,k):
    # Differentiate f=(E-exp(-ky))*T/(2*sinh(ky)) at fixed s,z.
    # b = m*d here. x, y, r are the two energies and drive length.
    w=2*h+z
    x=(w*w+V).sqroot()
    r=(h*h+b*b).sqroot()
    u=w/x
    v=h/r
    E=(-k*(x-2*r)).exp()
    H=(-k*(x+2*r-y)).exp()
    L=(-2*k*x).exp()
    T=(1-H)/(1-L)
    dT=2*k*((v+u)*H-2*u*L*T)/(1-L)
    df=(2*k*(v-u)*E*T+(E-(-k*y).exp())*dT)/((k*y).exp()-(-k*y).exp())
    return (frac(101,100)+h*h*frac(100,99))*df


PARAMETERS=((-101,101),(670,810),(1205,1280),(194,207),(1555,1587))


def cover():
    # Use one enlarged domain for both detector conventions.
    m=seg(Q(995,1000),Q(1005,1000))
    d=seg(Q(195,1000),Q(205,1000))
    tau=seg(Q(495,1000),Q(505,1000))
    ell=(1+d)*5/6
    s=seg(Q(5,100),Q(15,100))*ell*ell
    z=seg(Q(-1,10),Q(1,10))*ell
    V=s+m*m*(1-d)*(1-d)
    y=(s+z*z+m*m*(1+d)*(1+d)).sqroot()
    for v,(lo,hi) in zip((z,V,y,m*d,PI*tau),PARAMETERS,strict=True):
        check(lo*D<=v.l*1000<=v.h*1000<=hi*D,"ambient ranges")


def compact(N=128,stop=14):
    count=Counter()
    weights=(Q(7),Q(3,2),Q(1),Q(1),Q(2),Q(1,2))
    def visit(bounds,depth):
        v=der(*(seg(a,b) for a,b in bounds)).size()
        if 10*v<3*D:
            count[depth]+=1
            return
        check(depth<stop,"inconclusive derivative")
        i=max(range(6),key=lambda j: weights[j]*(bounds[j][1]-bounds[j][0]))
        a,b=bounds[i]
        mid=(a+b)/2
        for t in ((a,mid),(mid,b)):
            visit(bounds[:i]+(t,)+bounds[i+1:],depth+1)
    params=tuple(tuple(Q(t,1000) for t in pair) for pair in PARAMETERS)
    for j in range(N):
        visit(((Q(2*j,N),Q((2*j+2),N)),)+params,0)
    check(sum(Q(n,2**depth) for depth,n in count.items())==N,"cover")
    print("Direction derivative",sum(count.values()),"leaves, depth",max(count))


def tail():
    # h >= 2. For w=z+2h we have w>=1.94h, w/h<=2.051.
    # c=x-2r decreases to z. 0 <= -c' <= V/w^2.
    check(2051**2*207**2<670*10**9, "decreasing c")
    k1,k2=frac(1555,1000),frac(1587,1000)
    y=frac(1205,1000)
    E=(k2*frac(101,1000)).exp()/((k1*y).exp()-(-k1*y).exp())
    check(E.h*1000<185*D,"envelope")
    # B=x+2r-y>=4h-1.381. h^2 exp(-1.555*(4h-1.381)) decreases.
    expmin=(-k1*frac(6619,1000)).exp()
    ds=frac(81,100)/(frac(194,100)*frac(194,100))
    val=(frac(101,400)+frac(100,99))*frac(185,1000)*k2*(ds+16*expmin/(1-expmin))
    check(100*val.h<8*D,"tail")
    print("Direction tail upper in millionths",val.decimals(6)[1])



def patterns():
    # Directly recurse over unshifted patterns (including singular tops).
    # The full count includes the bottom scalar. Top rows denote the
    # sequence of lengths of each partition, with last part zero.
    def lower(v):
        return product(*(range(y,x+1) for x,y in zip(v,v[1:])))
    def dimension(v):
        return prod(Q(v[i]-v[j]+j-i,j-i) for i in range(len(v))
                    for j in range(i+1,len(v)))
    ntotal=full=strings=0
    for t in combinations_with_replacement(range(7),4):
        top=tuple(reversed(t))+(0,)
        n=top[0]
        R=D0=zero=0
        for row4 in lower(top):
            for row3 in lower(row4):
                for row2 in lower(row3):
                    R+=1
                    for (c,) in lower(row2):
                        vals=(0,c,sum(row2),sum(row3),sum(row4),sum(top))
                        weight=tuple(b-a for a,b in zip(vals,vals[1:]))
                        check(0<=min(weight)<=max(weight)<=n,"weight")
                        # Permuted diagonal (1,-3,1,1,0)
                        q=sum(row4)-4*sum(row2)+4*c
                        check(q==weight[0]-3*weight[1]+weight[2]+weight[3],"charge")
                        zero+=q==0
                        D0+=1
        check(D0==dimension(top),"dimension")
        check(R*(n+4)<=4*D0 and zero<=R and n*R<=4*(D0-zero),"patterns")
        if top[1]==0:
            check(R*(n+4)==4*D0,"symmetric power")
        ntotal+=1
        full+=D0
        strings+=R
    print(ntotal,"highest weights,",strings,"strings,",full,"full patterns")


def cube():
    # On a convex polytope a convex function is bounded by its maximum
    # over the vertices. Four of the five coordinates must be saturated.
    vals=Counter()
    for t in set(permutations((1,1,0,-1,-1))):
        c=t[:3]
        w=t[3:]
        s=sum(c)
        shifts=[x-y for x in w for y in w]
        shifts.remove(0)
        shifts+=[x+y for x in c for y in w]*2
        shifts+=[x-y for x in c for y in w]*2
        shifts+=list(c)*3+[-s]*3
        shifts+=[c[i]+c[j]-s for i in range(3) for j in range(i,3)]
        total=2*sum(map(abs,shifts))
        check(len(shifts)==45,"roster")
        vals[total]+=1
    check(vals=={80:18,92:12},"cube")
    print("Alternative absolute weight shifts",sorted(vals.items()))


def crossing():
    # A collision across strings in Sym^n(5) at an arbitrarily small
    # traceless diagonal perturbation. Pair original positions 1 and 4.
    X=(1,1,1,-3,0)
    for n in (2,5,19,10001,10**8):
        diff=(n,1-n,0,0,-1)
        t=Q(1,2*n-1)
        slope=(-t,t,0,0,0)
        pair=lambda x:sum(a*b for a,b in zip(diff,x,strict=True))
        check(sum(diff)==sum(slope)==0 and pair(X)==1 and diff[4],"labels")
        check(pair(slope)==-1 and 4-2*t>0,"crossing")
        if n>=10001:
            check(t<=Q(1,20000),"crossing size")
    print("Cross-string collision passed")


def joint():
    check(8*(1+Q(22,7)**2/(3*Q(398,100)**2))<10,"strings")
    check(16*Q(202,100)/2<17,"neutral allowance")
    # Verify the lower floor also with the integer quadrature. Derivative
    # signs and d allowance as in sharp.unit; other values from its table.
    for physical in (False,True):
        if physical:
            lower=integrate((1005,990,505,200),7,7,2,physical=True)[1]-frac(75,10**6)
            para=(1064633,132798,8762953,7511610,157568)
        else:
            lower=integrate((1005,990,505,195),7,7,2)[1]
            para=(1063859,119520,8769015,7507080,156646)
        check(lower.l*1000>92*D,"nonzero floor")
        a,b,L,U,V=(Q(t,10**6) for t in para)
        # (generator radius /1e6, shape bound /1e6, increase /1e6,
        #  K/G in thousandths, two vacuum margins and two prepared
        #  margins in thousandths). eps=1e-4 for the phase transform.
        for row in [(100,0,7000,0,33,13,32,13),(0,50,3000,5,45,26,22,3),
                    (50,20,4700,2,44,24,34,15)]:
            d,r,c=(Q(t,10**6) for t in row[:3])
            K=Q(row[3],1000)
            v=3*d+(Q(8,3)+17*d)*r
            check(v<Q(92,1000) and (1+a+c)*v<c*Q(92,1000),"null")
            err=Q(3,10)*92*d+240*r
            g=Q(51,49)
            excess=Q(49,50)*(L-err)-g*Q(51,50)*((a+c)*(U+err)+b*V)
            eps=Q(1,100000)
            h=Q(1001,1000)
            p=lambda x:g*((1+eps)*x+h*K)+h*K
            y=((1-eps)*(L-err)-h*K)/g-h*K
            prepared=(1-eps)*y-(1+eps)*((a+c)*p(U+err)+b*p(V))
            check(excess>Q(row[4+physical],1000),"excess")
            check(prepared>Q(row[6+physical],1000),"prepared")
            print("physical" if physical else "comoving",*row[:4],
                  "lower, millionths",int(excess*10**6),int(prepared*10**6))


if __name__=="__main__":
    cover()
    compact()
    tail()
    patterns()
    cube()
    crossing()
    joint()
    print("Direction and joint perturbation bounds passed")
