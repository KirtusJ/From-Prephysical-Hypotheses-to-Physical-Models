"""Finite complex-coin quartic certificates and a normalized critical packet.

Uses SymPy for exact arithmetic. The final packet table uses NumPy and SciPy.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product

import numpy as np
import sympy as sp
from scipy.optimize import brentq


t, z, k, c = sp.symbols("t z k c", nonzero=True, real=True)


def path_polynomial(n):
    bins = defaultdict(lambda: sp.S.Zero)
    for word in product((0,1), repeat=n):
        previous = 0
        flips = 0
        for outgoing in word:
            flips += outgoing != previous
            previous = outgoing
        bins[n-2*sum(word), previous] += t**(n-flips)*z**flips
    mass = sp.expand(sum((amp*amp.subs(z,1/z))**2 for amp in bins.values()))
    # z is a unit phase; c=cos(2 arg z), k=t^2.
    reduced = mass.coeff(z,0)
    for j in range(1,2*n+1):
        coefficient = mass.coeff(z,j)
        assert coefficient == mass.coeff(z,-j)
        if j%2:
            assert coefficient == 0
        else:
            reduced += 2*coefficient*sp.chebyshevt(j//2,c)
    out = sp.expand(reduced).subs(t**2,k)
    assert not out.has(t)
    return out


def quartic():
    raw = [path_polynomial(n) for n in range(6)]
    steps = [sp.factor((raw[n]-(1+k*k)*raw[n-1])/(4*k)) for n in (3,4,5)]
    third, fourth, fifth = steps
    assert sp.expand(third - (k*c*c+(k*k+1)*c+4*k)) == 0
    p = 44*k**8-347*k**6+816*k**4-83*k*k+2
    rem = sp.rem(fourth, third, c).expand()
    implied = sp.factor(-rem.subs(c,0)/rem.coeff(c,1))
    assert sp.cancel(implied+k*(5*k*k+7)/(4*k**4-12*k*k+2)) == 0
    result = sp.factor(sp.resultant(third,fourth,c))
    assert sp.cancel(result/(k**2*p)) == 1
    den = sp.denom(implied)
    assert sp.gcd(p,den)==1
    assert sp.gcd(p,sp.fraction(sp.cancel(fifth.subs(c,implied)))[0])==1
    for y in [sp.Rational(38,1000),sp.Rational(39,1000)]:
        print("quartic candidate interval endpoint",y,p.subs(k**2,y))
    assert p.subs(k**2,sp.Rational(38,1000))>0>p.subs(k**2,sp.Rational(39,1000))
    # Recover the witness. All deficit assertions above were polynomial identities.
    root = brentq(sp.lambdify(k,p),0.195,0.196)
    cosine = float(implied.subs(k,root))
    total = float(raw[5].subs({k:root,c:cosine})/(1+root*root)**5)
    print("k, cos(double phase), N4(5)", root,cosine,total)


def root_interval(value, degree):
    """Enclose a nonnegative rational radical within one unit of a decimal grid."""
    scale = 10**8
    whole = value.numerator * scale**degree // value.denominator
    below = int(sp.integer_nthroot(whole,degree)[0])
    return Fraction(below,scale), Fraction(below+1,scale)


def critical_bracket():
    # Along |A+z|=1, cos(theta) is strictly between zero and one:
    # ||(A,B)||_2 < ||(A,B)||_{3/2} = 1 < ||(A,B)||_1.
    rt2 = root_interval(Fraction(2),2)
    for t0,t32,sgn in ((1,1,1),(4,8,-1)):
        nlo,nhi = root_interval(Fraction((1+t32)**4),3)
        wlo,whi = nlo-1-t0*t0,nhi-1-t0*t0
        assert wlo>0
        h0 = (t0*t0-1)**2
        lo = root_interval((h0+wlo*wlo)**3,4)[0]
        hi = root_interval((h0+whi*whi)**3,4)[1]
        lower = 1+t0**3-hi-(2*rt2[1]-2)*t32
        upper = 1+t0**3-lo-(2*rt2[0]-2)*t32
        assert lower>0 if sgn==1 else upper<0
        print("critical third equation at ratio",t0,float(lower),float(upper))


def critical_packet():
    p = 1.5
    def coin(ratio):
        b=(1+ratio**p)**(-1/p)
        a=ratio*b
        cos_theta=(1-a*a-b*b)/(2*a*b)
        phase=cos_theta+1j*np.sqrt(1-cos_theta*cos_theta)
        return a,b*phase
    def norm_after_three(ratio):
        a,b=coin(ratio)
        # Two merging amplitudes and four singleton slots.
        return (a**(3*p) + 2*abs(a*a*b)**p + abs(a*b*b)**p
                + abs(2*a*b*b)**p + abs(b*(a*a+b*b))**p)
    assert norm_after_three(3) < 1 < norm_after_three(4) or norm_after_three(4) < 1 < norm_after_three(3)
    ratio=brentq(lambda q:norm_after_three(q)-1,3,4)
    a,b=coin(ratio)
    assert abs(abs(a+b)-1)<1e-13 and abs(a-b)<1
    predicted_variance=a/(p*b.real)
    print("critical p=3/2, ratio, limiting scaled variance",ratio,predicted_variance)
    max_time=1024
    lattice=np.arange(-max_time,max_time+1)
    state=np.zeros((2,len(lattice)),complex)
    state[0,max_time]=1
    for n in range(1,max_time+1):
        out=np.zeros_like(state)
        out[0,1:]=a*state[0,:-1]+b*state[1,:-1]
        out[1,:-1]=b*state[0,1:]+a*state[1,1:]
        state=out
        if n in (3,4,32,128,512,1024):
            mass=(abs(state)**p).sum(axis=0)
            raw=mass.sum()
            if n==3:
                assert abs(raw-1)<1e-12
            mass/=raw
            grid=np.exp(-lattice**2/(2*n*predicted_variance))
            grid[(lattice-n)%2!=0]=0
            grid/=grid.sum()
            print(n,"raw weight, scaled variance, Gaussian TV",raw,
                  (mass*lattice**2).sum()/n-(mass*lattice).sum()**2/n,
                  abs(mass-grid).sum()/2)


if __name__=="__main__":
    quartic()
    critical_bracket()
    critical_packet()
