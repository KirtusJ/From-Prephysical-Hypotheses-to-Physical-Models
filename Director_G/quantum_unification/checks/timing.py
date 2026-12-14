"""Enclose the optimal large-window squared overlap in Q10, b=2.
Whole-line trapezoid error by an analytic strip, exact log-concavity
bracket for the global maximum. The spectral phase of the shear matters.
"""
import json
from argparse import ArgumentParser
from pathlib import Path
from flint import arb,ctx

def need(cond,msg):
    if not cond:raise RuntimeError(msg)

def at(step,prec):
    ctx.dps=prec
    lo,hi=-8,72
    pi=arb.pi()
    alpha=2*(arb(1).digamma()-2*arb(2).log()).exp()
    need(arb(1)/4<alpha and alpha<1,'Gamma shape normalization')
    a=arb(1)/2
    h=arb(1)/step
    # Fixed b=2, analytic on |Im x| <= a. The horizontal L^1 norms
    # are <= 1/sqrt(cos(a) cos(2a)). Sum both aliases.
    alias=2/((a.cos()*(2*a).cos()).sqrt()*(2*pi*a/h).expm1())
    c0=arb(120209460)/10**8
    dc=arb(1)/10**7
    cs=[c0-dc,c0,c0+dc]
    need(all(c>1 and c<2 for c in cs),'translation range')
    # K0(z) <= sqrt(pi/(2z)) exp(-z). For every 1<c<2 the
    # integrand is at most 2 exp(-3x/4) exp(-exp(-x)/8).
    # At x<=lo this envelope grows with x at log slope > 1.
    need(arb(-lo).exp()/8-arb(3)/4>1,'left tail')
    left=2*h*(-3*arb(lo)/4-arb(-lo).exp()/8).exp()/h.expm1()
    right=2*h*(-3*arb(hi)/4).exp()/(3*h/4).expm1()
    bound=alias+left+right
    H=[arb(0)]*3
    factors=[(-c).exp()/alpha for c in cs]
    for k in range(lo*step,hi*step+1):
        z=alpha*(-k*h).exp()
        for j,coef in enumerate(factors):
            t=z**2*coef
            # Avoid cancellation in K0 at large argument. Bound
            # each omitted depth using the same elementary envelope.
            if z+t>120:
                H[j]+=arb(0,2)*(-3*k*h/4-60).exp()
            else:
                need(z+t<121,'cut')
                H[j]+=(2*z*z.bessel_k(0)*t*t.bessel_k(0)).sqrt()
    H=[2*h*x/pi+arb(0,1)*bound for x in H]
    low,mid,high=H
    need(0<low and 0<high and low<mid and high<mid,'interior shift')
    # Concavity of log H. Extrapolate the opposite secant by at
    # most one step, then square for the probability.
    lb=mid**2
    ub1=(mid**2/low)**2
    ub2=(mid**2/high)**2
    scale=10**12
    p=(lb*scale).floor().unique_fmpz()
    need(p is not None and ub1*scale<p+1 and ub2*scale<p+1,'maximum bin')
    return dict(b=2,points=1+(hi-lo)*step,step_denominator=step,decimal_precision=prec,
                quadrature_error_below_1e_minus_19=all(x.rad()<arb('1e-19') for x in H),
                maximum_shift_times_1e8=[120209450,120209470],
                probability_times_1e12=[int(p),int(p)+1])

def main():
    ap=ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    data=[at(16,150),at(19,165)]
    need(all(d['quadrature_error_below_1e_minus_19'] for d in data),'error budget')
    need(data[0]['probability_times_1e12']==data[1]['probability_times_1e12'],'step change')
    if args.save:args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS timing',data[0]['probability_times_1e12'])
if __name__=='__main__':main()
