"""Instant, second derivative and regularity checks for the equal charged pair.
These numerical tests are independent of the polynomial residual algorithm."""
import sys,math,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from orbit import h,pi,flight,t0,need,exp,sqrt

def assess(tol):
    ray=flight(pi/2,begin=2e-8,rtol=tol)
    need(ray.status==1,'equatorial exit')
    x,z,b,L,B=ray.y[:,-1]
    t=exp(ray.t[-1])
    need(abs(z)+abs(x)+abs(b-pi/2)<2.e-12,'symmetry')
    k=-B*t/L*h*(t+1)**2
    need(abs(k-.18577552933104969)<100*tol and abs(t-t0)<10*tol,'meridional derivative')
    return t,k

def experiment():
    for tol in (1e-9,1e-11,3e-13):
        t,k=assess(tol)
        print('normal derivative',tol,'%.15f %.15f'%(t,k))
    target=.18577552933104969
    errors=[]
    for a in [.1,.05,.025,.0125,.00625,.003125,.0015625]:
        ray=flight(pi/2-a)
        need(ray.status==1,'finite endpoint')
        t=exp(ray.t[-1])
        x,z,b,l,B=ray.y[:,-1]
        z=z/t
        need(l>0 and b>pi/2 and z>0 and t>t0,'ordering')
        gap=2*z
        est=8*(t-t0)/gap**2
        print('gap',a,'%.10f %.10f %.10f'%(gap,est,gap/sqrt(t-t0)))
        errors.append(est-target)
    need(errors[-1]<4.e-6 and all(3.9<x/y<4.3 for x,y in zip(errors,errors[1:])),'second order')
    # A critical exponent alone would also fit this deliberately wrong
    # coordinate convention, unlike the coefficient and its ratio.
    wrong=est/h
    need(abs(wrong-target)>1.,'clock scale')
    print('clock rescaling rejected')
if __name__=='__main__':experiment()
