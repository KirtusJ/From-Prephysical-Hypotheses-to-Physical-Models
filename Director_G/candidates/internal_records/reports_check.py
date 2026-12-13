"""Worst preserved overlap of n records with fixed binary calibration."""
from functools import cache
from math import comb, sqrt
from fractions import Fraction
from pathlib import Path
import sys


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def shells(n, h):
    # Distinct squares, in order, carrying an exact second moment.
    B = n + n*(n-1)*h*h
    j = max(i for i in range(n % 2, n, 2) if i*i <= B)
    p = (B-j*j)/(4*j+4)
    return [(j, 1-p), (j+2, p)]


@cache
def raw():
    rows = []
    for n in range(2, 15):
        for a in range(1, 4):
            h = Fraction(a, 4)
            (j, f), (k, g) = shells(n, h)
            Q = 16*(k*k-j*j)
            R = f*j + g*k
            bias = n*h/R
            need(0 < bias < 1, 'positive weights')
            # Compute the probability for three specified plus reports by
            # sampling without replacement from each fixed count.
            triple = Fraction(0)
            for z, w in ((j, f), (k, g)):
                for s in (1, -1):
                    r = (n+s*z)//2
                    if n >= 3 and r >= 3:
                        triple += w*(1+s*bias)/2*Fraction(comb(r,3),comb(n,3))
            mass = 2*Q*4*Q*R*comb(n,(n+j)//2)*comb(n,(n+k)//2)
            fields = (n, a, j, k, Q*f, Q*g, n*a*Q, 4*R*Q, mass%1000003,
                      (mass*triple)%1000003)
            need(all(int(x) == x for x in fields), 'noninteger')
            rows.append(list(map(int,fields)))
    return rows


def optimum(n, h):
    z = [(x, float(w)) for x, w in shells(n, h) if w]
    mu = float(n*h)
    def mom(g):
        return sum(w*g*x*x/sqrt(1+(g*x)**2) for x, w in z)
    start, end = 0., 1.
    while mom(end) < mu:
        end *= 2
        need(end < 1e10, 'multiplier bracketing')
    for _ in range(90):
        g = (start+end)/2
        if mom(g) < mu:
            start = g
        else:
            end = g
    g = (start+end)/2
    v = sum(w/sqrt(1+(g*x)**2) for x, w in z)
    dual = sum(w*sqrt(1+(g*x)**2) for x, w in z)-g*mu
    need(abs(v-dual) < 1e-10, 'duality')
    # Branch distribution over counts and its reflected law.
    p = [0.]*(n+1)
    for x, w in z:
        d = g*x/sqrt(1+(g*x)**2)
        for s in (1, -1):
            p[(n+s*x)//2] += w*(1+s*d)/2
    success = float((1+h)/2)
    need(abs(sum(p)-1) < 1e-11, 'mass')
    need(abs(sum(r*b/n for r, b in enumerate(p))-success)<1e-11, 'single')
    need(abs(sum(r*(r-1)*b/(n*(n-1)) for r, b in enumerate(p))-success**2)<1e-11, 'pair')
    need(abs(sum(sqrt(b*p[n-i]) for i,b in enumerate(p))-v)<1e-11, 'overlap')
    # All pairs of possible squared margins bounding the moment, not just adjacent.
    B = float(n+n*(n-1)*h*h)
    if n <= 32:
        for a in range(n%2, n+1, 2):
            for b in range(a+2, n+1, 2):
                if a*a <= B <= b*b:
                    w = (B-a*a)/(b*b-a*a)
                    val = (1-w)*sqrt(1+(g*a)**2)+w*sqrt(1+(g*b)**2)-g*mu
                    need(val <= v+1e-11, 'other shells')
    return v


def scaling():
    for n in (*range(2, 33), 64, 100, 256, 1000):
        for j in (1, 2, 3):
            h = Fraction(j, 4)
            v = optimum(n, h)
            r = sqrt(1-float(h*h))
            upper = sqrt((1-float(h*h))/(1+(n-1)*float(h*h)))
            need(r**n <= v+1e-10 and v <= upper+1e-10, 'hierarchy')
            if n in (2, 4, 8, 16, 100, 1000) and j == 2:
                print(n, 'common %.9g pair %.9g sequential %.9g' % (r,v,r**n))


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('REPORT ')]
    need(rows==list(raw()) and len(rows)==39,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['REPORT '+' '.join(map(str,row)) for row in raw()]
    verify(fixture)
    for bad in (fixture[:-1],fixture[::-1],fixture+fixture[:1],
                [fixture[0].rsplit(' ',1)[0]+' -93847']+fixture[1:]):
        try:
            verify(bad)
        except ValueError:
            continue
        raise ValueError('bad fixture accepted')
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]).read_text(errors='replace').splitlines())
        print('guest 39 exact rows')


if __name__ == '__main__':
    replay()
    scaling()
    print('PASS 39 exact witnesses, 105 optimality cases, 4 corruptions rejected')
