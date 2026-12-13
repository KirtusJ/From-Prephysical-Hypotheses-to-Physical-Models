"""Rational certificates over the complete angle interval. Standard library only."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys


def need(value,what):
    if not value:
        raise ValueError(what)


def scaled(P,c):
    return [c*x for x in P]


def plus(P,Q):
    return [(P[i] if i<len(P) else 0)+(Q[i] if i<len(Q) else 0)
            for i in range(max(len(P),len(Q)))]


T=[[1],[0,1]]
for i in range(2,16):
    T.append(plus([0]+scaled(T[-1],2),scaled(T[-2],-1)))


def evaluate(P,t):
    a=0
    for b in P[::-1]:
        a=a*t+b
    return a


def der(P):
    return [i*a for i,a in enumerate(P) if i]


def bracket(P,a,b):
    sign=evaluate(P,a)
    need(sign*evaluate(P,b)<0,'root bracket')
    for _ in range(96):
        m=(a+b)/2
        if sign*evaluate(P,m)<0:
            b=m
        else:
            a=m
    need(evaluate(P,a)*evaluate(P,b)<0,'isolating endpoints')
    return a,b


# Enclosures with rational endpoints.
def iv(x):
    return (F(x),F(x))


def add(x,y):
    return (x[0]+y[0],x[1]+y[1])


def multiply(x,y):
    v=[a*b for a in x for b in y]
    return (min(v),max(v))


def value(P,x):
    a=iv(0)
    for b in P[::-1]:
        a=add(multiply(a,x),iv(b))
    return a


def divide(P,r):
    # Monic synthetic division. Caller establishes exact divisibility.
    q=[P[-1]]
    for i in reversed(P[1:-1]):
        q.append(add(i,multiply(q[-1],r)))
    rem=add(P[0],multiply(q[-1],r))
    need(rem[0]<=0<=rem[1],'excluded remainder')
    return q[::-1]


def bernstein(P):
    # x=t-(1-t). Elevate each term to degree n with (t+(1-t))^(n-i).
    n=len(P)-1
    a=[iv(0)]*(n+1)
    for i,w in enumerate(P):
        for j in range(i+1):
            for k in range(n-i+1):
                s=(-1)**(i-j)*comb(i,j)*comb(n-i,k)
                a[j+k]=add(a[j+k],multiply(w,iv(s)))
    return [v[0]/comb(n,i) for i,v in enumerate(a)]


def certify(P,depth=0):
    # Lower bounds on the Bernstein coefficients. Bisect with de Casteljau.
    if min(P)>0:
        return 1
    need(depth<24 and P[0]>0 and P[-1]>0,'positivity not certified')
    lo,hi=[P[0]],[P[-1]]
    while len(P)>1:
        P=[(a+b)/2 for a,b in zip(P,P[1:])]
        lo.append(P[0])
        hi.append(P[-1])
    return certify(lo,depth+1)+certify(hi[::-1],depth+1)


def ratio(p,q,slope):
    # theta such that 2at=q theta and 2bt=p theta. x=sin(theta).
    # C is the even-frequency cosine. A and B use product-to-sum.
    even=p if p%2==0 else q
    C=scaled(T[even],(-1)**(even//2))
    S=scaled(T[p+q],(-1)**((p+q-1)//2))
    A=scaled(plus(S,[0,1]),F(1,2))
    B=scaled(plus(S,[0,-1]),F(1,2))
    if q%2==0:
        u=bracket(C,F(2*q*q-3,2*q*q),F(1))
        m=u
        num,den=value(der(A),u),value(der(C),u)
        need(den[0]*den[1]>0,'derivative')
        lam=multiply(num,(1/den[1],1/den[0]))
        poly=[add(multiply(lam,iv(c)),iv(-a)) for a,c in
              zip(A,C+[0]*(len(A)-len(C)))]
        poly[0]=add(poly[0],m)
        # A(u)=u at C(u)=0 and lambda=A'(u)/C'(u).
        quotient=divide(divide(poly,u),u)
        left=certify(bernstein(quotient))
    else:
        need((p,q)==(2,3),'ratio')
        u=bracket([-3,-4,22,48,24],F(327,1000),F(328,1000))
        m=value([2,2,-12,-16],u)
        left=certify(bernstein([value([-2,16,24],u),value([8,16],u),iv(8)]))
        need(F(40517357733682,10**14)<m[0]/2<m[1]/2<F(40517357733683,10**14),'2/3')
    # The other orientation admits an easier strict rational bound.
    dual=plus([m[0]],plus(scaled(C,slope),scaled(B,-1)))
    right=certify(bernstein(list(map(iv,dual))))
    need(m[1]-m[0]<F(1,10**23) and 0<m[0] and m[1]<1,'precision')
    print(p,q,'distance',format(float(m[0]/2),'.14f'),'leaves',left,right)


def raw():
    for j in range(300,351):
        x=F(j,1000)
        c=1-2*x*x
        d=((3*x-4*x**3)*c+c)/(2*(1+c))
        bottom=4*(1000+j)*10**9
        top=d*bottom
        need(top.denominator==1,'fraction')
        yield [j,*divmod(int(top),10**9),*divmod(bottom,10**9),int(d>F(810347,2000000))]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('RATIO ')]
    need(rows==list(raw()) and len(rows)==51,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['RATIO '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' 13']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 51 exact rows')


if __name__=='__main__':
    for p,v in enumerate([-414,-479,96,None,-40,None,22],1):
        if v is not None:
            ratio(p,p+1,F(v,1000))
    try:
        certify(bernstein(list(map(iv,[1,0,-2]))))
    except ValueError:
        pass
    else:
        raise ValueError('accepted negative endpoint')
    replay()
    print('PASS five global two-word certificates, exact rational witness, negative endpoint, four damaged logs')
