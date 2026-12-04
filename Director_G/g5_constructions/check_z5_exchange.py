"""Exact controls for two statements in Z5 PR 318 at 867f0fa."""
from collections import Counter
from itertools import product, combinations
from math import gcd


def lap(g,k):
    return tuple((g[(i+1)%len(g)]-2*x+g[i-1])%k for i,x in enumerate(g))


def modular_test(n,k):
    g = gcd(n,k)
    counts = Counter(lap(field,k) for field in product(range(k),repeat=n))
    for r in product(range(k),repeat=n):
        allowed = sum(r)%k==0 and sum(i*x for i,x in enumerate(r))%g==0
        if counts[r] != (k*g if allowed else 0):
            raise ValueError((n,k,r))
    print("cycle/order/fiber:",n,k,k*g)


def weight(words,t):
    bins=Counter()
    for word in words:
        x,amp=0,1
        for label in word:
            y=x^label
            if x==y==1:
                amp=-amp
            x=y
        bins[x,word[-t:]]+=amp
    return sum(v*v for v in bins.values())


def memory_test(t):
    for n in range(1,t+3):
        for a,b in combinations(product((0,1),repeat=n),2):
            old=weight((a,b),t)
            new=weight([w+(i,) for w in (a,b) for i in (0,1)],t)
            if new != 2*old:
                return n,a,b,old,new
    raise ValueError("no finite failure found")


if __name__=='__main__':
    for n,k in [(3,3),(4,2),(4,4),(5,4),(6,3)]:
        modular_test(n,k)
    for t in (1,2,3):
        result=memory_test(t)
        if result[0]!=t+1:
            raise ValueError(result)
        print("memory/depth/paths/old/continued:",t,*result)
