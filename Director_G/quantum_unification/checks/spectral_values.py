"""Enclosures for a smooth scale mixture, an unsmoothed comparison
and the three infrared diagnostics. No complex contour is continued
through the cut. The scale quadrature uses holomorphic ball checks.
"""
from fractions import Fraction as Q
from pathlib import Path
from flint import arb, ctx
from math import comb
import argparse
import json
from flint import acb


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def number(x):
    if isinstance(x, str):
        x = Q(x)
    if isinstance(x, Q):
        return arb(x.numerator) / x.denominator
    return arb(x)


def enclose(x, places=10):
    scale = 10**places
    a = int((x*scale).lower().floor().fmpz())
    b = int((x*scale).upper().ceil().fmpz())
    need(b == a+1 and arb(a) < x*scale and x*scale < arb(b),
         ('decimal enclosure', a, b, str(x)[:75]))
    def fmt(i):
        return ('-' if i < 0 else '')+str(abs(i)//scale)+'.'+str(abs(i)%scale).zfill(places)
    return [fmt(a), fmt(b)]



def integral(fn):
    r = arb(399)/400
    z = acb.integral(fn, -r, r, rel_tol=arb('1e-43'), abs_tol=arb('1e-48'))
    need(z.is_finite() and z.imag.contains(0), ('quadrature', str(z)[:60]))
    return z.real

def bump(u, analytic):
    return (-1/(1-u*u)).exp()

def mix():
    b=arb(1)/128
    tail=arb(1)/200*(-arb(160000)/799).exp()
    need(4*128*arb(1).exp()*tail < arb('1e-84'), 'tails')
    # The endpoint pieces of length 1/400 each have total mass at most tail.
    # The absolute log correction is at most 4/x <= 4*128*e.
    delta=arb(0,'1e-84')
    Z=integral(bump)+delta
    need(Z > (-arb(4)/3).exp(),'normalizer')
    result=[]
    for k in (2,4,6,8,10,12,14):
        z=arb(1)/4**k
        logref=-z.log()
        def integrand(u,analytic):
            q=(-b*(2**k)*u.exp()).exp()
            ratio=((1-q)**2+2*b*q)/(1-q**2)
            return 2*ratio.log(analytic=analytic)*bump(u,analytic)
        gap=(integral(integrand)+delta)/Z
        S=logref+gap
        need(gap<0 and 0<S and S<logref and z*S<b*arb(2).exp(),('gap',k,str(gap)))
        F2=S/(1-z*S)
        F0=S/(1+5*z*S)
        need(F0<S<F2 and 1-z*S>0, 'ordering')
        result.append(dict(k=k,reference=enclose(logref),S=enclose(S),
                           F2=enclose(F2),F0=enclose(F0),
                           log10_error=enclose((-gap).log()/arb(10).log())))
    return dict(Z=enclose(Z),rows=result)


def plateau():
    # Shifted Legendre coefficients from Rodrigues. For a polynomial T
    # with constant 1, the certificate is sum_{j>=1} -T_j/j.
    def P(n):
        return [(-1)**j*comb(n,j)*comb(n+j,j) for j in range(n+1)]
    def times(x,y):
        ans=[0]*(len(x)+len(y)-1)
        for i,c in enumerate(x):
            for j,d in enumerate(y):ans[i+j]+=c*d
        return ans
    def test(a):
        need(a[0]==1,'normalization')
        return -sum(Q(c,i) for i,c in enumerate(a) if i)
    total=0
    h=Q(0)
    for n in range(41):
        p=P(n)
        q=P(n+1)
        r=[]
        for u,v in zip(p,q):
            r.append((r[-1] if r else 0)+Q(u+v,2))
        need(times([2,-2],r)==[u+v for u,v in zip(p+[0],q)],'endpoint division')
        need(test(times(p,p))==2*h, ('even',n))
        need(test(times([1,-1],times(r,r)))==2*h+Q(1,n+1), ('odd',n))
        total+=2
        h+=Q(1,n+1)
    return total

def boundaries():
    # At b=B=M=kappa=1, S(-R) is real outside the bands, R>4/pi^2.
    def exterior(R):
        x=1/R.sqrt()
        return 1+2*R*(x/x.tan()).log()
    def pole(z):
        return 1-5*z*z.log()
    def bisect(fn,lo,hi):
        sign=1 if fn(lo)<0 else -1
        need(sign*fn(lo)<0<sign*fn(hi),'bracket')
        for _ in range(80):
            m=(lo+hi)/2
            y=sign*fn(m)
            if y<0:lo=m
            elif y>0:hi=m
            else:raise RuntimeError('insufficient precision')
        a=enclose(lo)
        need(a==enclose(hi),'interval precision')
        return a
    need(4/arb.pi()**2 < arb(41)/100, 'support')
    bad=bisect(exterior,arb(41)/100,arb(10))
    root=bisect(pole,arb(1),arb(2))
    b=arb(1)/128
    L=(b*arb(1).exp()/((1-b).acos()))**2
    majorant=2*arb(1).exp()*(arb(4)/3).exp()*L
    need(majorant < (arb(13)/3).exp()*b<1, 'edge test')
    return dict(exterior_mass2=bad,unstable_scalar=root,support=enclose(L),
                edge_upper_expression=enclose(majorant))

def band_bounds():
    # Positive-z check from the first 64 endpoint pairs. All later bands
    # are contained in the unfilled interval below the last pair.
    count=0
    for b in map(number,['1/128','1/16','1/2','1','3/2']):
        angle=(1-b).acos()
        pi=arb.pi()
        for k in (0,4,8,12,16):
            z=arb(1)/4**k
            x=b/z.sqrt()
            q=(-x).exp()
            target=2*((1-q)**2+2*b*q).log()-2*(1-q*q).log()-z.log()
            start=arb(0)
            for j in range(1,65):
                t=(j-1)*pi+angle if j%2 else j*pi-angle
                lo,hi=(b/(j*pi))**2,(b/t)**2
                need(0<lo<hi,'band order')
                start+=2*((z+hi)/(z+lo)).log()
            need(start<target<start+2*((z+lo)/z).log(),'endpoint inclusion')
            count+=1
    return count

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    ctx.prec=220
    d=mix()
    d.update(precision=ctx.prec,roots=boundaries(),plateau=plateau(),bands=band_bounds())
    if args.save:args.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS spectral',len(d['rows']),d['roots'],d['plateau'],d['bands'])
if __name__=='__main__':main()
