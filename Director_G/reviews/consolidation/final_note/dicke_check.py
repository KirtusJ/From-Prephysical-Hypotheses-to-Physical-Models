"""Resonant two-probe spin-bus replay. Collective formulas + independent site-basis diagonalization."""
from math import comb, cos, exp, pi, sqrt, tanh
import numpy as np
T = pi/sqrt(2)

def survival(n,t=T):
    beta2 = 4*(1-1/n)
    return ((beta2+2*cos(sqrt(2+beta2)*t))/(2+beta2))**2

def thermal(n,beta,symmetric):
    # For j=N/2-d the ladder index m=0,...,2j has physical excitation number d+m.
    numerator=weight=polarization=0.
    for d in range(1 if symmetric else n//2+1):
        mult = comb(n,d)-(comb(n,d-1) if d else 0)
        length=n-2*d
        for m in range(length+1):
            pop = mult*exp(-beta*(d+m))
            lower = m*(length-m+1)/n
            upper = (m+1)*(length-m)/n
            moment=(1-cos(pi*sqrt(lower+upper)))**2/4
            numerator+=pop*moment
            polarization+=pop*(1-2*(d+m)/n)
            weight+=pop
    return numerator/weight,polarization/weight

def direct(n,beta):
    size=2**(n+2)
    H=np.zeros((size,size))
    for x in range(size):
        for probe in (n,n+1):
            for site in range(n):
                if ((x>>probe)^(x>>site)) & 1:
                    H[x^(1<<probe)^(1<<site),x] = 1/sqrt(n)
    eigen,vec=np.linalg.eigh(H)
    U=(vec*np.exp(-1j*T*eigen))@vec.T
    initial=(1<<n)+(1<<(n+1))
    assert abs(abs(U[initial,initial])**2-survival(n))<1e-12
    p=[exp(-beta*x.bit_count()) for x in range(2**n)]
    result=sum(q*np.sum(abs(U[(1<<n):(2<<n),x+(1<<(n+1))])**2) for x,q in enumerate(p))/sum(p)
    assert abs(result-thermal(n,beta,False)[0])<1e-12
    if n==1:
        assert np.allclose([U[0,0],U[1,1],U[2,4],U[3,5]],[1,-1,-1,-1])

if __name__=="__main__":
    print("N, vacuum-double survival, exclusive thermal transfer (symmetric/full), susceptibility (symmetric/full), beta=1")
    for n in [1,2,4,8,16]:
        s,ps=thermal(n,1,True)
        f,pf=thermal(n,1,False)
        assert abs(pf-tanh(.5))<1e-14
        print(n,*(f"{v:.9f}" for v in [survival(n),s,f,ps,pf]))
    for n in range(1,5): direct(n,1)
    assert survival(1,T/2)<1e-30
    print("N=1 midpoint survival",survival(1,T/2))
    print("oscillator double survival",((2+cos(pi*sqrt(3)))/3)**2)
    print("oscillator thermal exclusive transfer at beta=1 (tail < exp(-100))",sum((1-exp(-1))*exp(-m)*(1-cos(pi*sqrt(2*m+1)))**2/4 for m in range(100)))
    print("N=1 thermal ratios",*[tanh(b/2) for b in (2,1,.5)])
