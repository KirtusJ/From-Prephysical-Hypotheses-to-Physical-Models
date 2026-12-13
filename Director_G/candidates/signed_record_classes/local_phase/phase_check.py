"""Classical octal clock comparison. NumPy only, optional serial log."""
from math import comb, factorial, pi, sqrt
from pathlib import Path
import sys
import numpy as np


def need(ok,why):
    if not ok:
        raise ValueError(why)


def weights(m):
    return np.array([comb(m,i)/2**m for i in range(m+1)])


def density(m,angles):
    modes=np.arange(m+1)
    V=np.exp(1j*np.outer(modes,angles))*np.sqrt(weights(m))[:,None]
    return V@V.conj().T/len(angles)


def dist(M):
    return abs(np.linalg.eigvalsh(M)).sum()/2


def parity(theta,m):
    c=np.mean(np.cos(theta)**m)
    s=np.mean(-np.sin(theta)*np.cos(theta)**(m-1))
    return c,s


def rotor():
    I=np.eye(2)
    X=I[::-1]
    J=np.array([[0.,-1.],[1.,0.]])
    decode=np.block([[I,0*I],[0*I,-J]])
    initial=np.diag([.5,.5,0.,0.])
    for theta in np.arange(19)*2*pi/19:
        u=np.array([np.cos(theta/2),-np.sin(theta/2)])
        W=u[0]*np.eye(4)+u[1]*np.kron(X,J)
        decoded=decode@W@initial@W.T@decode.T
        need(np.linalg.norm(decoded-np.kron(np.outer(u,u),I/2))<1e-12,'decode')
    # Real symmetric basis, without assuming the complex mode formula.
    for m in (2,4,6,8):
        def real(n):
            t=pi*np.arange(n)/n
            V=np.stack([sqrt(comb(m,i))*np.cos(t)**(m-i)*(-np.sin(t))**i
                        for i in range(m+1)])
            return V@V.T/n
        need(abs(dist(real(8)-real(19))-(0 if m<8 else 1/256))<1e-12,'real')


def grid():
    rng=np.random.default_rng(213)
    for N in range(2,21):
        for m in (N-1,N):
            angles=rng.uniform(-pi,pi)+np.arange(N)*2*pi/N
            delta=density(m,angles)-np.diag(weights(m))
            target=0 if m<N else 2.**(-N)
            need(abs(dist(delta)-target)<2e-12,'threshold')
        for _ in range(8):
            phases=rng.uniform(-pi,pi,size=N)
            need(dist(density(N,phases)-np.diag(weights(N)))>=2.**(-N)-1e-12,
                 'rank bound')
    # Blind parity setting, and fixed unknown offset across independent batches.
    base=pi*np.arange(8)/4
    cont=pi*np.arange(21)*2/21
    z0,x0=parity(cont,8)
    need(abs(z0-35/128)<1e-12 and abs(x0)<1e-12,'uniform parity')
    z,x=parity(base+pi/16,8)
    need(abs(z-z0)<1e-12 and abs(abs(x)-1/128)<1e-12,'blind axis')
    both=np.zeros((81,81),complex)
    avg=np.zeros((9,9),complex)
    ref=np.diag(weights(8))
    for delta in np.arange(37)*2*pi/37:
        z,x=parity(base+delta,8)
        need(abs(((z-z0)**2+x*x)/2-2/256**2)<1e-13,'two axes')
        # An actual binary test. No subtraction of the null mean in the score.
        t=2*pi*np.arange(3)/(3*8)
        prob=sum(parity(base+delta-g,8)[0]**2 for g in t)/3
        need(abs(prob-z0**2-2/256**2)<1e-13,'three calibrated settings')
        # A fixed laboratory parity axis alone can lose contrast.
        M=density(8,base+delta)
        both+=np.kron(M,M)/37
        avg+=M/37
    need(dist(avg-ref)<1e-12,'refreshed offset')
    need(abs(dist(both-np.kron(ref,ref))-1/256**2)<1e-12,'shared offset')


def raw():
    # The integral is a beta moment. Compute the grid instead by binomial
    # coefficients keeping all exponents congruent to zero mod 8.
    for m in range(17):
        for r in range(m+1):
            mean=grid=0
            if r%2==0 and m%2==0:
                a,b=r//2,(m-r)//2
                mean=factorial(2*a)*factorial(2*b)//(factorial(a)*factorial(b)*factorial(a+b))
                grid=sum((-1)**(a+i)*comb(r,i)*comb(m-r,j)
                         for i in range(r+1) for j in range(m-r+1)
                         if (m-2*i-2*j)%8==0)
            yield [m,r,grid,mean,grid-mean]


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('PHASE ')]
    need(rows==list(raw()) and len(rows)==153,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['PHASE '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 153 exact rows')


if __name__=='__main__':
    rotor()
    grid()
    replay()
    print('PASS 19 grid sizes, 152 irregular grids, real state and shared-offset checks, four mutations')
