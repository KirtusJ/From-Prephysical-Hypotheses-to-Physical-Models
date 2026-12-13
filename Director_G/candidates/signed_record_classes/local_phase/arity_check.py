"""Support, dimension and independent matrix controls. Needs NumPy, SciPy."""
from itertools import product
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


def averaged(G):
    N=len(G)
    lam,V=np.linalg.eigh(1j*G)
    q=V[:N//4]
    G0=(q.conj().T@q)*(4/N)
    valid=abs(lam[:,None]-lam[None,:])<1e-10
    R=V@(G0*valid)@V.conj().T
    need(np.linalg.norm(R.imag)<2e-11,'real')
    return R.real


def measures(R,n):
    parity=K('J'+'J'+'I'*(n-2))
    D=(R-parity@R@parity)/2
    local=[dist(np.trace(D.reshape([2]*(2*n)),axis1=i,axis2=i+n).reshape(2**(n-1),-1))
           for i in range(n)]
    return dist(D),max(local)


def blocks():
    for n in range(3,9):
        for left in range(1,n-1):
            # Tensor order A,B,C and the remaining n-3 planes.
            P=K('JII'+'X'*(left-1)+'I'*(n-left-2))
            R=K('IXJ'+'I'*(left-1)+'X'*(n-left-2))
            U=K('XJJ'+'X'*(n-3))
            D=K('ZZ'+'I'*(n-2))
            N=2**n
            need(np.linalg.norm(P@R-R@P)==0,'commute')
            target=(np.eye(N)+(D+U)/2)/N
            # Dense eigensolvers for the smaller cases. For the large cases
            # use the spectral projectors of G with eigenvalues 0,+2i,-2i.
            G=P+R
            if n<=5:
                actual=averaged(G)
            else:
                active=-(G@G)/4
                zero=np.eye(N)-active
                startN=(np.eye(N)[:,:N//4]*2/sqrt(N))
                parts=[zero@startN,active@startN/sqrt(2),G@startN/sqrt(8)]
                actual=sum(L@L.T for L in parts)
            need(np.linalg.norm(actual-target)<1e-12,'attain')
            d,l=measures(actual,n)
            need(abs(d-.25)<1e-11 and l<1e-11,'distance')
            yield [n,left,4*N,2*N,2*N,16*N,0,0]


def survey(n):
    k=(n-1)//2
    left=[];right=[]
    for word in product('IXZJ',repeat=n):
        weight=n-word.count('I')
        if weight<=k and word.count('J')%2==1:
            left.append(word)
        if weight==n and word.count('J')%2==0:
            right.append(word)
    def encode(a):
        return np.array([['IXZJ'.index(j) for j in s] for s in a],np.int16)
    X=encode(left)
    def stats(Y):
        mismatch=(X[:,None,:]!=Y[None,:,:])
        # Distinct nonidentity letters anticommute.
        anti=(mismatch & (X[:,None,:]>0) & (Y[None,:,:]>0)).sum(axis=2)%2==1
        return mismatch.sum(axis=2)[anti]
    small=stats(encode(['ZZ'+'I'*(n-2)]))
    large=stats(encode(right))
    need(max(small)<=k+1<n-k+1<=min(large),'separation')
    return [n,0,k,len(small),len(large),int(max(small)),int(min(large))]


def raw():
    for row in blocks():
        yield row
        if row[0]<=7 and row[1]==row[0]-2:
            yield survey(row[0])


def stress():
    rng=np.random.default_rng(872)
    for n in (3,5):
        gen=[K(w) for w in product('IXZJ',repeat=n) if
             w.count('I')==n-2 and w.count('J')==1]
        Z=K('ZZ'+'I'*(n-2))
        S=K('ZI'+'I'*(n-2))+K('IZ'+'I'*(n-2))
        Y=K('J'*n)
        N=2**n
        for trial in range(84):
            g=rng.normal(size=len(gen)) if trial>=4 else np.arange(len(gen))<trial
            G=sum(c*op for c,op in zip(g,gen))
            need(np.linalg.norm(Y@G@Y.T+G)<1e-12,'sign')
            rho=averaged(G)
            odd=N*(rho-Y@rho@Y.T)/2
            need(abs(np.linalg.norm(odd)**2/N-np.trace(S@rho))<1e-10,'projection')
            d,l=measures(rho,n)
            if n==3:
                need(d*d<=l+4*l*l+1e-10,'robust')
            if n==5 and np.linalg.norm(G)>1e-9:
                # Include leakage for tests away from exact hiding. The
                # conditional rate penalty itself assumes full support.
                split=K('J'+'J'+'I'*(n-2))
                dd=N*(rho-split@rho@split)/2
                res=N*rho-np.eye(N)-Z/2-dd
                s0=(np.eye(N)+Z+S)/N
                need(abs((np.linalg.norm(dd)**2+np.linalg.norm(res)**2)/N-
                         .25-np.trace(s0@dd))<1e-10,'normalization')
    # Add an onsite term to break the even-support assumption.
    d,l=measures(averaged(K('JII')+K('IXJ')),3)
    need(d>.24999 and l<1e-10,'onsite control')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('ARITY ')]
    need(rows==list(raw()) and len(rows)==26,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['ARITY '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 26 exact rows')


if __name__=='__main__':
    stress()
    replay()
    print('PASS 21 preparations, five support counts, 168 stress tests, onsite control and four mutations')
