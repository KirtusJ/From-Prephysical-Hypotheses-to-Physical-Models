"""Response certificate and an independent time-domain check of attainability."""
from fractions import Fraction as F
from math import factorial


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def decay(a):
    """Alternating tail for exp(-a), after the terms are decreasing."""
    require(0<a<=4,'exponential domain')
    lo=sum((-a)**i/factorial(i) for i in range(34))
    hi=lo+a**34/factorial(34)
    require(0<lo<hi<1,'enclosure')
    return lo,hi


def certificate():
    low,high=F(49,50),F(51,50)
    cap=F(31,40)
    eig=1-decay(high/2)[0]
    signed=(1-cap)*high/2+(2*cap-1)*eig
    steady=1-(1-decay(low)[0])/low
    tail=(1-decay(high)[0])**2*decay(4*low)[1]/(2*low)
    bias=F(1,200)
    require(signed<F(334478,10**6) and steady-tail>F(358423,10**6),'margin')
    require(signed+bias<F(346,1000)<steady-tail-bias,'threshold')
    print('signed upper, steady lower, ringdown allowance',
          *map(float,(signed,steady-tail,tail)))


def dynamics():
    import numpy as np
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq

    k=brentq(lambda x:x*np.tan(x/2)-1,1,2)
    j=brentq(lambda x:x/np.tan(x/2)+1,3.2,4.2)
    lam,mu=1/(1+k*k),1/(1+j*j)
    target=(3*lam+mu)/4
    # Top even/odd modes, normalized on [0,1].
    def pair(t):
        u=np.cos(k*(t-.5))/np.sqrt(.5+np.sin(k)/(2*k))
        v=np.sin(j*(t-.5))/np.sqrt(.5-np.sin(j)/(2*j))
        return np.array([np.sqrt(3)*u+v,-np.sqrt(3)*u+v])/2
    def solve(t,y):
        z=y[:2]
        inp=pair(t)
        return np.r_[inp-z,z*z,inp*inp,inp.sum()**2]
    run=solve_ivp(solve,[0,1],np.zeros(7),method="DOP853",rtol=1e-12,atol=1e-14)
    require(run.success,'integration')
    y=run.y[:,-1]
    require(max(abs(y[4:]-1))<1e-10,'normalization and overlap')
    measured=np.mean(y[2:4]+y[:2]**2/2)
    require(abs(target-measured)<1e-10,'eigenmode attainment')
    print('leading efficiencies, signed target and integrated response',lam,mu,target,measured)
    # Independent piecewise-constant collocation. Splitting the diagonal cells
    # exactly is unnecessary for this convergence diagnostic.
    last=1.
    for n in [32,64,128,256]:
        t=(np.arange(n)+.5)/n
        K=np.exp(-abs(t[:,None]-t[None,:]))/(2*n)
        roots=np.linalg.eigvalsh(K)[::-1]
        residual=max(abs(roots[0]-lam),abs(roots[1]-mu))
        require(residual<last and abs(K.sum()/n-np.exp(-1))<1/n**2,'convergence')
        last=residual
    print('256-node maximum leading eigenvalue error',last)


if __name__=='__main__':
    certificate()
    dynamics()
