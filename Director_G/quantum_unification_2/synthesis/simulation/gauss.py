"""Independent comparison for all charges using Gauss nodes and a complex disk bound.

Run with Python 3.11+ and python-flint 0.9.0. This file imports no solver
or quadrature routines from the study. Interval enclosures use real balls.
The Legendre nodes are checked by sign brackets and weights recomputed.
See the accompanying proof for the uniform analytic remainder.
"""
from flint import arb as R, ctx
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache


def check(p, name):
    if not p:
        raise ArithmeticError(name)


def rad(x):
    return R(0, 1)*x


def over(x, y):
    return R(x)/y


ORDER=22
I1=(2,54,12,10,12)
I2=(22,24,24,8,12)


def disk():
    # Allow |S-.10|<=.25, |Z|<=.4 and complex d on radius .025.
    # m, A, tau remain real. This radius is needed for d partials.
    kmax=R.pi()*over(505,1000)
    kmin=R.pi()*over(495,1000)
    s=over(35,100)*over(1025,1000)**2
    z=over(41,100)
    m=over(1005,1000)
    d=over(23,100)
    b=m*(1+d)
    a=m*over(83,100)
    B=over(995,1000)*over(117,100)
    C=over(995,1000)*over(77,100)
    im=m/40
    check(C*C-im*im-z*z-s>over(4,100),"real x^2")
    check(B*B-im*im-z*z-s>over(8,10),"real y^2")
    check(over(990,1000)**2-(m*d)**2>0,"real unit drive square")
    xmax,ymax,rmax=over(86,10),over(145,100),over(41,10)
    check((over(808,100)+z)**2+s+a*a<xmax**2,"x modulus")
    check(s+z*z+b*b<ymax**2,"y modulus")
    check(over(404,100)**2+(m*d)**2<rmax**2,"drive modulus")
    ax=kmin*over(4,100).sqrt()
    ay=kmin*over(8,10).sqrt()
    check(ax>over(3,10) and ay>over(13,10),"sinh denominator")
    f=((2*kmax*rmax).exp()+(kmax*(xmax+ymax)).exp())/(2*ax*ay)
    check(f<10**8 and ((kmax*z).exp()+1)/(2*ay)<2,"complex majorant")
    wmin=over(198,100)-z/2
    re=wmin*wmin-(z*z+s)/4
    check(re>3,"scaled root")
    gamma=(s+a*a)/(wmin+re.sqrt())+2*(m*d)**2/over(198,100)
    loss=kmax*gamma*(kmax*(z+gamma/2)).exp()/(2*ay)
    check(gamma<over(37,100) and loss<1,"loss majorant")
    check(Q(4*10**8*40,4**(2*ORDER))*Q(4,3)<Q(1,10**15),"Taylor tails")


def leg(n, x):
    a,b=R(1),x
    for j in range(1,n):
        a,b=b,((2*j+1)*x*b-j*a)/(j+1)
    return a,b


def nodes(n):
    result=[]
    for j in range(n):
        t=R.legendre_p_root(n,j)
        a,b=t-over(1,10**28),t+over(1,10**28)
        check(leg(n,a)[1]*leg(n,b)[1]<0,"root bracket")
        x=a.union(b)
        check(-1<x<1 and (not result or x<result[-1][0]),"distinct roots")
        # Weights for normalized integration on [-1,1].
        w=(1-x*x)/(n*leg(n,x)[0])**2
        check(w>0,"positive weights")
        result.append((x,w))
    for j in range(2*n):
        m=sum(w*x**j for x,w in result)
        check(m.contains(over(1-j%2,j+1)),"Legendre moments")
    return result


@lru_cache(None)
def cells(n):
    pts=nodes(n)
    return [(over(1,10)+x/20,y/10,a*b) for (x,a),(y,b) in product(pts,repeat=2)]


def mean(ph, par, q, diff=False):
    m,A,tau,d=par
    k=R.pi()*tau
    ell=(1+d)*5/6 if ph else R(1)
    v=over(5,6) if ph else R(0)
    b=m*(1+d)
    a=m*(1-d)
    if q is not None:
        h=A*q
        r=(h*h+(m*d)**2).sqrt()
        U=2*k*r
        a0=U.cosh()
        da0=U.sinh()*(2*k*m*m*d/r)
    f=R(0)
    for S,Z,w in cells(ORDER):
        s=S*ell**2
        z=Z*ell
        y=(s+z*z+b*b).sqrt()
        Y=k*y
        sy=Y.sinh()
        if q is None:
            check(not diff,"limit")
            f+=w*((-k*z).exp()-(-Y).exp())/(2*sy)
            continue
        x=(s+(z+2*h)**2+a*a).sqrt()
        X=k*x
        sx=X.sinh()
        prob=(a0-(X-Y).cosh())/(2*sx*sy)
        if diff:
            dX=k*(v*ell*S+(z+2*h)*v*Z-a*m)/x
            dY=k*(v*ell*S+z*v*Z+b*m)/y
            rate=(da0-(X-Y).sinh()*(dX-dY))/(2*sx*sy)
            prob=rate-prob*(X.cosh()/sx*dX+Y.cosh()/sy*dY)
        f+=w*prob
    return f+rad(over(1,10**15))


def par(maximize, d):
    sign=1 if maximize else -1
    return over(1000-5*sign,1000),over(100+sign,100),over(100-sign,200),d


def dot(row,vals):
    return sum(a*b for a,b in zip(row,vals,strict=True))


def expansion(ph,maximum,n=16):
    # At the selected m,A,tau check each closed d cell.
    q1=[]
    weighted=[]
    cap=[]
    for j in range(n):
        d=over(195*n+10*j,1000*n).union(over(195*n+10*(j+1),1000*n))
        v=[mean(ph,par(maximum,d),q,True) for q in range(5)]
        q1.append(v[1].lower())
        cap.append(v[1].upper())
        weighted.extend(dot(row,v).upper() for row in (I1,I2))
    check(min(q1)>over(5,10**4),"unit d sign")
    check((max(cap)<over(5,1000) if ph else min(q1)>over(15,1000)),
          "bin migration")
    check(max(weighted)<-1,"weighted d sign")
    print("d slopes",int(ph),int(maximum),min(q1).str(7),max(weighted).str(7))


def loss(ph, maximum, t):
    # t = 1/q. The kinematic difference is evaluated at the exact
    # corner. Use monotonicity in the argument of the exponential
    # integral J, whose value at 0 is 1, without any series cut.
    m,A,tau,d=par(maximum,over(195 if maximum else 205,1000))
    k=R.pi()*tau
    ell=(1+d)*5/6 if ph else R(1)
    H=2*(m*d)**2/((A*A+(t*m*d)**2).sqrt()+A)
    f=R(0)
    for S,Z,w in cells(ORDER):
        s=S*ell**2
        z=Z*ell
        V=s+(m*(1-d))**2
        y=(s+z*z+(m*(1+d))**2).sqrt()
        a=2*A+t*z
        gamma=V/((a*a+t*t*V).sqrt()+a)-H
        check(gamma>0,"gamma")
        lo,hi=(k*t*gamma).lower(),(k*t*gamma).upper()
        top=R(1) if lo<=0 else -(-lo).expm1()/lo
        J=top.union(-(-hi).expm1()/hi)
        f+=w*(k*gamma)*(-k*z).exp()*J/(2*(k*y).sinh())
    return f+rad(over(1,10**15))


def all_large(ph, a, n=32):
    floor=min((loss(ph,True,t)-a*loss(ph,False,t)).lower()
              for j in range(n) for t in (over(j,2*n).union(over(j+1,2*n)),))
    corr=2*a*(-R.pi()*over(495,1000)*over(65,10)).exp()
    print("scaled, tail, net",floor.str(10),corr.str(10),(floor-corr).str(10))
    return floor-corr


def contrast(ph, *, include_table=False):
    # First derivatives in m,A,tau and the neutral d derivative are
    # handled by the elementary inequalities in the proof.
    h,l=over(205,1000),over(195,1000)
    l0,l1=[mean(ph,par(False,l),q) for q in (0,1)]
    h0,h1=[mean(ph,par(True,h),q) for q in (0,1)]
    lowpar=par(False,h)
    highpar=par(True,l)
    li=mean(ph,lowpar,None)
    hi=mean(ph,highpar,None)
    L=dot(I1,[mean(ph,lowpar,q) for q in range(5)])
    U=dot(I2,[mean(ph,highpar,q) for q in range(5)])
    cmin=dot(I2,[mean(ph,lowpar,q) for q in range(5)])
    bstar=((L*cmin).sqrt()-U)/((L*cmin).sqrt()+U)
    if not ph:
        check(abs(cmin-over(706421186025,10**11))<over(1,10**11),"pair minimum")
        check(abs(bstar-over(2363882909,10**11))<over(1,10**11),"pair tolerance")
    print("Cmin bstar",cmin.str(15),bstar.str(15))
    V=90*h0
    check(0<l0<li and 1<U/V<li/l0,"cone")
    alpha=(hi-h0)/(li-l0)
    beta=h0/l0-alpha
    a=over(1064633 if ph else 1063859,10**6)
    b=over(132798 if ph else 119520,10**6)
    check(0<alpha<a and 0<beta<b,"upward slopes")
    unit=alpha*l1+beta*l0-h1
    check(unit>over(25838 if ph else 1414,10**8),"unit comparison")
    check(l1>over(92,1000) and h0<over(18,10000) and hi<over(13,100),"scale")
    Z=a*U+b*V
    margin=over(49,50)*L-over(51**2,50*49)*Z
    crit=(L.sqrt()-Z.sqrt())/(L.sqrt()+Z.sqrt())
    check(margin>over(7548 if ph else 9505,10**5),"margin")
    bound=2220635 if ph else 2277946
    check(over(bound,10**8)<crit<over(bound+2,10**8),"critical error")
    check((crit>over(222063611 if ph else 227794702,10**10) and
           crit<over(222063613 if ph else 227794705,10**10)),"critical digits")
    # Outward tolerance attached to each decimal in the manuscript.
    centers=(147079097,174050067,9282652816,9891596543,12109472439,12900348251,876901542856,750707963793,15664506011,106385886334,11951845140)
    if ph:
        centers=(146208607,175074439,9289962680,9883971675,12104176427,12905912680,876295324651,751160896776,15756699533,106463225461,13279683550)
    table=(l0,h0,l1,h1,li,hi,L,U,V,alpha,beta)
    for x,c in zip(table,centers,strict=True):
        check(abs(x-over(c,10**11))<over(1,10**11),"printed extrema")
    print("l0,h0,linf,hinf,l1,h1")
    for x in (l0,h0,li,hi,l1,h1):
        print(x.str(14))
    print("L,U,V,slopes,clearance,margin,relative error")
    for x in (L,U,V,alpha,beta,unit,margin,crit):
        print(x.str(14))
    if include_table:
        return table
    return a


def derivative_checks():
    # Rational and ball constants for the pointwise comparisons.
    kmin,kmax=R.pi()*over(495,1000),R.pi()*over(505,1000)
    amin,amax=over(795,1000),over(805,1000)
    bmin,bmax=over(1195,1000),over(1205,1000)
    mlo,mhi=over(995,1000),over(1005,1000)
    dlo,dhi=over(195,1000),over(205,1000)
    plo=over(5,100)*(bmin*5/6)**2
    p=over(16,100)*(bmax*5/6)**2
    check(p<over(162,1000) and p<(mlo*amin)**2,"momentum")
    xm0=amin/(1+p/(mlo*amin)**2).sqrt()
    ym=bmin/(1+p/(mlo*bmin)**2).sqrt()
    check(xm0>over(70,100) and ym>over(113,100),"neutral mass")
    check(1/(kmin*mlo*dlo).tanh()<over(35,10),"neutral coth")
    check(dhi+(bmax-xm0)/2<over(46,100),"neutral v rate")
    check(mlo*mlo*amin>p/bmin and p+(mhi*amax)**2<1,"neutral d")
    ylo,yhi=over(1205,1000),over(1280,1000)
    check(plo+(mlo*bmin)**2>ylo**2 and p+(mhi*bmax)**2<yhi**2,"y")
    lo,zh=over(99,100),over(101,1000)
    check(bmax/12<zh,"z")
    V=over(81,100)
    check((mhi*amax)**2+over(15,100)*(bmax*5/6)**2<V,"V")
    check((2+zh/lo)*dhi<amin,"sign A")
    check(mhi*amax**2/(2*lo-zh)<over(35,100),"charged x")
    check(mhi*dhi**2/lo<over(43,1000),"charged r")
    check(zh+V/(2*(2*lo-zh))<over(32,100),"charged c")
    check(1/(kmin*(ylo-over(32,100))/2).tanh()<2,"charged coth")
    # d for q>=2.
    w=4*lo-zh
    ch=zh+V/(2*w)
    P=1/((kmin*(ylo-ch)).exp()-1)
    cy=(mlo*mlo*bmin)/yhi
    cx=over(1,12)+mhi**2*amax/w+mhi**2*dhi/lo
    check(P<over(27,100) and cy>over(92,100) and cx<over(51,100),"d")
    # Test exactly the rounded inequalities displayed in the text.
    check(kmin*(over(73,100)*over(92,100)-over(127,100)*over(51,100))>
          over(3,100),"d margin")
    check(12*kmax/((kmin*over(65,10)).exp()-1)<over(1,100),"d tail")


def main():
    ctx.prec=155
    disk()
    derivative_checks()
    for ph in (False,True):
        print("physical" if ph else "comoving")
        expansion(ph,False)
        expansion(ph,True)
        a=contrast(ph)
        check(all_large(ph,a)>over(13 if ph else 21,10**5),"scaled comparison")
    print("Independent comparison passed")


if __name__=="__main__":
    main()
