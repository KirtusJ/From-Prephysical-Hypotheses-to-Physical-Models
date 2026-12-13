"""Exact arithmetic for the design calculation. No instrument data."""
from fractions import Fraction as F


def require(test):
    if not test:
        raise ArithmeticError('response check')


# 3 - sqrt(3) > 1.267949. All coefficients in the peak score are positive.
lower = F(1267949, 10**6)
require((3-lower)**2 > 3)
for n, scale, limit in [(60, F(1), F(1,100)), (96, F(995,1005)**2, F(4,1000))]:
    r = lower*scale
    prob = (F(115,100)*F(101,100)/(F(99,100)*r))**n
    require(prob < limit)
    print(n, 'ratio bound', float(r), 'false rejection below', float(prob))

# Uniform phase, period 1000, one bright cell. For a box of length one
# period the difference of independent delay indices randomizes both phases.
f = lambda x: F(5*x*x,5+x)
k = lambda x,y: f(x+y)-f(x)-f(y)
law = [(F(999,1000),1),(F(1,1000),100)]
true = sum(w*x*x for w,x in law)/sum(w*x for w,x in law)**2
ind = sum(w*u*k(x,y) for w,x in law for u,y in law)
diag = sum(w*k(x,x) for w,x in law)
first = 2*sum(w*f(x) for w,x in law)/ind
second = diag/ind
require(true>9 and 2<first<3 and 1<second<F(102,100))
print('true, single-branch denominator, zero-delay denominator', *map(float,(true,first,second)))

# F(x,y) = K(x,y) below, with K=xy for equal arguments and K=1.15xy
# at unequal arguments. A shifted period-two pair (1,1.1) has ratio > 1.
large = F(115,100)*2*F(11,10)/(1+F(11,10)**2)
require(large>1)
print('cross ratio at one-cell shift', float(large))
