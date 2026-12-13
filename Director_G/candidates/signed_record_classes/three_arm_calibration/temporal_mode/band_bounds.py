"""Rational enclosures for a unit-duration pulse. No numerical integration."""
from fractions import Fraction as F
from math import factorial


def require(ok):
    if not ok:
        raise ArithmeticError('band certificate')


def atan_inv(n):
    # Alternating arctan(1/n), ending first on a negative term.
    lo = sum(F((-1)**k, n**(2*k+1)*(2*k+1)) for k in range(16))
    return lo, lo+F(1,33*n**33)


def pi_bounds():
    # Machin identity. Twice and then twice again sends tan(theta)=1/5
    # to 120/119. Subtracting arctan(1/239) gives tan=1.
    x=F(1,5)
    for _ in range(2):
        x=2*x/(1-x*x)
    require((x-F(1,239))/(1+x/239)==1)
    a,b=atan_inv(5)
    c,d=atan_inv(239)
    return 16*a-4*d, 16*b-4*c


def alternating(coef):
    pl,pu=pi_bounds()
    require(3<pl<pu and pu**2<10)
    # Both series have monotonically decreasing terms for 0<=b<=1/2.
    lo=sum((-1)**i*coef(i)*(pl if i%2==0 else pu)**(2*i) for i in range(14))
    hi=sum((-1)**i*coef(i)*(pu if i%2==0 else pl)**(2*i) for i in range(15))
    require(0<hi-lo<F(1,10**15))
    return lo,hi


def band(b):
    require(0<b<=F(1,2))
    return alternating(lambda k: F(2**(2*k+2),factorial(2*k+2)*(2*k+1))*b**(2*k+1))


def main():
    # Integral of sinc(2*pi*nu) on [-1/2,1/2], i.e. Si(pi)/pi.
    sl,su=alternating(lambda k: F(1,factorial(2*k+1)*(2*k+1)))
    full,_=band(F(1,2))
    inner,_=band(F(9,20))
    ideal=F(1,2)+su/4
    unfiltered=F(1,2)+F(11,40)*su
    require(ideal<F(647373,10**6) and full>F(773695,10**6))
    require(unfiltered<F(66211,10**5) and inner>F(72905,10**5))
    signed=F(1,50)+F(49,50)*unfiltered
    steady=F(49,50)*inner
    require(signed<F(668868,10**6) and steady>F(714470,10**6))
    require(steady-signed>F(456,10**4))
    print('Si(pi)/pi',float(sl),float(su))
    print('nominal upper/lower',float(ideal),float(full))
    print('tolerance upper/lower/margin',float(signed),float(steady),float(steady-signed))


if __name__=='__main__':
    main()
