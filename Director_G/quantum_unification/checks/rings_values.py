"""Arb existence test for a pair of annular modes at exact ratio seven."""
from argparse import ArgumentParser
from pathlib import Path
import json
from flint import arb as A, ctx

# These decimal centres are inputs. No decimal centre is treated as a zero.
X0='0.00115454629636824960037259488991878795845442822085'
Z0='2.62559450212332767337629836570795476085892905025062'
RAD='1e-32'
P=99
K=7

def need(c,t):
    if not c:raise ArithmeticError(t)

def nearest(a,n):
    y=(a*10**n+A(1)/2).floor().unique_fmpz()
    need(y is not None,'ambiguous rounding')
    return int(y)

def row(x,z,j):
    a,b=x*j,z*j
    p,q=a.bessel_j(0),a.bessel_y(0)
    r,s=b.bessel_j(0),b.bessel_y(0)
    return (p*s-q*r,j*(a.bessel_y(1)*r-a.bessel_j(1)*s),
            j*(q*b.bessel_j(1)-p*b.bessel_y(1)),(r*r+s*s)/(p*p+q*q))

def certify(x0,z0,rad):
    # The real closed box has exact decimal centre and radius. Evaluate on a cover.
    x,z=x0+A(0,rad),z0+A(0,rad)
    f,a,b,_=row(x0,z0,1)
    g,c,d,_=row(x0,z0,K)
    det=a*d-b*c
    need(not det.contains(0),'singular centre')
    inv=((d/det,-b/det),(-c/det,a/det))
    _,a,b,r1=row(x,z,1)
    _,c,d,r7=row(x,z,K)
    for i,(u,v) in enumerate(inv):
        need(abs(u*f+v*g)<rad/4,'Newton displacement')
        need(abs(int(i==0)-u*a-v*c)+abs(int(i==1)-u*b-v*d)<A(1)/4,
             'contraction')
    need(0<x and x<z and 0<r1<1 and 0<r7<1,'orientation')
    return x,z,r1,r7

def run():
    ctx.prec=256
    x0,z0,rad=map(A,(X0,Z0,RAD))
    x,z,r1,r7=certify(x0,z0,rad)
    # A miscentred input must not get the same conclusion.
    rejected=0
    for dx,dz in [(2,0),(-2,0),(0,2),(0,-2)]:
        try:certify(x0+dx*rad,z0+dz*rad,rad)
        except ArithmeticError as err:
            need(str(err)=='Newton displacement','unrelated failure')
            rejected+=1
        else:raise ArithmeticError('miscentred box accepted')
    a=x/z
    p=A(P)/100
    t=1/A(K*K)
    zeta=p*((1-r1)+t*t*(1-r7))/(2*(1-t)**2)
    generic=(1-a)/2
    peak=p*((r1.sqrt()+t*r7.sqrt())/(1-t))**2
    alpha,beta=A(5)/100,A(567)/1000
    C=1-alpha
    k=C*(-zeta).exp()
    need(k>beta>k*p and C*peak<alpha,'wall inequalities')
    need(zeta>generic and zeta<1-a,'energy comparison')
    vals=dict(a=a,z=z,first=r1,seventh=r7,energy=zeta,half=generic,
              relative_gain=zeta/generic-1,inner_bound=peak,
              rate=k/C,outer=k,cone=k-beta,
              inner_slack=alpha-C*peak,outer_slack=beta-k*p,cap=beta/k,flip=p*((1+t)/(1-t))**2)
    need(vals['flip']>1,'opposite phase control')
    dots=[]
    # Time t here is a phase. Outer and inner dimensionless loads.
    # For the two selected modes the derivative signs between ends
    # are checked independently below by the sign of J0 at the two ends.
    ratios=[]
    for j,r in [(1,r1),(K,r7)]:
        # The coefficient connecting the two vectors (J0,Y0) is
        # J0(z*j)/J0(x*j). At a zero it has squared modulus r.
        q=(z*j).bessel_j(0)/(x*j).bessel_j(0)
        need((q*q-r).contains(0),'boundary direction')
        need(q>0 or q<0,'zero boundary slope')
        ratios.append(r.sqrt() if q>0 else -r.sqrt())
    for i in range(257):
        t0=A.pi()*i/256
        v,w=t0.cos(),t*(K*t0).cos()
        pB=p*((v-w)/(1-t))**2
        pA=p*((ratios[0]*v-ratios[1]*w)/(1-t))**2
        dots.append([i,nearest(pB,7),nearest(pA,7)])
    curves=[]
    for i in range(257):
        u=A.pi()*i/256
        v,w=u.cos(),t*(K*u).cos()
        curves.append([i,nearest(p*((v-w)/(1-t))**2,7),nearest(p*((v+w)/(1-t))**2,10)])
    need(all(d[1]==s[1] for d,s in zip(dots,curves)),'first graph')
    scales=dict(first=r1,seventh=r7,wave=z,log_span=(z/x).log(),energy=zeta)
    return dict(bits=ctx.prec,x0=X0,z0=Z0,radius=RAD,displaced_boxes=rejected,
        near_12={name:nearest(v,12) for name,v in vals.items()},
        guest_9={name:nearest(v,9) for name,v in scales.items()},
        signs=[1 if q>0 else -1 for q in ratios],phase_7=dots,curves_7_10=curves)

if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    output=run()
    if args.save:
        args.save.write_bytes((json.dumps(output,indent=2)+'\n').encode())
    else:
        need(json.loads(Path(__file__).with_suffix('.json').read_bytes())==output,
             'reference mismatch')
    print('PASS Q16.D',output['near_12'],output['guest_9'],output['signs'])
