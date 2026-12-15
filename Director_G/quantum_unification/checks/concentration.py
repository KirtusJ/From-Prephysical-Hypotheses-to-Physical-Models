"""Certified even concentration traces in a uniform band and a weak background.

Only integer and rational arithmetic is used.  The independent truncation error
on the trace is included before printing an outward decimal enclosure.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from math import factorial as fac, lcm, prod
from pathlib import Path
import json


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def pibracket():
    def atan(d):
        t = [Q((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(21)]
        return sum(t[:-1]), sum(t)
    a,b = atan(5)
    c,d = atan(239)
    return 16*a-4*d,16*b-4*c


def polynomial(r):
    """Return scale D and det(I+xC^2), C/D=diag((-1)^i/(2i)!) G."""
    I = range(r)
    D = lcm(*((2*i+2*j+1)*fac(2*i) for i in I for j in I))
    C = [[(-1)**i*(D//((2*i+2*j+1)*fac(2*i))) for j in I] for i in I]
    # det(I-zC), via the adjugate recurrence.
    p = [1]
    M = [row[:] for row in C]
    for k in range(1,r+1):
        q, rem = divmod(-sum(M[i][i] for i in I), k)
        need(not rem,'nonintegral recurrence')
        p.append(q)
        for i in I:
            M[i][i] += q
        if k < r:
            cols = list(zip(*M))
            M = [[sum(a*b for a,b in zip(row,col)) for col in cols] for row in C]
    need(not any(map(any,M)),'Cayley-Hamilton')
    # Independent leading coefficient via the determinant of the Cauchy matrix.
    den = prod((2*i+2*j+1) for i in I for j in I)*prod(fac(2*i) for i in I)
    num = D**r*prod((2*i-2*j)**2 for i in I for j in range(i))
    need(p[-1]*den == (-1)**(r*(r+1)//2)*num, 'Cauchy minor')
    coeff = [sum((-1)**(k+j)*p[j]*p[2*k-j]
                 for j in range(max(0,2*k-r),min(r,2*k)+1)) for k in range(r+1)]
    need(all(a>0 for a in coeff),'positive elementary functions')
    need(coeff[1]==sum(C[i][j]*C[j][i] for i in I for j in I),'squared trace')
    return D,coeff


def trace_fraction(c,x):
    # x P'(x)/P(x).  Common positive denominator cancels.
    a,b = x.numerator,x.denominator
    v = w = 0
    power = 1
    for j in range(len(c)-1,-1,-1):
        term = c[j]*power
        v,w = v*a+term,w*a+j*term
        power *= b
    return Q(w,v)


def roots(c):
    """Dyadic brackets for eigenvalues of C^2, by exact polynomial signs."""
    def sign(y):
        # det(yI-C^2), dropping the common denominator.
        a,b = y.numerator,y.denominator
        v,power = 1,1
        for d in c[1:]:
            power *= -b
            v = a*v+power*d
        need(v,'root at endpoint')
        return 1 if v>0 else -1
    last = None
    brackets = []
    for k in range(1,len(c)):
        # Coefficient ratios are only guesses. Sign changes prove inclusion.
        scale = c[k].bit_length()-c[k-1].bit_length()-12
        unit = Q(2)**scale
        q = Q(c[k],c[k-1])//unit
        l,u = unit*(q*99//100),unit*((q*101+100)//100)
        need(0<l<u and (last is None or last>u),'disjoint roots')
        need(sign(l)==(-1)**k and sign(u)==(-1)**(k-1),('root estimate',k))
        brackets.append((l,u))
        last = l
    return brackets


def capacities(bounds,eps,err):
    # Individual concentration and sums of the top entries.
    def p(a):
        return (1+eps)*a/(a+eps)
    target = Q(9,10)
    unit = 10**14
    lo = [((p(l)-err)*unit)//1 for l,u in bounds]
    hi = [-((-(p(u)+err))*unit//1) for l,u in bounds]
    cutoff = target*unit
    sub = sum(a>cutoff for a in lo)
    need(sub==sum(a>=cutoff for a in hi),'subspace capacity')
    def length(v):
        return max([0]+[j for j in range(1,len(v)+1) if sum(v[:j])>=j*cutoff])
    m = length(lo)
    need(m==length(hi)<len(bounds) and m>=sub,'list capacity')
    need(sum(lo[:m])>m*cutoff,'strict list threshold')
    need(err<target,'unseen remainder')
    return sub,m

def enclose(r,exponents,places):
    D,c = polynomial(r)
    lo,hi = pibracket()
    need(Q(3)<lo<hi<Q(22,7),'pi bracket')
    delta = Q(1,fac(2*r))
    sc = 10**places
    result = []
    bounds = [(l*2/hi/D**2,u*2/lo/D**2) for l,u in roots(c)]
    prev = 0
    for k in exponents:
        eps = Q(1,10**k)
        error = (1+eps)*delta*(2+delta)/eps
        x = 2/(eps*D**2)
        l = (1+eps)*trace_fraction(c,x/hi)-error
        u = (1+eps)*trace_fraction(c,x/lo)+error
        left,right = (l*sc)//1,-((-u*sc)//1)
        need(prev<left<right and right-left<=2,(k,'trace bracket'))
        prev = right
        sub,m = capacities(bounds,eps,error)
        result.append([k,left,right,sub,m])
    return result


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('--save',type=Path)
    args = ap.parse_args()
    r,places = 39,10
    exponents = [1,2,4,6,8,12,16,24,32,48,64,96]
    rows = enclose(r,exponents,places)
    again = enclose(15,exponents[:7],places)
    need(again==rows[:7],'separate lower rank calculation')
    need(any(z[3]<z[4] for z in rows),'distinct capacities')
    result = dict(rank=r,decimal_places=places,threshold='9/10',
        columns=['minus_log10_weight','trace_floor','trace_ceil',
                 'subspace_dimension','list_length'], rows=rows)
    if args.save:
        args.save.write_bytes((json.dumps(result,indent=2)+'\n').encode())
    print('PASS Q15C concentration',json.dumps(result))


if __name__=='__main__':
    main()
