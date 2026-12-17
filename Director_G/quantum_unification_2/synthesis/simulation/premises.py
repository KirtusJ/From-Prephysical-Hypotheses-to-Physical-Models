"""Adverse changes to two hypotheses, checked with Arb.

Rebuild the projected charges from the H character algebra. Change both
directions by a common relative central coupling, leaving the coordinate
pulses as specified. Enclose the direct hyperbolic formula by a tensor
five-node rule on subrectangles. No empirical counts are used.
"""
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys

from flint import arb as R, fmpq as Q, arb_series, ctx
sys.path.insert(0, str(Path(__file__).resolve().parent))
from characters import X, SWAP, ZERO, even_content, fundamental, measured, spectra
from enclose import series_factor, boole, ball, radius6, ensure

DIRECTIONS = X, SWAP, ZERO
LISTS = {"I": spectra()[1], "5": even_content(fundamental(range(5)))}


def separate(x, c):
    # S(U(3) x U(2)) has one central torus direction. Change the
    # block averages, leaving the two traceless blocks unaltered.
    v = tuple(Q(y) + (c-1)*Q(sum(x[:3]),3) for y in x[:3]) + tuple(
        Q(y) + (c-1)*Q(sum(x[3:]),2) for y in x[3:])
    ensure(sum(v)==0, "central direction")
    return v


@lru_cache(None)
def limits(charge, inputs, phys, panels):
    params = [R(Q(a,1000)) for a in inputs]
    fac = Q(1000+inputs[-1],1200) if phys else Q(1)
    # Use different widths in the two coordinate conventions.
    # The result is the normalized mean. A constant Jacobian drops out.
    h = fac**2/(20*panels)
    g = fac/(10*panels)
    total = R(0)
    coeff = Q(1,7)+Q(1,6)
    for i, j in product(range(panels),repeat=2):
        s = fac**2/20+(2*i+1)*h
        z = -fac/10+(2*j+1)*g
        v = sum(series_factor(charge,u,v,*params)*a*b
                for (u,a),(v,b) in product(boole(s,h),boole(z,g)))
        grid = ball(s,h),ball(z,g)
        e = h**6*radius6(charge,*grid,params,0)+g**6*radius6(charge,*grid,params,1)
        total += v+R(0,(e*coeff).abs_upper())
    return total/(panels**2)


def adverse(kind, fixed=False):
    low = (1000 if fixed else 1005,990,505,205)
    high = (1000 if fixed else 995,1010,495,195)
    if kind == "I":
        return low,high,high[:3]+(205,)
    return high,low,low[:3]+(195,)


def witness(kind,c,phys,fixed=False,panels=6):
    spec=LISTS[kind]
    values=[]
    for x,inputs in zip(DIRECTIONS,adverse(kind,fixed),strict=True):
        table = measured(spec,separate(x,c))
        ensure(sum(table.values())==(90 if kind=="I" else 10), "components")
        values.append(sum(n*limits(q,inputs,phys,panels) for q,n in table.items()))
    return values


def margin(kind,Y,a,b):
    l,h = (Q(49,50),Q(51,50)) if kind=="I" else (Q(51,50),Q(49,50))
    return l*Y[0]-Q(51,49)*h*(a*Y[1]+b*Y[2])


def output(v,places=8):
    n=10**places
    return int((v*n).lower().floor().unique_fmpz()), int((v*n).upper().ceil().unique_fmpz())


def weights(phys):
    return Q(1073,1000),Q(125 if phys else 111,1000)




def base(phys):
    a,b=weights(phys)
    old = witness("I",Q(1),phys)
    d = margin("I",old,a,b)
    def population(n):
        return margin("I",[90*n+(1-2*n)*v for v in old],a,b)
    k = margin("I",[R(90)]*3,a,b)
    critical = d/(2*d-k)
    ensure(d>0 and k<0 and critical>0 and critical<Q(1,2), "uniform cutoff")
    vals = [population(t) for t in (Q(0), Q(1,2000), Q(1,1000))]
    ensure((vals[1]<0 if phys else vals[1]>0) and vals[2]<0, "population sign")
    print("Physical" if phys else "Comoving", "uniform n", *(output(v) for v in vals))
    print("Uniform population cutoff at 1e-10",output(critical,10))
    for kind,c,fixed in (("I",99,False),("5",105,False),("5",110,True)):
        y = witness(kind,Q(c,100),phys,fixed)
        v = margin(kind,y,a,b)
        print("Central",kind,c,fixed,*(output(u) for u in y),output(v),flush=True)
        ensure(v<0 if kind=='I' and phys else v>0, "direction sign")


def sharp(phys):
    gain(phys)
    # Rounded above the exact minimizing coefficients in sharp.py.
    a,b = (Q(1064633,10**6),Q(132798,10**6)) if phys else (
           Q(1063859,10**6),Q(119520,10**6))
    initial = witness("I",Q(1),phys)
    m = margin("I",initial,a,b)
    k = margin("I",[R(90)]*3,a,b)
    top = m/(2*m-k)
    print("Upward weights, margin, n threshold",output(m),output(top,10))
    ensure(top>Q(286 if phys else 379,100000) and top<Q(1,2) and
           m>Q(75 if phys else 95,1000) and k<0,"upward guarantee")
    for kind,c,fixed in (("I",99,False),("5",105,False),("5",110,True)):
        y = witness(kind,Q(c,100),phys,fixed)
        v = margin(kind,y,a,b)
        print("Upward central",kind,c,fixed,output(v),flush=True)
        ensure(v>0,"upward sign")


def gain(phys):
    # Error magnitudes 21/1000. Distinguish changing the assumed
    # maximum from retaining the old decision rule on new readings.
    e=Q(21,1000)
    r=Q(51,49)
    rx=(1+e)/(1-e)
    a,b=weights(phys)
    u,v,w=witness("I",Q(1),phys)
    met=a*v+b*w
    k0=(u-r*met)/(u+r*met)
    k1=(u.sqrt()-met.sqrt())/(u.sqrt()+met.sqrt())
    keep=(1-e)*u-r*(1+e)*met
    expand=(1-e)*u-rx*(1+e)*met
    ensure(keep<0 if phys else keep>0, "previous rule")
    ensure(expand<0, "revised gain ratio")
    high0,low0=(995,1010,495,205),(1005,990,505,195)
    singlet=(1+e)*limits(0,high0,phys,6)-r*(1-e)*(a+b)*limits(0,low0,phys,6)
    ensure(singlet>0,"unsound with old ratio at 21/1000")
    print("M0 at 21/1000 unchanged, rescaled, singlet unchanged per spin",
          output(keep),output(expand),output(singlet,10))
    print("Cutoffs on alternative unchanged, rescaled",output(k0,10),output(k1,10))
    a,b=(Q(1064633,10**6),Q(132798,10**6)) if phys else (
           Q(1063859,10**6),Q(119520,10**6))
    improved=(1-e)*u-rx*(1+e)*(a*v+b*w)
    ensure(improved>0, "new weights and adjusted error")
    print("Upward at 21/1000 rescaled",output(improved))


def main():
    ctx.prec,ctx.cap=128,7
    for phys in (False,True):
        base(phys)
        sharp(phys)
    print("Changed-premise checks passed. These cases are not extrema over directions.")


if __name__=="__main__":
    main()
