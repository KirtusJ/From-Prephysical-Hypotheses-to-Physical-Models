"""Finite algebra in the one-scale criterion. Large dimension proved by bounds."""
from math import comb, factorial
from fractions import Fraction as Q
from pathlib import Path
import json
from curves import need

def rising(a,k):
    y=1
    for j in range(k):
        y*=a+j
    return y

def laguerre(j):
    return [Q((-1)**i*comb(j+1,i+1),factorial(i)) for i in range(j+1)]

def inner(p,q,a):
    return sum(c*d*rising(a,i+j) for i,c in enumerate(p) for j,d in enumerate(q))

def results():
    # Small exact checks for signs and convention. The general proof is in the text.
    polynomials=[laguerre(i) for i in range(16)]
    for j,p in enumerate(polynomials):
        v=[factorial(i)*p[i] if i<=j else 0 for i in range(3)]
        need(v==[(-1)**i*comb(j+1,i+1) for i in range(3)],"Laguerre jets")
        a,b,d=v
        need(inner(p,p,-2)==a*a-4*a*b+2*b*b+2*a*d,"signed functional")
        for k,q in enumerate(polynomials):
            need(inner(p,q,2)==(j+1 if j==k else 0),"Laguerre normalization")
    # The total signed contribution is not positive by itself.
    need(inner([1,1],[1,1],-2)==-1,"negative witness")
    root=Path(__file__).resolve().parents[1]/"records"
    eps=Q(json.loads((root/"sampling.json").read_bytes())["absolute_a2_strictly_below"])
    spec=json.loads((root/"spectrum.json").read_bytes())
    D=spec["denominator"]
    a,b=spec["numerators"][:2]
    need(Q(a-1,16*D)>Q("689.1") and Q(a+1,16*D)<690,"fourth moment")
    need(Q(b-1,64*D)>Q("860.1"),"sixth moment")
    # Controls with lambda = +/- 10^(-120). Their new quadratic coefficient
    # equals -lambda times [z^2]G. This is distinct from a generic-change bound.
    xi=Q(4,10**120)
    lam=Q(1,10**120)
    correction=2_000_000*xi/(1-xi)
    need((xi+lam)*2_000_000/(1-xi)<Q(1,10),"perturbation margin")
    need(0<lam*(690+correction)<eps,"quadratic margin")
    cost=5*10**60
    good=46080*860**2
    # Completing a square needs only a one-sided estimate.
    bad=8*eps**2*cost**4
    need(bad<good,"quadratic-form comparison")
    need(Q(1,4)+Q(1,3)<1,"one-sided estimate")
    # Stronger comparison at T=1 after retaining the mass in excess of c.
    upperA=8*eps**2
    lowerB=384*Q("689.1")**2
    c=384*689**2
    need(lowerB>c+upperA and
         upperA**2*10**480<36*(lowerB-c-upperA)*good,"residual mass")
    # For changed controls with 1/2 <= 10^120 |lambda| <= 1.
    lowerA=8*(lam*688/2)**2
    upperB=384*691**2
    C=10**206
    need(2*14000*160*3**200<10**103,"kernel integral")
    need((a+1)<690*16*D and correction<1,"control amplitude")
    J=10**115
    need(upperA*J**2<lowerB,"test value")
    need(lowerA**2*J**6>39*C*(upperB+upperA),"negative witness")
    need(2*18*Q(17,16)<39,"norm bound")
    # Directly check scaled Laguerre witnesses of small degrees.
    for k in range(1,8):
        v=[Q(0)]*(4*k-1)
        for j in range(k,2*k):
            for i,f in ((j,2),(2*j,-1)):
                for r,g in enumerate(laguerre(i)):
                    v[r]+=f*g/((i+1)*2**r*k)
        need(v[0]==1 and v[1]==0 and -Q(k*k,3)<=2*v[2]<=-Q(k*k,12),"witness jets")
        z=[u*2**i for i,u in enumerate(v)]
        need(4*inner(z,z,2)<Q(18,k*k),"witness norm")
    # Formal three-term control T² + 1 + T^(-2).
    # With floor 1, the two by two determinant is negative at T=4.
    t=Q(4)
    m0=t*t+t**-2
    m1=-2*t*t+2*t**-2
    m2=2*t*t+6*t**-2
    det=m0*m2-m1*m1
    need(det<0,"negative determinant")
    return dict(gram_entries=256,signed_diagonals=16,polynomial_witness=-1,
                unit_scale_pass_through=10**80,control_failure_by=16*J,
                scaled_witnesses=7,
                matrix_dimension_times_scale_bound=cost,bare_floor=384*689**2,
                good_lower=good,bad_upper=str(bad),positive_margin=str(good-bad),
                three_term_determinant=str(det))

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
