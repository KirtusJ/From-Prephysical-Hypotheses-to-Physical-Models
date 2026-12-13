from functools import reduce
from math import sqrt, pi
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm


def need(ok,what):
    if not ok:
        raise ValueError(what)


def K(word):
    return reduce(np.kron,[pauli[i] for i in word])


pauli={'X':np.eye(2)[::-1],'Z':np.diag([1.,-1.]),
       'J':np.array([[0.,-1.],[1.,0.]]),'I':np.eye(2)}
I=np.eye(8)
A,B,F=map(K,['JXI','XIJ','XJI'])
Q=-K('JJI')
start=np.diag([.5,.5,0,0,0,0,0,0])


def dist(H):
    return abs(np.linalg.eigvalsh(H)).sum()/2


def check_state(rho):
    need(abs(np.trace(rho)-1)<1e-11 and np.linalg.norm(rho.T-rho)<1e-11
         and np.min(np.linalg.eigvalsh(rho))>-1e-12,'state')
    D=(rho-Q@rho@Q)/2
    local=[dist(np.trace(D.reshape((2,)*6),axis1=i,axis2=i+3).reshape(4,4))
           for i in range(3)]
    return dist(D),max(local)

from math import comb
from itertools import product

arrows=[B,K('IXJ'),K('JIX'),K('IJX')]
H=K('JZJ')
W=K('IXX')
Z=K('IZI')
decode=np.eye(4)[[0,1,3,2]]
err=[]


def same(x,y):
    delta=float(np.max(abs(np.asarray(x)-np.asarray(y))))
    need(delta<2e-11,('mismatch',delta))
    err.append(delta)


def raw():
    for j in range(256):
        V=I
        den=2
        for k in range(4):
            t=(j+2*k)%5-2
            den*=1+t*t
            V=(I+t*arrows[(j//(4**k))%4])@V
        M=2*V@start@V.T
        row=[0,j,den]
        for words in (('JZJ','IXX','IZI'),('ZJJ','XIX','ZII')):
            h,x,z=[int(np.trace(M@K(w))) for w in words]
            need(x*x+z*z>=h*h,'decoder')
            row.extend([h,x,z,x*x+z*z-h*h])
        yield row
    for n,f in product(range(1,9),range(4,9)):
        yield [1,n,f,sum(f**i*(8-f)**(n-i) for i in range(n+1))]


def qubit(rho):
    pair=np.trace(rho.reshape(2,4,2,4),axis1=0,axis2=2)
    return np.trace((decode@pair@decode.T).reshape(2,2,2,2),axis1=1,axis2=3)


def power(M,n):
    return reduce(np.kron,[M]*n)


def proj(n):
    weights=np.array([j.bit_count() for j in range(2**n)])
    vec=np.eye(n+1)[weights,:]
    return (vec/vec.sum(axis=0))@vec.T


def sym(n,r):
    return sum(comb(n+1,j)*r**(j-1) for j in range(1,n+2,2))/2**n


def test():
    for n in range(1,9):
        P=proj(n)
        same(P@P,P)
        same(np.trace(P),n+1)
        for r in np.linspace(0,1,5):
            q=(pauli['I']+r*(.6*pauli['X']+.8*pauli['Z']))/2
            same(np.sum(P*power(q,n)),sym(n,r))
        # Exactly n+1 directions suffice for moment order n.
        avg=np.zeros(P.shape)
        for j in range(n+1):
            angle=2*pi*j/(n+1)
            V=expm(angle/2*arrows[3])@expm(pi/4*B)
            rho=V@start@V.T
            same(8*rho,(I+H)@(I+np.cos(angle)*Z+np.sin(angle)*W))
            ab=np.trace(rho.reshape((2,)*6),axis1=2,axis2=5).reshape(4,4)
            at=np.trace(rho.reshape((2,)*6),axis1=1,axis2=4).reshape(4,4)
            bt=np.trace(rho.reshape(2,4,2,4),axis1=0,axis2=2)
            decoded=qubit(rho)
            same(decode@bt@decode.T,np.kron(decoded,np.eye(2)/2))
            same(ab,(np.eye(4)+np.trace(decoded@pauli['Z'])*K('IZ'))/4)
            same(at,(np.eye(4)+np.trace(decoded@pauli['Z'])*K('JJ'))/4)
            avg+=power(decoded,n)/(n+1)
        vals=np.linalg.eigvalsh(avg)
        same(vals[-n-1:],sorted(comb(n,j)/2**n for j in range(n+1)))
        same(dist(avg-np.eye(2**n)/2**n),1-(n+1)/2**n)
        same(np.trace(P@avg),1)
    rng=np.random.default_rng(2613)
    for _ in range(120):
        w=rng.dirichlet([1]*4)
        C2=Msum=h=0
        pred=np.zeros(2)
        for p in w:
            U=I
            for j in range(3):
                U=expm(sum(a*m for a,m in zip(rng.normal(size=4),arrows)))@U
            rho=U@start@U.T
            m=qubit(rho)
            x,z=np.trace(W@rho),np.trace(Z@rho)
            same(m,(np.eye(2)+x*pauli['X']+z*pauli['Z'])/2)
            same(qubit((rho+Q@rho@Q)/2),np.eye(2)/2)
            u,v=U[[0,5,3,6],0],U[[0,5,3,6],6]
            q=Q[np.ix_([0,5,3,6],[0,5,3,6])]
            t=(u@np.diag([1,-1,1,-1])@u+v@np.diag([1,-1,1,-1])@v)/2
            same(x*x+z*z,(np.trace(H@rho))**2+t*t+(u@q@v)**2)
            C2=C2+p*np.kron(m,m)
            Msum=Msum+p*m
            pred+=p*np.array([x,z])
            h+=p*np.trace(H@rho)
        diff=C2-np.kron(Msum,Msum)
        a=np.trace(proj(2)@diff)
        local=sum(np.trace(power(pauli[j],2)@diff) for j in 'XZ')/4
        same(a,local)
        need(a+2e-11>=(h*h-pred@pred)/4,'two-trial bound')
    # Near-perfect hidden example from the preceding fixed clock.
    for p,q in [(3,2),(17,12),(99,70)]:
        t=p*pi/4
        dt=(2*q-p)*pi/(4*sqrt(2))
        V=[expm(s*(B+sqrt(2)*arrows[1])) for s in (t-dt,t+dt)]
        vals=[np.trace(K('ZII')@U@start@U.T) for U in V]
        same(sum(vals),0)
        same(sum(v*v for v in vals)/2,np.sin(2*dt)**2)
    # One axis alone can be blind even at h=1.
    for b in (-1,1):
        rho=(I+H)@(I+b*W)/8
        same([np.trace(Z@rho),np.trace(W@rho)],[0,b])


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('COPY ')]
    need(rows==list(raw()) and len(rows)==296,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['COPY '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 296 exact rows')


if __name__=='__main__':
    test()
    replay()
    print('worst residual',max(err))
    print('PASS 296 rows, 8 sharp ensembles, 40 mixed powers, 120 switched ensembles, 3 timing pairs, 4 damaged logs')
