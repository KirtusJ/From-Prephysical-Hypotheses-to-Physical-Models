"""Count all zeros of the completed function in |s-1|<2 for conductor 234446."""
from math import factorial
import json
from curves import CURVES, coeffs, need

N=234446
DEG=80
D=10**21

def coefficients():
    from flint import arb, acb, acb_poly, ctx
    ctx.prec=210
    c=2*arb.pi()/arb(N).sqrt()
    n=7200
    f=acb_poly([0]+coeffs(CURVES[N],n))
    q=(-c).exp()
    u=arb(10).exp()
    Q=(-c*u).exp()
    def major(x): return 4*(x*x/c+2*x/c**2+2/c**3)
    err=major(1)*q**(n+1)/(1-q)+major(u)*Q/(1-Q)
    need(err<arb("1e-29"),"tail error")
    tol=arb(2)**-156
    p=[]
    for j in range(4,DEG+1,2):
        def h(t, analytic):
            v=t.exp()
            return (2*t)**j*v*f((-c*v).exp())/factorial(j)
        s=acb(0)
        for x,y in ((0,1),(1,3),(3,5),(5,7),(7,10)):
            s+=2*acb.integral(h,x,y,abs_tol=tol,rel_tol=tol,depth_limit=100,eval_limit=100000)
        need(s.is_finite() and s.imag.contains(0),"analytic quadrature")
        y=(s.real+arb(0,err.upper()))*D
        a=int((y.mid()+arb(1)/2).floor().unique_fmpz())
        need(abs(y-a)<1,"coefficient rounding")
        p.append(a)
    return p

def trim(p):
    while p and p[-1]==0: p.pop()
    return p

def graeffe(p):
    r=[0]*len(p)
    for i,x in enumerate(p):
        for j in range(i%2,len(p),2):
            r[(i+j)//2]+=(-1 if i%2 else 1)*x*p[j]
    return trim(r)

def count(p):
    seq=[]
    a=trim(p.copy())
    for k in range(9):
        total=sum(map(abs,a))
        j=max(range(len(a)),key=lambda i:abs(a[i]))
        seq.append(j)
        if 2*abs(a[j])>total:
            return seq
        a=graeffe(a)
    raise ArithmeticError("inconclusive root squaring")

def radial(p):
    # Chebyshev expansion of |P|^2, evaluated as a polynomial in 1+cos(angle).
    n=len(p)
    r=[0]*n
    prev=[0]*n
    cur=[1]+[0]*(n-1)
    for k in range(n):
        b=sum(x*y for x,y in zip(p,p[k:]))*(2 if k else 1)
        r=[a+b*x for a,x in zip(r,cur)]
        t=[2*((cur[j-1] if j else 0)-cur[j])-prev[j] for j in range(n)]
        if k==0:t=[x//2 for x in t]
        prev,cur=cur,t
    need(r[0]==sum((-1)**i*a for i,a in enumerate(p))**2,"endpoint")
    need(sum(x<<j for j,x in enumerate(r))==sum(p)**2,"opposite endpoint")
    return r

def verify(p):
    from fractions import Fraction as Q
    need(len(p)==DEG//2-1 and all(type(x) is int for x in p),"polynomial size")
    # Use the cluster check for |A_2|. For |z|<=2, after stripping the
    # two low coefficients the error includes rounding and a Taylor tail.
    eps=Q(4,10**20)
    need(4*Q(1,10**100)+Q(len(p),D)+Q(8*factorial(8)*80**9,4**82)<eps,"error budget")
    h=radial(p)
    lower=0
    for a in reversed(h): lower=a+2*min(lower,0)
    need(lower>38**2*D**2,"boundary modulus")
    steps=count(p)
    need(steps[-1]==1,"unit disk count")
    scale=10**20
    lo=173353224715782688313
    for endpoint, target in ((lo,1),(lo+1,-1)):
        w=-Q(endpoint,2*scale)**2
        b=0
        for a in reversed(p):b=a+w*b
        need(target*w*w*b/D>eps,"imaginary-axis sign")
    return dict(curve=N,denominator=D,numerators=p,negative_indices=[j for j,v in enumerate(h) if v<0],
                radial_lower_numerator=lower,graeffe_max_indices=steps,
                height_denominator=scale,heights=[lo,lo+1])

def results():
    return verify(coefficients())

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
