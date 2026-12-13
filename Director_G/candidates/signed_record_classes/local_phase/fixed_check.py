"""Fixed directions, corrected direction and logarithm checks. NumPy, SciPy."""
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


def dynamics():
    target=(I-B)@(I-A)/2
    corrected=expm(-pi*(F+B)/4)
    even=[0,1,6,7]
    odd=[2,3,4,5]
    need(np.linalg.norm(target[:,even]-corrected[:,even])<2e-14,'even')
    need(np.linalg.norm(target[:,odd]@target[:,odd].T-corrected[:,odd]@corrected[:,odd].T)<2e-13,'same odd range')
    need(np.max(abs(np.diag(target[:,odd].T@corrected[:,odd])))<1e-13,'odd tests')
    need(np.linalg.norm(target@start@target.T-corrected@start@corrected.T)<1e-13,'source')
    worst=0.
    rng=np.random.default_rng(20013)
    for a,b in [(0.,0.),(pi/4,pi/4),(0.,pi/2),(pi/2,0.)]+list(rng.uniform(-9,9,(200,2))):
        for first in (A,F):
            R=expm(-a*first-b*B)
            d,l=check_state(R@start@R.T)
            if first is A:
                r=np.hypot(a,b)
                c=np.cos(r)
                f=np.sinc(r/pi)
                q=2*a*f*c
                visible=(abs(c*c-(a*f)**2)+(b*f)**2)/2
                need(visible>=(1-abs(q))/2-1e-12,'lower limit')
                if a==b:
                    need(l>1/6-1e-12 and d*d>1/8-1e-12,'equal')
            else:
                q=np.sin(2*a)*np.cos(2*b)
                visible=abs(np.cos(2*a))/2
            worst=max(worst,abs(l-visible),abs(4*d*d+q*q-1))
    need(worst<1e-11,'dynamics')
    return float(worst)


def branches():
    C=A@B
    axis=(A+B+C)/sqrt(3)
    goal=(I-B)@(I-A)/2
    rng=np.random.default_rng(19)
    count=0
    for sign in (1,-1):
        for turns in [(0,0,0,0),(0,0,0,1),(0,-1,0,0)]+list(rng.integers(-3,4,(20,4))):
            # Random orthogonal planes paired by the complex structure.
            H=np.zeros((8,8))
            P=I.copy()
            tr=0.
            for n in turns:
                x=P@rng.normal(size=8)
                x/=np.linalg.norm(x)
                y=axis@x
                P-=np.outer(x,x)+np.outer(y,y)
                angle=(-pi/3 if sign==1 else 2*pi/3)+2*pi*n
                H+=angle*(np.outer(y,x)-np.outer(x,y))
                tr+=2*angle
            need(np.linalg.norm(expm(H)-sign*goal)<1e-10,'logarithm')
            need(abs(np.sum(C*H)-tr/sqrt(3))<1e-10,'trace')
            need(abs(np.sum(C*H))>=4*pi/(3*sqrt(3))-1e-10,'gap')
            count+=1
    return count


def raw():
    for mode in (0,1):
        for c in range(mode,4):
            for a in range(-3,4):
                for b in range(-3,4):
                    if not (a or b or c):
                        continue
                    r,s,t=c*c,a*a,b*b
                    if mode==0:
                        h,q,x,y,u=r+s+t,2*c*a,r-s-t,r-s+t,2*a*b
                    else:
                        h,q=(r+s)*(r+t),2*c*a*(r-t)
                        x,y,u=(r-s)*(r-t),(r-s)*(r+t),4*r*a*b
                    yield [mode,c,a,b,2*h,2*q,2*x,2*y,2*u,
                           4*(h*h-q*q),4*(x*x+y*y),4*x*x,4*y*y]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('FIXED ')]
    need(rows==list(raw()) and len(rows)==342,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['FIXED '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 342 exact rows')


if __name__=='__main__':
    print('worst dynamics error',dynamics(),'logarithms',branches())
    replay()
    print('PASS 408 evolutions, 46 logarithms, basis checks and four damaged logs')
