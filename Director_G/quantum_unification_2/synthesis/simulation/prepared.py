"""Check the prepared competitors for the nominal three readings.

Only integer operations. The assignment is fixed in incoming kinetic
momenta for every exposure, not in canonical labels. Per Dirac component
there are two spins, and particles and antiparticles are averaged.
"""
from pathlib import Path
import sys
from itertools import product

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dyadic import D, ONE, I, frac, check, cells, integrate, sample, summed, W_C, W_I

NOM = (1000, 1000, 500, 200)
PARAMS = [frac(i,1000) for i in NOM]
DIFFERENCE = tuple(i-c for i,c in zip(W_I,W_C,strict=True))
X = ((1,1,1,-3,0),(1,1,0,-3,1),(0,0,0,0,0))


def weights(x):
    # The two exterior-weak lines in 10 + 10*, and three defining color blocks.
    a = x[3]+x[4]
    return (a,-a),tuple(x[:3])*3


def reach():
    # Work in thousandths of m0. With 0.05 <= s <= 0.15 and |z| <= 0.1,
    # radius squared in units of 10^-6 is in the following closed interval.
    for j,x in enumerate((*X,X[0])):
        det,color = weights(x)
        check(len(det)==2 and len(color)==9, "degeneracy")
        for row in (det,color):
            for q in row:
                shift = abs((1000 if j==3 else 2000)*q)
                lo = max(shift-100,0)**2+50000
                hi = (shift+100)**2+150000
                if row == det and j==0:
                    check(lo >= 5900**2 and hi <= 6200**2, "outer shell coverage")
                else:
                    check(hi < 5000**2, "outer avoidance")
                if row == det and j==3:
                    check(lo >= 2900**2 and hi <= 3200**2, "inner shell coverage")
                else:
                    check(hi < 2500**2 or lo > 3500**2, "inner avoidance")
    check(6100**2+50000 > 6000**2+150000, "transverse-only control")


def isotropic():
    means = integrate(NOM,7,7)
    gap = summed(means, DIFFERENCE)
    capacity = 4*(ONE-2*means[3])
    t = gap/capacity
    check(1000000*t.l > 569878*D and 1000000*t.h < 569879*D, "isotropic population")
    variance = 8*t*(1-t)
    check(19609*D < 10000*variance.l and 10000*variance.h < 19610*D, "variance")
    print("Nominal intervals in units 1e-9")
    for key, value in (("gap",gap),("B3",means[3]),("capacity",capacity),
                       ("isotropic",t),("net count variance",variance)):
        print(key,*value.decimals(9))
    new = integrate((1000,500,500,200),7,7)
    x, y = summed(new,W_C), summed(new,W_I)
    ref = summed(means,W_C)
    t2 = (y-x)/(4*(ONE-2*new[3]))
    ratio_c,ratio_i = (x*51)/(ref*49),(y*49)/(ref*51)
    check(1000*ratio_c.h < 871*D and 1000*ratio_i.l > 940*D, "fourth setting")
    check(1000000*t2.l > 327136*D and 1000000*t2.h < 327137*D, "second population")
    for key,value in (("fourth C",x),("fourth I",y),("C ratio ceiling",ratio_c),
                      ("I ratio floor",ratio_i),("inner shell",t2)):
        print(key,*value.decimals(9))


def hull(a):
    return I(min(x.l for x in a),max(x.h for x in a))


def axial():
    gaps,capacities,populations = [],[],[]
    # Includes an open collar for smooth extension beyond the measured bin.
    for s,z in product(cells(45,155,5),cells(-110,110,10)):
        b = [(sample(s,z,q,*PARAMS)+sample(s,-z,q,*PARAMS))/2 for q in range(5)]
        gap = summed(b,DIFFERENCE)
        capacity = 4*(1-2*b[3])
        gaps.append(gap)
        capacities.append(capacity)
        populations.append(gap/capacity)
    check(len(populations)==50, "coverage")
    g,a,t = map(hull,(gaps,capacities,populations))
    check(100*g.l>150*D and 100*g.h<204*D, "gap")
    check(100*a.l>301*D and 100*a.h<315*D, "capacity")
    check(100*t.l>48*D and 100*t.h<68*D, "axial population")
    print("Axial on 50 cells in units 1e-7")
    for key,value in (("gap",g),("capacity",a),("axial",t)):
        print(key,*value.decimals(7))


if __name__ == "__main__":
    reach()
    isotropic()
    axial()
    print("Verified shell geometry and both probability bounds")
