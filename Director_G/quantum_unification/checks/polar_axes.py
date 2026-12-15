"""Q12. Independent Dicke-space and partial-transpose checks in complex balls.

The finite score reconstruction exponentiates collective generators. It never
uses the polynomial coefficients. The angle-grid comparison starts from the
untransposed density, with local relabellings and no assumed twirl formula.
"""
import json, math
from pathlib import Path
from itertools import product
from flint import acb, acb_mat, arb, ctx
ctx.prec=162
ii=acb(0,1)
def need(ok,label):
    if not ok:raise RuntimeError(label)
def close(a,b,tol=125):
    need(abs(a-b)<arb(2)**(-tol),('residual',a,b))
def dag(a):return a.transpose().conjugate()
def rot(z,y):
    # spin sum in the normalized symmetric basis indexed by minus counts
    m=8
    t=acb_mat(m+1,m+1)
    for j in range(m+1):
        t[j,j]=z*(m-2*j)
        if j:
            t[j,j-1]=ii*y*arb(j*(m+1-j)).sqrt()
            t[j-1,j]=-t[j,j-1]
    u=(t*(ii*2*(arb(5).sqrt()/21).atan()/arb(5).sqrt())).exp()
    a=acb_mat(81,81,[u[j//9,k//9]*u[j%9,k%9] for j in range(81) for k in range(81)])
    return (a+dag(a))*(arb(1)/2)
def frob(a,b):
    return sum(x.conjugate()*y for x,y in zip(a.entries(),b.entries()))
def density():
    table=json.loads(Path(__file__).with_name('polar.json').read_bytes())
    data={(l,r):v for l,r,v in table['scores']}
    den=table['denominator']
    c,d=rot(2,-1),rot(-1,-2)
    rows=[(8-2*i,8-2*j,arb(math.comb(8,i)*math.comb(8,j)).sqrt()/256)
          for i,j in product(range(9),repeat=2)]
    roots=[(acb(n)/32).exp_pi_i() for n in range(64)]
    tests=[(0,0),(8,8),(-3,5),(4,-14),(16,0)]
    for l,r in tests:
        a=acb_mat(81,81,[p*q*roots[((i+I+l)*(j+J+r))%64]
            for i,j,p in rows for I,J,q in rows])
        close(frob(a,a),1)
        x,y=c*a,d*a
        diff=x-y.transpose()
        noise=frob(diff,diff).real
        comm=2*frob(x,y).imag
        score=(comm-noise)/4
        lo,hi=data[l%32,r%32]
        need(score*den>lo and score*den<hi,('independent rotation',l,r,score))
        if not l and not r:
            need((-comm-noise)/4<0,'wrong order')
    return len(tests)

def grid():
    m,a,g,w=960,12,16,4
    # Nonzero center and both parity classes of the individual labels.
    x0,y0,da,db=3,-2,1,4
    p=[m//r for r in (g,g-w,g+w)]
    q=m//(2*a)
    need(p==[60,80,48] and q==40,'shifts')
    theta=arb.pi()/(4*m)
    def at(H,G,bad=False):
        # Every projector is unnormalized. The input amplitudes are
        # divided out as in the positivity proof.
        def phase(x,y,r,s):
            l=x+da*r+y+db*s+H+G
            v=x-da*r+y-db*s+H-G
            return l*v
        def raw(P,Q):
            pts=[]
            for h in [-1,1]:
                for dr,k in [(0,1),(w,1),(g,-1),(g+w,-1)]:
                    u,v=x0+y0+P+h*a,x0-y0+Q+dr
                    x,y=(u+v)//2,(u-v)//2
                    for i,j in [(x,da),(y,db)]:
                        need(abs(i)+abs(j)<=m and (i+j-m)%2==0,'off lattice')
                    pts.append((x,y,-h*k))
            total=0
            for t,z,r,s in product([-1,1],repeat=4):
                for i,(x,y,c) in enumerate(pts):
                    for X,Y,C in pts[:i]:
                        n=phase(t*x,z*Y,r,s)-phase(t*X,z*y,r,s)
                        total+=2*c*C*(arb(n)/(4*m)).cos_pi()
            return 8+total/16
        val=sum(raw(sum(u*(v+4*bad) for u,v in zip(sign,p)),sign[3]*q)
                for sign in product([-1,1],repeat=4))/16
        pred=-8*(theta*a*w).sin()**2*(2*theta*H*w).cos()*(2*theta*(x0+y0)*w).cos()
        for v in p:pred*=(2*theta*w*v).cos()
        if bad:
            need(abs(val-pred)>arb(2)**-24,'shift sensitivity')
        else:
            close(val,pred)
        return val
    need(at(0,0)<0 and at(11,-8)<0 and at(480,43)>0,'charge controls')
    at(0,0,True)
def gaussian():
    c=arb.pi()/2
    nu=(1+c*c).sqrt()
    d=arb.pi()/5
    value=(-nu).exp()*(c.cosh()-nu.cosh()+(nu*d.cos()).sinh()*d.sin().sin())/2
    need(arb(3123133165)<value*10**11<arb(3123133166),('gaussian',value))
def parity():
    # M=1, alpha=pi. Without the odd-frequency momentum law literal
    # deletion can fail even though a local ramp suffices.
    mass={(l,r):(2+[1,0,-1,0][(2*r+l)%4]) for l,r in product(range(4),repeat=2)}
    need(sum(mass.values())==32 and min(mass.values())>0,'residue law')
    phases=[1,1j,-1,-1j]
    changed=0
    pts=list(product(range(-1,2),repeat=2))
    for (x,y),(X,Y) in product(pts,repeat=2):
        i,j=x-X,y-Y
        f=sum(v*phases[(i*r+j*l)%4] for (l,r),v in mass.items())
        expected={(0,0):32,(2,1):8,(2,3):8}.get((i%4,j%4),0)
        need(f==expected,'edge transform')
        entry=f*(-1)**((x*y-X*Y)%2)
        need(entry==f*(-1)**((i+j)%2),'local ramp')
        changed+=entry!=f
    need(changed==8,'edge sensitivity')
def laplace():
    from fractions import Fraction
    # Bounds for the independent continuous follow-up in Polarization.md.
    w=Fraction(1,80)
    positive=(4+2/(1+w)**4+2/(1-w)**4)/100
    negative=Fraction(4,17)*(1-Fraction(101,4800))
    need((negative-positive)/2>Fraction(75,1000),'Laplace upper')
    need(6*(arb(2).sin()/2)**2-arb(4)/5>arb(44)/100,'Laplace lower')
    for B,L,t in product([10,21],[0,10],[arb(1),arb(13)/8,arb(2)]):
        w=1/(arb(8)*B)
        def c(r):
            x=L*t*r
            # Differences of the same grid point are exactly zero by index.
            return ((x.sin()/x)**2 if L and r!=0 else arb(1))/(1+4*(t*r*B)**2)
        def p(r):return 4*(t*r).sin()**2*c(r)
        f=-4*p(w)+4*p(1)+2*p(1-w)+2*p(1+w)
        g=32*(2*t*(1+w)).cos()*(t*w).cos()**2*t.sin()**2*c(2)
        cols=[(0,1),(w,1),(1,-1),(1+w,-1)]
        pts=[(s,m,d,-s*k) for s in (-1,1) for m,(d,k) in enumerate(cols)]
        direct=sum(k*j*((t*(s+S)*(d-D)).cos()*c(0 if m==n else d-D)
                       +(t*(d+D)*(s-S)).cos()*c(s-S))
                   for s,m,d,k in pts for S,n,D,j in pts)
        close(f+g,direct)
        need(f+g<0 if L else f+g>0,'Laplace sign')
if __name__=='__main__':
    parity()
    laplace()
    grid()
    gaussian()
    n=density()
    print('PASS Q12 parity, interval, density grid, Gaussian limit,',n,'independent finite rotations and adverse controls')
