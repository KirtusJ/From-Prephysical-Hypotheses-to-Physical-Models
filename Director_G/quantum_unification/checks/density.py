"""Exact checks for one-channel energy-density inversion.

Run with Python 3.11+ and the standard library. No floating-point roots
or numerical differencing. The tests do not establish the analytic
Hadamard hypotheses or validate a physical measurement procedure.
"""
import argparse
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, factorial
from pathlib import Path
import json


def need(p, s):
    if not p:
        raise RuntimeError(s)


def ratios(x):
    # x = 1/r, compactified. x=0 represents an infinite tilt.
    p = 16-4*x**2
    b = 64-36*x**2-2*x**3
    f = 256-192*x**2+20*x**4
    return b**2/(p*f), b**2/p**3


def threshold(n, m):
    """Enclose infimal symmetric relative error by monotone rational tests."""
    need(0 < n < m, "counts")
    target = Q(n, m)**2

    def cross(x):
        chi, beta = ratios(x)
        return chi*beta**2

    unit = 10**15
    lo, hi = 0, unit
    if cross(Q(1)) <= target:
        a, b = Q(0), Q(1)
        for _ in range(110):
            x = (a+b)/2
            if cross(x) >= target:
                a = x
            else:
                b = x
        need(cross(a) >= target >= cross(b), "tilt bracket")
        def succeeds(e):
            return ((1-e)/(1+e))**2 >= ratios(a)[0]
        while hi-lo > 1:
            k = (hi+lo)//2
            if succeeds(Q(k, unit)):
                lo = k
            else:
                hi = k
        need(succeeds(Q(lo, unit)) and
             ((unit-hi)**2)*ratios(b)[0].denominator <
             ((unit+hi)**2)*ratios(b)[0].numerator, "uncertainty enclosure")
        kind = "interior"
    else:
        def below(k):
            return 12*n*(unit+k)**3 <= 7*m*(unit-k)**3
        while hi-lo > 1:
            k = (hi+lo)//2
            if below(k):
                lo = k
            else:
                hi = k
        need(below(lo) and not below(hi), "saturation enclosure")
        kind = "saturated"
    return dict(n=n, m=m, regime=kind, lower=f"0.{lo:015d}", upper=f"0.{hi:015d}")


def rank(rows):
    a = [list(map(Q,row)) for row in rows]
    k = 0
    for j in range(len(a[0])):
        h = next((i for i in range(k,len(a)) if a[i][j]), None)
        if h is None:
            continue
        a[k], a[h] = a[h], a[k]
        a[k] = [x/a[k][j] for x in a[k]]
        for i in range(k+1, len(a)):
            s = a[i][j]
            a[i] = [x-s*y for x,y in zip(a[i], a[k])]
        k += 1
    return k


def powers():
    exps = [0, 1, 3, 7]
    d = [[x**j for j in exps] for x in range(1,11)]
    for h in combinations(d, 4):
        need(rank(h) == 4, "phase retrieval")
    def lift(a):
        return [[v[i]*v[j] for i in range(4) for j in range(i,4)] for v in a]
    need(rank(lift(d)) == 10, "quadratic identification")
    need(rank(lift([[x**j for j in range(4)] for x in range(1,11)])) == 7,
         "ordinary cubic control")
    return dict(minors=comb(10,4), lifted=10, cubic_control=7)


def cov(v):
    return [-v[0], *v[1:]]


def dot(v,w):
    return sum(x*y for x,y in zip(v,w))


def X(v):
    z = cov(v)
    q = dot(z,v)
    need(q>0, "nonspacelike")
    return [[(-1 if i==0 else 1)*(i==j)-Q(4*z[i]*z[j],q)
             for j in range(4)] for i in range(4)]


def fusion():
    samples = [X(v) for v in product(range(-2,3),repeat=4) if dot(cov(v),v)>0]
    def lift(H):
        return [H[i][j] for i in range(4) for j in range(i,4)]
    need(rank(list(map(lift,samples))) == 9,"traceless span")
    need(all(-h[0][0] + sum(h[i][i] for i in range(1,4)) == 0 for h in samples),
         "tracelessness")
    units = [[int(i==j) for j in range(4)] for i in range(4)]
    # ±3/4 time, 5/4 space give exact normalized spacelike probes.
    p, m = X((3,0,5,0)), X((-3,0,5,0))
    base = X(units[2])
    for i,j in product(range(4),repeat=2):
        need(p[i][j]+m[i][j]-2*base[i][j]==-Q(9,2)*(i==j and i in (0,2)),
             "transverse component")
    def first(z,a):
        M = X(z)
        w = cov(z)
        L = [[a[i]*w[j]-w[i]*a[j] for j in range(4)] for i in range(4)]
        # The coefficient linear in ε of (M+εL)(M+εL)^T.
        return [[dot(L[i],M[j])+dot(M[i],L[j]) for j in range(4)] for i in range(4)]
    def obs(z):
        t = [first(z,a) for a in units]
        return [[sum(dot(x,y) for x,y in zip(test,f)) for f in t] for test in samples]
    one, two = obs(units[1]), obs(units[2])
    need(rank(one)==rank(two)==3 and rank(one+two)==4, "gain identification")
    need(all(row[1]==0 for row in one), "parallel control")
    return dict(measurements=len(samples), span=9, one_axis=3, two_axes=4)


def nulls():
    """Use rational unit directions for sixteen independent endpoint rows."""
    directions=[]
    for p,q in [(1,0),(0,1),(-1,0),(0,-2)]:
        u,v = Q(p,8), Q(q,8)
        r = u*u+v*v
        directions.append(((1-r)/(1+r),2*u/(1+r),2*v/(1+r)))
    def leg(x,y):
        return [a-b for a,b in zip(x,y)]
    def metric(x):
        return dot(x,cov(x))
    def block(n,m):
        a = Q(1,4)
        b = (1-2*a*n[0])/(2*(m[0]+a*(1-dot(n,m))))
        p, y = [0]*4, [0,1,0,0]
        U,V = [a]+[a*t for t in n],[-b,1-b*m[0],-b*m[1],-b*m[2]]
        sites=[p,U,V,y]
        for i,j in combinations(range(4),2):
            r = metric(leg(sites[i],sites[j]))
            need(r==0 if j==i+1 else r>0,"null incidence")
        factors = [dot(cov(leg(sites[i-1],sites[i])),cov(leg(sites[i+1],sites[i])))
                   for i in (1,2)]
        z = cov(leg(U,p))
        w = cov(leg(V,y))
        return [x*t*factors[0]*factors[1] for x in z for t in w]
    rows = [block(n,m) for n,m in product(directions,repeat=2)]
    need(not any(block([1,0,0],[1,0,0])), "straight control")
    need(rank(rows)==16, "endpoint directions")
    return dict(null_quartets=len(rows),rank=16,straight=0)

# For the radial profile use terms λ^j s^(j-1) times a polynomial
# in log s. Differentiation lowers the common exponent offset by 1.
def diff(poly, offset):
    out = {}
    for (j,p),v in poly.items():
        out[j,p] = out.get((j,p),0)+(j+offset)*v
        if p:
            out[j,p-1] = out.get((j,p-1),0)+p*v
    return out


def mul(a,b,n):
    out={}
    for (i,p),x in a.items():
        for (j,q),y in b.items():
            if i+j<=n:
                out[i+j,p+q]=out.get((i+j,p+q),0)+x*y
    return out


def series(n):
    c = {j:Q(1,4**j*factorial(j)*factorial(j-1)) for j in range(1,n+1)}
    for k in range(1,n):
        need(4*k*(k+1)*c[k+1]==c[k],"transport")
    for seed in [0,-3,11]:
        w = {(0,0):Q(1)}
        for j in range(1,n+1):
            w[j,1] = c[j]
            w[j,0] = Q(seed*(-3)**j,5*j+2)
        d1=diff(w,-1)
        d2=diff(d1,-2)
        ww=mul(w,w,n)
        p=mul(d1,d1,n)
        t=mul(d1,d2,n)
        h=mul(d2,d2,n)
        def transverse(j,k):
            return 8*p.get((j,k),0)
        def full(r,j,k):
            return (8*(p.get((j,k),0)+t.get((j,k),0)+r**2*h.get((j,k),0))+
                    4*r*p.get((j-1,k),0)+Q(1,2)*ww.get((j-2,k),0))
        need([transverse(1,0),transverse(2,1),transverse(3,1)]==
             [-4,-Q(1,2),Q(1,12)],"transverse series")
        need([full(1,1,0),full(1,2,1),full(1,3,1)]==
             [-2,0,Q(1,8)],"scalar series")
        for j in range(4,n+1):
            need(full(1,j,2)>0 and transverse(j,2)==8*sum(
                (k-1)*(j-k-1)*c[k]*c[j-k] for k in range(2,j-1))>0, "log squared")
        for r in range(1,10):
            need(full(r,2,0)==Q(3,2)*r**2-2*r+Q(1,4)
                 and full(r,2,1)==0,"angle dependence")
        for u,v in product(range(-3,4),repeat=2):
            def data(r):
                return u+r*v+full(r,2,0)
            need(data(5)-2*data(3)+data(1)==12,"smooth nuisance cancellation")
    return dict(highest_degree=n, regular_profiles=3, tilt_cases=3*49,
                transverse=[str(transverse(j,int(j>=2)+int(j>=4))) for j in range(1,6)],
                scalar=[str(full(1,j,int(j>=2)+int(j>=4))) for j in range(1,6)])


def newton():
    # With multiplicity and zero roots. Reconstruct the annihilating
    # polynomial using only the count and the first n power sums.
    from itertools import combinations_with_replacement
    cases=0
    for n in range(1,8):
        for values in combinations_with_replacement([Q(0),Q(1,3),Q(1),Q(7,4),Q(8)],n):
            power=[sum(v**k for v in values) for k in range(n+1)]
            a=[Q(1)]
            for j in range(1,n+1):
                a.append(-sum(a[j-k]*power[k] for k in range(1,j+1))/j)
            test=[Q(1)]
            for v in values:
                test=[x-y*v for x,y in zip(test+[Q(0)], [Q(0)]+test)]
            need(test==a,"Newton")
            cases+=1
    return cases


def run():
    return dict(
        thresholds=[threshold(n,m) for n,m in [(1,2),(2,3),(10,11),(100,101),(1,8)]],
        directions=powers(), fusion=fusion(), nulls=nulls(),
        jets=series(48), multiset_cases=newton())


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--save", type=Path)
    a=p.parse_args()
    result=run()
    if a.save:
        a.save.write_bytes((json.dumps(result,indent=2)+"\n").encode())
    print("PASS Q14 coefficients", json.dumps(result))
