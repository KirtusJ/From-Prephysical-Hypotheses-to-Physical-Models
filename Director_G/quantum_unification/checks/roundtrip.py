"""Exact enclosure of the last witness crossing for a compact axial pulse.
Standard library. Coefficients are rationals, ordered by increasing power.
All interval decisions have explicit series remainders. No root solver.
"""
from math import comb,factorial
from fractions import Fraction as Q
from pathlib import Path
import argparse,json

def need(b,msg):
    if not b:raise RuntimeError(msg)

def trim(p):
    q=p.copy()
    while len(q)>1 and not q[-1]:q.pop()
    return q
def mul(*args):
    z=[Q(1)]
    for p in args:
        if not isinstance(p,list):p=[p]
        q=[0]*(len(p)+len(z)-1)
        for i,a in enumerate(z):
            for j,b in enumerate(p):q[i+j]+=a*b
        z=trim(q)
    return z
def add(*args):
    z=[Q(0)]*max(len(p) for p in args)
    for p in args:
        for i,a in enumerate(p):z[i]+=a
    return trim(z)
def ev(p,x):return sum(a*x**i for i,a in enumerate(p))
def change(p,h,s):return add(*[mul(a,*([[h,s]]*i)) for i,a in enumerate(p)])
def rev(p):return [(-1)**i*a for i,a in enumerate(p)]
def divide(p,L):
    a=p.copy()
    need(len(L)==2 and abs(L[1])==1,'monic up to sign')
    q=[0]*(len(a)-1)
    for j in range(len(q)-1,-1,-1):
        q[j]=a[j+1]*L[1]
        a[j]-=L[0]*q[j]
    need(a[0]==0,'inexact division')
    return trim(q)
def deriv(p):return [i*p[i] for i in range(1,len(p))]
def scale(p,d):return [(i-d)*v for i,v in enumerate(p)]
def radial(p):return scale(scale(p,1),3)
def negative(p,a,b,n):
    # Bernstein coefficients on an equal partition. The polynomial lies
    # in the closed convex hull of the coefficients on each subinterval.
    m=len(p)-1
    ceilings=[]
    for j in range(n):
        c=change(p,a+(b-a)*j/n,(b-a)/n)
        values=[sum(c[i]*Q(comb(k,i),comb(m,i)) for i in range(min(k+1,len(c)))) for k in range(m+1)]
        ceilings.append(max(values))
    need(max(ceilings)<0,('Bernstein',[(i,float(x)) for i,x in enumerate(ceilings) if x>=0]))
    return str(max(ceilings))
r=[0,1]
l=[1,-1]
u=[1,1]
def moments():
    q=[0,0,0,1,-3,3,-1]
    # Integrate q(t)q(t+r) over 0 <= t <= 1-r.
    p=add(*[mul(Q(x*y*comb(j,k),i+k+1),*([r]*(j-k)),*([l]*(i+k+1)))
            for i,x in enumerate(q) for j,y in enumerate(q) for k in range(j+1)])
    dq=deriv(deriv(deriv(q)))
    need(sum(Q(x,i+1) for i,x in enumerate(dq))==0,'no constant')
    # - integral on unit square of q'''(s)q'''(t) log |t-s|
    # triangles with s=t v, integrate log t + log(1-v).
    norm=sum(2*x*y*(Q(1,(i+j+2)**2*(j+1))+
                    sum(Q(1,k) for k in range(1,j+2))/((j+1)*(i+j+2)))
             for i,x in enumerate(dq) for j,y in enumerate(dq))
    need(norm==Q(3,2),'spectral normalization')
    # Polynomial remainder after subtracting the pole on each half of [-1,1].
    poly=add(*[mul(x*Q((-1)**j-1,i-j),*([r]*j)) for i,x in enumerate(p) for j in range(i)])
    # Apply 3-3r d+r² d² to the remainder and the two log products.
    a=radial(p)
    b=rev(a)
    c=rev(p)
    y=add(radial(poly),divide(add(mul(-3,p),mul(2,r,deriv(p))),l),
        mul(-1,p),mul(r,r,divide(divide(p,l),l)),
        divide(add(mul(3,c),mul(-2,r,deriv(c))),u),
        c,mul(-1,r,r,divide(divide(c,u),u)))
    D=scale(a,5)
    e=add(scale(y,5),divide(a,l),mul(-1,divide(b,u)))
    need(a==mul(Q(1,20020),[5,25,88,240,688,1800,1960,1000,200],*([l]*5)),'sign A')
    need(D==mul(Q(-1,20020),[25,100,289,656,1408,2752,7040,9760,6400,1600],*([l]*4)),'sign D')
    return a,b,y,D,rev(D),e

def monotone(D,H,E):
    a,b=Q(2,5),Q(1)
    # D, H are nonpositive. Replace both logarithms by lower bounds.
    # For log r use the geometric bound on the discarded tail.
    n=22
    l1=add(*[add(mul(Q(1,k),*([r]*k)),mul(-Q(1,k),*([l]*k))) for k in range(1,n+1)],
           mul(-1/(a*(n+1)),*([l]*(n+1))))
    l2=add([sum(Q(2,(2*k+1)*3**(2*k+1)) for k in range(n))],
           *[mul(Q(2**k-1,k*2**k),*([l]*k)) for k in range(1,n+1)])
    return dict(order=n,H=negative(H,a,b,4),margin=negative(add(E,mul(D,l1),mul(H,l2)),a,b,6))

# Outward rounding at 40 places after each elementary series.
scale40=10**40
def box(x,e):
    return (Q((x-e)*scale40//1,scale40),Q(-(-(x+e)*scale40//1),scale40))
def log_interval(w):
    z=(w-1)/(w+1)
    need(abs(z)<=Q(1,2)+Q(1,10),'log series range')
    n=108
    a=sum(2*z**(2*j+1)/(2*j+1) for j in range(n))
    return box(a,2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z)))
def atan(q):
    n=40
    return box(sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(n)),q**(2*n+1)/(2*n+1))
def weighted(*args):
    return tuple(sum(w*q[i if w>=0 else 1-i] for w,q in args) for i in (0,1))
pi=weighted((16,atan(Q(1,5))),(-4,atan(Q(1,239))))
def trig(x,hyper):
    need(0<=x<=2,'Taylor domain')
    n=24
    a=sum((1 if hyper else (-1)**j)*x**(2*j)/factorial(2*j) for j in range(n))
    return box(a,2*x**(2*n)/factorial(2*n))
def unit(z):return z,z
def fmt(x):
    # Directed downward display of lower endpoint, upward for upper.
    def show(x,upper):
        p=10**18
        u=-(-x*p//1) if upper else x*p//1
        return ('-' if u<0 else '')+str(abs(u)//p)+'.'+str(abs(u)%p).zfill(18)
    return [show(x[0],False),show(x[1],True)]
def point(data,x):
    A,B,Y=data[:3]
    fac=10/x**5
    ch=weighted((fac*ev(A,x),pi))
    h=weighted((fac*ev(B,x),log_interval((1+x)/x)),(fac,unit(ev(Y,x))))
    if x<1:h=weighted((1,h),(fac*ev(A,x),log_interval(x/(1-x))))
    need(0<h[0]<=h[1]<1 and 0<=ch[0]<=ch[1]<2,'comparison range')
    ch=box((ch[0]+ch[1])/2,(ch[1]-ch[0])/2)
    h=box((h[0]+h[1])/2,(h[1]-h[0])/2)
    weak=tuple(a*a+b*b-1 for a,b in zip(ch,h))
    finite=tuple(trig(h[i],True)[i]-trig(ch[i],False)[1-i]-trig(Q(1),True)[1-i]+1 for i in (0,1))
    return ch,h,weak,finite

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    p=moments()
    record={'order':monotone(*p[3:]),'rows':{}}
    for loc,check in [('0.4',None),('0.40439147855365',3),('0.41',None),
                      ('0.41140765813074',2),('0.42',None),('1',None)]:
        z=point(p,Q(loc))
        record['rows'][loc]=list(map(fmt,z))
        if loc=='0.41':need(z[0][1]<1 and z[2][0]>0>z[3][1],'countercheck')
        if check is not None:
            x=Q(loc)+Q(1,10**14)
            u=point(p,x)
            need(z[check][0]>0>u[check][1],'sign bracket')
            record['rows'][loc[:-1]+str(int(loc[-1])+1)]=list(map(fmt,u))
    if args.save:args.save.write_text(json.dumps(record,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS axial profile, monotone terminal interval, weak and unit-cost roots')
if __name__=='__main__':main()
