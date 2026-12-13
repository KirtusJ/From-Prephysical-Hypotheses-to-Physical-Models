"""Conditional probability, pulse-energy and timing checks. Standard library."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache


def require(test):
    if not test:
        raise ArithmeticError('failed window check')


def legal(a,b,c):
    return min(a,b,c)>=0 and (c==a+b or (c-a-b)**2==4*a*b)


def triple(main, extra):
    require(legal(*main) and legal(*extra))
    return tuple(x+y for x,y in zip(main,extra))


def accepts(row, windows):
    return tuple(lo<=val<=hi for val,(lo,hi) in zip(row,windows))


def adverse():
    old = [(F(1,2),F(3,2))]*2+[(F(3,10),F(9,10))]
    new = [(F(4,5),F(6,5))]*3
    e = F(11,1480)
    twin = (e,e,4*e)
    old_case = triple((F(3,2)-e,F(1,2)-e,F(3,10)-4*e),twin)
    require(all(accepts(old_case,old)) and not all(accepts(old_case,new)))
    first = (F(81,80),F(49,80),F(4,80))
    extra = (F(15,80),F(15,80),F(60,80))
    require(all(accepts(triple(first,extra),new)))
    require(accepts(triple(first,tuple(F(999,1000)*x for x in extra)),new)==(True,False,False))
    require(accepts((1,1,0),new)==(True,True,False))
    require(triple((F(3,4),F(3,4),0),(F(1,4),F(1,4),1))==(1,1,1))
    # Make a time share arbitrarily short while preserving integrated energy.
    for f in [F(1,2),F(1,1000),F(1,10**12)]:
        p = tuple(x/f for x in extra)
        q = tuple(x/(1-f) for x in first)
        require(legal(*p) and legal(*q))
        require(tuple(f*x+(1-f)*y for x,y in zip(p,q))==triple(first,extra))
    # If one learns the setting first, two different legal states suffice.
    for index,row in enumerate([(1,1,0),(1,1,0),(F(1,2),F(1,2),1)]):
        require(legal(*row) and accepts(row,new)[index])
    print('first break, new break, factor',e,extra[0],extra[0]/e)


@lru_cache(None)
def wins(n,d,m):
    """Maximum number of words giving <= d failures and <= m exceptions.
    Each ordinary node has <= 2 passes, each exceptional node <= 3.
    The node type can depend on the entire past.
    """
    if d<0 or m<0:
        return 0
    if n==0:
        return 1
    ordinary = 2*wins(n-1,d,m)+wins(n-1,d-1,m)
    exceptional = 3*wins(n-1,d,m-1)
    return max(ordinary,exceptional)


def analytic(n,d,m,q=F(2,3)):
    r=max(n-m,0)
    return sum(comb(r,i)*(1-q)**i*q**(r-i) for i in range(min(d,r)+1))


def replay():
    adverse()
    count=0
    for n in range(65):
        for d in range(5):
            for m in range(n+1):
                require(F(wins(n,d,m),3**n)==analytic(n,d,m))
                count+=1
    print('tree / exact tail comparisons',count)
    for m in [0,3,6,33,34]:
        print(m,'exception cap, probability',float(analytic(64,4,m)))
    for q in [F(2,3),F(7,10)]:
        last=max(m for m in range(65) if analytic(64,4,m,q)<F(1,100))
        print('ordinary ceiling',q,'last cap below 1%',last)
        require(last==(33 if q==F(2,3) else 29))
    require(analytic(64,4,0)<F(1,10**6) and analytic(64,5,0)>F(1,10**6))
    print('tail energy on 34 exceptional trials, divided by 64',F(34*3,16*64))


if __name__=='__main__':
    replay()
