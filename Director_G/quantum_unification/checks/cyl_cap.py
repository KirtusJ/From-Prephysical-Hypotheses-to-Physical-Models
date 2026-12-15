"""Rigorous finite reading brackets at bR=2 by Poisson lattice rounding."""
from flint import arb, ctx
from pathlib import Path
import json
from argparse import ArgumentParser

grid=128
heights=(1,2,4,8,12,16,24,32)
scale=10**12
unit=1<<110


def require(ok,s):
    if not ok:
        raise ArithmeticError(s)


def down(x):
    y=x.floor().unique_fmpz()
    require(y is not None,'cell rounding')
    return int(y)


def bounds(n,m):
    # Each lower w is placed at the right endpoint and each upper at the left.
    # The one-photon density has fourth derivative bounded by 3*4^4/pi.
    h=arb(1)/m
    err=3*256*h**5/(2880*arb.pi())
    a=3/arb.pi()
    lower=[0]
    upper=[]
    def q(i):
        return a*(h*i/2).sinc()**4
    x=q(0)
    for i in range(n):
        y=q(2*i+2)
        part=(x+4*q(2*i+1)+y)*h/6
        lower.append(max(0,down(unit*(part-err))))
        upper.append(1+down(unit*(part+err)))
        x=y
    require(sum(lower)<unit,'mass')
    return lower[:n],upper


def law(weights,ceil):
    # [z^j] exp(sum(w_k z^k)-1), with outward rounding at each coefficient.
    q=unit*(arb(weights[0])/unit-1).exp()
    data=[down(q)+int(ceil)]
    w=[k*u for k,u in enumerate(weights)]
    for j in range(1,len(weights)):
        s=sum(a*b for a,b in zip(w[1:j+1], reversed(data),strict=True))
        d=j*unit
        data.append((s+d-1)//d if ceil else s//d)
    return data


def output(m=grid):
    ctx.prec=187
    n=m*max(heights)
    lo,hi=bounds(n,m)
    lower=law(lo,False)
    upper=law(hi,True)
    require(all(x>=0 for x in lower+upper),'order')
    factor=[1-(-arb(k)/m).exp() for k in range(1,n+1)]
    rows=[]
    for h in heights:
        N=m*h
        def value(seq):
            return 1-sum(d*v for d,v in zip(seq[:N],reversed(factor[:N]),strict=True))/unit
        u,v=value(upper),value(lower)
        require(0<u and u<v and v<1 and v/u<arb('1.06'),'brackets')
        X=arb(h).exp()
        rows.append([h,down(scale*u),down(scale*v)+1,down(100*u*X),down(100*v*X)+1])
    return dict(bR=2,grid=m,scale=scale,units='log cap, normalized lower and upper times 10^12, raw lower and upper times 100',rows=rows)


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data=output()
    if args.save:args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS cylinder cutoffs',len(data['rows']),data['rows'][-1])
