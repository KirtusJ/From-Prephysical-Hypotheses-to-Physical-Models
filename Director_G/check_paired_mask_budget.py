"""Replay the paired calibration budget and the conditional-selection checks (Python 3)."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log, sqrt

NEAR_N = 1_500_000_000
FAR_N = 90_000_000_000
LOG_TERM = log(2 * 37 / .05)
CONTRASTS = ((-3, 1), (-1, -1))


def copy_distribution(graph):
    """Enumerate both independent rail masks and both far outcomes of one copy."""
    effects = ((1, -1, 0), (3, -1, -2), (3, 1, 2), (1, 1, 0))
    x = (-4, 0, 0, 4)
    z = (2, -2, 2, -2)
    joint = defaultdict(F)
    for xa, za, xb, zb in product((-1, 1), repeat=4):
        for i, j in product(range(4), repeat=2):
            a, b, c = effects[i]
            d, e, f = effects[j]
            if graph:
                weight = a*d + F(b*xa*f*zb + c*za*e*xb, 2)
            else:
                weight = (a+F(b*xa+c*za, 2)) * (d+F(e*xb+f*zb, 2))
            first = xa * zb * x[i] * z[j]
            other = za * xb * z[i] * x[j]
            assert weight >= 0
            joint[first, other] += weight / (16*64)
    assert sum(joint.values()) == 1
    return joint


def nominal_moments(graph):
    dist = copy_distribution(graph)
    mean = sum(t[0]*p for t,p in dist.items())
    assert mean == (F(1,2) if graph else F(1,4))
    assert sum(t[0]**2*p for t,p in dist.items()) == 16
    assert sum(t[0]*t[1]*p for t,p in dist.items()) == 0
    q_law = defaultdict(F)
    for t,p in dist.items():
        q_law[sum(t)] += p
    numerators = (1, 8, 38, 16, 1) if graph else (1, 10, 38, 14, 1)
    assert {q: 64*p for q, p in q_law.items() if p} == dict(zip((-16, -8, 0, 8, 16), numerators))
    assert sum(q*q*p for q,p in q_law.items()) == 32
    vals = []
    for a,b in CONTRASTS:
        if not graph:
            a,b = 2*a,4*b
        terms = [(a*(u+v)+b*u*v,pu*pv) for u,pu in q_law.items() for v,pv in q_law.items()]
        mu = sum(y*p for y,p in terms)
        var = sum((y-mu)**2*p for y,p in terms)
        assert var == (1209 if graph else 17145)
        vals.append((mu,var))
    return vals


def interval_radius(limit, second_moment, n, *, population_power=False):
    # For coverage second_moment is observed. For power bound its possible excess.
    moment_radius = limit**2 * sqrt(LOG_TERM/(2*n))
    extra = 2 if population_power else 1
    upper = min(limit**2, second_moment + extra * moment_radius)
    return sqrt(2*upper*LOG_TERM/n) + 4*limit*LOG_TERM/(3*n)


def certified_lower_gap(near, science, calibration, paired):
    """Inputs are a mean, then sequences of (observed mean, observed mean of squares).
    Word order: four weight-two, four weight-four. Pairs are ordered as CONTRASTS.
    Uses fixed panel sizes above. Returns None for an unresolved gain.
    """
    if (len(science),len(calibration),len(paired)) != (8,8,2):
        raise ValueError("Expected eight science words, eight reference words and two paired scores.")
    remainders = []
    for i,((s,ss),(k,kk)) in enumerate(zip(science,calibration)):
        c,ratio,limit = (.25,2,8) if i<4 else (.0625,4,64)
        hs = interval_radius(limit,ss,FAR_N)
        hk = interval_radius(limit,kk,FAR_N)
        ends = (k-hk,k+hk)
        if ends[0] <= 0 <= ends[1]:
            return None
        gain_error = max(abs(c/g-1) for g in ends)
        residual = abs(s-ratio*k)+hs+ratio*hk
        remainders.append(gain_error * residual)
    upper = []
    for (a,b),(y,yy) in zip(CONTRASTS,paired):
        rem = abs(a)*sum(remainders[:4])+abs(b)*sum(remainders[4:])
        upper.append(y+interval_radius(1568,yy,FAR_N)+rem)
    return near-sqrt(2*LOG_TERM/NEAR_N)-max(upper)


def verify_budget():
    sci,cal = nominal_moments(True),nominal_moments(False)
    assert sci[0][0] == cal[0][0] == -5 and sci[1][0] == cal[1][0] == -3
    second = sci[0][1]+cal[0][1]
    def worst(limit,v):
        return interval_radius(limit,v,FAR_N,population_power=True)
    h2,h4 = worst(8,16),worst(64,256)
    def remainder(c,ratio,h):
        assert c>2*h
        return (2*h/(c-2*h))*(2*(1+ratio)*h)
    rem = 12*remainder(.25,2,h2)+4*remainder(.0625,4,h4)
    paired_cost = 2*worst(1568,second)
    near_cost = 2*sqrt(2*LOG_TERM/NEAR_N)
    gap = 1/256-rem-paired_cost-near_cost
    assert .00019964 < gap < .00019965
    ss=[(.5,16)]*4+[(.25,256)]*4
    ks=[(.25,16)]*4+[(.0625,256)]*4
    paired=[(0,second)]*2
    assert certified_lower_gap(1/256,ss,ks,paired)>gap
    assert certified_lower_gap(0,ss,ks,paired)<0
    assert certified_lower_gap(1/256,ss,[(0,16)]+ks[1:],paired) is None
    # If science and calibration vectors share correlated randomness, variance
    # of their difference need not be the sum. Opposite centered signs double it.
    assert sum((u-(-u))**2 for u in (-1,1))/2 == 4
    attempts=256*(NEAR_N+2*FAR_N)
    print(f"nominal variance of each paired score {second}; interval costs {near_cost:.10f}, {paired_cost:.10f}, {rem:.10f}")
    print(f"certified nominal margin {gap:.12f}; expected attempts {attempts:,}; prior/new {6678679049677312/attempts:.6f}")


def verify_mask_strata():
    # Two equally likely masks; S=u*c; P(u=+)=3/8; q chosen small so all chances are physical.
    prior = ((1,F(3,8)),(-1,F(5,8)))
    r=F(1,2)
    displacements=[]
    total_weight=pooled=baseline=F(0)
    for mask in (1,-1):
        weights=[(u*mask, p, 1+r*u*mask) for u,p in prior]
        a=sum(p*v for s,p,v in weights)
        base=sum(p*s for s,p,v in weights)
        selected=sum(p*s*v for s,p,v in weights)
        delta=a-1
        bound=(r**2-delta**2)/(r*a)
        assert selected/a-base == bound
        displacements.append(bound)
        total_weight+=a/2
        pooled+=selected/2
        baseline+=base/2
    assert total_weight==1 and pooled-baseline==r
    assert displacements==[F(15,28),F(5,12)] and sum(displacements)/2==F(10,21)
    print("pooled 1/2; individual 15/28 and 5/12; original-mask-weighted 10/21")


if __name__ == "__main__":
    verify_mask_strata()
    verify_budget()
