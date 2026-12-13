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

from itertools import combinations
from math import comb
C=K("IXJ")
arrows=[B,C,K("JIX"),K("IJX")]
even=[0,5,3,6]
odd=[1,4,2,7]
q=Q[np.ix_(even,even)]
err=[]


def same(x,y):
    diff=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    need(diff<2e-10,('mismatch',diff))
    err.append(diff)


def stats(x):
    a,b,c,d=x
    return np.array([2*(a*b+c*d),a*a-b*b+c*c-d*d]),np.array(
        [2*(a*c+b*d),a*a+b*b-c*c-d*d]),float(x@q@x)


def audit(V):
    U=V[np.ix_(even,even)]
    same(V[np.ix_(odd,odd)],q@U@q)
    same(U.T@U,np.eye(4))
    u,v=U[:,0],U[:,3]
    xa,xb,s=stats(u)
    ya,yb,t=stats(v)
    w=u@q@v
    same(xa@ya+xb@yb,-2*w*w)
    same((xa@ya-xb@yb)**2,4*((1-s)*(1-t)-w*w)*((1+s)*(1+t)-w*w))
    d,l=check_state(V@start@V.T)
    same(d,(np.linalg.norm(xa)+np.linalg.norm(ya))/4)
    same(l,max(np.linalg.norm(xa-ya),np.linalg.norm(xb-yb),
               abs(xa[1]+ya[1]),abs(xb[1]+yb[1]))/4)
    need(4*l*l+sqrt(max(0,1-4*d*d))>=1-2e-10,'floor')
    return d,l


def raw():
    for mode in range(2):
        for j in range(17 if mode else 256):
            if mode:
                V=(16*I-j*B)@(16*I+j*C)
            else:
                V=I
                for k in range(4):
                    V=(I+arrows[(j>>(2*k))&3])@V
            yield [mode,j]+[int(x) for x in np.r_[V[even,0],V[odd,1]]]


def checks():
    for mode,j,*digits in raw():
        if mode:
            V=expm(np.arctan(j/16)*(C-B))
            norm=256+j*j
            c=(256-j*j)/norm
            same(audit(V),[c*sqrt(2-c*c)/2,c/2])
            h=32*j/norm
            rho=V@start@V.T
            same(4*(rho-Q@rho@Q),c*(K('ZII')+K('IZI'))+c*h*(K('ZJJ')-K('JZJ')))
        else:
            V=I
            for i in range(4):
                V=expm(pi/4*arrows[(j>>(2*i))&3])@V
            norm=4
            audit(V)
        same(np.r_[V[even,0],V[odd,1]]*norm,digits)
    rng=np.random.default_rng(23013)
    for j in range(512):
        V=I
        for i in range(1+j%6):
            V=expm(sum(x*y for x,y in zip(rng.normal(size=4),arrows)))@V
        audit(V)
    # Compare all fifteen at equal angles. The all-rate proof is separate.
    wins=[]
    for i,j in combinations(range(6),2):
        lib=arrows+[A,F]
        V=expm(-pi/4*(lib[i]+lib[j]))
        d,l=check_state(V@start@V.T)
        if d>1e-9 and l<1e-9:
            wins.append((i,j))
            same(d,.5)
    need(wins==[(0,5),(1,4)],wins)
    V=expm(.1*(B+C))
    need(audit(V)[1]>.48,'common control')
    for a,b in rng.normal(size=(64,2)):
        V=expm(-a*F-b*B)
        rho=V@start@V.T
        ca,cb=np.cos(2*a),np.cos(2*b)
        sa,sb=np.sin(2*a),np.sin(2*b)
        same(4*(rho-Q@rho@Q),ca*cb*K('ZII')+ca*K('IZI')
             +sa*sb*K('ZJJ')-sb*K('JZJ'))
    x=expm(pi/4*B)
    y=expm(-pi/4*B-pi/2*C)
    same(audit(x),[.5,.5])
    same(audit(y),[.5,.5])
    X,Y=[V@start@V.T for V in (x,y)]
    same(8*X,(I+K('JIJ'))@(I+K('IZI')))
    same(8*Y,(I-K('JIJ'))@(I-K('IZI')))
    same(4*(X+Y),I+K('JZJ'))
    for t in np.linspace(0,1,41):
        same(check_state(t*X+(1-t)*Y),[.5,abs(2*t-1)/2])


def cursor():
    v=expm(-pi/4*A)
    w=expm(-pi/4*B)@v
    r=[V@start@V.T for V in (I,v,w)]
    for m in (2,3,4,5,7,10,14,20,32,48):
        for shaped in (False,True):
            weights=[sqrt(j*(m+1-j))*2/(m+1) if shaped else 1
                     for j in range(1,m+1)]
            H=np.diag(weights,1)+np.diag(weights,-1)
            P=np.linalg.eigh(H)[1]**2
            a,b=(P@P[0])[:2]
            p=comb(2*m,m)/4**m
            same([a,b],[p,p*m/(2*m-1)] if shaped else [1.5/(m+2),1/(m+2)])
            d,l=check_state(a*r[0]+b*r[1]+(1-a-b)*r[2])
            same(l,a/2)
            need(d+1e-12>=(1-a-b)/2,'cursor')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('STAR ')]
    need(rows==list(raw()) and len(rows)==273,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['STAR '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 273 exact rows')


if __name__=='__main__':
    checks()
    cursor()
    replay()
    print('worst numerical residual',max(err))
    print('PASS 273 rows, 512 switched schedules, 15 pairs, 64 common targets, 41 mixtures, 20 clocks, 4 damaged logs')
