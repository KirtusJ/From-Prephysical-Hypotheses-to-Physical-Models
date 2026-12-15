"""Independent enclosures for the two limiting optimization problems.
Python 3.11+, python-flint. Root brackets from the closed solution are checked
by integrating its power series and radial derivative with tail bounds.
"""
from fractions import Fraction as Q
from pathlib import Path
from flint import arb, ctx
import argparse
import json
import math


def need(ok, problem):
    if not ok:
        raise RuntimeError(problem)


def number(x):
    if isinstance(x, str):
        x = Q(x)
    if isinstance(x, Q):
        return arb(x.numerator) / x.denominator
    return arb(x)


def enclose(x, places=10):
    scale = 10**places
    a = int((x*scale).lower().floor().fmpz())
    b = int((x*scale).upper().ceil().fmpz())
    need(b == a+1 and arb(a) < x*scale and x*scale < arb(b),
         ('decimal enclosure', a, b, str(x)[:75]))
    def fmt(i):
        return ('-' if i < 0 else '')+str(abs(i)//scale)+'.'+str(abs(i)%scale).zfill(places)
    return [fmt(a), fmt(b)]


def constants():
    pi = arb.pi()
    return pi, pi/6


def closed(t):
    pi, V = constants()
    if t.is_zero():
        return 360/pi, 10/(7*V)
    a = t.sqrt()/2
    D = a*a.coth()-1
    Dp = a.coth()-a/(a.sinh()**2)
    I = 3*V/t*(arb(1)/3-D/a**2)
    Ip = 3*V/t**2*(-arb(1)/3+2*D/a**2-Dp/(2*a))
    need(I > 0 and Ip < 0, ('integral signs', str(t)[:80]))
    return 1/I, -Ip/I**2


def radial(t):
    # y=r/R. Before normalization the density is proportional to
    # sum w_n*(1-y^(2n)). Use w_n=(t/4)^(n-1)/(2n+1)!.
    # Both the density and its negative derivative are nonnegative.
    _, V = constants()
    d = t/4
    N = 40
    while True:
        need(N <= 1024, ('series size', N))
        lead = d**N/math.factorial(2*N+3)
        if d*4 < (2*N+4)*(2*N+5) and lead < arb(2)**-135:
            break
        N *= 2
    coeff = [arb(1)/6]
    for n in range(2, N+1):
        coeff.append(coeff[-1]*d/((2*n)*(2*n+1)))
    S = sum(coeff)
    A = B = J = D = arb(0)
    for n, c in enumerate(coeff, 1):
        A += c*(arb(1)/3-arb(1)/(2*n+3))
        D += c*2*n
        for m in range(1, n+1):
            w = c*coeff[m-1]*(1 if m == n else 2)
            B += w*(arb(1)/3-arb(1)/(2*n+3)-arb(1)/(2*m+3)+arb(1)/(2*n+2*m+3))
            J += w*4*n*m/(2*n+2*m+1)
    # Ratios of consecutive omitted terms are <=1/4. For their
    # derivatives the ratio is <=1/2. Integrating on [0,1] can only
    # decrease these uniform bounds.
    err = 2*lead
    der = 4*(N+1)*lead
    W = S+arb(0, err.upper())
    A += arb(0, err.upper())
    B += arb(0, (err*(2*S+err)).upper())
    J += arb(0, (der*(2*D+der)).upper())
    norm = 3*V*A**2
    need(A > 0 and B > 0 and J > 0, 'direct radial moments')
    return (1+d*W)*4/(3*V*A), B/norm, 4*J/norm, N


def price(kind, u, v, q):
    pi, V = constants()
    if kind == 'K':
        t = q*u**2*V/v
        C, W = closed(t)
        a = (q/(4*v*C)).sqrt()
        prime = 1/(4*a)+u**2*V*a*W-pi**2*q
        value = (q*v*C).sqrt()-pi**2*q**2/2
    elif kind == 'Z':
        # v = 1/h, including v=0 for the infinite limit
        t = u**2/(4*q)
        C, W = closed(t)
        a = 1/(16*V*q*C).sqrt()
        gamma = pi**2*v/(8*V**2)
        prime = a*(C-t*W)-1+gamma/(4*q**2)
        value = (q*C/(4*V)).sqrt()-q-gamma/(4*q)
    else:
        raise ValueError(kind)
    return prime, value, a, t


def solve(kind, first, second):
    u, v = map(number, (first, second))
    def g(x):
        return price(kind, u, v, number(x))[0]
    lo, hi = Q(1, 128), Q(64)
    for _ in range(32):
        if g(lo) > 0:
            break
        lo /= 2
    for _ in range(32):
        if g(hi) < 0:
            break
        hi *= 2
    need(g(lo) > 0 and g(hi) < 0, ('initial bracket', first, second))
    for _ in range(136):
        mid = (lo+hi)/2
        sign = g(mid)
        if sign > 0:
            lo = mid
        else:
            need(sign < 0, 'undecided sign')
            hi = mid
    need(g(lo) > 0 and g(hi) < 0 and hi-lo < Q(1, 2**120), 'refined bracket')
    q = number(lo).union(number(hi))
    prime, value, a, t = price(kind, u, v, q)
    need(prime.contains(0), 'dual derivative')
    C, W = closed(t)
    C1, W1, J1, n = radial(t)
    need(C1.overlaps(C) and W1.overlaps(W) and J1.overlaps(C-t*W), 'radial consistency')
    pi, V = constants()
    if kind == 'K':
        p = 1/(4*a)+u**2*V*a*W1
        primal = v*a*J1+p**2/(2*pi**2)
        need(p.overlaps(pi**2*q), 'quadratic equality')
    else:
        b = pi*(2*v).sqrt()/(4*V)
        need((a*J1).overlaps(1-b**2/(4*q**2)), 'slack')
        primal = 1/(16*V*a)+u**2*a*W1/4
        if not b.is_zero():
            need(1-a*J1 > 0, 'feasible energy')
            primal -= b*(1-a*J1).sqrt()
    need(primal.overlaps(value), ('trial versus dual', first, second))
    return dict(parameters=[first, second], q=enclose(q), a=enclose(a),
                value=enclose(primal.union(value)), terms=n)


def run():
    ctx.prec = 352
    pi, V = constants()
    pairs = [('0','1'), ('1/4','1'), ('1/2','1'), ('1','1'), ('1','1/4'),
             ('1','1/64'), ('1','1/4096')]
    K = [solve('K', x, y) for x,y in pairs]
    Z = [solve('Z', beta, inv) for beta in ('0','1','4','16')
         for inv in ('0','1','256','1024')]
    K0 = 540/(pi*(5760*pi).root(3))
    need(K[0]['value'] == enclose(K0), 'unrestricted coefficient')
    need(Z[0]['value'] == enclose(135/pi**2), 'field threshold')
    need(Z[2]['value'][0][0] != '-' and Z[3]['value'][0][0] == '-', 'threshold crossing')
    return dict(K_xy=K, Z_beta_inverse_h=Z, K10=enclose(1/(2*pi**2)),
                cutoff=enclose(1/K0**3, 12), precision_bits=ctx.prec)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--save', type=Path)
    args = ap.parse_args()
    record = run()
    if args.save:
        args.save.write_bytes((json.dumps(record, indent=2)+'\n').encode())
    print('PASS radial moments and dual enclosures', len(record['K_xy']),
          len(record['Z_beta_inverse_h']), record['cutoff'])
