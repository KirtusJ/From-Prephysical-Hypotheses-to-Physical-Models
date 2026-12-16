"""U75. Exact tree-level algebra with only the Python standard library."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def need(test,label):
    if not test:
        raise ArithmeticError(label)


# Sparse complexified sl5. Factors of i are removed from both sides.
def unit(i,j):
    return {(i,j):1}


def diagonal(*v):
    return {(i,i):x for i,x in enumerate(v) if x}


def mul(a,b):
    out={}
    for (i,j),s in a.items():
        for (k,l),t in b.items():
            if k==j:
                out[i,l]=out.get((i,l),0)+s*t
    return {k:x for k,x in out.items() if x}


def add(a,b,r=1):
    z=a.copy()
    for k,x in b.items():
        z[k]=z.get(k,0)+r*x
    return {k:x for k,x in z.items() if x}


def comm(a,b):
    return add(mul(a,b),mul(b,a),-1)


def tr(a,b):
    return sum(x*b.get((j,i),0) for (i,j),x in a.items())


def inner(a,b):
    return 2*tr(a,b)


def tail(A,B):
    return add(mul(A,B),mul(B,A))


T=diagonal(2,2,2,-3,-3)
T2=mul(T,T)
Hc=diagonal(1,0,-1)
Hw=diagonal(0,0,0,1,-1)
H={"3":[Hc,diagonal(0,1,-1)],"2":[Hw],"1":[T],"X":[]}
for a,b in product(range(5),repeat=2):
    if a!=b:
        tag="X" if (a<3)!=(b<3) else ("3" if a<3 else "2")
        H[tag].append(unit(a,b))
keys=tuple(H)
V={"3":2,"2":-3,"1":-1,"X":Q(-1,2)}


def forms(a,b):
    c=tail(a,b)
    return (inner(a,b), tr(T,c), tr(T2,c), 2*tr(mul(T,a),mul(T,b)),
            tr(T,a)*tr(T,b), tr(T,T)*inner(a,b))


def tangent(z,a,b):
    c=tail(a,b)
    # Derivatives with respect to the adjoint, with the gauge fields fixed.
    return (0,tr(z,c),tr(tail(z,T),c),
            2*tr(mul(z,a),mul(T,b))+2*tr(mul(T,a),mul(z,b)),
            tr(z,a)*tr(T,b)+tr(T,a)*tr(z,b),2*tr(T,z)*inner(a,b))


def blocks():
    eig={}
    for i in H:
        for j in H:
            for a,b in product(H[i],H[j]):
                ab=inner(a,b)
                f=forms(a,b)
                if i!=j or ab==0:
                    need(not any(f),"block diagonality")
                else:
                    val=tuple(Q(x,ab) for x in f)
                    need(eig.setdefault(i,val)==val,"common block")
    for i in H:
        w=V[i]
        need(eig[i]==(1,w,6-w, -6 if i=="X" else 6-w,
                      15 if i=="1" else 0,30),"invariant traces")
    need(len(H["X"])==12 and sum(map(len,H.values()))==24,"dimensions")
    for a,b in product(H["X"],repeat=2):
        need(inner(comm(a,T),comm(b,T))==-25*inner(a,b),"orbit norm")
        need(all(not inner(comm(a,b),c) for c in H["X"]),"symmetric space")
    print("vacuum traces and mass metric OK")
    return eig


def orbit(eig):
    count=0
    for a,b in product(H["X"],repeat=2):
        z=comm(a,T)
        for i in ("1","2","3"):
            for h in H[i]:
                t=inner(b,comm(a,h))
                recorded=tangent(z,b,h)
                rhs=tuple(t*(x-y) for x,y in zip(eig[i],eig["X"]))
                need(recorded==rhs,"orbit Ward identity")
                # Trace of angular covariant derivatives. Real generator
                # factors give (-i)^2, while the order is X then X dagger.
                cm=tr(comm(comm(a,T),comm(b,T)),h)
                need(cm*2==25*t,"derivative trace")
                count+=1
    print("mixed components",count,"per invariant")


def dot(p,q):
    return p[0]*q[0]-sum(x*y for x,y in zip(p[1:],q[1:]))


def neg(p):
    return tuple(-x for x in p)


def vertex(p,r,a,b,j,h,x,y,ki,kx):
    # All three derivative placements in -K(F,F)/4.
    k=tuple(s-t for s,t in zip(r,p))
    vec=((k,j,h,ki),(p,a,x,kx),(neg(r),b,y,kx))
    ans=0
    for n in range(3):
        l,e,A,z=vec[n]
        _,f,B,_=vec[(n+1)%3]
        _,u,C,_=vec[(n+2)%3]
        ans+=z*inner(A,comm(B,C))*(dot(l,f)*dot(e,u)-dot(l,u)*dot(e,f))
    return ans


def breit(K):
    t=(1,0,0,0)
    transverse=(0,1,0,0)
    total=0
    for m,k,e in ((3,4,5),(12,5,13),(4,3,5)):
        p,r=(e,0,0,-k),(e,0,0,k)
        q=(0,0,0,2*k)
        l=(-Q(k,m),0,0,Q(e,m))
        b=(Q(k,m),0,0,Q(e,m))
        need(dot(p,l)==dot(r,b)==0 and dot(p,p)==m*m,"polarizations")
        for g,h in (("1",T),("2",Hw),("3",Hc)):
            for i,j in product(range(3),range(3,5)):
                x,y=unit(i,j),unit(j,i)
                charge=h.get((i,i),0)-h.get((j,j),0)
                if not charge:
                    continue
                def v(a,f,current):
                    return vertex(p,r,a,f,current,h,x,y,K[g],K["X"])/(2*K["X"]*charge)
                tt=v(transverse,transverse,t)
                tx=-v(l,transverse,transverse)
                ll=v(l,b,t)
                kappa=K[g]/K["X"]
                need(tt==2*e and -m*tx/(k*tt)==1+kappa,"Breit magnetic")
                need(ll/tt==1-2*kappa*Q(k*k,m*m),"Breit longitudinal")
                for f1,f2 in product((l,transverse),(b,transverse)):
                    need(not v(f1,f2,q),"unbroken Ward identity")
                total+=1
    print("Breit channels",total)


def model(eig,t,k0,c1,a=0,b=0,d=0,r=0):
    # Connection coefficients. The last four parameters multiply two
    # adjoints, including the two independent double traces.
    coeff=(k0,t*c1,t*t*a,t*t*b,t*t*d,t*t*r)
    return {i:sum(x*y for x,y in zip(row,coeff)) for i,row in eig.items()}


def moments(eig):
    g0,eps=Q(2),Q(1,1000)
    need(30*103*eps**2<1,"example vev")
    for c in map(Q,(-1,0,1)):
        K=model(eig,eps,g0,c*g0)
        k=K["X"]
        need(min(K.values())>0,"positive")
        mass2=25*eps*eps/k
        def inverse(q2):
            return (mass2+q2)*k
        need(inverse(0)==25*eps**2,"static contact")
        q2=mass2*Q(3,5)
        need((inverse(q2)-inverse(0))/q2==k,"transverse slope")
        h=K["1"]/k
        u=1-h
        need(Q(-1,5)<u<Q(1,5) and k*(1+u)==g0,"hypercharge inverse")
        need(2*u/((1+u)*eps)==c and 2*u*k/eps==c*g0,"coefficient")
        need(mass2*g0/(25*eps*eps)==1+u,"mass shift")
        need(2*k==K["2"]+K["3"] and 5*K["1"]==3*K["2"]+2*K["3"],"plane")
        need(K["2"]/k==1-5*u and K["3"]/k==1+5*u,"moments")
        need(u in (Q(0),Q(-1,2001),Q(1,1999)),"signed range")
        if c==1:
            breit(K)
        for y,expected in ((-1,Q(-5,2)*u),(1,5*u)):
            hyp,weak=Q(-5,6),Q(y,2)
            moment=(hyp*K["1"]+weak*K["2"])/((hyp+weak)*k)
            need(moment-1==expected,"electric projections")
        print("canonical c5",c,"mass squared ratio",1+u,"hypercharge anomaly",-u)


def quadratic(eig):
    t=Q(1,1000)
    k0=Q(2)
    # Two coefficients on opposite sides of the proposed cap.
    x=model(eig,t,k0,k0)
    y=model(eig,t,k0,k0+t,1,0,0,-Q(1,5))
    need(x==y and (k0+t)/k0>1,"invisible change")
    def derivative(B,C):
        return {i:B[i]+2*C[i] for i in keys}
    for a,b,d,r in product((-1,0,1),repeat=4):
        c1=Q(5,4)
        K=model(eig,t,k0,c1,a,b,d,r)
        eta=(K["3"]-K["2"])/5
        need(eta==t*c1-t*t*(a+b),"linear alias")
        need(K["3"]+K["2"]-2*K["X"]==25*t*t*b,"crossed trace")
        need(5*K["1"]-2*K["3"]-3*K["2"]==75*t*t*d,"double trace")
        lin=model(eig,t,0,c1)
        quad=model(eig,t,0,0,a,b,d,r)
        deriv=derivative(lin,quad)
        need((2*K["3"]-deriv["3"]-2*K["2"]+deriv["2"])==5*t*c1,
             "radial recovery")
        dx=2*K["X"]-deriv["X"]
        d1=2*K["1"]-deriv["1"]
        need(2*dx-d1==2*k0 and 2*(dx-d1)==t*c1,"two-pole recovery")
    breit(model(eig,t,k0,Q(3,2),1,-1,1,0))
    need(model(eig,t,k0,Q(1))==model(eig,t,k0,1+t,1,0,0,-Q(1,5)),
         "connection cap ambiguity")
    print("81 quadratic cases and cap ambiguity OK")


def scalar():
    # Physical and analytically continued two-particle invariants.
    for m,q in product((Q(1),Q(3,2)),(Q(0),Q(1),Q(2),Q(3),Q(4))):
        d=(q*q-2*m*m)/2
        det=d*d/(m*m)-m*m
        need(det==q*q*(q*q-4*m*m)/(4*m*m),"determinant")
        need((det==0)==(q==0 or q==2*m),"exceptions")
        if det:
            for b in (Q(1),Q(2),Q(0)):
                a=Q(7,2)
                tt,ll=-a-d*b,d*a/(m*m)+m*m*b
                need((m*m*tt+d*ll)/det==a,"mass projector")
    # Expand (u+h)*(u^2-(u+h)^2)^n around h=0 by a direct binomial sum.
    u=Q(1,1000)
    for n in range(1,11):
        for i in range(n+1):
            coeff=sum(comb(n,j)*(-1)**j*u**(2*n+1-i)*comb(2*j+1,i)
                      for j in range(n+1))
            need(coeff==(0 if i<n else u*(-2*u)**n),"invisible polynomial")
    print("spin projectors and radial zeros through n=10 OK")


if __name__=="__main__":
    eig=blocks()
    orbit(eig)
    moments(eig)
    quadratic(eig)
    scalar()
    print("U75 PASS")
