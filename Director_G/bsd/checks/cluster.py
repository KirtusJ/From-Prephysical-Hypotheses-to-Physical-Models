"""Two Arb quadratures for the rank-four test. All bounds concern the completed function."""
from flint import arb, acb, ctx, acb_poly
from math import factorial
from curves import CURVES, coeffs, need
import json

N = 234446

def evaluate(coefficients, n, bits, coord):
    ctx.prec=bits
    c=2*arb.pi()/arb(N).sqrt()
    poly=acb_poly([0]+coefficients[:n])
    q=(-c).exp()
    B=4*(1/c+1/c**2)
    need(B*q/(1-q)<2000000, "coefficient majorant")
    if coord=="t":
        edges=list(range(12))
        U=arb(11).exp()
    elif coord=="u":
        edges=[2**k for k in range(16)]
        U=arb(edges[-1])
    else:
        raise ValueError("coordinate")
    tail=(-c*U).exp()
    e=B*q**(n+1)/(1-q)+4*(U/c+1/c**2)*tail/(1-tail)
    need(e<arb("1e-107"), "tail")
    tol=arb(2)**(42-bits)
    results=[]
    for j in (2,4):
        if coord=="t":
            def h(t, analytic):
                u=t.exp()
                return t**j*u*poly((-c*u).exp())
        else:
            def h(u, analytic):
                # The logarithm is analytic in the open right half-plane.
                if not (u.real>0):
                    return acb("nan")
                return u.log(analytic=analytic)**j*poly((-c*u).exp())
        v=acb(0)
        for a,b in zip(edges,edges[1:]):
            v+=acb.integral(h,a,b,abs_tol=tol,rel_tol=tol,depth_limit=100,eval_limit=100000)
        v=2*v/factorial(j)
        need(v.is_finite() and v.imag.contains(0), "integral failed")
        results.append(v.real+arb(0,e.upper()))
    return results

def results():
    cs=coeffs(CURVES[N],21760)
    a=evaluate(cs,20480,416,"t")
    b=evaluate(cs,21760,448,"u")
    for pair in zip(a,b):
        need(pair[0].overlaps(pair[1]),"coordinate disagreement")
    low=arb("689.2327823095034")
    high=arb("689.2327823095035")
    for x,y in (a,b):
        need(abs(x)<arb("1e-100"),"quadratic coefficient")
        need(low<y<high,"quartic coefficient")
    return dict(curve=N,coordinates=["t","exp(t)"],powers=[2,4],
                terms=[20480,21760],bits=[416,448],bound_all=2000000,
                absolute_a2_strictly_below="1e-100",a4_open=["689.2327823095034","689.2327823095035"])

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
