"""Source dephasing, loss, and a sharp rank-two construction. NumPy only."""
from functools import reduce
from math import sqrt
from pathlib import Path
import sys
import numpy as np


def need(ok,why):
    if not ok:
        raise ValueError(why)


def kron(*mats):
    return reduce(np.kron,mats)


J=np.array([[0.,-1.],[1.,0.]])
X=np.array([[0.,1.],[1.,0.]])
Z=np.diag([1.,-1.])
I=np.eye(2)
Q=-kron(J,J)
U=kron(X,J,J)


def contrast(rho):
    q=kron(Q,np.eye(len(rho)//4))
    return (rho-q@rho@q)/2


def discard(D,dim,i):
    return np.trace(D.reshape(*dim,*dim),axis1=i,axis2=i+len(dim)).reshape(
        len(D)//dim[i],-1)


def distance(D):
    return abs(np.linalg.eigvalsh(D)).sum()/2


def source(d,w):
    need(0<=d<=.5 and .5<=w<=1,'parameters')
    y=min(d/2,(1-w)/2)
    x=d-y
    def block(weight,t):
        r=weight**2-4*t*t
        need(r>=-1e-14,'discriminant')
        a=(weight+sqrt(max(r,0)))/2
        return np.array([[a,t],[t,weight-a]])
    z,t=I
    plus=np.array([1.,0.,0.,-1.])/sqrt(2)
    minus=np.array([1.,0.,0.,1.])/sqrt(2)
    L=np.column_stack([kron(plus,z),kron(minus,t)])
    R=np.column_stack([kron(plus,t),kron(minus,z)])
    return L@block(w,x)@L.T+R@block(1-w,-y)@R.T


def rank_two():
    err=0.
    for w in np.linspace(.5,1,21):
        for d in np.linspace(0,.5,21):
            state=source(d,w)
            spec=np.linalg.eigvalsh(state)
            D=contrast(state)
            marginal=[distance(discard(D,[2,2,2],i)) for i in range(3)]
            err=max(err,np.max(abs(spec-np.array([0.]*6+[1-w,w]))),
                    abs(distance(D)-d),abs(np.trace(U@D)/2-d),
                    abs(marginal[2]),abs(max(marginal)-max(0.,d+w-1)))
    need(err<2e-12,'frontier')
    return float(err)


def spectral():
    rng=np.random.default_rng(781)
    err=0.
    for n in [1,2,3,7,13]:
        for rank in [1,2,4,4*n]:
            for _ in range(20):
                A=rng.normal(size=(4*n,rank))
                state=A@A.T/np.sum(A**2)
                w=np.linalg.eigvalsh(state)[-1]
                D=contrast(state)
                d=distance(D)
                a,b=[distance(discard(D,[2,2,n],i)) for i in (0,1)]
                if n==1:
                    err=max(err,abs(d-max(a,b)))
                if rank==1:
                    q=np.trace(kron(Q,np.eye(n))@state)
                    err=max(err,abs(d-a),abs(d-b),abs(4*d*d+q*q-1))
                err=max(err,d+w-1-min(a,b))
    need(err<2e-12,'mixed and pure')
    return float(err)


def controls():
    # A pure complex two-plane example invalidates a field-independent reading.
    v=np.array([1.,0.,0.,1j])/sqrt(2)
    D=contrast(np.outer(v,v.conj()))
    need(abs(distance(D)-.5)<1e-12 and
         all(distance(discard(D,[2,2],i))<1e-12 for i in (0,1)),'field')
    # A fresh known blank cannot hide a pure-state clue.
    v=kron(I[0],I[0],I[0])
    D=contrast(np.outer(v,v))
    need(all(distance(discard(D,[2,2,2],i))==.5 for i in (0,1)),'fresh plane')
    # Direct conserved test for two contacts. Tensor order A,B,T,A1,B1,A2,B2.
    def at(M,i):
        return kron(np.eye(2**i),M,np.eye(2**(6-i)))
    observable=kron(U,Z,I,Z,I)
    alternate=kron(Z,J,J,Z,I,Z,I)
    need(np.linalg.norm(observable@observable-np.eye(128))==0,'involution')
    for i,j in [(0,3),(1,4),(3,5),(4,6)]:
        G=(np.eye(128)-at(J,i)@at(X,j))/sqrt(2)
        for probe in (observable,alternate):
            need(np.linalg.norm(G.T@probe@G-probe)<1e-12,'write')
    # Product observables with real symmetric factors miss the hidden difference.
    D=contrast(source(.5,.5))
    for a in (I,X,Z):
        for b in (I,X,Z):
            for c in (I,X,Z):
                need(abs(np.trace(kron(a,b,c)@D))<1e-12,'real product')
    need(abs(np.trace(U@D)-1)<1e-12,'joint read')


def contacts():
    # Use the same writer gate twice on independently initialized planes.
    F=(np.eye(8)-kron(J,X,I))/sqrt(2)
    G=(np.eye(8)-kron(X,I,J))/sqrt(2)
    probe=kron(Z,J,J)
    blank=np.diag([1.,0.])
    for w in np.linspace(.5,1.,11):
        start=kron(blank,blank,np.diag([w,1-w]))
        for rev,W in enumerate((G@F,F@G)):
            state=W@start@W.T
            D=contrast(state)
            goal=0. if rev else .5
            clue=0. if rev else w-.5
            need(abs(distance(D)-goal)<1e-12,'order')
            need(abs(np.trace(probe@D)-2*goal)<1e-12,'contact probe')
            for i in range(3):
                need(abs(distance(discard(D,[2,2,2],i))-
                         (clue if i!=2 else 0.))<1e-12,'contact clue')


def raw():
    for m in range(1,8):
        for n in range(m+1):
            for r in range(m*n+1):
                q=16*(m*n-r)**2
                yield [m,n,r,2*(m*m+n*n+2*r),4*(m*n+r),0,q,q]


    for rev in range(2):
        for k in range(11):
            s=0 if rev else 64*k*k
            yield [0,rev,k,80,0 if rev else 80,0,s,s]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('HIDE ')]
    need(rows==list(raw()) and len(rows)==519,'source guest')


if __name__=='__main__':
    need(len(sys.argv)<=2,'optional guest log')
    print('worst spectral and frontier errors',spectral(),rank_two())
    controls()
    contacts()
    fixture=['HIDE '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0][:-1]+'1']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 497 source and 22 preparation rows exact')
    print('PASS 400 real states and 441 saturating examples, controls, four mutations')
