"""Independent dyadic enclosure check on the decisive field-off result.

Requires only Python integers and the standard library. No field solver,
Arb, numerical integration package or table of floating-point constants is
imported. The targets are the charged response ratio, the neutral constants
and the inequalities needed for the three-reading separation.

Represent [a,b] by integers lo<=hi in units of 2^-112. Bound sqrt by isqrt.
For N=2^52 and |x|<N, bracket exp(x) by (1+x/N)^N and (1-x/N)^(-N).
Use monotone dyadic squaring. The derivative code operates on the exact
functions. The directed rounding enters only in the enclosing intervals.
"""
from itertools import product
from math import isqrt

BITS = 112
D = 1 << BITS


def check(ok, why):
    if not ok:
        raise ArithmeticError(why)


class I:
    __slots__ = ("l","h")

    def __init__(self, l, h):
        if type(l) is not int or type(h) is not int or l>h:
            raise ValueError("invalid interval")
        self.l = l
        self.h = h

    def __add__(self, b):
        if type(b) is int:
            return I(self.l+b*D, self.h+b*D)
        if type(b) is I:
            return I(self.l+b.l, self.h+b.h)
        return NotImplemented

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if type(b) is int:
            return I(self.l*b, self.h*b) if b>=0 else I(self.h*b,self.l*b)
        if type(b) is not I:
            return NotImplemented
        v=(self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return I(min(v)>>BITS, -((-max(v))>>BITS))

    __rmul__ = __mul__

    def inv(self):
        if self.l<=0:
            raise ArithmeticError("nonpositive divisor")
        return I(D*D//self.h, -((-D*D)//self.l))

    def __truediv__(self,b):
        if type(b) is int and b>0:
            return I(self.l//b, -((-self.h)//b))
        if type(b) is I:
            return self*b.inv()
        return NotImplemented

    def __rtruediv__(self,b):
        return self.inv()*b

    def sqroot(self):
        if self.l < 0:
            raise ArithmeticError("negative root")
        return I(isqrt(self.l*D), isqrt(self.h*D)+1)

    def exp(self):
        n=52
        N=1<<n
        if self.l<=-D*N or self.h>=D*N:
            raise ArithmeticError("outside exponential bound")
        x = D+(self.l>>n)
        y = -((-D*D*N)//(D*N-self.h))
        for _ in range(n):
            x = (x*x)>>BITS
            y = -((-y*y)>>BITS)
        return I(x,y)

    def size(self):
        return max(abs(self.l),abs(self.h))

    def decimals(self,places=10):
        return self.l*10**places//D, -((-self.h*10**places)//D)



def frac(a,b=1):
    check(b>0, "denominator")
    return I(a*D//b, -((-a*D)//b))


def cells(a,b,n,den=1000):
    check(a<b and den>0 and n>0,"bad cell array")
    def edge(i):
        return frac(a*(n-i)+b*i,n*den)
    return [I(edge(j).l,edge(j+1).h) for j in range(n)]


def atan_inv(i):
    # Odd and even partial sums for alternating arctan(1/i).
    check(i>1,"argument")
    v = sum(frac((-1)**j,(2*j+1)*i**(2*j+1)) for j in range(30))
    return I(v.l,(v+frac(1,61*i**61)).h)


# Machin identity: tan(4 arctan(1/5) - arctan(1/239)) = 1.
PI = 16*atan_inv(5)-4*atan_inv(239)
ZERO,ONE = frac(0), frac(1)


class Jet:
    """First partial derivatives in m, A, tau, d."""
    __slots__=("v","g")

    def __init__(self,v,g):
        self.v = v
        self.g = g

    def __add__(self,b):
        if type(b) is Jet:
            return Jet(self.v+b.v,tuple(a+c for a,c in zip(self.g,b.g,strict=True)))
        return Jet(self.v+b,self.g)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v,tuple(-t for t in self.g))

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if type(b) is not Jet:
            return Jet(self.v*b,tuple(a*b for a in self.g))
        return Jet(self.v*b.v,tuple(b.v*a+self.v*c for a,c in zip(self.g,b.g,strict=True)))

    __rmul__ = __mul__

    def __truediv__(self,b):
        if type(b) is not Jet:
            return Jet(self.v/b,tuple(a/b for a in self.g))
        ratio=self.v/b.v
        return Jet(ratio,tuple((a-ratio*c)/b.v for a,c in zip(self.g,b.g,strict=True)))

    def __rtruediv__(self,b):
        return Jet(b,(ZERO,)*4)/self

    def sqroot(self):
        s = self.v.sqroot()
        return Jet(s,tuple(a/(2*s) for a in self.g))

    def exp(self):
        s = self.v.exp()
        return Jet(s,tuple(a*s for a in self.g))


def variables(box):
    return [Jet(v,tuple(ONE if j==k else ZERO for j in range(4)))
            for k,v in enumerate(box)]


def configurations(region):
    bounds = ((50,150),(-100,100),(995,1005),(990,1010),(495,505),(195,205))
    g = [cells(a,b,n) for (a,b),n in zip(bounds,region,strict=True)]
    return tuple(product(*g[:2])), tuple(product(*g[2:]))



def squared(x):
    return x*x


def response_log(s,z,setting,t,full,*,physical=False):
    m,A,k,d = setting
    if physical:
        factor = (1+d)*5/6
        s,z = s*factor*factor,z*factor
    # k is pi*tau, with its gradient. t is an interval for 1/q.
    Z = s+z*z
    M = m*(1+d)
    y = (Z+M*M).sqroot()
    qx = 2*A+t*z
    X = (squared(qx) + t*t*(s+squared(m*(1-d)))).sqroot()
    R = (A*A+squared(t*m*d)).sqroot()
    if physical:
        C = z+t*((s+squared(m*(1-d)))/(X+qx)-2*squared(m*d)/(R+A))
    else:
        C = (4*z*A + t*(Z+m*m*((1+d)*(1-3*d))))/(X+2*R)

    def parts(b):
        # logarithmic derivative of 1-exp(-b)
        v = 1-(-b).exp()
        return [a/v.v for a in v.g]
    p = [a+b-c for a,b,c in zip((-(k*(y+C))).g,parts(k*(y-C)),parts(2*k*y),strict=True)]
    if full:
        check(t.l==t.h==D,"unit charge")
        p = [a+b-c for a,b,c in zip(p,parts(k*(X+2*R-y)),parts(2*k*X),strict=True)]
    return sum(a.size() for a in p)+p[1].size()


def largest(region, ts, full):
    grid, settings = configurations(region)
    peak = 0
    for box in settings:
        pack = variables(box)
        pack[2] = PI*pack[2]
        for s,z in grid:
            for t in ts:
                peak = max(peak, response_log(s,z,pack,t,full))
    return peak



def charge_check():
    # For positive charge q, first handle 1. For q>=2 the last
    # quotient is omitted in response_log and restored here.
    unit = largest((9,16,3,3,3,3),[ONE],True)
    rest = largest((5,10,1,1,1,1),cells(0,500,24),False)
    check(max(unit,rest)*1000 < 7022*D,"log bound")
    top = (I(unit,unit)/100).exp()
    lowk = PI*frac(495,1000)
    # 2x >= 7.7, 2r+x-y >= 6.5 for q>=2 throughout the box.
    check(4*990-100 >= 3850 and 2*1980+3850-1300 >= 6500,"lower exponents")
    check((frac(16,100)+squared(frac(1005,1000)*frac(1205,1000))
           -squared(frac(13,10))).h<0, "upper y")
    tail = (I(rest,rest)/100).exp()/(
          (1-(-lowk*frac(77,10)).exp())*(1-(-lowk*frac(65,10)).exp()))
    check(max(tail.h,top.h)*1000 < 1073*D, "charged ratio")
    print("Ratio upper endpoints in units 1e-8:",top.decimals(8)[1],
          tail.decimals(8)[1],flush=True)


def sample(s,z,q,m,A,tau,d,*,physical=False):
    if physical:
        factor = (1+d)*5/6
        s,z = s*factor*factor,z*factor
    k = tau*PI
    V = s + squared(m*(1-d))
    Y = s + z*z
    y = (Y+squared(m*(1+d))).sqroot()
    if q==0:
        x = (V+z*z).sqroot()
        c = x-2*m*d
        b = Y*(2*m*d+4*m*m*d/(y+x))/((x+m*(1-d))*(y+m*(1+d)))
    else:
        h = q*A
        w = z+2*h
        x = (V+w*w).sqroot()
        r = (squared(m*d)+h*h).sqroot()
        c = z + V/(x+w)-2*squared(m*d)/(r+h)
        b = x+2*r-y
    def g(v):
        return 1-(-(k*v)).exp()
    return (-(k*(y+c))).exp()*g(y-c)*g(b)/(g(2*x)*g(2*y))


# Derived independently from the two block characters. Negative and
# positive q have the same integrals in this symmetric bin.
W_C = (22,24,24,8,12)
W_I = (2,54,12,10,12)


def summed(means,w):
    return sum(y*n for y,n in zip(means,w,strict=True))


def signs(region,*,physical=False):
    grid, settings = configurations(region)
    for box in settings:
        pars = variables(box)
        c = [sum(sample(s,z,q,*pars,physical=physical) for s,z in grid) for q in range(5)]
        # Independent mass shifts of individual components are allowed.
        # For a minimum move every term to m_max first. For a maximum
        # move every term to m_min. Only then need the weighted signs.
        check(all(item.g[0].h<0 for item in c),"individual mass")
        out = [c[0],summed(c,W_C),summed(c,W_I)]
        for item,sign in zip(out,[(-1,0,-1,1),(-1,1,-1,-1),(-1,1,-1,-1)],strict=True):
            for g,sn in zip(item.g,sign,strict=True):
                if sn:
                    check((g*sn).l>0,"derivative sign")
                else:
                    check(g.l==g.h==0,"neutral A")
    print("Integrated derivatives using",len(grid),"bin cells and",len(settings),
          "parameter boxes",flush=True)



class Series:
    """Univariate Taylor coefficient enclosures through degree four.

    Multiplication uses convolution. The recurrences for q=a/b, s=sqrt(a),
    e=exp(a) come from qb=a, s*s=a and e'=a'e respectively.
    """
    __slots__ = ("c",)

    def __init__(self,c):
        self.c = tuple(c)
        check(len(self.c)==5 and all(type(x) is I for x in self.c),"order")

    @classmethod
    def constant(cls,v):
        if type(v) is int:
            v = frac(v)
        return cls((v,ZERO,ZERO,ZERO,ZERO))

    @classmethod
    def axis(cls,v):
        return cls((v,ONE,ZERO,ZERO,ZERO))

    def __add__(self,b):
        if type(b) is not Series:
            return Series((self.c[0]+b,)+self.c[1:])
        return Series(x+y for x,y in zip(self.c,b.c,strict=True))

    __radd__=__add__

    def __neg__(self):
        return Series(-x for x in self.c)

    def __sub__(self,b):
        return self+(-b)

    def __rsub__(self,b):
        return -self+b

    def __mul__(self,b):
        if type(b) is not Series:
            return Series(x*b for x in self.c)
        return Series(sum(self.c[i]*b.c[j-i] for i in range(j+1)) for j in range(5))

    __rmul__=__mul__

    def __truediv__(self,b):
        if type(b) is not Series:
            return Series(x/b for x in self.c)
        q = []
        for j,x in enumerate(self.c):
            q.append((x-sum(q[i]*b.c[j-i] for i in range(j)))/b.c[0])
        return Series(q)

    def __rtruediv__(self,b):
        return Series.constant(b)/self

    def sqroot(self):
        s = [self.c[0].sqroot()]
        for j in range(1,5):
            s.append((self.c[j]-sum(s[i]*s[j-i] for i in range(1,j)))/(2*s[0]))
        return Series(s)

    def exp(self):
        e = [self.c[0].exp()]
        for j in range(1,5):
            e.append(sum((self.c[i]*i)*e[j-i] for i in range(1,j+1))/j)
        return Series(e)


def panels(a,b,n):
    h = frac(b-a,2*n*1000)
    Q = h*frac(1,3).sqroot()
    for i,v in enumerate(cells(a,b,n)):
        center = frac(a,1000)+(2*i+1)*h
        yield v,(center-Q,center+Q),squared(squared(h))


def integrate(p,ns,nz,howmany=5,*,physical=False):
    # Both the continuous mean and the Gauss rule are positive normalized
    # functionals. The degree-4 Taylor errors for each coordinate are
    # at most (1/5 + 1/9) * half_width^4 * sup |fourth coefficient|.
    params = tuple(frac(v,1000) for v in p)
    total=[ZERO]*howmany
    for (s,X,H),(z,Y,K) in product(panels(50,150,ns),panels(-100,100,nz)):
        for q in range(howmany):
            mean = sum(sample(a,b,q,*params,physical=physical) for a,b in product(X,Y))/4
            def fourth(x,y):
                e = sample(x,y,q,*params,physical=physical).c[4].size()
                return I(-e,e)
            bound = H*fourth(Series.axis(s),z)+K*fourth(s,Series.axis(z))
            total[q] += mean + frac(14,45)*bound
    return [x/(ns*nz) for x in total]


def main():
    charge_check()
    signs((10,20,1,1,1,1))
    low = summed(integrate((1005,990,505,205),7,7),W_I)
    high = summed(integrate((995,1010,495,195),7,7),W_C)
    minimum = integrate((1005,990,505,195),7,7,1)[0]
    maximum = integrate((995,1010,495,205),7,7,1)[0]
    print("In units 1e-10",flush=True)
    for k,v in zip(("I min","C max","neutral min","neutral max"),
                   (low,high,minimum,maximum),strict=True):
        print(k,v.decimals())
    check(sum(W_C)==sum(W_I)==90,"components")
    check(low.l*10000 > D*87690 and high.h*10000 < D*75071, "on")
    check(minimum.l>0 and maximum.h*1000 < minimum.l*1184, "neutral ratio")
    check(maximum.h*90*10000 < D*1567, "off")
    e = frac(98,100)*low - frac(51,49)*frac(102,100)*(
        frac(1073,1000)*high + frac(111,1000)*90*maximum)
    check(e.l*1000 > D*23,"margin")
    print("Lower endpoint of worst case excess in units 1e-8",e.decimals(8)[0])


if __name__=="__main__":
    main()
