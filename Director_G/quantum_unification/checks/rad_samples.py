"""Checks of the critical sampling offsets and the shell normalization.
All printed inferences use Arb enclosures. The compact spectrum here is a
test of an integration formula only, not a proposed Hadamard covariance.
"""
from flint import arb, ctx
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path
import argparse
import json


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def ball(x):
    return arb(x.numerator)/x.denominator


def enclose(x):
    p = 10**10
    a = int((p*x).lower().floor().fmpz())
    b = int((p*x).upper().ceil().fmpz())
    need(b == a+1 and arb(a) < p*x and p*x < arb(b), ('precision', str(x)[:100]))
    return [a,b]


def origin(n, d):
    # The sum of n independent uniforms on [-1/n,1/n] has this
    # derivative of its density at zero, by inclusion-exclusion.
    m = n//2
    need(n == 2*m and 0 <= d < n-1, 'spline derivative')
    r = n-1-d
    return Q(m**(d+1)*sum((-1)**j*comb(n,j)*(m-j)**r
                          for j in range(m)), factorial(r))


def cosine(n, x, r):
    # C_l and S_l integrate cos or sin at frequency r against u^(-l)
    # from x to infinity. x is strictly positive.
    if r == 0:
        return 1/(x**(n-2)*(n-2)*(n-1))
    freq = ball(r)
    arg = x*freq
    c, s = -arg.ci(), arb.pi()/2-arg.si()
    ca, sa = arg.cos(), arg.sin()
    for j in range(1, n):
        prev = c
        c, s = (ca/(x**j)-freq*s)/j, (sa/(x**j)+freq*c)/j
    return prev-x*c


def offset(n, count):
    p = arb.pi()
    m = n//2
    m0, m2, m4 = [origin(n,d) for d in (0,2,4)]
    w = ball(-m2/m0)/(8*p**2)
    E = ball(m4/m0)/(48*p**2)
    # K = sinc(u/n)^n/(2*pi*m0). At positive x,
    # e(x) = integral from x to infinity of (u-x)*K(u).
    A = arb(n)**n/(2*p*ball(m0))
    wsum = Esum = arb(0)
    for j in range(count):
        x = p*(2*j+1)
        e = comb(n,m)*cosine(n,x,0)
        for r in range(1, m+1):
            e += 2*(-1)**r*comb(n,m-r)*cosine(n,x,Q(r,m))
        e *= A/(2**n)
        need(e > 0, ('positivity', n, j))
        wsum += e/p
        Esum += x**2*e/p
    # e(x)<= A*x^(2-n)/((n-1)(n-2)). Bound the omitted
    # positive monotone majorant by integration from the preceding node.
    def radius(d):
        bound = A*(p*(2*count-1))**(3+d-n)/(2*p**2*(n-1)*(n-2)*(n-3-d))
        need(0 < bound < arb(10)**-12, ('tail bound', str(bound)))
        return arb(0,bound.upper())
    wsum += radius(0)
    Esum += radius(2)
    need((w-wsum).overlaps(arb(1)/24), 'Wick-square shift')
    need((E-Esum).overlaps(-7*p**2/240), 'energy shift')
    need(w > wsum and E < Esum and E > 0, 'omitted constants')
    return dict(power=n,count=count,spline=[str(q) for q in (m0,m2,m4)],
                w=enclose(w),energy=enclose(E),
                shift_w=enclose(w-wsum),shift_energy=enclose(E-Esum))


def band(j):
    # Sum peaks on [2*pi*j,4*pi*j]. Compare the continuum integral on
    # the same interval and verify its rigorous oscillatory error.
    p = arb.pi()
    a = 2*p*j
    log2 = arb(2).log()
    continuous = (log2-(2*a).ci()+a.ci())/2
    peaks = (arb(2*j)+arb(1)/2).digamma()-(arb(j)+arb(1)/2).digamma()
    need(abs(continuous-log2/2) < 1/(4*a), 'continuum bound')
    need(0 < log2-peaks < arb(1)/(12*j*j), 'midpoint bound')
    # Verify the conversion M=4*pi*R*m of the 3D and 1D shell masses.
    R = arb(1)/2
    factor = (4*p*R)**2/(8*p**2*R**2)
    need(factor.overlaps(2) and (factor/2).overlaps(1), 'normalization')
    return dict(start=j,peak_sum=enclose(peaks),integral=enclose(continuous),
                ratio=enclose(peaks/continuous))


def run():
    ctx.prec = 320
    return dict(precision=ctx.prec,unit='1e-10',offsets=[offset(n,160) for n in (12,16)],
                shell=[band(2**k) for k in (0,3,6,10,16)])


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--save', type=Path)
    args = ap.parse_args()
    data = run()
    if args.save:
        args.save.write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print('PASS two spline controls and five radial bands',data['shell'][-1])
