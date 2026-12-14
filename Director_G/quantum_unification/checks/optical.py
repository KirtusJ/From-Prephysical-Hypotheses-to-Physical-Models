"""Finite detector prediction conditional on the rounded optical matrix
being the exact covariance of a centered Gaussian state. Expand local
histories separately, with Gaussian integer coefficients. No fitting,
sampling, truncation of oscillator levels or binary floating point."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import sys,json,argparse
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angle import H,U,D,mm,block,T,wit
from probes import times,star,scaled,accumulate,reduce_rows,Z,one,decimal,need

def sumc(*args):return tuple(map(sum,zip(*args,strict=True)))
def letters(side):
    e=[(1,0,1),(0,1,1)]
    if side==0:e+=[(1,0,1),(0,1,1)]
    else:e+=[(-5,12,13),(-12,-5,13)]
    for j,(x,y,d) in enumerate(e):
        u=one if j<2 else (0,-1)
        yield scaled(u,x),scaled(u,y),d

def histories(side):
    # Each label l projects onto |0> + l*g for l=+/-1, or the orthogonal
    # dark component for zero. g=(u,v)/d. Common amplitude divisor 2*d*d.
    r={(): (one,Z,Z)}
    den=1
    for u,v,d in letters(side):
        d2=d*d
        need(times(star(u),u)[0]+times(star(v),v)[0]==d2,'normalized')
        m={}
        for a,(g,x,y) in r.items():
            ov=sumc(times(star(u),x),times(star(v),y))
            for l in (-1,0,1):
                if l:
                    f=sumc(scaled(g,d),scaled(ov,l))
                    z=(scaled(f,d),scaled(times(u,f),l),scaled(times(v,f),l))
                else:
                    z=(Z,sumc(scaled(x,2*d2),scaled(times(u,ov),-2)),
                         sumc(scaled(y,2*d2),scaled(times(v,ov),-2)))
                if z!=(Z,Z,Z):m[a+(l,)]=z
        r=m
        den*=2*d2
    need(sum(times(star(a),a)[0] for z in r.values() for a in z)==den*den,'histories')
    return r,den

def quad(v,S,w):return sum(a*b*s for a,r in zip(v,S) for b,s in zip(w,r))
def local(side):
    arms,den=histories(side)
    H0=H[side*4:side*4+4]
    L=mm(mm(T(H0),[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]]),H0)
    h={v:sum(L[i][j]*v[i]*v[j] for i in range(4) for j in range(i+1,4)) for v in arms}
    tabs=[{} for j in range(5)]
    for u,(a,b,c) in arms.items():
        a,b,c=star(a),star(b),star(c)
        for v,(g,x,y) in arms.items():
            w=tuple(i-j for i,j in zip(v,u))
            k=h[v]-h[u]+quad(u,L,v)
            t=(sumc(times(a,g),scaled(times(b,x),-1),scaled(times(c,y),-1)),
               sumc(times((0,1),times(b,g)),times((0,-1),times(a,x))),
               sumc(times((0,1),times(c,g)),times((0,-1),times(a,y))),
               sumc(times(b,g),times(a,x)),sumc(times(c,g),times(a,y)))
            for tab,y0 in zip(tabs,t):
                if y0!=Z:accumulate(tab,(w,k),y0)
    tabs=[reduce_rows(tab) for tab in tabs]
    return tabs,den**2,len(arms)

def box(values,weight,r,tx):
    # Integrate the gradient before taking entrywise absolute values.
    # 'values' contains, for each difference f, the signed real part
    # of the degree-5 characteristic sum times a common denominator.
    scaleH=200
    R=block(H[:4],H[4:])
    x=F(tx,2500)
    E=F(1,20000)
    width=2*scaleH**2*D*2500
    den=weight*factorial(5)*width**5
    G=[[0]*8 for i in range(8)]
    for f,z in values.items():
        if not z:continue
        d=[sum(a*b for a,b in zip(h,f)) for h in R]
        for i,u in enumerate(d):
            w=z*u
            for j,v in enumerate(d):
                G[i][j]+=w*v
    l1=F(r[0],weight)
    arg=x*F(r[1],2*scaleH**2*D)
    maxd=F(2*sum(abs(x) for row in H for x in row),scaleH)
    u=x*E*maxd**2/2
    grad=x*E*F(sum(abs(x) for row in G for x in row),2*scaleH**2*den)
    trunc=l1*u*arg**6/factorial(6)
    rem=l1*u**2/2
    # Signed perturbation in a single explicit symmetric direction.
    R4=mm(H,T(H))
    v=sum(a*((b>0)-(b<0)) for row,ref in zip(G,R4,strict=True)
          for a,b in zip(row,ref,strict=True))
    alt=-x*F(49,10**6)*F(v,2*scaleH**2*den)
    return dict(perturbed_linear=alt,raw_mass=l1,argument=arg,excursion=u,first=grad,first_error=trunc,second=rem,total=grad+trunc+rem)
def terms():
    s,d,n=local(0)
    t,e,m=local(1)
    S=mm(mm(T(block(H[:4],H[4:])),U),block(H[:4],H[4:]))
    norms={}
    data={}
    L=maxz=0
    for i,j,w in [(0,0,-13),(1,1,13),(2,2,13),(3,3,-5),(3,4,12),(4,3,-12),(4,4,-5)]:
        for (u,k),x in s[i].items():
            z=scaled(x,w)
            for (v,l),y in t[j].items():
                f=u+v
                if f not in norms:
                    norms[f]=[quad(f,S,f),{}]
                a,row=norms[f]
                accumulate(row,(k+l)*2*D,times(z,y))
    den=26*d*e
    grad16={}
    grad25={}
    width=2*200**2*D*2500
    for f,(a,row) in norms.items():
        h16=h25=0
        need(all(-2<=w<=2 for w in f),'difference')
        for b,(p,q) in row.items():
            if p==q==0:continue
            accumulate(data,(-a,b),(p,q))
            L+=abs(p)+abs(q)
            maxz=max(maxz,a+abs(b))
            u0,v0,k0=p,q,1
            u1,v1=p,q
            for j in range(5,0,-1):
                k0*=width*j
                u0,v0=p*k0-16*(a*u0+b*v0),q*k0+16*(b*u0-a*v0)
                u1,v1=p*k0-25*(a*u1+b*v1),q*k0+25*(b*u1-a*v1)
            h16+=u0
            h25+=u1
        grad16[f]=h16
        grad25[f]=h25
    # The identity term has no covariance dependence.
    accumulate(data,(0,0),(13*d*e,0))
    return reduce_rows(data),den,n*m,box(grad16,den,(L,maxz),16),box(grad25,den,(L,maxz),25)

def moments(P,den,N):
    # Exact numerator z=(a+ib)/(2*200^2*10000).
    width=2*200**2*D
    h=[0]*(N+1)
    l1=0
    r=0
    for (a,b),(u,v) in P.items():
        need(a<=0 and P.get((a,-b))==(u,-v),'conjugation')
        if b>0:continue
        if b<0:u*=2;v*=2
        l1+=abs(u)+abs(v)
        r=max(r,abs(a)+abs(b))
        for j in range(N+1):
            h[j]+=u
            u,v=a*u-b*v,a*v+b*u
    values=[F(x,den*width**i*factorial(i)) for i,x in enumerate(h)]
    need(values[0]==0 and -values[1]==F(wit()['gap']),'tangent')
    return values,F(l1,den),F(r,width)
def enclose(tab,l1,r,t):
    x=t*t
    center=sum(a*x**i for i,a in enumerate(tab))
    rad=l1*(x*r)**len(tab)/factorial(len(tab))
    k=10**14
    lo=(center-rad)*k//1
    hi=-((rad-center)*k//1)
    return [decimal(lo),decimal(hi)]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    p,d,n,b,c=terms()
    v,l,r=moments(p,d,20)
    ts=[F(1,20),F(2,25),F(1,10),F(3,25)]
    tests={str(t):enclose(v,l,r,t) for t in ts}
    need(all(F(tests[str(t)][1])<0 for t in ts[:3]),'expected sign')
    need(F(tests['3/25'][0])>0 and F(tests['2/25'][1])<F(-1,10**5),'two strengths')
    top=F(tests['2/25'][1])+b['total']
    bottom=F(tests['1/10'][0])+c['perturbed_linear']-c['first_error']-c['second']
    need(top<-F(44,10**7) and bottom>F(4,10**6),'rounding and reversal')
    out=dict(robust_upper=str(top),adverse_lower=str(bottom),
        covariance_box={t:{k:str(x) for k,x in r.items()} for t,r in [('2/25',b),('1/10',c)]},
        assumption='centered Gaussian at the printed matrix',
             terms=len(p),paths=n,denominator=d,l1=str(l),radius=str(r),
             coefficients=[str(x) for x in v],witness=tests)
    if args.save:args.save.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS optical Gaussian calculation,',n,'ket paths,',len(p),'terms, four strengths and two rounding tests')
if __name__=='__main__':main()
