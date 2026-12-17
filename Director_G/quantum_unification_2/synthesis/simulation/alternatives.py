"""Calibration comparisons for charged alternatives, with a field-off control.

Arb, 128 bits. Run with the sibling uniform.py, catalogue.py and enclose.py.
All inputs vary on the closed boxes. No floating-point interpolation of
the physics, optimization over samples or independent multiplicative errors
per charge enter this proof.
"""
from pathlib import Path
import sys
from itertools import product
from flint import arb, ctx, fmpq as Q
sys.path.insert(0, str(Path(__file__).resolve().parent))
from enclose import (COUNT, DOMAIN, ensure, ball, piece, gradient,
                     stable, radius6, boole)
import catalogue
import uniform

# Absolute projected counts for nonzero charges q=1,...,9, with either sign.
charges = tuple(range(10))
five45 = (82,6,0,2)
five49 = (90,6,0,2)
five50 = (92,6,0,2)
two = (2,24,54,8,0,0,2)
u = (1,)  # one neutral component


def total(x, counts):
    ensure(len(x)==len(charges) and 0<len(counts)<=10, "charge table")
    return sum(x[j]*n for j,n in enumerate(counts))


def derivatives():
    ctx.cap = 2
    sizes = (10,20,2,2,2,2)
    grids = [[piece(a,b,i,n) for i in range(n)]
             for (a,b),n in zip(DOMAIN,sizes,strict=True)]
    n = 0
    for pars in product(*grids[2:]):
        n += 1
        deriv = [[arb(0)]*4 for _ in charges]
        for s,z in product(*grids[:2]):
            for q in charges:
                g = gradient(q,s,z,*pars)
                for i,j in enumerate(g):
                    deriv[q][i] += j
        columns = list(zip(*deriv,strict=True))
        # Averages divide by the same positive number of cells. It suffices
        # to test the sums. A and d signs use positive absolute q and the
        # fact that integral means for +/- q agree by reflection.
        for q,(m,A,tau,d) in enumerate(deriv):
            ensure(m<0 and tau<0, "mass or duration derivative")
            ensure(A>0 if q else A.is_zero(), "amplitude derivative")
            ensure(d>0 if q<=1 else d<0, "expansion derivative")
        for counts in [five45,five49,five50]:
            ensure(total(columns[3],counts)>0, "five with singlets")
        for counts in (*COUNT,two):
            ensure(total(columns[3],counts)<0, "matched traces")
    ensure(n==16, "coverage")
    print("Verified integrated derivative signs for 10 absolute charges,",
          n,"input boxes and six lists")


def corner(p,ns=8,nz=8):
    """Positive tensor Boole rule and two interval Taylor remainders."""
    ctx.cap = 7
    pars = tuple(arb(Q(v,1000)) for v in p)
    hs,hz = Q(1,20*ns), Q(1,10*nz)
    factor = Q(1,7)+Q(1,6)
    means = [arb(0) for _ in charges]
    for i,j in product(range(ns),range(nz)):
        s = Q(1,20)+(2*i+1)*hs
        z = Q(-1,10)+(2*j+1)*hz
        R = ball(s,hs),ball(z,hz)
        nodes = list(product(boole(s,hs),boole(z,hz)))
        for q in charges:
            vals = sum(stable(q,x,y,*pars)*w*f for (x,w),(y,f) in nodes)
            rem = sum(h**6*radius6(q,*R,pars,k) for k,h in enumerate((hs,hz)))
            means[q] += vals+arb(0,(factor*rem).abs_upper())
    return [v/(ns*nz) for v in means]


def quantities():
    # H uses the upper setting for A and lower settings for m and tau.
    # Add a plus when d is at its higher endpoint.
    Lp = corner([1005,990,505,205])
    Lm = corner([1005,990,505,195])
    Hp = corner([995,1010,495,205])
    Hm = corner([995,1010,495,195])
    lower = Lm[:2]+Lp[2:]
    upper = Hp[:2]+Hm[2:]
    for q,(a,b) in enumerate(zip(lower,upper,strict=True)):
        ensure(0 < a < b < 1, "positive charge means")
        if q:
            ensure(a>Q(92,1000) and b<Q(1066,1000)*a, "small charged ratio")
        else:
            ensure(a>Q(1470,10**6) and b<Q(1741,10**6) and b<Q(1184,1000)*a,
                   "neutral ratio")
        print("charge",q,"low",a,"high",b)
    bounds = {}
    for label,counts,lo,hi in [
        ("C", COUNT[0], Lp,Hm), ("I",COUNT[1],Lp,Hm), ("other",two,Lp,Hm),
        ("unit",u,Lm,Hp), ("D45",five45,Lm,Hp),
        ("D49",five49,Lm,Hp), ("D50",five50,Lm,Hp)]:
        bounds[label] = total(lo,counts),total(hi,counts)
    return bounds


def compare(B):
    neg, pos = Q(49,50), Q(51,50)
    K = pos/neg
    a = B["I"][0]
    hl = B["C"][1]  # I after the swap
    # I starts above the separating line at the adverse calibration.
    floor = neg*a/(pos*hl)
    cut = Q(5611,5000)
    ensure(floor > cut, "I at threshold")
    print("Lowest observed I ratio",floor)

    def ratio(s):
        lo,hi = B[s]
        return hi/lo

    # If c>=16 charged entries out of at most 98,
    # neutral/charged <=82/16. At c=8 with a five alone it is 2/8.
    # r=(1.066 + z*h0)/(1 + z*l0), z=neutral_count/second_charged_mean.
    # This increases with z. The coefficients below round outwards.
    rpos,low = Q(1066,1000),Q(92,1000)
    nlo,nhi = Q(1470,10**6),Q(1741,10**6)
    z = 82/(16*low)
    ensure(nhi>rpos*nlo and Q(2,8)<Q(82,16), "neutral fraction")
    upper = (rpos+z*nhi)/(1+z*nlo)
    # For a single five padded with singlets, after fixing the two
    # mass endpoints the ratio is fractional linear in the padding.
    # At fixed A,tau,d per shot its maximum is at zero or full padding.
    ensure(upper < ratio("D45") < ratio("D49") < ratio("D50"), "padding")
    ensure(K*ratio("D49") < cut < floor < K*ratio("D50"), "size boundary")
    ensure(ratio("C") < ratio("other") < ratio("D45"), "other complete")
    print("Ratio ceiling with >=16 charged entries",arb(upper*K))
    for key in ("C","other","D45","D49","D50"):
        hi = ratio(key)
        s = (a/(hl*hi)).sqrt()
        crit = (s-1)/(s+1)
        print(key,"ideal",B[key],"highest observed ratio",K*hi,"error boundary",crit)

    # Rational hypotheses consumed by lean/ReadoutWitness.lean.
    for lo,v,hi,scale in [
        (876900, a,876903,100000), (750707,hl,750709,100000),
        (98778,B["D50"][1],98779,100000),
        (91591,B["D50"][0],91593,100000),
        (0,90*B["unit"][1],1567,10000),
        (0,ratio("D49"),107813,100000),
        (10750,ratio("D45"),10770,10000)]:
        ensure(lo<scale*v<hi, "formal interface")
    ensure(upper < Q(1075,1000), "small ratio")
    print("Checked interface to the formal comparison")

    # At 50 low and high refer to the same fixed representation.
    lo,hi = B["D50"]
    gain = pos*hl/(neg*lo)
    first = neg*a/(gain*hi)
    ensure(neg < first < pos and gain > 8 and pos*hi < neg*a, "ambiguity")
    print("At D50, matching gain",gain,"first factor",first)
    # A single singlet can realize the floor continuously even with
    # both error factors chosen to be one for that singlet.
    ensure(1 < floor < ratio("unit"), "singlet ambiguity")


    # For any number of components, complete lists, including only
    # singlets, obey the linear field-off bound. Each neutral occurrence
    # contributes at least l0 to the field-off shot. I has count 90.
    p, u0 = Q(1073,1000), Q(1184,1000)
    v0 = B["unit"][1]*90
    ensure(0 < p < u0 and ratio("unit") < u0, "neutral term")
    mix = p*hl + (u0-p)*v0
    gap = neg*a-K*pos*mix
    ensure(gap > Q(23,1000), "three readings")
    # Additional independent error included multiplicatively in each
    # setting. Both hypotheses can have different biases. If
    # (pos/neg)^2 K_add^2 mix < a then a changed threshold works.
    ceiling = (a/mix).sqrt()/K
    print("I excess at unit gain",gap,"with K",K)
    print("Sufficient upper limit for further max/min drift",ceiling)


def split_check():
    # The union of a color triplet and a weak doublet has the content
    # of the defining rep before mass resolution. Compare both assignments
    # outside the allowed mass interval and preserve both signs.
    light = corner([1000,1000,500,200])
    heavy = corner([10000,1000,500,200])
    for (t,w,lo,hi) in ((light,light,-97,-96),(heavy,light,-239,-238),
                        (light,heavy,142,143)):
        x = 2*(3*t[1]+w[3]+w[0])
        y = 2*(2*t[1]+t[0]+w[3]+w[1])
        z = 2*(3*t[0]+2*w[0])
        gap = x-Q(51,49)*(Q(1073,1000)*y+Q(111,1000)*z)
        ensure(lo<1000*gap<hi, "split control sign")
        print("Split control",x,y,z,"excess",gap)
    c,i = [total(light,f) for f in COUNT]
    z0 = 90*light[0]
    ensure(abs(z0*10**8-14411301)<1, "off at nominal setting")
    excess = i-Q(51,49)*(Q(1073,1000)*c+Q(111,1000)*z0)
    ensure(excess>Q(89,100),"nominal decision")
    print("Nominal",i,c,z0,"excess",excess)


def main():
    catalogue.verify()
    uniform.verify()
    derivatives()
    B = quantities()
    compare(B)
    split_check()
    print("Checked the 49/50 transition and the three-reading witness")


if __name__ == "__main__":
    main()
