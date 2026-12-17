"""Additional direct checks for the two companions. Run python -IBO Reader.py."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, gcd
from pathlib import Path

import sympy as s


def check(p, name):
    if not p:
        raise ValueError(name)


def rows(folder):
    name=folder.upper()
    file=Path(__file__).parent/'lines'/folder/'Run1'/'bounds.serial'
    data=[t.split()[1:] for t in file.read_text(encoding="utf8").splitlines()
          if t.startswith(name+" ")]
    check(data[-1]==["fail","0"],"native status")
    return [tuple(map(int,t)) for t in data[:-1]]


def labels():
    data=rows('Lines')
    check(Counter(map(len,data))=={5:11,11:114,12:12},"row layout")
    pos=0
    for n in range(2,13):
        count=sum(p for p in range(1,n+1) if n%p==0)
        check(data[pos][:2]==(n,count) and len(data[pos])==5,"summary")
        pos+=1
        for p in range(1,n+1):
            if n%p:continue
            for a in range(p):
                check(data[pos][:3]==(n,p,a) and len(data[pos])==11+(n==6),"label")
                pos+=1
    check(pos==len(data)==137 and pos-11==126,"subgroups")
    print("LINES 11 summaries and 126 subgroups")
    lifts=0
    for row in rows('Orbits'):
        if len(row)==4:continue
        n,p,b,step,_,g,count=row
        check(n%p==0 and 0<=b<p and g==gcd(p,b),"quotient")
        # Integral shift t is forced by the pure integral flux.
        # Enumerate its residues through p^2, without assuming the
        # minimum step or the number needed to recover the same graph.
        valid=[t for t in range(1,p*p+1) if (t*b)%p==0]
        fixed=[t for t in valid if b*(t*b//p)%p==0]
        h=p//g
        check(step==h and valid==list(range(h,p*p+1,h)),"integrality")
        check(fixed==list(range(h*h,p*p+1,h*h)),"graph")
        for k in (-2,-1,1,2):
            c=b+k*p
            check(all((t*(c*c-b*b))%(p*p)==0 for t in valid),"representative")
        check(gcd(n//p,p,b*b*step//p)==count,"joint orbit")
        lifts+=1
    check(lifts==1929,"lifts")
    print("ORBITS",lifts,"lifts checked through the square of the modulus")


def ratios():
    r=Q('2.48')*Q('101.743')/(Q('57.77')*Q('0.48352'))
    check(r==Q(78850825,8729047),"interval endpoints")
    loss=Q(75,32)*Q(106,333)
    check(loss==Q(1325,1776)<Q(3,4),"scaled log")
    term=lambda j:Q(3,4)**j/factorial(j)
    check(sum(term(j) for j in range(7))+term(7)*Q(32,29)<Q(17,8),"Taylor")
    check(r*Q(8,17)>Q(4250895,10**6)>Q(17,4),"lower endpoint")
    check(Q(112,100)*Q('0.8921983310')<1<Q(112,100)*Q('0.896763'),"twelve percent")
    for u,c in [('0.8921983310','1.120827'),('0.8323071293','1.201479')]:
        check(Q(u)*Q(c)<1,"necessary factor")
    print("Mass and scale comparisons checked")


def direction():
    I=s.I
    U=s.Matrix([[3,4*I],[4*I,3]])/5
    V=s.Matrix([[5,12],[-12*I,5*I]])/13
    check(U.H*U==V.H*V==s.eye(2),"basis")
    d=(2,4)
    D=U*s.diag(*d)*V.H
    v=V[:,1]
    e=(D*v/4).applyfunc(s.simplify)
    check(D!=D.T and e==U[:,1],"left direction")
    for R0,vals,L2 in [((3,6),(-1,-2,4,8),s.Integer(0)),
                       ((0,15),(-1,-2,2,16),s.Rational(16,17))]:
        R=V.conjugate()*s.diag(*R0)*V.H
        M=max(R0)
        A=s.zeros(2).row_join(D).col_join(D.T.row_join(R))
        B=-D.T.inv()*R*D.inv()
        check(A==A.T and (A.inv()[:2,:2]-B).applyfunc(s.expand)==s.zeros(2),"inverse")
        W=s.zeros(4)
        for j,a in enumerate(vals):
            k,= [i for i in range(2) if a*a-R0[i]*a==d[i]**2]
            w=s.zeros(4,1)
            w[k]=d[k]
            w[k+2]=a
            W[:,j]=s.diag(U.conjugate(),V)*w*(I if a<0 else 1)/s.sqrt(d[k]**2+a*a)
        sigma=s.diag(*map(abs,vals))
        check((W.H*W).applyfunc(s.simplify)==s.eye(4),"orthogonal")
        check((W.T*A*W).applyfunc(s.expand)==sigma,"Takagi")
        b=(e.T*W[:2,:]).applyfunc(s.simplify)
        z=[s.simplify(b[j]**2/sigma[j,j]) for j in range(4)]
        c=(e.T*B*e)[0].simplify()
        check(sum(z)==c==-(v.T*R*v)[0].simplify()/16,"contraction")
        check(abs(c)<=s.Rational(M,16) and abs(sum(z[2:]))<=s.Rational(1,2),"tail")
        check(sum(abs(x)**2 for x in b)==1 and abs(b[0])**2==L2,"overlap")
        # D has active rows. Test the transpose in the congruence and
        # the conjugation in the doublet eigenvector separately.
        L=s.Matrix([[5,12*I],[12,-5*I]])/13
        check(L.H*L==s.eye(2),"doublet basis")
        Y=D.T
        vt=e.conjugate()
        check((Y.H*Y*vt-16*vt).applyfunc(s.expand)==s.zeros(2,1),"top direction")
        J=s.diag(L,s.eye(2))
        Ap=J.T*A*J
        Wp=J.H*W
        Dp=L.T*D
        ep=L.T*e
        check(Ap[:2,2:]==Dp and (Dp*v-4*ep).applyfunc(s.expand)==s.zeros(2,1),
              "doublet transpose")
        check((Wp.T*Ap*Wp-sigma).applyfunc(s.expand)==s.zeros(4),"rotated Takagi")
        check((ep.T*Wp[:2,:]-b).applyfunc(s.expand)==s.zeros(1,4),"invariant contraction")
        check((ep.conjugate()-L.H*vt).applyfunc(s.expand)==s.zeros(2,1),
              "mixing row")
        floor=L2/(s.Rational(M,16)+(1-L2)/2)
        check(floor==[0,s.Rational(256,263)][int(M==15)] and floor<=sigma[0,0],"floor")
        print("Projected mass floor",floor,"actual",sigma[0,0])


if __name__=='__main__':
    labels()
    ratios()
    direction()
