"""Python 3 standard library. Use -IBO. Optional argument is a serial log."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product, combinations
from math import comb
from pathlib import Path
import sys

def need(ok,tag):
    if not ok:
        raise ArithmeticError(tag)

def three():
    # Representatives where the named sign is positive.
    reports=[]
    for values in product((1,-1),repeat=4):
        scores=[]
        for u,v in product((1,-1),repeat=2):
            weights=0
            for a,b,c in product((1,-1),repeat=3):
                flips=(a<0)+(b!=u)+(c!=v)
                out=a*values[2*(a!=b)+(a!=c)]
                if out==1:
                    weights+=19**(3-flips)
            need(weights%2==0,'parity')
            scores.append(weights//2)
        reports.append(scores)
    # Perfect and one-bit cleartext depend only on the two relative signs.
    for k in range(1,65):
        best=[]
        for size in [1,2,4]:
            best.append(max(sum(max(col)**k for col in zip(*book))
                            for book in combinations(reports,size)))
        a,b,c,d=(j**k for j in (3971,3629,371,3800))
        need(best==[4*d if k<=28 else a+2*b+c, a+3*d if k<=16 else 2*a+2*b,4*a],
             ('policy',k))
        if k in (2,16,17,26,28,29,64):
            print(k,*('%.10f'%(q/(4*4000**k)) for q in best))

# Closed combinatorics and directed powers. No repeated rounding in the
# binomial probabilities. Powers are enclosed to avoid huge denominators.
S=1<<144
def low(x): return x.numerator*S//x.denominator
def high(x): return -low(-x)
def power(x,k):
    a,b=low(x),high(x)
    l=h=S
    while k:
        if k&1:
            l=l*a//S
            h=(h*b+S-1)//S
        a=a*a//S
        b=(b*b+S-1)//S
        k>>=1
    return Q(l,S),Q(h,S)

@lru_cache(None)
def leaf(m,d):
    # d positions where the mask disagrees with the true relative hub signs.
    need(m%2==1 and 0<=d<=m,'leaf')
    z=sum(comb(d,i)*comb(m-d,j)*19**(i+m-d-j)
          for i in range(min(d,m//2)+1)
          for j in range(min(m-d,m//2-i)+1))
    return Q(z,20**m)

def masked(k,m,b):
    tails=[power(Q(sum(comb(m-1,i) for i in range(d,m)),2**(m-1)),2**b)
           for d in range(m+1)]
    # Summation by parts, independent of the guest's probability-mass loop:
    # E f(D) = f(0) - sum_{d>=1} Pr(D >= d) [f(d-1)-f(d)].
    vals=[power(leaf(m,d),k) for d in range(m)]
    lo,hi=vals[0]
    for d in range(1,m):
        lo-=tails[d][1]*(vals[d-1][1]-vals[d][0])
        hi-=tails[d][0]*max(0,vals[d-1][0]-vals[d][1])
    need(0<=lo<=hi<=1 and hi-lo<Q(1,10**28),'precision')
    return lo,hi

def bounds():
    table={}
    for k,m in ((26,7),(1000,11),(10**6,19)):
        # For an even count the last vote is worth zero with fair tie-breaking.
        p=power(leaf(m,0),k)
        q=power(leaf(m-2,0),k)
        r=tuple((a+b)/2 for a,b in zip(p,q))
        table[k,m,m-1,0]=p
        table[k,m-1,m-2,0]=q
        table[k,m,m-2,1]=r
        need(p[0]>Q(99,100)>r[1]>q[1],'minimum input and message')
    for k,m,b in ((26,15,6),(1000,31,8),(1000,101,7),
                  (10**6,101,10),(10**6,101,11),(10**6,101,12)):
        p=masked(k,m,b)
        table[k,m,b,2]=p
        if b==10:
            need(p[1]<Q(99,100),'ten-bit comparison')
        else:
            need(p[0]>Q(99,100),'mask design')
    return table

def check(data,table):
    rows=[list(map(int,x.split()[1:])) for x in data.splitlines() if x.startswith('CAST ')]
    need([tuple(r[:4]) for r in rows]==list(table),'missing, extra or reordered records')
    for row,(a,b) in zip(rows,table.values()):
        *_,l,h=row
        need(len(row)==6 and 0<=h-l<=2 and 0<=l<=a*10**9<=b*10**9<=h<=10**9,('interval',row))

if __name__=='__main__':
    three()
    table=bounds()
    for key,(a,b) in table.items():
        print(*key,'%.12f'%a,'width below 1e-28' if b-a<Q(1,10**28) else 'wide')
    if len(sys.argv)>1:
        data=Path(sys.argv[1]).read_text(encoding='utf8',errors='replace')
        check(data,table)
        r=next(x for x in data.splitlines() if x.startswith('CAST 1000000 101 11 '))
        tokens=r.split()
        for m in ('',r+'\n'+r,' '.join(tokens[:-1]+[tokens[-2]]),r.replace(' 11 ',' 10 ')):
            try:
                check(data.replace(r,m),table)
            except ArithmeticError:
                continue
            raise ArithmeticError('accepted mutation')
        print('all 15 intervals enclosed, four mutants rejected')
