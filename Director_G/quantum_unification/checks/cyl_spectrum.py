"""Continuum predictions for a triangular-axis coherent displacement and a time filter."""
from pathlib import Path
from functools import lru_cache
from math import comb, factorial
import json
from argparse import ArgumentParser
from flint import arb, acb, ctx

grid=(1,2,4,8,16,32,64)  # four times bR
order=72
places=12


def require(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def nearest(x,p=places):
    v=(x*10**p+arb(1)/2).floor().unique_fmpz()
    require(v is not None,'rounding: '+str(x))
    return int(v)


def spline(s,a):
    """s times the integral of (a-t)^3/(s^2+t^2) over [0,a]."""
    v=(a/s).atan()
    w=s*(1+(a/s)**2).log()/2
    return a**3*v-3*a*a*w+3*a*(a*s-s*s*v)-(s*a*a/2-s*s*w)


@lru_cache(None)
def photon(index,A):
    if index==0:
        return arb(1)
    s=arb(4*index)/A
    ans=(spline(s,4)-4*spline(s,2))/(16*arb.pi())
    require(0<ans and ans<1,'Laplace transform')
    return ans


@lru_cache(None)
def moment(index,A):
    return (photon(index,A)-1).exp()


def series(A,n,p):
    """E[L^(-2p) sin(pi L)^(2n)], p no larger than n."""
    require(0<=p<=n<=4,'order')
    terms=[]
    for j in range(n,order+1):
        # Trigonometric power reduction, with the vanishing lower terms removed.
        a=sum(2*(-1)**k*comb(2*n,n-k)*(2*k)**(2*j) for k in range(1,n+1))
        h=(-1)**j*a*arb.pi()**(2*j)/(4**n*factorial(2*j))
        terms.append(h*moment(2*(j-p),A))
    e=(2*n*arb.pi())**(2*order+2)/factorial(2*order+2)
    require(e<arb(2)**-90,'Taylor budget')
    return sum(terms)+arb(0,e)


def predictions(A):
    p=series(A,1,0)
    q=series(A,2,0)
    s=series(A,1,1)/p
    t=series(A,2,1)/q
    w=series(A,2,2)/q
    e=1-moment(1,A)
    require(0<q and q<p and p<1-arb(-1).exp(),'success')
    require(1<t and 1<s and t*t<w,'conditional moments')
    require(0<e and e<1,'physical energy')
    return [A]+[nearest(v) for v in (e,p,s,q,t,w)]+[nearest(v,5) for v in (p,q)]


def output():
    ctx.prec=302
    return dict(order=order,columns=['four_bR','energy_over_cap','P1','G1','P2','G2','G2_second',
        'P1_guest','P2_guest'],scales=[0,12,12,12,12,12,12,5,5],rows=[predictions(A) for A in grid],
        laplace_5=[[A,*[nearest(moment(2*k,A),5) for k in range(1,35)]] for A in grid])


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data=output()
    if args.save:
        args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS cylinder',len(data['rows']),data['order'],[v[-2:] for v in data['rows']])
