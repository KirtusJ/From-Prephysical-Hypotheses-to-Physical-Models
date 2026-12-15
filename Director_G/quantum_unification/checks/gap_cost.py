"""Validated enclosures for the stationary energy infimum in Q14.B.

Requires python-flint. The integral and both error estimates are given in
the numerical appendix of the research manuscript. No divergent vacuum
integral is numerically subtracted. The decimal output is outward rounded.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
from flint import arb, ctx


def need(ok, label):
    if not ok:
        raise RuntimeError(label)


def val(q):
    return arb(q.numerator)/q.denominator


def u(t):
    return (t/2*(t/2).coth()-1)/t**2


def rule(n):
    rows=[arb.legendre_p_root(n,i,weight=True) for i in range(n)]
    need(all(-1<t and t<1 and w>0 for t,w in rows),'nodes and weights')
    for k in range(2*n):
        need(sum(w*t**k for t,w in rows).contains(arb(1+(-1)**k)/(k+1)),
             ('Gauss moment',n,k))
    return rows


def energy(mu, rows, extra=128):
    """Use the divided difference form for the mass mu>0, spatial gap one."""
    need(mu>0 and extra>=16,'domain')
    m=val(mu)
    um=u(m)
    need(0<um and um<arb(1)/12,'coefficient')
    n=len(rows)
    L=mu+extra
    l=Q(0)
    total=arb(0)
    err=arb(0)
    panels=0
    while l<L:
        r=min(L,l+max(mu,l)/6)
        c=(r+l)/2
        h=(r-l)/2
        need(144*h*h<=mu*mu+c*c,'Cauchy radius')
        a=val(c)
        w=val(h)
        tc=(m*m+a*a).sqrt()
        M=(1+tc)**2*(40+m*m)*(40+2*tc*tc)**2/(8*tc*tc)
        err+=4*w*M*4/(3*4**(2*n))
        for z,weight in rows:
            s=a+w*z
            t=(m*m+s*s).sqrt()
            D=(um-u(t))/(s*s)
            need(s>0 and D>0 and D.is_finite(),'divided difference')
            total+=w*weight*(1+t/2+um*t*t)/(t.expm1()*t*D)
        panels+=1
        l=r
    x=val(L)
    tail=5*(40+m*m)*(-x).exp()*(x**3+3*x*x+6*x+6)
    enclosure=(total+arb(0,err.upper())+arb(0,tail.upper()))/(2*arb.pi()**2)
    need(enclosure>0 and enclosure.is_finite(),'stationary cost')
    return enclosure,panels


def coefficient(mu):
    """Pole contribution to the short-time expansion."""
    m=val(mu)
    a=1/u(m)
    # phi'(im), computed using the two entire numerator functions.
    product=(a+m*m)**2-(a*m/2)**2
    deriv=m*m*(m*m-a*(a/4-3))/(2*product)
    need(deriv>0,'positive imaginary-node derivative')
    b=m*m/(4*arb.pi()*deriv)
    return b


def normalization(mu,b):
    """Compare the real-axis, pole and divided-difference formulas."""
    m=val(mu)
    a=1/u(m)
    # L_m(m) is minus the derivative in m^2.
    L=(2*m*m*u(m)-m/2*(m/2).coth()+m*m/4/(m/2).sinh()**2)/(2*m**4)
    c=(1+m/2+m*m*u(m))/(4*arb.pi()*m*m.expm1()*L)
    need(c>0 and c.overlaps(b) and abs(c-b)<b*arb('1e-24'),'endpoint residue')
    for scale in (Q(65,64),Q(3,2),Q(5,2)):
        t=m*val(scale)
        q=t*t+a
        r=a*t/2
        numerator=((q*q-r*r)-(-t).exp()*(q+r)**2)/2
        I=arb.pi()*numerator/(t**3*(t*t-m*m))
        S=q*(t/2).sinh()-r*(t/2).cosh()
        A=S/(t*t*(t*t-m*m))
        real=I/(A*A)
        pole=arb.pi()*t*(t*t-m*m)*(q+r)*(-t/2).exp()/S
        divided=2*arb.pi()*(1+t/2+u(m)*t*t)*(t*t-m*m)/(t*t.expm1()*(u(m)-u(t)))
        for term in (pole,divided):
            need(real>0 and term.overlaps(real) and abs(real-term)<real*arb('1e-24'),
                 ('normalization',str(mu),str(scale)))


def bounds(v, precision=13):
    e=0
    while v>=10:
        e+=1
        v=v/10
    while v<1:
        e-=1
        v=v*10
    scale=10**precision
    lo=int((scale*v).lower().floor().fmpz())
    hi=int((scale*v).upper().ceil().fmpz())
    need(hi-lo==1 and arb(lo)<v*scale and v*scale<arb(hi),'interval width')
    return [str(t//scale)+'.'+str(t%scale).rjust(precision,'0')+'e'+str(e)
            for t in (lo,hi)]


def run():
    ctx.prec=256
    tab=[]
    rules=(rule(48),rule(57))
    for mu in (Q(1,1024),Q(1,16),Q(1,4),Q(1),Q(4),Q(16),Q(64)):
        v,j=energy(mu,rules[0])
        w,k=energy(mu,rules[1],extra=157)
        need(v.overlaps(w),'quadrature comparison')
        b=coefficient(mu)
        normalization(mu,b)
        v=v.union(w)
        tab.append(dict(mu=str(mu),panels=[j,k],stationary=bounds(v),
                        short_time_gain=bounds((arb.pi()*b)**2)))
    return dict(precision_bits=ctx.prec,resolvent_scales=["65/64","3/2","5/2"],orders=[48,57],table=tab)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',type=Path)
    args=parser.parse_args()
    result=run()
    if args.save:
        args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS energy integrals and residue constants at',len(result['table']),'masses')
