"""Blind time, fixed generator, and discrete-sampling controls. NumPy / SciPy."""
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

Z1,Z2,Z12,L,C,U=map(K,['ZII','IZI','ZZI','JII','IXJ','XJJ'])
best=(2*I+Z12+U)/16


def propagator(H,t):
    W=expm(-H*t)
    return W@start@W.T


def pinched(H,T=None):
    # Equal spectral values stay in one block, including zero.
    w,V=np.linalg.eigh(1j*H)
    lag=w[:,None]-w[None,:]
    if T is None:
        fac=(abs(lag)<1e-10)
    else:
        r=lag*T/2
        fac=np.exp(1j*r)*np.sinc(r/pi)
    rho=V@((V.conj().T@start@V)*fac)@V.conj().T
    need(np.linalg.norm(rho.imag)<1e-11,'real')
    return rho.real


def bounds(rho,limit):
    d,l=check_state(rho)
    D=(rho-Q@rho@Q)/2
    err=np.sum(rho*(rho-start))
    square=np.sum((rho-D-I/8-Z12/16)**2)
    need(abs(square+np.sum(D**2)-1/32-np.sum(start*D)-err)<2e-12,'projection identity')
    need(d*d+2*square<=1/16+l+2*abs(err)+1e-11,'budget')
    if limit:
        need(abs(err)<2e-11,'stationary requirement')
    return d,l


def continuous():
    for H in (L+C,2*A+L+C,3*A+L+C):
        rho=pinched(H)
        need(np.linalg.norm(rho-best)<1e-12,'attainment')
        need(np.allclose(bounds(rho,True),[.25,0],atol=1e-12,rtol=0),'hidden')
        need(np.linalg.norm(H@rho-rho@H)<1e-12,'stationary')
    need(np.linalg.norm(pinched(L+1.01*C)-I/8)<1e-12,'detuned')
    for t in np.linspace(0,pi,13):
        need(np.allclose(check_state(propagator(L+C,t)),[.5,.5],atol=1e-12,rtol=0),
             'time known')
    # Two sources of classical timing randomness with the same marginals.
    independent=sum(expm(-i*L*pi/4)@propagator(C,j*pi/4)@expm(i*L*pi/4)
                    for i,j in product(range(4),repeat=2))/16
    need(np.linalg.norm(independent-I/8)<1e-12,'independent phases')
    selected=(propagator(L+C,pi/4)+propagator(L+C,3*pi/4))/2
    need(np.linalg.norm(selected-(I+U)/8)<1e-12,'two selected phases')
    need(np.allclose(bounds(selected,False),[.5,0],atol=1e-12,rtol=0),'false ceiling')
    try:
        bounds(selected,True)
    except ValueError as exc:
        need(str(exc)=='stationary requirement','wrong rejection')
    else:
        raise ValueError('selector mistaken for dephasing')
    rng=np.random.default_rng(2193)
    for _ in range(120):
        X=rng.normal(size=(8,8))
        H=X-X.T
        bounds(pinched(H),True)
        bounds(pinched(H,T=rng.uniform(.1,12)),False)


def timing():
    out=[]
    for cycles,c in product([1,10,25,50,100],[1.,1.01,.5,2.]):
        T=pi*cycles
        d,l=bounds(pinched(L+c*C,T),False)
        def f(x):
            return np.exp(1j*x*T)*np.sinc(x*T/pi)
        # An incomplete B period leaves a one-plane term in addition to the joint one.
        local=abs(f(c).real)/2
        joint=abs(f(c-1)-f(-c-1))/4
        need(abs(l-local)<1e-11 and abs(d-np.hypot(local,joint))<1e-11,'window')
        if cycles==50 and c==1.01:
            R=pinched(L+c*C,T)
            need(abs(np.trace(U@R))<1e-11,'blind axis')
            need(abs(abs(np.trace(K('ZJJ')@R))/2-d)<1e-11,'rotated axis')
        if c==1.01:
            out.append((cycles,round(float(d),9),round(float(l),9)))
    return out


def raw():
    # Four quarter-turn samples. Frequencies 4 and -4 alias to zero.
    alias=[]
    for a,b,c in product(range(-2,3),repeat=3):
        H=a*A+b*L+c*C
        rho=sum(propagator(H,t*pi/4) for t in range(4))/4
        if np.linalg.norm(pinched(H)-rho)>1e-9:
            alias.append((a,b,c))
        scaled=np.rint(64*rho)
        need(np.linalg.norm(scaled-64*rho)<1e-9,'integer')
        yield [a,b,c]+list(scaled.astype(int).flat)
    need((0,2,2) in alias and (0,1,1) not in alias,'alias control')
    need(all(sum(abs(x)==2 for x in t)>=2 for t in alias),'unpredicted alias')


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('MEAN ')]
    need(rows==list(raw()) and len(rows)==125,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['MEAN '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 125 exact rows')


if __name__=='__main__':
    continuous()
    print('one-percent detuning',timing())
    replay()
    print('PASS independent clocks, biased sampling, 240 spectral checks and 20 windows')
