"""Independent count from cyclic parity and exact arithmetic on pair orbits."""
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


@cache
def words(s,h,even):
    states = Counter({(0,0,0):1,(1,1,1):1})
    for j in range(1,s):
        other = Counter()
        for (first,last,parity),w in states.items():
            other[first,0,parity]+=w
            if not last:
                other[first,1,parity^(1<<(j%h))]+=w
        states = other
    return sum(w for (first,last,p),w in states.items()
               if not(first and last) and (not even or not p))


def solve(n,d):
    s = gcd(n,2*d)
    h = gcd(s,2)
    m = s//h
    need(d%m==0,'stride')
    test = (d//m)%2==1
    return [n,d,2**(s-h*test),words(s,h,test)]


def sparse(a):
    return all(not(x and y) for x,y in zip(a,a[1:]+a[:1]))


def cyclecheck(n,q):
    words_n = list(product(range(2),repeat=n))
    def op(a,b,c):
        if q==90:
            return (a+c)%2
        if q==22:
            return int(a+b+c==1)
        return int(bool(b)!=bool(a or c))
    stencil = {w:tuple(op(w[i-1],w[i],w[(i+1)%n]) for i in range(n)) for w in words_n}
    allowed = {a for a in words_n if sparse(a)}
    def membership(a,b):
        return (not any(a),not any(a) and b in allowed,a in allowed)
    # Work in the inverse direction.
    todo = set(product(words_n,repeat=2))
    N = len(todo)
    terms = []
    while todo:
        start = todo.pop()
        a,b = start
        front,back = [],[]
        while True:
            front.append(membership(a,b))
            back.append(membership(b,a))
            a,b = tuple((x+y)%2 for x,y in zip(b,stencil[a])),a
            if (a,b)==start:
                break
            todo.remove((a,b))
        m = list(map(sum,zip(*front)))
        need(m==list(map(sum,zip(*back))) and m[0]<=2,'rims')
        terms.append((len(front),m))
    squares = []
    for j in range(3):
        M = sum(m[j] for _,m in terms)
        p = Fraction(M,N)
        mean = sum(Fraction(m[j]**2,k) for k,m in terms)
        spread = sum(k*(Fraction(m[j],k)-p)**2 for k,m in terms)
        need(mean==M*p+spread and mean>=1,'variance')
        need(any(m[j]==k==1 for k,m in terms),'vacuum')
        if q==90 and j<2:
            need(mean==Fraction(sum(solve(n,d)[j+2] for d in range(1,2*n+1)),2*n),
                 'two averages')
        squares.append(sum(m[j]**2 for _,m in terms))
    return [-q,n,len(terms),max(k for k,_ in terms),*squares]


@cache
def raw():
    rows = []
    for n in range(5,17):
        rows.extend(solve(n,d) for d in range(1,2*n+1))
        if n<=8:
            rows.extend(cyclecheck(n,q) for q in (90,54,22))
    for n in (5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101):
        a,b = 2,1
        for _ in range(n):
            a,b = b,a+b
        counts = [solve(n,d)[-1] for d in range(1,2*n+1)]
        need([d+1 for d,z in enumerate(counts) if z>1]==[n,2*n], 'support')
        need(counts[n-1]==(a+1)//2 and counts[-1]==a, 'prime')
        need(Fraction(sum(counts),2*n)==1+Fraction(3*(a-1),4*n), 'factor')
    return rows


def verify(lines):
    rows=[[int(x) for x in line.split()[1:]] for line in lines if line.startswith('VISIT ')]
    need(rows==list(raw()) and len(rows)==264,'guest rows')


def replay():
    need(len(sys.argv)<=2,'optional serial log')
    fixture=['VISIT '+' '.join(map(str,row)) for row in raw()]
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
        print('guest 264 exact rows')


if __name__ == '__main__':
    replay()
    print('PASS 252 counts, 12 pair decompositions, 24 primes, 4 corruptions rejected')
