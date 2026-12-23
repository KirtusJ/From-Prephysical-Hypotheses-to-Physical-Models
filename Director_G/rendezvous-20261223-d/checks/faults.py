"""Finite-observation repair and falsifying controls for the first-departure design."""
import sys
from pathlib import Path
from math import exp
sys.path.insert(0,str(Path(__file__).resolve().parent))
from departures import LO,HI,Z,JITTER,N1,N2,ERR,TOL,GUARD,p,flows,B0
from direction import coeff,example,tests
from model import F,H,W,PI,ONE,require,roots

def leave(b,z,i):
    return (1-z)*flows(b,z,i)[1]/(PI[i]*coeff(b)[0])

def main():
    per_frame=F(2,10**7)
    n=500
    minimum=(1-Z-JITTER)*(1-max(PI))
    require(minimum>F(".046"),"minimum departure")
    timeout=(1-minimum)**n
    require(timeout<F(1,10**10) and timeout+per_frame/minimum<ERR,"coupling radius")
    print("departure floor",float(minimum),"timeout bound",float(timeout))
    print("per-path total error upper bound",float(timeout+per_frame/minimum))
    print("frame budget hard maximum",n*(N1+N2))
    print("ideal expected frames bounded by",float((N1+N2)/minimum))
    print("with errors, expected frames bounded by",float((N1+N2)*(1+n*per_frame)/minimum))
    print("expected frames nominal uncapped ideal",float(N1/leave(B0,Z,0)+N2/leave(B0,Z,1)))
    # Derivative of A(z)/D(z) where A,D are affine. Cancellation is exact.
    a,d=flows(B0,Z,0)
    a0,d0=flows(B0,0,0)
    a1,d1=flows(B0,1,0)
    deriv=((a1-a0)*d-a*(d1-d0))/(d*d)
    print("finite-cadence derivative at center",float(deriv))
    for b in (B0,F('.2715')):
        w,gx,gy,x,y=coeff(b)
        require(0<b<1 and tests(b)["rates"]>0,"admissible")
        require(len(roots(list(zip(x,gx)),list(zip(y,gy))))==example(b),"strict roots")
    b=F(".2715")
    q=p(B0,Z)
    d=leave(b,Z,0)
    raw=p(b,Z)
    require(example(b)==2 and b>HI and raw<q and p(b,Z,1)<F(".48"),"alternative")
    eps=d*(q-raw)/((1-d)*(1-q))
    biased=(d*raw+(1-d)*eps)/(d+(1-d)*eps)
    require(0<eps<ONE and biased==q and q-raw>TOL,"false flag witness")
    print("false flag b",float(b),"true changes",example(b),"d",float(d),"p",float(raw))
    print("false flag ppm",float(eps*10**6),"guard",float(p(b,Z,1)),"result",float(biased))
    # For independent, identically distributed trials the recorded count is binomial.
    # The altered sensor stops no later than the ideal one. The timeout changes the mean by <1e-10.
    require(TOL-timeout>F(".00005"),"false acceptance margin")
    print("false acceptance probability lower bound",1-2*exp(-4)-exp(-5))
    print("PASS")
if __name__=='__main__':
    main()
