"""Finite tests for Q13.C. The integer P tests only the count comparison.
The continuum insertions depend on additional analytic constants.
"""
from fractions import Fraction
from pathlib import Path
from itertools import accumulate
from bisect import bisect_right
from hashlib import sha256
import argparse, json

def need(ok, message):
    if not ok:
        raise RuntimeError(message)

def spectrum(a):
    # w_i = 2^a_i. Exact cumulative sum on a common grid.
    base = max(0, max(x-4*i for i,x in enumerate(a)))
    z = list(accumulate(1 << (4*i-x+base) for i,x in enumerate(a)))
    p = [max(0,(x-1).bit_length()-base) for x in z]
    # Separately form rational partial sums. Verify both sides of rounding.
    sums = list(accumulate(Fraction(1 << (4*i),1 << x) for i,x in enumerate(a)))
    for d,s in zip(p,sums,strict=True):
        need(s <= 2**d and (d == 0 or s > 2**(d-1)), 'rounding')
    return p,sums

def greedy(p, h, L):
    n, result = 16, [16]
    while n < L:
        v = bisect_right(p, (7*n)//2+h)-1
        need(v == L or 12*v >= 13*n+3*h, 'short step')
        result.append(v)
        n = v
    return result

def optimum(sums, h, L):
    # Shortest path directly with exact thresholds, no rounded logarithms.
    # Edge criterion is S(j)^2 <= 2^(7n+2h) when n is even. At odd n
    # the stipulated floor reduces this exponent by one.
    size = [L+1]*(L+1)
    size[16] = 0
    pairs = [(s.numerator**2, s.denominator**2) for s in sums]
    for n in range(16,L):
        power = 7*n+2*h-n%2
        for j in range(n+1,L+1):
            num, den = pairs[j]
            if num > (den << power):
                break
            size[j] = min(size[j],size[n]+1)
    return size

def slow(sums, h, L, P):
    n, result = 16, []
    while n < L:
        cap = 1 << (P*(n+h))
        J = next((j for j,s in enumerate(sums) if s>cap), L+1)
        if J+10 > L:
            break
        need(3*J >= P*(n+h) and J >= 2*n, 'radius')
        need(2*(sums[J]-sums[n+5]) >= cap, 'available portion')
        need((32 << J)*32 <= (1 << L), 'duration')
        result.append((n,J))
        n = J+10
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--save', type=Path)
    args = ap.parse_args()
    L = 512
    exponents = [[s*i for i in range(L+1)] for s in (1,2,3,4,5,8)]
    # Variable increments produce both plateaus and renewed growth.
    for unit in (4,11,31,101):
        exponents.append(list(accumulate(
            (1 if (i//unit)%3 else 8 for i in range(L)),initial=7)))
    cases = nslow = labels = 0
    totals, record = [], sha256()
    for a in exponents:
        p, s = spectrum(a)
        need(all(0 <= y-x <= 4 for x,y in zip(p,p[1:])), 'jump')
        row = []
        for h in (0,1,7,49,100,509):
            best = optimum(s,h,L)
            labels += len(best)-16
            for end in (16,17,20,31,32,41,57,88,119,255,511,512):
                steps = greedy(p[:end+1],h,end)
                need(len(steps)-1 == best[end], 'path length')
                cases += 1
                for P in (6,7,10,16,32,80):
                    completed = slow(s[:end+1],h,end,P)
                    need(best[end] <= (12*(P+2)+1)*(1+len(completed)), 'comparison')
                    nslow += bool(completed)
                    record.update(repr((steps,P,completed)).encode('ascii'))
            row.append(best[-1])
        totals.append(row)
    # A missing lower growth hypothesis really can break the prescribed rule.
    bad,_ = spectrum([0]*(L+1))
    first = bisect_right(bad,56)-1
    need(first < 16, 'no slow-weight control')
    d = dict(cases=cases,goal=L,compared=cases*6,nonempty=nslow,labels=labels,
             hash=record.hexdigest(),steps_to_goal=totals,outside_class=first)
    if args.save:
        args.save.write_bytes((json.dumps(d,indent=2)+'\n').encode())
    print('PASS Q13C',cases,'exact greedy/optimum checks,',d['compared'],
          'slow counts,',nslow,'nonempty, outside-class step',first)
if __name__ == '__main__':
    main()
