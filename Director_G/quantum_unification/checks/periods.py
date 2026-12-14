"""Independent determinant check of the proposed crossings in diamonds.py.
Use only the proposed endpoints from that file. Compute the Toeplitz symbol
directly, bound complex rounding and discarded terms, and compare phases.
"""
from fractions import Fraction as F
from math import factorial,lcm
from pathlib import Path
import argparse,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diamonds import claims,interval
S=10**106

def need(b,d):
    if not b:raise RuntimeError(d)
def size(z):return abs(z[0])+abs(z[1])
def add(z,w):return z[0]+w[0],z[1]+w[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def sign(z):return -z[0],-z[1]
def cup(a,b):return (a+b-1)//b

def symbol(h,L,a):
    # (1+z w)^nu * (1+z/w)^nu, z=2L/(1+L^2).
    # L=0 denotes the limit with first factor exp(2iaw).
    p=2*h-1
    z=F(2*L,1+L*L)
    re=-z*F(p,2)
    im=z*L*a if L else 2*a
    d=lcm(re.denominator,im.denominator,z.denominator)
    u,v,t=int(d*re),int(d*im),int(d*z)
    co=[]
    x=(S,0)
    error=mass=0
    tol=0
    for j in range(2048):
        # The one-norm ratios for all future terms are at most b/den.
        den=(j+1)*d
        b=max(abs(u-j*t)+abs(v),t*(j+1))
        if j>=p and b<den:
            tail=cup((size(x)+error)*den,den-b)
            if tail<10**12:break
        co.append(x)
        mass+=size(x)
        tol+=error
        y=mul(x,(u-j*t,v))
        x=(y[0]//den,y[1]//den)
        error=2+cup(b*error,den)
    else:raise RuntimeError('series tail too large')
    tol+=tail
    # Each Fourier coefficient is a single coefficient of the product.
    # Both the approximate coefficients and the following error use scale S^2.
    e=tol*(2*mass+tol)
    out=[]
    for k in range(p):
        s=(0,0)
        for x,y in zip(co,co[k:]):
            s=add(s,mul(x,y))
        out.append(s)
    return out,e,j

def determinant(t,e):
    p=len(t)
    cols=1<<p
    minors=[(0,0)]*cols
    minors[0]=(1,0)
    for mask in range(1,cols):
        row=mask.bit_count()-1
        d=(0,0)
        for col in range(p):
            if mask&(1<<col):
                term=mul(minors[mask^(1<<col)],t[abs(row-col)])
                d=add(d,sign(term) if (mask>>(col+1)).bit_count()%2 else term)
        minors[mask]=d
    M=max(map(size,t))+e
    return minors[-1],p*factorial(p)*M**(p-1)*e

def check(L,h):
    d=[]
    for a in interval(L,h):
        row,e,n=symbol(h,L,a)
        v,r=determinant(row,e)
        need(size(v)>10**16*r,('det error',L,h))
        d.append((v,r,n))
    (x,err,i),(y,tol,j)=d
    dot=x[0]*y[0]+x[1]*y[1]
    radius=size(x)*tol+size(y)*err+err*tol
    need(dot+radius<0,('det sign',L,h))
    # Rotating real line of possible determinants. Absolute change in
    # its angle is bounded by (2h-1) * |K1-K0| * z^2/(1-z^2).
    z=F(2*L,1+L*L)
    lo,hi=interval(L,h)
    angle=(2*h-1)*L*(hi-lo)*z*z/(1-z*z)
    need(angle<F(1,100),'phase uncertainty')
    return {'L':L,'h':h,'orders':[i,j],'opposite':True}

def j2(x):
    """Alternating Bessel series. Return an exact enclosure."""
    a=x*x/8
    s=a
    for j in range(1,30):
        a*=-x*x/(4*j*(j+2))
        s+=a
    need(0<x<6 and a<0,'Bessel parameter')
    return s,s-a*x*x/(4*30*32)

def run():
    rows=[check(L,h) for L in claims for h in range(1,len(claims[L])+1)]
    g=interval(0,3)
    need(j2(F(5))[0]>0 and j2(F(26,5))[1]<0 and F(26,5)<4*g[0],
         'wrong Bessel extrapolation not rejected')
    return {'sign_checks':rows,
            'control':'J2 has a positive zero below 5.2, strictly below the gravity root.'}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--save',type=Path)
    arg=parser.parse_args()
    d=run()
    if arg.save:arg.save.write_text(json.dumps(d,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS Q5 contour determinants:',len(d['sign_checks']),'opposite signs. J2 control rejected.')
