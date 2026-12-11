"""Fiber-resolvent quadrature for the split coined walk, without a rest-energy input."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from math import cos,sin,atan2,hypot,pi,sqrt,tan

def bands(k,theta):
    c,s=cos(k),sin(k)
    n=hypot(sin(theta)*c,s)
    return atan2(n,cos(theta)*c), n


def cayley(w,theta,K):
    def f(q):
        k,l=K*.5+q,K*.5-q
        e,a=bands(k,theta); g,b=bands(l,theta)
        d=(sin(theta)**2*cos(k)*cos(l)+sin(k)*sin(l))/(a*b)
        sm=e+g;df=e-g
        # cot[(w−f)/2]+cot[(w+f)/2] = 2 sin(w)/(cos(f)-cos(w))
        # denominator is written as a product to avoid loss near w=f.
        return (1-d)/(2*sin((w+sm)/2)*sin((w-sm)/2))+(1+d)/(2*sin((w+df)/2)*sin((w-df)/2))
    # cos(f)-cos(w)=2 sin[(w+f)/2] sin[(w-f)/2]
    return sin(w)*.5*quad(f,0,pi/2,epsabs=1.e-8,epsrel=2.e-10,limit=160,points=[min(pi/4,theta)])[0]*2/pi

def solution(theta,K,chi):
    lower=2*np.arcsin(cos(theta)*sin(abs(K)/2))
    upper=2*np.arccos(cos(theta)*cos(K/2))
    r=upper-lower
    def h(w): return cayley(w,theta,K)-1/tan(chi/2)
    for margin in (3e-5,1e-6,1e-8,1e-10):
        x,y=lower+margin*r,upper-margin*r
        if h(x)*h(y)<0:
            return brentq(h,x,y,xtol=1e-14,rtol=4e-15)
    raise ArithmeticError(f'gap root missing: {theta},{K},{chi}')

if __name__=='__main__':
    for chi in (pi/2,2*pi/3,pi):
        print("chi",chi)
        for t in (.3,.15,.08,.04,.02,.01,.005):
            E0=solution(t,0,chi)/t
            res=[]
            for ratio in (.25,1,2):
                E=solution(t,ratio*t,chi)/t
                res.append((E,sqrt(max(0,(E**2-E0**2)/ratio**2))))
            print(t,round(E0,9),[(round(x,8),round(y,8)) for x,y in res],flush=True)
