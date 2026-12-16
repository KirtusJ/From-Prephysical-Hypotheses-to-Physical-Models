"""Universal-soft comparison. Rational Bernstein bounds on the whole box.
See Conventions.md for the reduction and the two threshold variables.
"""
from math import comb, isqrt, factorial
from fractions import Fraction as F

def f(B):
    return B-1+F(169,144)*(F('.255')*(3-B)+F('.235')*F('.133')+F('.001'))+F(25,144)*F('.00025')

def root(x):
    return F(isqrt(x.numerator*10**12//x.denominator),10**6)

def gain(x0,x1,i):
    # Degree 8 Bernstein coefficient of 1-exp(-.37*x^2), truncated at 4.
    def power(j):
        return sum(F(comb(i,k)*comb(8-i,j-k),comb(8,j))*x1**k*x0**(j-k)
                   for k in range(j+1))
    return -sum(power(2*j)*F('-.37')**j/factorial(j) for j in range(1,5))

def margins(b0,b1,x0,x1,m):
    c=1-5*b1/24 if b1<=F('.84') else F('.75')
    y=root(f((b0+b1)/2))
    for i in range(9):
        p=gain(x0,x1,i)
        x=((8-i)*x0+i*x1)/8
        def weight(b):
            return 5*b/24+c*p-F('.00361')
        def cost(b):
            return x*(m+(F('2.016')*(f(b)+y*y)/(2*y)-
                        (1-b-F('.0064')+f(b))/F('2.9'))/F('1.03'))
        def entry(a,b):
            return 3*root(a/F('.74'))*weight(b)-cost(b)
        yield i,entry(b0,b0),(entry(b0,b1)+entry(b1,b0))/2,entry(b1,b1)

def require(p,label):
    if not p:
        raise ValueError(label)


def check(m=F('.066'),verbose=True):
    bb=list(map(F,'.445 .5 .6 .7 .8 .84 1 1.2'.split()))
    xx=list(map(F,'.1 .55 1 1.5'.split()))
    require(0<f(bb[0])<F('.25')<f(bb[-1])<1,'range')
    require(3-F('.133')-F(53,24)*F('.84')-1>0,'crossing')
    require(2*F('.0053')/3+F('.00007')+F('.000004')**2<F('.00361'),'adjoint')
    require(F('.0053')/3+F('.014')<F('.016'),'bilinear')
    require(F('.133')/22+F('.00025')<F('.0064'),'trace')
    allc=[]
    for a,b in zip(bb,bb[1:]):
        for x,y in zip(xx,xx[1:]):
            for i,*v in margins(a,b,x,y,m):
                require(len(v)==3 and min(v)>F('.0014'),('margin',a,b,x,y,i))
                allc.extend(v)
    require(len(allc)==567,'count')
    if verbose:
        print("PASS U22 signed gap.",len(allc),"positive coefficients. Minimum",min(allc))

if __name__=="__main__":
    check()
    # A stronger numerical margin cannot pass this certificate.
    try:
        check(F('.07'),False)
    except ValueError as e:
        require(e.args[0][0]=='margin','expected margin failure')
    else:
        raise ValueError('adverse case')
