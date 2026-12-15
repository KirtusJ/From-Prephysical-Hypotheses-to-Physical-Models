"""Independent integration of the triangular example and its limits."""
import json
from pathlib import Path
from math import factorial
from functools import lru_cache
from argparse import ArgumentParser
from flint import arb,acb,ctx


def require(ok,s):
    if not ok:
        raise ArithmeticError(s)


def nearest(x,d=12):
    y=(x*10**d+arb(1)/2).floor().unique_fmpz()
    require(y is not None,'rounding '+str(x))
    return int(y)


def limits():
    ctx.prec=175
    pi=arb.pi()
    mean=3*arb(2).log()/pi
    C=3/(8*pi)
    z=3*arb(1)/4+mean*mean
    norm=3/pi*arb(-1).exp()
    a=arb(38)
    arr=[]
    small=[]
    def calc(k,p,far):
        # Large bR coefficient: v^-4 sin^4(pi exp(-v)) exp(2pv).
        # Small bR coefficient: sin^(2k)(pi exp(-v)) exp(2pv), p<k.
        def left(v,analytic):
            z=pi*(1-(-v).exp())
            x=z.sinc()*pi*(-v/2).exp()*(v*acb(0,1)/2).sinc()
            return x**4*(2*p*v).exp()
        def right(v,analytic):
            y=(pi*(-v).exp()).sinc()*pi
            value=y**(2*k)*(-2*(k-p)*v).exp()
            return value/v**4 if far else value
        if far:
            y=acb.integral(left,0,1)+acb.integral(right,1,a)
        else:
            y=acb.integral(right,0,a)
        require(y.imag.contains(0),'real integral')
        high=pi**(2*k)
        if p==k:
            require(far and k==2,'power law')
            tail=high/(3*a**3)
            error=tail*2*pi*pi*(-2*a).exp()/3
            return (y.real+tail+arb(0,error))*3*C
        error=high*(-2*(k-p)*a).exp()/(2*(k-p))
        return (y.real+arb(0,error))*(3*C if far else norm)
    arr=[calc(2,p,True) for p in (0,1,2)]
    small=[calc(k,p,False) for k,p in ((1,0),(2,0),(2,1))]
    u=arr[1]/arr[0]
    v=arr[2]/arr[0]
    require(u>1 and v>u*u,'nondegenerate limit')
    labels=['tail','A1','first_mean_log','A20','A21','A22','second_mean',
            'second_moment','B10','B20','B21']
    vals=[C,pi*pi*z,6*C/z,*arr,u,v,*small]
    return dict(scale=12,values=dict(zip(labels,map(nearest,vals),strict=True)))


@lru_cache(None)
def direct_moment(num,den):
    if num==0:
        return arb(1)
    s=arb(num)/den
    # Integrate 3/(pi*s) times sinc(v/s)^4 exp(-v), v=s*u.
    def f(v,analytic):
        return (v/s).sinc()**4*(-v).exp()
    y=acb.integral(f,0,98,rel_tol=arb(2)**-118,abs_tol=arb(2)**-117)
    require(y.imag.contains(0),'Laplace')
    value=(y.real+arb(0,arb(-98).exp()))*3/(s*arb.pi())
    return (value-1).exp()


def rows():
    ctx.prec=190
    # Expand a single sin^2 factor. Square by convolution for the second filter.
    u=arb.pi()*2
    m=39
    tail=u**(2*m+2)/factorial(2*m+2)/2
    require(tail<arb('1e-45'),'truncation')
    sin=[arb(0)]+[(-1)**(i+1)*u**(2*i)/(2*factorial(2*i)) for i in range(1,m+1)]
    conv=[arb(0)]*(2*m+1)
    for i,x in enumerate(sin):
        for j,y in enumerate(sin):
            conv[i+j]+=x*y
    seq=[]
    for A in [1,2,4,8,16,32,64]:
        def lap(k):return direct_moment(4*k,A)
        def evalpoly(c,p):
            t=sum(c[j]*lap(2*(j-p)) for j in range(p,len(c)))
            # Pointwise error after dividing by L^(2p), using 0<L<=1.
            return t+arb(0,tail*(2+tail))
        P1=evalpoly(sin,0)
        P2=evalpoly(conv,0)
        ratios=[1-lap(1),P1,evalpoly(sin,1)/P1,P2,evalpoly(conv,1)/P2,evalpoly(conv,2)/P2]
        seq.append([A,*map(nearest,ratios),nearest(P1,5),nearest(P2,5)])
    return seq


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    u=limits()
    print('limits',u,flush=True)
    rows2=rows()
    data=json.loads((Path(__file__).parent/'cyl_spectrum.json').read_bytes())
    require(data['rows']==rows2,'independent comparison')
    if args.save:
        args.save.write_bytes((json.dumps(u,indent=2)+'\n').encode())
    print('PASS direct cylinder',len(rows2))
