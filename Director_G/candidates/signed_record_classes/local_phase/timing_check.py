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

from functools import cache
from math import cos, sin
from itertools import product

C=K('IXJ')
HA,HB=K('JZJ'),K('ZJJ')
ONE=1<<30


def rounded(x,m):
    return (1 if x>=0 else -1)*((abs(x)+m//2)//m)


@cache
def raw():
    # Only the initially even column is needed. Flipping T and
    # conjugating by ZA ZB supplies the other for this generator.
    rows=[]
    for n in range(1,128):
        v=[ONE,0,0,0]
        for k in range(1,5+8*n):
            a=v[:]
            for m in range(1,13):
                a=[rounded(210828714*(1 if j in [1,2] else -1)*
                           (a[j^1]+rounded(a[j^2],n)),ONE*m) for j in range(4)]
                v=[x+y for x,y in zip(v,a)]
            if k==4 or k==4+8*n:
                u=[0]*16
                for j,i in enumerate([0,5,3,6]):
                    u[i]=v[j]
                    u[8+(i^1)]=(1 if j in (0,3) else -1)*v[j]
                rows.append([n,k]+u)
    return rows


errors=[]


def same(x,y,tol=3e-10):
    e=float(np.max(abs(np.asarray(x)-np.asarray(y))))
    errors.append(e)
    need(e<tol,('matrix',e))


def avg(G,times):
    V=[expm(t*G) for t in times]
    return sum(M@start@M.T for M in V)/len(V)


def guest():
    mx=md=0.
    for n in range(1,128):
        G=B+C/n
        approx=np.zeros((8,8))
        for _,k,*u in raw()[2*n-2:2*n]:
            V=np.array(u).reshape(2,8).T/ONE
            exact=expm(k*pi/16*G)[:,:2]
            mx=max(mx,float(np.max(abs(V-exact))))
            approx+=V@V.T/4
        rho=avg(G,[pi/4,pi*(2*n+1)/4])
        d=cos(pi/(2*n))/2 if n%2 else 0
        same(check_state(rho),[d,0])
        same(4*(rho-Q@rho@Q),2*d*HA)
        md=max(md,float(dist(rho-approx)))
    need(max(mx,md)<4e-6,'fixed point')
    print('guest |column| max and density half trace-norm error',mx,md)


def spectral(G,times):
    # Long evolution can spoil normalization in a direct scaled exponential.
    w,U=np.linalg.eigh(1j*G)
    V=[(U*np.exp(-1j*t*w))@U.conj().T for t in times]
    for M in V:
        same(M.imag,0)
        same(M.real.T@M.real,I)
    return sum(M.real@start@M.real.T for M in V)/len(V)


def pell():
    p,q=1,0
    G=B+sqrt(2)*C
    for k in range(1,6):
        p,q=3*p+4*q,2*p+3*q
        need(p*p-2*q*q==1 and p%2 and not q%2,'Pell')
        T=p*pi/4
        h=(2*q-p)*pi/(4*sqrt(2))
        t=[T-h,T+h]
        need(t[0]>0,'positive time')
        f=(3-2*sqrt(2))**k
        d=cos(pi*f/sqrt(2))*cos(pi*(1+sqrt(2))*f/(2*sqrt(2)))/2
        rho=spectral(G,t)
        same(rho,avg(G,t))
        same(check_state(rho),[d,0])
        same(4*(rho-Q@rho@Q),sin(2*h)*cos(2*T*sqrt(2))*sin(2*T)*
             (-sin(2*h*sqrt(2)))*HB)
        for delta in [.001,.01,.05]:
            r=spectral(G,[a+b for a in t for b in [-delta,delta]])
            same(check_state(r),[d*cos(2*delta)*cos(2*sqrt(2)*delta),0])
        L=4*(1+sqrt(2))*max(t)/pi
        need((1-2*d)*L*L>=1/49,'resource')
        print('Pell',p,q,'latest',round(max(t),6),'distance',round(d,11))


def scheduled():
    # Independently inspect both orientations, including degenerate C.
    rng=np.random.default_rng(25013)
    for i in range(160):
        G=sum(x*P for x,P in zip(rng.normal(size=4),[B,C,K('JIX'),K('IJX')]))
        if i<4:
            G=[B,0*B,B+C,B-C][i]
        t=rng.uniform(0,4,size=4)
        rho=avg(G,t)
        d,l=check_state(rho)
        L=max(1,4*np.linalg.norm(G,2)*max(t)/pi)
        e=1-2*d+12*l
        need(e*L**2+1e-10>=1/49,'bound')
        measures=[]
        for odd,H in [([5,3],HA),([3,5],HB)]:
            for sign in (-1,1):
                D=sign*G[np.ix_(odd,[0,6])]
                left,w,right=np.linalg.svd(D)
                right=right.T
                for z in (left,right):
                    if np.linalg.det(z)<0:
                        z[:,1]*=-1
                        w[1]*=-1
                if np.trace(left.T@right)<0:
                    left=-left
                    w=-w
                same(D,left@np.diag(w)@right.T)
                c=np.trace(left.T@right)/2
                pred=c*np.sin(2*np.outer(w,t)).mean()
                same(pred,sign*np.trace(H@rho))
                measures.append(pred)
        need(max(measures)>=1-e-1e-10,'words')
    # A switch of generator invalidates the conclusion at finite time.
    X=avg(B,[pi/4])
    Y=avg(-B-2*C,[pi/4])
    same(check_state((X+Y)/2),[.5,0])


def arithmetic():
    # Small odd signed representatives, all sign and zero-index cases.
    ks=list(product(range(-5,6),repeat=2))
    for (a,b),(c,d) in product(ks,repeat=2):
        det=(1+4*a)*(1+4*d)-(1+4*b)*(1+4*c)
        need(abs(det)>=4 or (det==0 and (a-c-b+d)%2==0),'relative sign')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('TIME ')]
    need(rows==list(raw()) and len(rows)==254,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['TIME '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 254 exact rows')


if __name__=='__main__':
    replay()
    guest()
    pell()
    scheduled()
    arithmetic()
    print('worst floating identity residual',max(errors))
    print('PASS 127 rate ratios, 5 fixed-generator pairs, 15 jitter tests, 160 ensembles, 14641 determinants, 4 damaged logs')
