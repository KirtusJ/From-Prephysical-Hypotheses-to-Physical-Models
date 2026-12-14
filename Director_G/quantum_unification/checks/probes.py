"""Q4. Exact Heisenberg replay of two local qutrit probes.

Pull the five settings through each pulse as operators. Use the channel
adjoint or the bipartite characteristic function only after collecting
the finite Weyl words. The complementary guest expands ket histories.

No floating-point arithmetic or Hilbert-space cutoff. Matrix coefficients
are Gaussian integers with a common denominator. Throughout, an ordered
quadrature pair has symplectic form Omega(q,p)=1.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import argparse,json,hashlib

def need(ok,what):
    if not ok:raise RuntimeError(what)

Z=(0,0)
one=(1,0)
def times(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def star(a):return (a[0],-a[1])
def accumulate(out,k,w):
    a,b=out.get(k,Z)
    out[k]=a+w[0],b+w[1]
def scaled(w,t):return (w[0]*t,w[1]*t)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def reduce_rows(d):return {i:v for i,v in d.items() if v!=Z}
def prod(a,b):
    c={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if j==k:accumulate(c,(i,l),times(x,y))
    return reduce_rows(c)
def obs(key):
    if key=='Z':return {(0,0):one,(1,1):(-1,0),(2,2):(-1,0)}
    i=int(key[1:])
    s=one if key[0]=='X' else (0,-1)
    return {(0,i):s,(i,0):star(s)}
settings=[('Z','Z',-1),('Y1','Y1',-1),('X1','X2',-1),('X2','X1',-1),('Y2','Y2',1)]
# Couple ground to an excited level with phase g in the lower left entry.
# Each projection is multiplied by two, including the zero eigenspace.
def projectors(level,g):
    out={0:{(3-level,3-level):(2,0)}}
    for s in (-1,1):
        out[s]={(0,0):one,(level,level):one,(level,0):scaled(g,s),
                (0,level):scaled(star(g),s)}
    return out

# Ordered real directions on the state source have symplectic matrices
# -J and K. Channel sender uses two mutually commuting input quadratures.
A=((1,(-1,0)),(2,(0,-1)),(2,one),(1,(0,-1)))
B=((1,one),(1,(0,1)),(2,one),(2,(0,1)))
S=((1,(-1,0)),(2,(-1,0)))
JA=((0,0,0,1),(0,0,1,0),(0,-1,0,0),(-1,0,0,0))
KB=((0,1,0,0),(-1,0,0,0),(0,0,0,1),(0,0,-1,0))
OS=((0,0),(0,0))
OPS={'A':(A,JA),'B':(B,KB),'S':(S,OS)}

@lru_cache(None)
def backwards(which,key,skip=-1):
    # For a later Weyl word W(v), the matrix sandwich on slot k is
    # W(-l f_k) W(v) W(r f_k). Retain its momentum difference and phase.
    pulses,omega=OPS[which]
    n=len(pulses)
    out={}
    def visit(k,op,b,eta,theta):
        if k<0:
            if (0,0) in op:accumulate(out,(b,eta if which=='S' else (),theta),op[0,0])
            return
        p=projectors(*pulses[k])
        for l,P in p.items():
            left=prod(P,op)
            if not left:continue
            for r,Q in p.items():
                pair=prod(left,Q)
                if not pair:continue
                w=0 if k==skip else (2 if which=='S' else 1)
                d,m=w*(r-l),w*(r+l)
                visit(k-1,pair,(d,)+b,(m,)+eta,theta+m*dot(omega[k][k+1:],b))
    visit(n-1,obs(key),(),(),0)
    return reduce_rows(out)

def packet(which,noise=30,skip=-1,flip=False):
    # noise=20*y in the channel. For the state, off-diagonal = -noise/20.
    L='S' if which=='channel' else 'A'
    d=len(OPS[L][0])
    den=4**(d+4)
    polys=[]
    fc={}
    for left,right,weight in settings:
        P={}
        parts=backwards(L,left,skip if 0<=skip<d else -1)
        targets=backwards('B',right,skip-d if d<=skip<d+4 else -1)
        for (a,m,f),u in parts.items():
            for (b,_,g),v in targets.items():
                if L=='S':
                    # Xb=(-b0,b3,b2,b1). The remaining input word is
                    # W(Xb); it lies between both arms of the sender.
                    joined=(a[0]-b[0],b[3],a[1]+b[2],b[1])
                    D=20*dot(joined,joined)+noise*dot(b,b)
                    angle=f+g+(-1 if flip else 1)*(m[0]*b[3]+m[1]*b[1])
                else:
                    D=40*(dot(a,a)+dot(b,b))-2*noise*dot(a,b)
                    angle=f+g
                need(D>=0,'covariance')
                accumulate(P,(D,angle),times(u,v))
        P=reduce_rows(P)
        for (D,k),z in P.items():
            need(P.get((D,-k))==star(z),'reality')
            accumulate(fc,(D,k),scaled(z,weight))
        polys.append(P)
    accumulate(fc,(0,0),(den,0))
    return reduce_rows(fc),2*den,polys

# Evaluate sum p_{D,k} exp[(-D/40+i k) x] / den at x=1/m^2.
# Taylor error <= |z|^(N+1)/(N+1)! from the integral remainder and Re z<=0.
# A uniform denominator for all terms and exact integer Horner recursion
# keep the comparison independent of numerical linear algebra.
def poly_moment(P,n):
    # Sum the unnormalized nth powers of (-D,40*k). Keep both components.
    a=b=0
    for (D,k),(u,v) in P.items():
        for _ in range(n):
            u,v=-D*u-40*k*v,40*k*u-D*v
        a+=u
        b+=v
    need(b==0,'imaginary part')
    return a

@lru_cache(None)
def exp_interval(D,k,N=42,m=5):
    need(D>=0 and N>=1 and m>=1,'Taylor parameters')
    a,b,d=1,0,1
    c=40*m*m
    for j in range(N,0,-1):
        d*=c*j
        a,b=d-D*a-40*k*b,40*k*a-D*b
    factor=c*(N+1)
    # Return a center and a componentwise outward radius, with shared divisor.
    return a*factor,b*factor,(D+40*abs(k))**(N+1),d*factor

def bracket(P,den):
    val=im=err=0
    need(den>0,'denominator')
    if not P:return F(0),F(0)  # an omitted pulse can set a correlator identically to zero
    for (D,k),(u,v) in P.items():
        a,b,e,d=exp_interval(D,k)
        val+=a*u-b*v
        im+=a*v+b*u
        err+=e*(abs(u)+abs(v))
    need(im==0,'complex sample')
    lo,hi=F(val-err,d*den),F(val+err,d*den)
    return lo,hi
def decimal(x,digits=14):
    sign='-' if x<0 else ''
    p=abs(x)
    return f'{sign}{p//10**digits}.{p%10**digits:0{digits}d}'
def enclose(P,den):
    a,b=bracket(P,den)
    scale=10**14
    lo=a*scale//1
    hi=-((-b*scale)//1)
    need(lo<=hi<=lo+1,'widening')
    return [decimal(lo),decimal(hi)]

def compare(typ,noise,skip=-1):
    P,den,ops=packet(typ,noise,skip)
    need(poly_moment(P,0)==0,'ground')
    slope=F(poly_moment(P,1),den*40)
    lo,hi=bracket(P,den)
    if typ=='state':
        need(slope==F(-6,5) and hi<F(-317,10000) if skip<0 else
             slope==F(11,10) and lo>0,'state')
    else:
        need(slope==F(noise-40,5),'channel slope')
        need(hi<F(-432,10000) if noise==30 else lo>0,'channel margin')
    # Exact outward values of all five product expectations.
    values=[enclose(q,den//2) for q in ops]
    need(all(-1<=F(a)<=F(b)<=1 for a,b in values),'settings')
    canon=sorted((d,k,a,b) for (d,k),(a,b) in P.items())
    return dict(case=typ,parameter=Fstr(noise),omitted=skip,x='1/25',derivative=str(slope),
        settings=values,witness=enclose(P,den),terms=len(P),
        coefficient_sha256=hashlib.sha256(json.dumps([den,canon],separators=(',',':')).encode()).hexdigest())

def Fstr(n):
    return str(F(n,20))
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    a=ap.parse_args()
    rows=[compare('channel',i) for i in (30,40)]+[compare('state',23,i) for i in range(-1,8)]
    for r in rows:print(r['case'],r['parameter'],r['omitted'],r['terms'],r['witness'])
    result=dict(observables=[list(s) for s in settings],cases=rows)
    if a.save:a.save.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS 2 channels, 1 state, 8 omissions, 55 correlator intervals')
if __name__=='__main__':main()
