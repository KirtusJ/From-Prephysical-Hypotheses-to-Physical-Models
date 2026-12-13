"""Cyclic-delay witnesses, adverse cases and prospective error calculation."""
from math import pi, sqrt, cos
from fractions import Fraction as F
import numpy as np


def require(test, why):
    if not test:
        raise ArithmeticError(why)


def cyclic(x):
    return np.array([x @ np.roll(x,-k)/(x@x) for k in range(x.size)])


def verify(a,b):
    n = len(a)
    require(np.allclose([a@a,b@b,(a+b)@(a+b)],n,rtol=0,atol=1e-9),'one pulse')
    c = (cyclic(a)+cyclic(b))/2
    for x in a,b:
        whole = cyclic(x)
        # Each zero-padded autocorrelation is obtained from a separate tap.
        linear = np.correlate(x,x,mode='full')[n-1:]/(x@x)
        require(np.allclose(linear+np.r_[0.,linear[:0:-1]],whole,atol=1e-12,rtol=0),'two taps')
    require(abs(c.mean()-(a.mean()**2+b.mean()**2)/2)<1e-12,'DC')
    return c


def discrete():
    # Exact frequencies for the finite circle Z/4Z, then larger cyclic grids.
    for law in [[1,1,1,1],[1,0,1,0],[0,1,1,1],[0,1,0,0],[4,1,2,1],[3,1,0,1],
                [1]*32,[1,0,2,8,0,0,3,0,1,1,2],[2,5,1,0,0,0,0,1,5]]:
        n=len(law)
        weights=np.array(law)/sum(law)
        coeff=np.fft.fft(weights).real
        k=np.argmax(coeff[1:])+1
        beta=coeff[k]
        f=np.cos(2*pi*k*np.arange(n)/n)
        f /= sqrt(np.mean(f**2))
        a,b=(sqrt(3)+f)/2,(-sqrt(3)+f)/2
        observed=weights@verify(a,b)
        require(abs(observed-(3+beta)/4)<1e-12,'attainment')
        print('bins',n,'harmonic',k,'beta,score',round(beta,8),round(observed,8))
    n=120
    # Equal bins on either side of each switch. Total AND combined are constant.
    for k in [1,2,3,5,10,15,30]:
        f=np.tile(np.repeat([1.,-1.],n//(2*k)),k)
        a,b=(sqrt(3)+f)/2,(-sqrt(3)+f)/2
        c=verify(a,b)
        require(np.allclose((a+b)**2,1.) and np.allclose(a*a+b*b,2.),'constant powers')
        w=k*np.arange(n)/n
        require(np.max(abs(c-(1-abs(w-np.rint(w)))))<1e-12,'square wave law')
        require(abs(c.mean()-.75)<1e-12,'uniform')
        require(np.allclose(c[::n//k],1.),'alias')


def alias():
    # A finite menu with noncommensurate times. Numeric example only.
    menu=[sqrt(2)-1,sqrt(3)-1,pi-3]
    score,n=max((min(1-abs(k*d-round(k*d)) for d in menu),k)
                for k in range(1,100001))
    require(score>.98,'near alias')
    print('finite menu, square-wave frequency and worst overlap',n,score)
    # A reference tracking the carrier can recover full apparent retention
    # for a real wave occupying two real quadratures.
    t=2*pi*np.arange(128)/128
    a=sqrt(2)*np.cos(7*t)
    b=sqrt(2)*np.cos(7*t+2*pi/3)
    c=verify(a,b)
    require(abs(c.mean())<1e-12,'raw untracked carrier')
    for x in [a,b]:
        two=sum((np.mean(x*y))**2 for y in [sqrt(2)*np.cos(7*t),sqrt(2)*np.sin(7*t)])
        require(abs(two-1)<1e-12,'two real quadratures')
    # Pulse-level mixing defeats a pooled gate.
    pulses=[(F(3,4),1,-1),(F(1,4),1,1)]
    require(sum(p*(a+b)**2 for p,a,b in pulses)==1,'pooled counterexample')


def prospective():
    tol,beta=F(1,20),F(1,10)
    dc=F(3,4)+tol/2
    expected=(1+dc+(1-dc)*beta)/2
    q=expected/(F(98,100)-F(1,100))
    require(q**64<F(7578,10**6),'64-trial design')
    require(q**63>F(7578,10**6),'trial count sensitivity')
    print('prospective upper',expected,q,float(q**64))


if __name__=='__main__':
    discrete()
    alias()
    prospective()
