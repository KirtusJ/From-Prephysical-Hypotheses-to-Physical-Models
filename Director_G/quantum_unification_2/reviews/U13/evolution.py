"""U13. Conditional high-scale matching diagnostics. Couplings in MS bar
below the scalar step, DR bar above it. The independent time variable is
ln(Q/Q0)/(8*pi**2). See report.md for domains, missing terms and sources.
"""
from functools import lru_cache
from itertools import product
from math import ceil, log, pi, sqrt, exp

LOOP=1/(16*pi*pi)
HIGH=2.2e16
CASES=(1e5,1.5e5,3.5e5,1e6,3e6,1e7)


def need(ok,why):
    if not ok:
        raise RuntimeError(why)


def weak(mt=172.69,as5=.118,mh=125.1):
    """Alam and Martin, Eqs. (1.3)-(1.16), (3.1)-(3.12).
    Inputs other than the three shown are fixed at their reference values.
    """
    t=mt-172.5
    h=10*(mh-125.25)
    s=1000*(as5-.1179)
    g3=1.1525136966*(1+.0037875*s-3.98e-5*t-1.07e-5*s*s+2.5e-8*h)
    g2=.64683244428*(1+5.735e-5*t-5.97e-6*s-8.5e-7*h+1.9e-7*t*t-7.8e-8*t*s)
    gy=.35885152738*(1-2.609e-5*t+3.29e-6*s+2.6e-7*h)
    yt=.92377763013*(1+.006352*t-.000776*s-2.36e-6*h+8.9e-7*t*t-1.23e-6*s*s)
    l=.12353343830*(1+.0016823*h-.0001488*t-2.2e-7*s+1.528e-5*t*t
            -4.02e-6*t*s+7e-7*h*h-6.1e-7*h*t+3e-7*s*s+6.4e-8*h*s
            +1.9e-7*t**3-7.6e-8*t*t*s)
    return (5*gy*gy/3,g2*g2,g3*g3,yt*yt,l)


def sm3(x,y,z,h,l):
    """Pure SM third-loop increments. Buttazzo et al., App. B.
    x,y,z = g1^2,g2^2,g3^2, h = h_t^2. Other Yukawas set to zero.
    """
    p1=(h*(189*h/16-29*z/5-471*y/32-2827*x/800)+l*(-9*l/5+9*y/10+27*x/50)
        +297*z*z/5+789*y*y/64-388613*x*x/24000-3*y*z/5-137*x*z/75+123*x*y/160)
    p2=(h*(147*h/16-7*z-729*y/32-593*x/160)+l*(-3*l+3*y/2+3*x/10)
        +81*z*z+324953*y*y/1728-5597*x*x/1600+39*y*z-x*z/5+873*x*y/160)
    p3=(h*(15*h-40*z-93*y/8-101*x/40)+65*z*z/2+109*y*y/8-523*x*x/120
        +21*z*y+77*z*x/15-3*x*y/40)
    pt=(h*h*(58.6028*h+198*l-157*z-1593*y/16-2437*x/80)
        +l*h*(15*l/4+16*z-135*y/2-127*x/10)
        +h*(363.764*z*z+16.990*y*y-24.422*x*x+48.370*z*y+18.074*z*x+34.829*x*y)
        +l*l*(-36*l+45*y+9*x)+l*(-171*y*y/16-1089*x*x/400+117*x*y/40)
        -619.35*z**3+169.829*y**3+16.099*x**3+73.654*z*z*y-15.096*z*z*x
        -21.072*z*y*y-22.319*z*x*x-321*z*x*y/20-4.743*y*y*x-4.442*y*x*x)
    pl=(l**3*(6011.35*l+873*h-387.452*y-77.490*x)
        +l*l*h*(1768.26*h+160.77*z-359.539*y-63.869*x)
        -l*l*(790.28*y*y+185.532*x*x+316.64*y*x)
        -l*h*h*(223.382*h+662.866*z+5.470*y+21.015*x)
        +l*h*(356.968*z*z-319.664*y*y-74.8599*x*x+15.1443*z*y+17.454*z*x+5.615*y*x)
        +l*y*y*(-57.144*z+865.483*y+79.638*x)+l*x*x*(-8.381*z+61.753*y+28.168*x)
        +h**3*(-243.149*h+250.494*z+74.138*y+33.930*x)
        +h*h*(-50.201*z*z+15.884*y*y+15.948*x*x+13.349*z*y+17.570*z*x-70.356*y*x)
        +h*z*(16.464*y*y+1.016*x*x+11.386*y*x)+h*y*y*(62.500*y+13.041*x)
        +h*x*x*(10.627*y+11.117*x)+z*(7.536*y**3+.663*x**3+1.507*y*y*x+1.105*y*x*x)
        -114.091*y**4-1.508*x**4-37.889*y**3*x+6.500*y*y*x*x-1.543*y*x**3)
    return p1,p2,p3,pt,pl


def rates(v,wino,gluino,loops,adjoint):
    x,y,z,h,l=v
    a,b,c=4.1,-19/6+4*wino/3,-7+2*gluino
    t=4.5*h-8*z-9*y/4-17*x/20
    f=l*(12*l+6*h-9*y/2-9*x/10)-3*h*h+9*y*y/16+27*x*x/400+9*y*x/40
    if loops>=2:
        w=wino*adjoint
        g=gluino*adjoint
        a+=LOOP*(44*z/5+27*y/10+199*x/50-17*h/10)
        b+=LOOP*(12*z+(35/6+64*w/3)*y+9*x/10-3*h/2)
        c+=LOOP*((-26+48*g)*z+9*y/2+11*x/10-2*h)
        t+=LOOP*(h*(-12*h-12*l+36*z+225*y/16+393*x/80)+6*l*l
                +(-108+40*g/3)*z*z+(-23/4+w)*y*y+1187*x*x/600+9*z*y+19*z*x/15-9*x*y/20)
        f+=LOOP*(l*l*(-156*l-72*h+54*y+54*x/5)+l*h*(-1.5*h+40*z+45*y/4+17*x/4)
                +l*((-73/16+5*w)*y*y+1887*x*x/400+117*x*y/40)
                +h*h*(15*h-16*z-4*x/5)+h*(-9*y*y/8-171*x*x/200+63*y*x/20)
                +(305/32-2*w)*y**3-3411*x**3/4000-(289/160+2*w/5)*y*y*x-1677*y*x*x/800)
    if loops>=3:
        da,db,dc,dt,df=sm3(x,y,z,h,l)
        a+=LOOP**2*da
        b+=LOOP**2*db
        c+=LOOP**2*dc
        t+=LOOP**2*dt
        f+=LOOP**2*df
    return a,b,c,t,f


def lower(v,wino,gluino,loops,adjoint):
    x,y,z,h,_=v
    a,b,c,t,f=rates(v,wino,gluino,loops,adjoint)
    return x*x*a,y*y*b,z*z*c,h*t,f


def upper(v,loops=2):
    x,y,z,h=v
    a,b,c=33/5,1,-3
    t=6*h-13*x/15-3*y-16*z/3
    if loops>=2:
        a+=LOOP*(199*x/25+27*y/5+88*z/5-26*h/5)
        b+=LOOP*(9*x/5+25*y+24*z-6*h)
        c+=LOOP*(11*x/5+9*y+14*z-4*h)
        t+=LOOP*(h*(-22*h+16*z+6*y+6*x/5)-16*z*z/9+8*z*y+136*z*x/45
                 +15*y*y/2+y*x+2743*x*x/450)
    return x*x*a,y*y*b,z*z*c,h*t


def evolve(v,span,rhs,steps):
    a=span/steps
    def add(y,k,f):
        return tuple(z+f*d for z,d in zip(y,k))
    for _ in range(steps):
        k1=rhs(v)
        k2=rhs(add(v,k1,a/2))
        k3=rhs(add(v,k2,a/2))
        k4=rhs(add(v,k3,a))
        v=tuple(q+a*(b+2*c+2*d+e)/6 for q,b,c,d,e in zip(v,k1,k2,k3,k4))
    return v


@lru_cache(None)
def eft(M,mt=172.69,as5=.118,mh=125.1,w=.0028,g=.026,loops=3,adjoint=True,steps=24):
    """Step the wino and gluino at w*M and g*M with continuous matching."""
    v=weak(mt,as5,mh)
    need(200<=w*M<=g*M<=M,"threshold order")
    for a,b,p,q in [(200,w*M,0,0),(w*M,g*M,1,0),(g*M,M,1,1)]:
        if b>a:
            v=evolve(v,2*LOOP*log(b/a),lambda u:lower(u,p,q,loops,adjoint),steps)
    return v


def ew(v,t,mu,bino,wino):
    """Eq. (11), numerator in the twice-quartic convention.
    The light limit removes power corrections. The finite check uses
    nondegenerate real input masses away from loop function poles.
    """
    x,y,z,h,l=v
    b=3*x/5
    r=bino/mu
    s=wino/mu
    p=(t/(1+t*t))**2
    D=((1-t*t)/(1+t*t))**2
    L=(b+y)*D/4
    beta=2*L*(b+3*y)-b*b-(5-8*p)*y*y-2*b*y
    slope=beta/2-D*(b*b+y*y)/6
    if not r and not s:
        return slope*log(mu*mu)-2*p*(b*b+3*y*y+2*b*y)-L*(b+3*y)/2
    need(0<r<.25 and 0<s<.25 and abs(r-s)>1e-6,"finite electroweakino ratios")
    R,S=r*r,s*s
    def fn(H,d,A,B):
        return 2*(A+H*log(H)*B/(H-1))/(d*(H-1)**2)
    f1=fn(R,7,3*(R+3)*R,3*(R-5)*R)
    f2=fn(S,9,(S+11)*S,(5*S-17)*S)
    f3=fn(R,3,R*R+9*R+2,R*R-7*R-6)
    f4=fn(S,7,5*S*S+25*S+6,S*S-19*S-18)
    def mixed(q,fun):
        return q/((R-1)*(S-1))+(fun(r)*log(R)/(R-1)**2-fun(s)*log(S)/(S-1)**2)/(r-s)
    F5=mixed(1+(r+s)**2-R*S,lambda a:a**3*(a*a+1))
    F6=mixed(R+S+r*s-R*S,lambda a:a**5)
    F7=mixed(1+r*s,lambda a:a**3)
    F8=mixed(r+s,lambda a:a**4)
    return (slope*log(mu*mu)-(7*f1*b*b/12+9*f2*y*y/4)*(1-2*p)
        -(1.5*f3*b*b+3.5*f4*y*y)*p
        -b*y*(2*F5*p+F6*(1-2*p)+2*F7*p+4*F8*sqrt(p))
        +2*sqrt(p)*(f(r)*b*(L-2*b)/3+f(s)*y*(L-2*y))
        +L*(gfun(r)*b/3+gfun(s)*y))


def f(r):
    x=r*r
    return 3*r*(1-x*x+2*x*log(x))/(1-x)**3 if r else 0


def gfun(r):
    x=r*r
    return -1.5*(x*x-6*x+1)/(x-1)**2+(3*x*x*(x-3)*log(x)/(x-1)**3 if x else 0)


def quartic(v,t,mu=1.,ma=1.,at=0.,bino=0.,wino=0.,order=2):
    """Equal soft sfermion masses in DR at Q=M. Dimensionful input ratios to M."""
    x,y,z,h,_=v
    b=3*x/5
    G=y+b
    c=(1-t*t)/(1+t*t)
    tree=G*c*c/8
    if not order:
        return tree
    X=(at-mu/t)**2
    c4=2*c*c-1
    c8=2*c4*c4-1
    conv=-.09*x*x-.3*x*y-(.75-c*c/6)*y*y
    heavy=((261*x*x+630*x*y+1325*y*y-4*c4*(9*x*x+90*x*y+175*y*y)
            -9*c8*(3*x+5*y)**2)*log(ma*ma)/4800-3*G*G*(1-c4*c4)/16)
    stops=6*h*h*X*(1-X/12)+h*X*G*(3*c-c*c)/4
    ewino=ew(v,t,mu,bino,wino)
    qcd=-4*LOOP**2*z*h*h*(3-2*X+X**2/6) if order>=2 else 0
    return tree+LOOP*(conv+heavy+stops+ewino)/2+qcd


def match_top(v,t,mu=1.,ma=1.,at=0.,bino=0.,wino=0.,gluino=0.):
    """Eqs. (19)-(25), subtracting active gaugino gauge logs."""
    x,y,z,h,_=v
    b=3*x/5
    lm,la=log(mu*mu),log(ma*ma)
    X=at-mu/t
    u=1/mu**2
    def f6(p):
        if p==1:
            return 0
        return (p-3)/(4*(1-p))+p*(p-2)*log(p)/(2*(1-p)**2)
    def a(p):
        return 1 if p==1 else (p*log(p)/(p-1) if p else 0)
    def f8(r):
        p=r*r
        return -2+2*(u*a(u)-p*a(p))/(u-p)
    def f9(r):
        p=r*r
        return 2*(a(u)-a(p))/(u-p)
    def F(m):
        return f6(1/m**2)+log(abs(m)) if m else -.25
    def J(m):
        if not m:
            return 0
        p=1/m**2
        return 2*X*(p-1-log(p))/(m*(p-1)**2)
    r=bino/mu
    s=wino/mu
    ct=1/t
    reg=x/120+3*y/8-4*z/3
    heavy=(-4*z*(2*F(gluino)-J(gluino))/3
           -y*(.75*F(wino)-1.5*lm-.75*f8(s)-.75*s*ct*f9(s))
           -b*(17*F(bino)/36-.5*lm-.25*f8(r)-J(bino)/9-r*ct*f9(r)/4)
           -h*((.75*lm+1.5*f6(u))*(1+ct*ct)+.375*ct*ct*(2*la-1)-X*X/4))
    ewino=(-t/(1+t*t)*(b*f(r)/6+y*f(s)/2)
           -b*(gfun(r)+3*lm)/12-y*(gfun(s)+3*lm)/4)
    return (x*(1+LOOP*b*(-lm/3-la/12))**2,
            y*(1+LOOP*y*(1/3-lm/3-la/12))**2,
            z*(1+LOOP*z/2)**2,
            h*(1+LOOP*(reg+heavy+ewino))**2)


def solve(v,lo=1.,hi=20.,**pars):
    """A bracketed fit for given effective quartic, with no monotonicity assumed."""
    def fun(t):
        return quartic(v,t,**pars)-v[4]
    a,b=fun(lo),fun(hi)
    need(a*b<0,"no bracket")
    for _ in range(51):
        md=(lo+hi)/2
        if a*fun(md)<=0:
            hi=md
        else:
            lo=md
    return (hi+lo)/2


def top_at(M,v,t,loops=2,end=HIGH,steps=128,**pars):
    x,y,z,h=match_top(v,t,**pars)
    return evolve((x,y,z,h*(1+t**-2)),2*LOOP*log(end/M),
                  lambda u:upper(u,loops),steps)


def one_loop_z(M,x,y,z,end=HIGH,steps=128):
    """Inverse initial y_t squared for the endpoint cut and the pole."""
    T=2*LOOP*log(end/M)
    def e(r):
        return ((1-6.6*x*r)**(13/99)*(1-y*r)**3*(1+3*z*r)**(-16/9))
    p=2*T/steps*sum(e(i*T/steps)*(1 if i in (0,steps) else 2+2*(i%2))
                    for i in range(steps+1))
    return p+e(T)/(4*pi),p
