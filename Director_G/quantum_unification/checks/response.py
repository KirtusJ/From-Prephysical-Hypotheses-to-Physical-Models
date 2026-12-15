"""Interval evaluation of a temporal quadrature in the massless scalar field."""
from argparse import ArgumentParser
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import json

from flint import arb, acb, ctx

sizes=(12,16,20,24,32,48,64,96,128,192,256,384,512)


def need(ok,problem):
    if not ok:
        raise RuntimeError(problem)


def rounded(x,places):
    z=(x*10**places+arb(1)/2).floor().unique_fmpz()
    need(z is not None,'inconclusive rounding')
    return int(z)


def moment(n,j,k):
    """Integral u^(j-n) sin^(2n)(u) exp(iku), k = 0 or 1."""
    r=n-j
    need(n>0 and not n%2 and r>=2 and j in (3,4) and k in (0,1),'invalid')
    # Sum real logarithms and the jump across zero separately with integer coefficients.
    coefficients={}
    jump=0
    exact=0
    for i in range(2*n+1):
        a=2*(i-n)+k
        if not a:
            continue
        c=(-1)**i*comb(2*n,i)*a**(r-1)
        exact+=c
        jump+=c if a>0 else -c
        coefficients[abs(a)]=coefficients.get(abs(a),0)+c
    need(exact==0,'residue')
    z=sum(arb(a).log()*c for a,c in coefficients.items() if c)
    rotate=acb(0,-1)**((r-1)%4)
    value=(-1)**r*rotate*acb(z,-arb.pi()*jump/2)/(4**n*factorial(r-1))
    if k==0:
        need(value.real>0 and value.imag.is_zero(),'normalization')
    return value


def limits():
    ctx.prec=220
    # Rational bracketing followed by monotone subdivision.
    lo,hi=arb(2),arb(5)/2
    for _ in range(142):
        mid=(lo+hi)/2
        f=(mid/2).tan()-mid
        if f>0:
            hi=mid
        elif f<0:
            lo=mid
        else:
            raise RuntimeError('stationary point')
    root=lo.union(hi)
    slope=2*(1-root.cos())/root
    return [rounded(v,14) for v in (root,slope,arb.pi()**2/4)]


@lru_cache(None)
def compute(n):
    ctx.prec=256+3*n
    I=moment(n,3,0).real
    mean=moment(n,4,0).real/I
    rho=moment(n,3,1)/I
    need(abs(rho)<1 and mean>0,'complex overlap')
    # At r=lambda=E=1, N=n^2 and epsilon=n*mean.
    N=n*n
    w=1+(1-rho*rho)/(N*n*mean)
    ov=(1/w)**(N//2)
    # Evaluate the real part a second way by using modulus and phase.
    polar=(abs(w)**(-N//2))*(w.arg()*(N//2)).cos()
    need(polar.overlaps(ov.real),'phase')
    s=2*(1-ov.real)
    need(0<s and s<4 and (n*s)<arb('1.45'),'response')
    return [n,*[rounded(v,12) for v in (mean,rho.real,rho.imag,s,n*s)],
            *[rounded(v,6) for v in (mean,rho.real,rho.imag)]]


def result():
    roots=limits()
    data=[compute(n) for n in sizes]
    need(all(v[5]*100<roots[1] for v in data),'upper bound')
    return dict(units='root, slope and variance times 10^14, first five data columns times 10^12, guest columns times 10^6',
                constants=roots,columns=['n','mean_over_n','rho_re','rho_im','squared','n_times_squared_response',
                                         'guest_mean','guest_re','guest_im'],rows=data)


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    rec=result()
    if args.save:
        args.save.write_bytes((json.dumps(rec,indent=2)+'\n').encode())
    print('PASS interval response',len(rec['rows']),rec['constants'])
