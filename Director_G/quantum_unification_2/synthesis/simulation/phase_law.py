"""Adverse controls for phase averaging in the Dirac measurement.

Only the endpoints in rational() and the gain bounds in contrast()
use outward or rational arithmetic. Matrix and integral checks below
are tests of the proof and conventions, not interval guarantees.
"""
from fractions import Fraction as Q
from math import factorial, cosh, cos, sqrt, pi
from cmath import exp
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_jacobi

GAP = Q(79,100)
T = 13


def require(p,where):
    if not p:
        raise ArithmeticError(where)


def hyperbolic(y,n=28):
    """Enclose cosh(y) by positive series and a decreasing ratio."""
    require(0 <= y <= 11 and n >= 12,"range")
    partial = sum(y**j/factorial(j) for j in range(0,2*n+1,2))
    first = y**(2*n+2)/factorial(2*n+2)
    rate = y*y/((2*n+3)*(2*n+4))
    require(0 <= rate < 1,"series ratio")
    return partial,partial+first/(1-rate)


def rational():
    lo,hi = hyperbolic(GAP*T)
    require(10000 < lo <= hi and 69314750*hi < 10**12 < 69314751*lo,
            "clock envelope")
    # Bracket the critical duration at error 1/10000 by monotonicity.
    mid = 12536060189
    require(hyperbolic(GAP*Q(mid,10**9))[1] < 10000 <
            hyperbolic(GAP*Q(mid+1,10**9))[0], "critical duration")
    require(10000 < (GAP*T)**4, "four uniform waits")
    require(Q(995,1000)*Q(795,1000)>GAP, "incoming gap")
    print("duration bracket, in billionths",mid,mid+1)


def contrast():
    for j,(x,y,z,A,B,cut) in enumerate([
            (87690153,75070798,1566452,1066859,119520,22),
            (87629531,75116091,1575671,1067633,132798,3)]):
        k=Q(1,200)
        a,b=Q(A,10**6),Q(B,10**6)
        f,h,e=Q(1,100000),Q(1001,1000),Q(1,50)
        lower=(1-f)*(Q(x,10**7)-Q(90,7500))-h*k
        upper=(1+f)*(Q(y,10**7)+Q(90,7500))+h*k
        base=(1+f)*Q(z,10**7)+h*k
        value=(1-f)*((1-e)*lower/(1+e)-h*k) - (1+f)*(
            (1+e)/(1-e)*(a*upper+b*base)+(a+b)*h*k)
        require(value>Q(cut,1000), "positive margin")
        require((1+e)*base<40*k and (1+e)*h<40, "gain cap")
        print("lower bound, in billionths",j,value*10**9//1)


def response(t,g,x):
    w = t*sqrt(abs(x*x-g*g))
    return (cos(w) if x>=g else cosh(w))/cosh(t*g)


def telegraph(t,g,x):
    # Half the trace selects histories returning to their initial sign.
    # Generator is complex tilted. Divide by the untilted return probability.
    rate = 2*g
    m = (t/2)*np.array([[-rate+2j*x,rate],[rate,-rate-2j*x]])
    answer = np.trace(expm(m))/(1+np.exp(-2*t*g))
    return answer


def mixture(t,g,x):
    # Conditional on 2k flips, plus and minus durations have k+1 and
    # k intervals in one order or the other. Average over the starts.
    # Symmetrizing Beta(k+1,k) gives Beta(k,k). At k=0 use the two atoms.
    y = t*g
    den = cosh(y)
    weight = 1/den
    value = weight*cos(t*x)
    for k in range(1,51):
        z,a = roots_jacobi(96,k-1,k-1)
        factor = np.average(np.cos(t*x*z),weights=a)
        weight *= y*y/((2*k-1)*(2*k))
        value += factor*weight
    return value


def compare():
    v=0.0
    g=float(GAP)
    tests = (0,.375,.789,.79,.791,.93,1.04,1.9,3.52,5.1)
    for x in tests:
        h=response(T,g,x)
        v=max(v,abs(h-telegraph(T,g,x)),abs(h-mixture(T,g,x)))
    require(v<2e-13, "two realizations")
    p=1/cosh(T*g)
    for j in range(128):
        x=sqrt(g*g+(j*pi/T)**2)
        require(abs(response(T,g,x)-(-1)**j*p)<2e-14,"peaks")
    # Each atom has mass p/2. Dropping the atoms and renormalizing
    # almost doubles the envelope at the extremum with index five for this clock.
    x=sqrt(g*g+(5*pi/T)**2)
    dropped=(response(T,g,x)-p*cos(T*x))/(1-p)
    require(abs(dropped)>1e-4, "dropping atoms")
    print("matrix and mixture max deviation",format(v,".2g"))
    print("peak with index five after removing atoms",format(dropped,".9g"))


def value(a,b):
    return float(np.trace(a+b-2*a@b).real/2)


def frame(r,n,k):
    z=r.normal(size=(n,k))+1j*r.normal(size=(n,k))
    return np.linalg.qr(z)[0]


def covariances():
    r=np.random.default_rng(50318)
    cnt=0
    for rank in (1,2,4):
        n=2*rank
        p=np.diag([1]*rank+[0]*rank)
        for x in [.79, .86, 1.06, 3.18, 7.7, 52.,900.]:
            # Compute the coherence factor by the matrix exponential.
            phase=exp(1j*x*T)*telegraph(T,float(GAP),x)
            for _ in range(40):
                w=frame(r,n,rank)
                q=w@w.conj().T
                v=frame(r,n,n)
                g=v@np.diag(r.uniform(size=n))@v.conj().T
                pure=v[:,:rank]@v[:,:rank].conj().T
                for state in (g,pure,.99999*p+.00001*g):
                    old=state.copy()
                    old[:rank,rank:]=0
                    old[rank:,:rank]=0
                    mix=state.copy()
                    mix[:rank,rank:]*=phase
                    mix[rank:,:rank]*=np.conjugate(phase)
                    N,F=value(state,p),value(p,q)
                    u,diag,out=(value(i,q) for i in (state,old,mix))
                    require(abs(sqrt(u)-sqrt(F)) <= sqrt(N)+2e-11, "chord")
                    require(abs(diag-F) <= N+2e-11, "diagonal")
                    require(abs(out-F) <= 1.001*N+.00001*F+2e-11, "mix")
                    cnt+=1
    print("checked covariances",cnt)


def adverse():
    # Two-level example. Feedback locking the source to the trigger
    # cancels the random phase and restores the unattenuated excess.
    n,f=1e-7,1/8
    r=np.array([sqrt(1-n),-sqrt(n)])
    q=np.array([sqrt(1-f),sqrt(f)])
    q=np.outer(q,q)
    p=np.diag([1.,0.])
    i=np.outer(r,r)
    y=value(i,q)
    require(abs(y-f-n*(1-2*f)-2*sqrt(n*f*(1-n)*(1-f)))<2e-15, "rotation")
    cap=1.001*n+.00001*f
    for t in np.linspace(0,T,37):
        u=np.diag([exp(.91j*t),exp(-.91j*t)])
        crafted=u.conj().T@i@u
        require(abs(value(crafted,p)-n)<1e-15, "feeding")
        z=value(u@crafted@u.conj().T,q)
        require(abs(z-y)<1e-14 and z-f>100*cap, "trigger lock")
    print("trigger-locked excess",format(y-f,".6g"),"allowance",cap)


if __name__=="__main__":
    rational()
    contrast()
    compare()
    covariances()
    adverse()
    print("Delay and covariance checks passed")
