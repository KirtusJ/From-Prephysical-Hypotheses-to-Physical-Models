"""Arb enclosures at rational endpoints of the real heat-flow collision for 990.e2."""
from flint import acb, acb_poly, arb, ctx
from curves import CURVES, coeffs, need
import json

# tau is the inverse of four times the heat time. Both endpoints exact decimals.
SCALE=10**13
LO=66223660945076
HI=LO+1

def bracket(tau, prec=144, n=352, T=7, cuts=1):
    ctx.prec=prec
    a=arb(tau)/SCALE
    c=2*arb.pi()/arb(990).sqrt()
    poly=acb_poly([0]+coeffs(CURVES[990],n))
    def integrand(t, analytic):
        # Entire in t. No branch cuts. Only the finite sum is integrated.
        return 2*(t-a*t*t).exp()*poly((-c*t.exp()).exp())
    tol=arb(2)**(-min(88,prec-28))
    z=acb(0)
    for j in range(cuts):
        z+=acb.integral(integrand,arb(T)*j/cuts,arb(T)*(j+1)/cuts,
                        abs_tol=tol,rel_tol=tol,eval_limit=100000,depth_limit=100)
    need(z.is_finite() and z.imag.contains(0),"inconclusive quadrature")
    q=(-c).exp()
    qT=(-c*arb(T).exp()).exp()
    err=(4/c)*(q**(n+1)/(1-q)+qT/(1-qT))
    need(err<arb("1e-25"),"truncation width")
    return z.real+arb(0,err.upper())

def results():
    brackets=[]
    for endpoint,target in ((LO,1),(HI,-1)):
        v=bracket(endpoint)
        w=bracket(endpoint,176,400,8,8)
        need(v.overlaps(w) and target*v>0 and target*w>0, "collision sign")
        # Report only outward enclosures independently satisfied by BOTH calls.
        r=v.union(w)*10**20
        lo=int(r.lower().floor().unique_fmpz())
        hi=int(r.upper().ceil().unique_fmpz())
        need((lo>0 if target==1 else hi<0),"interval reporting")
        brackets.append([endpoint,lo,hi])
    return {"tau_denominator":SCALE,"value_denominator":10**20,
            "rows_tau_lower_upper":brackets}

if __name__=="__main__":
    print(json.dumps(results(),indent=2))
