"""Bounds on a vacuum to low pair matrix element in the specific bare
regulator of Q10. Finite radial integrals with explicit remainder bounds.
Requires python-flint. No large mode arrays or evolved states are built.
"""
from argparse import ArgumentParser
from math import factorial
from pathlib import Path
from flint import arb,ctx
import json

def need(b,m):
    if not b:raise RuntimeError(m)
def harmonic(n):
    return (arb(n)+1).digamma()+arb.const_euler()

def averages(alpha,N):
    """Return E[f-1], E[(w-1)(f-1)] for f=b(alpha*w), d(alpha*w)
    where b(y)=(sinh(sqrt y)/sqrt y)^2, d=1/b, w exponential of mean 1.
    Integrate only finite Taylor polynomials for d. Its Taylor series
    cannot be integrated term by term to infinity.
    """
    pi=arb.pi()
    z=alpha/pi**2
    b,m,d,n=arb(0),arb(0),arb(0),arb(0)
    for j in range(1,N+1):
        v=factorial(j)*alpha**j*(2**(2*j+1))/factorial(2*j+2)
        u=2*(-1)**j*(2*j-1)*arb(2*j).zeta()*factorial(j)*z**j
        b+=v;m+=j*v
        d+=u;n+=j*u
    # First omitted term. For b, even with the extra factor j,
    # the ratio of successive terms in this tail is at most 1/2.
    j=N+1
    need(0<alpha and alpha<1 and j>=5,'series range')
    err=arb(0,1)
    v=factorial(j)*alpha**j*(2**(2*j+1))/factorial(2*j+2)
    # Differentiate the partial fractions for coth. The tail for each
    # r=alpha*w/(k*pi)^2 is 2(-r)^j [(2j-1)+(2j-3)r]/(1+r)^2.
    # Use |w-1| <= w+1 in the signed moment.
    u=2*(2*j-1)*arb(2*j).zeta()*factorial(j)*z**j
    return b+err*2*v,m+err*2*j*v,d+err*u,n+err*(j+2)*u

def at(e,n,N):
    K=2**e
    t=2**(e//4)
    need(e%4==0 and n%2==1 and 0<n<2*K,'grid')
    ell=2*arb.pi()
    A=(harmonic(2*K)-harmonic(K)/2)/ell
    if e<=12:
        need((sum(arb(1)/(2*j+1) for j in range(K))/ell).overlaps(A),'variance')
    D=2*K/ell
    B=K*K/ell
    alpha=2*A/t
    b,wb,d,wd=averages(alpha,N)
    # kappa=1. Ratio of delta*<2_n|H|0> to 4/(9 ell sqrt(2) n).
    # The same ratio applies after zero-momentum projection and normalization.
    delta=arb(t)**2/(K*K*A)
    first=B*(wb+wd)/(2*A)
    second=-D**2*(wd-d)/(8*A**2)
    rest=arb(1)/(4*t*t)+n*n*(b-d)/2
    c=4/(9*ell)
    ans=delta*(first+second+rest)/(2*c)
    without=delta*(first+rest)/(2*c)
    approx=1-3/(10*ell*A)
    need(second<0 and ans>0 and ans<without,'kinetic ordering')
    return ans,without,approx

def digits(x):
    v=(x*10**9).floor().unique_fmpz()
    need(v is not None,'interval straddles a bin')
    return int(v)
def floor_tests():
    """Two examples of lower bounds with b=2. Their hypotheses differ."""
    pi=arb.pi()
    b=arb(2)
    u=arb(1)/3
    gap=1/((pi*u/2).cosh()*(1+u*u).sqrt())-1/b
    low=u**2/2*gap**2
    def angle(v):
        return (1/(pi*v/2).cosh()).acos()
    full=((angle(arb(1))-angle(1/b))/2).sin()**2
    # Equivalent expression for the squared half-angle
    c=1/(pi/2).cosh()
    d=1/(pi/(2*b)).cosh()
    direct=(1-c*d-((1-c*c)*(1-d*d)).sqrt())/2
    need(gap>0 and full.overlaps(direct),'two endpoint bounds')
    need(low>arb('0.00612') and full>arb('0.04883'),'strict floors')
    return dict(b=2,one_label_u='1/3',one_label=digits(low),
                global_vacuum_u=1,global_vacuum=digits(full),
                unit='probability, rounded down to multiples of 10^-9')

def scan():
    ctx.dps=104
    out=[]
    for e in (12,16,20,24,32,40,48,64,80,96,128,192,256):
        for n in [1,3]:
            x=at(e,n,24)
            y=at(e,n,32)
            need(all(a.overlaps(b) for a,b in zip(x,y,strict=True)),'radial integral')
            out.append([e,n,*map(digits,y)])
    return dict(endpoint_floors=floor_tests(),columns=['log2_K','wave_number','ratio','Weyl_ratio','asymptote_with_first_correction'],
                bin='last three entries specify [integer,integer+1)*10^-9',rows=out)
def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    d=scan()
    if a.save:a.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS shear',len(d['rows']),d['rows'][0],d['rows'][-1])
if __name__=='__main__':main()
