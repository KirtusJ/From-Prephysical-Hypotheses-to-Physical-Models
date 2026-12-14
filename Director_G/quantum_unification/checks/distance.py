"""Two enclosures of the first finite-distance correction.
The axis here is b=K/d, with K=atanh(lambda)/pi. Distances are
measured in lab radii. At finite separation b differs from a=rK.
Pure integer intervals, outward rounding. Negative controls in run().
"""
from fractions import Fraction as F
from math import comb, factorial
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diamonds import interval,pi_box
import argparse,json

S=10**48
proposals=['0.60120638942394319215540796983161',
           '0.95792649255187807890360897157704',
           '1.30706177741188925332050024872161',
           '1.65220086356544180395839230933292']

def need(b,s):
    if not b:raise RuntimeError(s)

class Box:
    def __init__(self,a,b=None):
        if b is None:b=a
        self.l=(F(a)*S).__floor__()
        self.r=(F(b)*S).__ceil__()
        need(self.l<=self.r,'interval')
    @classmethod
    def raw(cls,l,r):
        need(l<=r,'outward rounding')
        v=object.__new__(cls)
        v.l=l
        v.r=r
        return v
    def __neg__(self):return Box.raw(-self.r,-self.l)
    def __add__(self,x):
        if not isinstance(x,Box):x=Box(x)
        return Box.raw(self.l+x.l,self.r+x.r)
    __radd__=__add__
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return (-self)+x
    def __mul__(self,x):
        if not isinstance(x,Box):x=Box(x)
        w=[self.l*x.l,self.r*x.r,self.l*x.r,self.r*x.l]
        return Box.raw(min(w)//S,-((-max(w))//S))
    __rmul__=__mul__
    def __truediv__(self,x):
        if not isinstance(x,Box):x=Box(x)
        need(x.l*x.r>0,'division by zero')
        return self*Box(F(S,x.r),F(S,x.l))
    def overlap(self,x):
        return max(self.l,x.l)<=min(self.r,x.r)
    def bounds(self,d):
        t=S//10**d
        return [str(self.l//t)+'e-'+str(d),str(-((-self.r)//t))+'e-'+str(d)]

def bessel(x):
    def get(n):
        # Fourier integral gives |d J_n(4b) / db| <= 4.
        z=F(x.l+x.r,2*S)
        e=F(2*(x.r-x.l),S)
        t=(2*z)**n/factorial(n)
        v=t
        for j in range(1,46):
            t*=-4*z*z/(j*(j+n))
            v+=t
        need(0<z<2 and t<0,'alternating tail')
        return Box(v-e,v+e-t*4*z*z/(46*(46+n)))
    pos=cache(get)
    def J(n):return (-pos(-n) if n%2 else pos(-n)) if n<0 else pos(n)
    @cache
    def deriv(n,k):
        return 2**k*sum((-1)**j*comb(k,j)*J(n-k+2*j) for j in range(k+1))
    return deriv

zero=Box(0)
def determinant(n,t,imag=False):
    # Coefficients up to degree two. For imag=True the linear
    # coefficient represents i times the recorded real number.
    out=[(Box(1),zero,zero)]
    for mask in range(1,1<<n):
        i=mask.bit_count()-1
        X=Y=Z=zero
        for j in range(n):
            if mask>>j&1:
                a,b,c=out[mask^(1<<j)]
                x,y,z=t[i-j]
                u=-1 if (mask>>(j+1)).bit_count()%2 else 1
                X+=u*a*x
                Y+=u*(a*y+b*x)
                Z+=u*(a*z+c*x+(-b*y if imag else b*y))
        out.append((X,Y,Z))
    return out[-1]

def derivatives(n,x):
    f=bessel(x)
    return determinant(n,{k:(f(k,0),f(k,1),f(k,2)/2) for k in range(1-n,n)})

def angular(n,x):
    f=bessel(x)
    t={}
    for k in range(1-n,n):
        g,y,z,w,v=(f(k,j) for j in range(5))
        p=n*y/2+2*x*(z/4+2*g)
        q=n*(-z/4-2*g)+8*x*(-w/8-3*y/2)/3
        q+=(-n*n*z/4+4*n*x*(-w/8-y)-4*x*x*(v/16+z+4*g))/2
        t[k]=g,p,q
    return determinant(n,t,True)

def certify(h,b):
    n=2*h-1
    p,q=interval(0,h)
    l,r=b-F(1,10**31),b+F(1,10**31)
    need(p<l<r<q,'nested interval')
    need(derivatives(n,Box(p,q))[1].r<0,'uniqueness')
    need(derivatives(n,Box(l))[0].l>0 and derivatives(n,Box(r))[0].r<0,'first root')
    x=Box(l,r)
    v,y,z=derivatives(n,x)
    k,m,j=angular(n,x)
    need(all(t.overlap(zero) for t in (v,k,m)),'parity or normalization')
    c=Box(1-n*n)/(24*x)
    # Ward reduction and direct angular differentiation must both
    # enclose the same shift. z is HALF the second derivative.
    c=c-4*x/3-z/(12*y)
    direct=-j/y
    need(c.overlap(direct) and c.r<0 and max(c.r-c.l,direct.r-direct.l)<S//10**15,'curvature')
    need(not c.overlap(-4*x/3-z/(12*y)) or n==1,'missing n-dependent term')
    return {'h':h,'b0':x.bounds(28),'b2':c.bounds(14),
            'correction_to_log':(-2*Box(*pi_box())*c).bounds(12)}

def run():
    data=[certify(i,F(a)) for i,a in enumerate(proposals,1)]
    return {'units':'K = d b0 + b2/d + O(1/d^3), distance in radii','limits':data}

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--save',type=Path)
    args=cli.parse_args()
    data=run()
    if args.save:args.save.write_text(json.dumps(data,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q5 first corrections (two derivations):',[d['b2'] for d in data['limits']])
