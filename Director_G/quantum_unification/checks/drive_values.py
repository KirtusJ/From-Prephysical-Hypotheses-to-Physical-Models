"""Interval bounds for the clock law and the triangular coefficient experiment."""
from argparse import ArgumentParser
from pathlib import Path
from flint import acb, arb, ctx
import json


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


def rnd(x, places):
    v=(x*10**places+arb(1)/2).floor().unique_fmpz()
    check(v is not None, 'inconclusive rounding '+str(x))
    return int(v)


def clock(cost, theta):
    a=arb(cost)/32
    h=arb(theta)
    pi=arb.pi()
    cap=h*(1-(-2*a).exp())
    if cap>pi:
        x=-(1-pi/h).log()
        p=arb(1)/2
        z=pi
        d=arb(1)
        perfect=1
        check(0<x and p*x<a, 'unavailable antipodes')
    else:
        check(cap<pi, 'unresolved threshold')
        low=2*a
        high=arb(30) if h<pi else -(1-pi/h).log()
        def sign(t):
            q=(-t).exp()
            v=h*(1-q)/2
            return (t-2*a)*v.sin()-t*(t-a)*h*q*v.cos()
        check(sign(low)<0 and sign(high)>0, 'root not bracketed')
        for _ in range(148):
            mid=(low+high)/2
            value=sign(mid)
            if value<0:
                low=mid
            else:
                check(value>0,'failed bisection')
                high=mid
        x=low.union(high)
        p=a/x
        z=h*(1-(-x).exp())
        d=2*(p*(1-p)).sqrt()*(z/2).sin()
        check(0<p and p<arb(1)/2 and 0<z and z<pi and 0<d and d<1,'range')
        perfect=0
        # Check the signs and both contact conditions of the supporting function.
        r=1-p+p*acb(0,z).exp()
        phi=r.arg()
        lam=(h-z)*(z-phi).sin()
        check(0<phi and phi<z and lam>0, 'dual slopes')
        check((phi.cos()-(z-phi).cos()-lam*x).contains(0), 'contacts')
        check((abs(r)**2+d*d-1).contains(0),'overlap relation')
        check((phi.cos()-lam*a-abs(r)).contains(0),'dual value')
    width=pi/z-1 if not perfect else arb(0)
    values=[x,p,d,(1+d)/2,width,d*d]
    return dict(cost32=cost,theta=theta,perfect=perfect,
                scaled12=[rnd(t,12) for t in values],
                display=[rnd(t,6) for t in values[:-1]],
                guest=[1,cost,theta,perfect,rnd(x,3),rnd(p,3),rnd(d*d,8)])


def drive(k, f):
    z=arb(f)/4
    # Continuous limits of the two removable poles.
    if z==k:
        c=acb(0,2*arb.pi()*k*k)
    elif z==k+1:
        c=acb(0,-2*arb.pi()*k*k)
    else:
        c=k*k*(acb(0,2*arb.pi()*z).exp()-1)/((1+k-z)*(z-k))
    if f==2:
        check((c.real-arb(32)/15).contains(0) and c.imag.contains(0),'half frequency')
    return dict(k=k,z4=f,scaled12=[rnd(t,12) for t in (c.real,c.imag)],
                guest=[2,k,f,rnd(c.real,6),rnd(c.imag,6)])


def output():
    ctx.prec=292
    visits=[drive(k,f) for k in (-2,2) for f in (-8,-4,0,2,4,5,8,12)]
    laws=[clock(a,t) for a in (1,4,16,64) for t in (1,3,5,9)]
    d=arb(2).sqrt()/2
    b=(3*d-d**3)/2
    energy=-sum(c*(1-arb(j)/4).log() for j,c in enumerate((1,3,3,1)))/8
    check(energy<arb(9)/16 and d<b and b<1,'band comparison')
    return dict(columns=['x','p','bias','success','width_ratio','bias_squared'],
                bisections=148,clock=laws,transfer=visits,
                bands=[rnd(t,12) for t in (d,b,energy)],
                band_display=[rnd(t,6) for t in (d,b,energy)])


def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data=output()
    path=Path(__file__).with_suffix('.json')
    if args.save:
        args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    else:
        check(json.loads(path.read_bytes())==data,'host record mismatch')
    print('PASS',len(data['clock']),len(data['transfer']),data['band_display'])


if __name__=='__main__':
    main()
