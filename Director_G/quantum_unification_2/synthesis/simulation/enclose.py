"""Enclose the common-input contrast and the two-setting gain threshold with Arb."""
from itertools import product
from flint import arb_series, arb, fmpq, ctx

# Order: transverse momentum squared, longitudinal kinetic momentum,
# mass, amplitude, conformal duration, half the change of scale factor.
# Thousandths of the fixed reference units. Signed counts are I minus C.
DOMAIN = ((50,150),(-100,100),(995,1005),(990,1010),(495,505),(195,205))
COEFF = (1,-6,15,-20,15,-6,1)
COUNT = ((22,24,24,8,12), (2,54,12,10,12))


def ensure(test, where):
    if not test:
        raise ArithmeticError(where)


def ball(c,r):
    y=arb(c,r)
    ensure(y.contains(c-r) and y.contains(c+r), "endpoints")
    return y


def piece(a,b,j,count):
    c = fmpq(2*count*a+(2*j+1)*(b-a),2000*count)
    r = fmpq(b-a,2000*count)
    return ball(c,r)


def stable(q, s, z, m, A, tau, d):
    h = q*A
    k = tau*arb.pi()
    mi, mf = m*(1-d), m*(1+d)
    t = s+z*z
    x = (s+(z+2*h)*(z+2*h)+mi**2).sqrt()
    y = (t+mf**2).sqrt()
    r = ((m*d)**2+h**2).sqrt()
    # c=x-2r, b=2r+x-y. Avoid cancellation across intervals.
    c = (t+4*z*h + m*m*(1-2*d-3*d*d))/(x+2*r)
    b = 2*r+x-y if q else t*(1/(x+mi)-1/(y+mf))
    def g(t):
        return 1-(-k*t).exp()
    return (-k*(y+c)).exp()*g(y-c)*g(b)/(g(2*x)*g(2*y))


def differentiated(q,v,i):
    y=list(v)
    y[i]=arb_series([y[i],1])
    p=stable(q,*y)
    ensure(p.prec==2 and p[1].is_finite(), "gradient")
    return p[1]


def gradient(q,*v):
    return [differentiated(q,v,i) for i in range(2,6)]


def aggregate(N):
    grids=[[piece(a,b,j,n) for j in range(n)] for (a,b),n in zip(DOMAIN,N,strict=True)]
    for parms in product(*grids[2:]):
        rows=[[arb(0)]*4 for j in range(5)]
        for s,z in product(*grids[:2]):
            for q in range(5):
                grad = gradient(q,s,z,*parms)
                for i in range(4):
                    rows[q][i]+=grad[i]
        yield [[sum(g*n for g,n in zip(row,weights,strict=True))/(N[0]*N[1])
                for row in zip(*rows,strict=True)] for weights in COUNT]


# Use the hyperbolic difference directly here. The exponential form above
# is better conditioned for whole-box first derivatives.
def series_factor(q,s,z,m,A,tau,d):
    k = tau*arb.pi()
    x = (s+(z+2*q*A)*(z+2*q*A)+m*m*(1-d)**2).sqrt()
    y = (s+z*z+m*m*(1+d)**2).sqrt()
    r = (m*m*d*d+(q*A)**2).sqrt()
    a,b = k*x,k*y
    return (((2*k*r).exp()+(-2*k*r).exp())-((a-b).exp()+(b-a).exp()))/(
        (a.exp()-(-a).exp())*(b.exp()-(-b).exp()))


def boole(t,h):
    # Points and weights for a panel of half-width h, weights sum to one.
    return [(arb(t+fmpq(i-2,2)*h), fmpq(n,90)) for i,n in enumerate((7,32,12,32,7))]


def radius6(q,s,z,params,ind):
    var=[s,z]
    var[ind]=arb_series([var[ind],1])
    p=series_factor(q,*var,*params)
    ensure(p.prec == 7, 'series degree')
    return p[6].abs_upper()


def corner(p,ns,nz):
    pars = [arb(fmpq(v,1000)) for v in p]
    mean = [arb(0) for _ in range(5)]
    hs,hz = fmpq(1,20*ns),fmpq(1,10*nz)
    factor = fmpq(1,7)+fmpq(15,90)
    for i in range(ns):
        s=fmpq(1,20)+(2*i+1)*hs
        for j in range(nz):
            z=fmpq(-1,10)+(2*j+1)*hz
            for q in range(5):
                y=sum(stable(q,u,v,*pars)*w*h
                      for u,w in boole(s,hs) for v,h in boole(z,hz))
                R=(ball(s,hs),ball(z,hz))
                errs=[h**6*radius6(q,*R,pars,k) for k,h in enumerate((hs,hz))]
                mean[q]+=y+arb(0,(factor*sum(errs)).abs_upper())
    return [sum(x*n for x,n in zip(mean,weights,strict=True))/(ns*nz) for weights in COUNT]


def contrast():
    def cell(i,j):
        states=[piece(*ab,n,m) for ab,n,m in zip(DOMAIN,(i,j,0,0,0,0),(5,10,1,1,1,1),strict=True)]
        return sum(c*stable(q,*states) for q,c in enumerate(COEFF,-3))
    tests=[cell(i,j) for i,j in product(range(5),range(10))]
    ensure(len(tests)==50 and all(4*x>5 and 100*x<231 for x in tests),"common contrast")
    print('50 common-input boxes with 5/4 < I-C < 231/100 at every point')


def signs():
    ctx.cap=2
    grid=10,20,2,2,2,2
    grads=list(aggregate(grid))
    ensure(len(grads)==16,"missing cell")
    # Marginal sign on the full bin for m,A,tau,d. The interval spans all
    # parameter values on the cell. The center of the ball has no special role.
    targets=(((-16,-11),(0,2),(-30,-23),(-4,-1)),
             ((-19,-14),(1,3),(-36,-29),(-4,0)))
    for j,row in enumerate(targets):
        for i,(lo,hi) in enumerate(row):
            ensure(all(lo<h[j][i]<hi for h in grads),"signs")
    print("Enclosures of integrated derivatives (m,A,tau,d)",targets)


def main():
    ctx.prec=128
    contrast()
    signs()
    ctx.cap=7
    # Integrated signs fix the extrema at these two corners.
    lo,li=corner([1005,990,505,205],8,8)
    hi,ui=corner([995,1010,495,195],8,8)
    base,alt=corner([1000,1000,500,200],8,8)
    for key,v,j in zip(("C min","C max","I min","I max","C nominal","I nominal"),
                       (lo,hi,li,ui,base,alt),
                       (706421186,750707964,876901543,931906942,728358882,904140135),strict=True):
        ensure(abs(10**8*v-j)<1,"bin mean "+key)
        print(key,v)
    ensure(0<lo<hi<li<ui,"order")
    g=(lo*li).sqrt()
    critical=(g-hi)/(g+hi)
    ensure(23638828<critical*10**9<23638831,"threshold")
    e=fmpq(1,50)
    ensure(9*hi*(1+e)<10*lo*(1-e) and 9*li*(1-e)>10*hi*(1+e),"fixed rule")
    print("Critical relative error",critical)
    print("At relative error 1/50 the ratio threshold 10/9 separates")


if __name__=="__main__":
    main()
