"""Independent finite controls. Python 3.10 or newer."""
from fractions import Fraction as F
from itertools import product
from math import comb


def need(test,name):
    if not test:
        raise RuntimeError(name)


def boolean(a,b):
    return tuple(int(any(a[2*i+k] and b[2*k+j] for k in (0,1)))
                 for i,j in product(range(2),repeat=2))


def seq(*args):
    v = (1,0,0,1)
    for a in args:
        v = boolean(v,a)
    return v


def atoms():
    p = (1,0,0,0)
    q = (0,0,0,1)
    t = (1,1,1,1)
    z = (0,0,0,0)
    tests = [p,q,t]
    for a in tests:
        need(seq(a,a)==a,"idempotence")
        for x in product(range(2),repeat=4):
            need(seq(a,x,a) in [a,z], "atomic")
    def scalar(a,*others):
        return int(seq(a,*others,a)==a)
    for a,b,c in product(tests,repeat=3):
        need(scalar(a,b)==scalar(b,a),"symmetric")
        need(scalar(a,b,c)*scalar(a,c,b) ==
             scalar(a,b)*scalar(b,c)*scalar(c,a),"loop")
    need(seq(p,q)==z and scalar(t,p)+scalar(t,q)==2,"additive control")
    need(seq(p,t)!=seq(t,p),"noncommuting")
    return 27


def finite():
    # Guest results challenged by direct binomial expansion on host.
    for n in range(1,31):
        v = sum(F(comb(n,k)*2**(n-k),3**n)*F(3*k-n,n)**3*(1+3*k-n)**2
                for k in range(n+1))
        need(v==F(64,n)-F(40,n*n), "finite formula")
        if n in [3,6]:
            need(v=={3:F(152,9),6:F(86,9)}[n], "guest comparison")
        need(v>0,"no finite zero")
    # Signed, not an admissible global nonnegative valuation
    def f(a,b,c):
        return 2**a*F([2,1,-1,-2,-1,1][(b-c)%6],2)-1
    need(f(0,0,0)==0 and f(8,3,0)<0, "signed")
    for a,b,c in product(range(5),repeat=3):
        for m in [1,2]:
            need(f(a+m,b,c)+f(a,b+m,c)+f(a,b,c+m)==3*f(a,b,c),"mode")
    # Classical shared lookup of the four-axis transition law
    for i,j in product(range(4),repeat=2):
        for old in (-1,1):
            outcomes = [x[i]*old*x[j] for x in product([-1,1],repeat=4)]
            need(sum(outcomes)==16*old*int(i==j), "table")
    return 30


if __name__ == "__main__":
    print("atomic triples",atoms(),"finite binomial checks",finite())
    print("signed mode and four-axis table controls passed")
