"""U22. Coupled SQUT-1 diagnostic only. All arguments of solve() are public.
Energies are in GeV. Return data include both mass ratios and signed masses.
Uses only the Python standard library. See report.md for the physical prior.
"""
from math import log, log1p, sinh, cosh, exp, pi, sqrt, isfinite

LOOP = 1/(16*pi*pi)
INPUT = 2.435e18/sqrt(103)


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
    need(0<abs(r)<.25 and 0<abs(s)<.25 and abs(r-s)>1e-6,"finite electroweakino ratios")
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


def stop_functions(p):
    """Bagnaschi et al. (69), p=log(mQ3/mU3). Return also p*coth(p)."""
    if abs(p)<.004:
        r=p*p
        first=1-r/6+7*r*r/360-31*r**3/15120
        a=1+r/3-r*r/45+2*r**3/945
        second=1-2*r/5+2*r*r/21-4*r**3/225
        xy=p*(1/3-7*r/90+31*r*r/2520)
        fifth=1-3*r/10+17*r*r/280
    else:
        sh,ch=sinh(p),cosh(p)
        first=p/sh
        a=first*ch
        second=3*(a-1)/(sh*sh)
        xy=(a-1)/sh
        fifth=1.5*(ch-first)/(sh*sh)
    return (first,second,first+5*xy/3,first-xy,fifth,a)


def scalar_logs(sf):
    return tuple(sum(log(x) for x in row) for row in sf)


def quartic(v,t,sf,mu,ma,binom=0.,winom=0.,qcd=True,at=0.):
    """Return additive terms, V contains lambda*(H^dag H)^2.
    Entries of sf are squared masses. All mass inputs in units of match scale.
    """
    x,y,z,h,_=v
    b=3*x/5
    G=b+y
    c=(1-t*t)/(1+t*t)
    tree=G*c*c/8
    c4=2*c*c-1
    c8=2*c4*c4-1
    scheme=-.09*x*x-.3*x*y-(.75-c*c/6)*y*y
    heavy=((261*x*x+630*x*y+1325*y*y-4*c4*(9*x*x+90*x*y+175*y*y)
            -9*c8*(3*x+5*y)**2)*log(ma*ma)/4800-3*G*G*(1-c4*c4)/16)
    q2,u2=sf[0][2],sf[1][2]
    lq,lu=log(q2),log(u2)
    q,u,d,l,e=scalar_logs(sf)
    scal=(3*h*((h+.5*(y-x/5)*c)*lq+(h+2*x*c/5)*lu)
          +c*c/300*(x*x*(3*q+24*u+6*d+9*l+18*e)+25*y*y*(3*q+l)))
    mix=(at-mu/t)**2/sqrt(q2*u2)
    p=(lq-lu)/2
    A=(lq+lu)/2
    f1,f2,f3,f4,f5,a=stop_functions(p)
    stops=(6*h*h*mix*(f1-mix*f2/12)
           +h*mix*c*(3*(b*f3+y*f4)-c*G*f5)/4)
    ewino=ew(v,t,mu,binom,winom)
    # Eq. (34) in symmetric form. Leading term for a light gluino.
    k0=3+2*p*p+6*A*A-4*A
    k1=f1*(6*(2*A-1)+4*a)
    k2=f2*(2.5-2*a-3*A)/3
    strong=-4*LOOP**2*z*h*h*(k0+mix*k1+mix*mix*k2) if qcd else 0.
    return (tree,*(LOOP*x/2 for x in (scheme,heavy,scal,stops,ewino)),strong)


def match_gauge(v,sf,mu,ma):
    q,u,d,l,e=scalar_logs(sf)
    H=log(mu*mu)/3+log(ma*ma)/12
    delta=(3/5*(-H-(l+2*e)/12-(q+8*u+2*d)/36),
           1/3-H-(3*q+l)/12,.5-(2*q+u+d)/12)
    # Inverse form at this order, excluding active adjoint running logs.
    return tuple(1/(1/x-2*LOOP*a) for x,a in zip(v,delta))


def f6(p):
    """The argument is the square of the argument of tilde F6."""
    d=p-1
    if abs(d)<.0002:
        return .5*(log1p(d)+d*(-1/3+d*(1/4+d*(-1/5+d/6))))
    return (p-3)/(4*(1-p))+p*(p-2)*log(p)/(2*(1-p)**2)


def a0(p):
    return 1. if p==1 else (p*log(p)/(p-1) if p else 0.)


def f89(p,q):
    """tilde F8 and F9, with squared arguments."""
    if abs(p-q) < 1e-7*max(p,q):
        x=(p+q)/2
        d=x-1
        der=.5-d/3+d*d/4-d**3/5 if abs(d)<1e-4 else (d-log(x))/d**2
        return -2+2*(a0(x)+x*der),2*der
    return (-2+2*(p*a0(p)-q*a0(q))/(p-q),2*(a0(p)-a0(q))/(p-q))


def top_terms(v,t,sf,mu,ma,binom=0.,winom=0.,gluim=0.,at=0.):
    """Eqs. (22)-(25), signed masses in match-scale units."""
    x,y,z,h,_=v
    b=3*x/5
    q,u=sf[0][2],sf[1][2]
    ft=at-mu/t
    lm,la=log(mu*mu),log(ma*ma)
    r=binom/mu
    s=winom/mu
    qr,ur,qs=f89(q/mu**2,r*r),f89(u/mu**2,r*r),f89(q/mu**2,s*s)
    def F(m,p):
        return f6(p/m**2)+log(abs(m)) if m else log(p)/2-.25
    def J(m):
        return ft/m*f89(q/m**2,u/m**2)[1] if m else 0.
    reg=x/120+3*y/8-4*z/3
    heavy=(-4*z*(F(gluim,q)+F(gluim,u)-J(gluim))/3
           -y*(.75*F(winom,q)-1.5*lm-.75*qs[0]-.75*s/t*qs[1])
           -b*(F(binom,q)/36+4*F(binom,u)/9-.5*lm+qr[0]/12-ur[0]/3-J(binom)/9
               +r/t*(qr[1]/12-ur[1]/3))
           -h*((.75*lm+f6(q/mu**2)+.5*f6(u/mu**2))*(1+1/t**2)
               +.375/t**2*(2*la-1)-ft*ft/sqrt(q*u)/4*stop_functions(.5*log(q/u))[4]))
    ewino=(-t/(1+t*t)*(b*f(r)/6+y*f(s)/2)
           -b*(gfun(r)+3*lm)/12-y*(gfun(s)+3*lm)/4)
    return (LOOP*reg,LOOP*heavy,LOOP*ewino)


def Lratio(t,mu,ma):
    """Heavy-Higgsino correction in units of m, signed contraction convention."""
    d=(mu/ma)**2-1
    return mu*(2*t/(1+t*t))*(log1p(d)/d if d else 1.)


def below(v0, W, G, M, n, loops, adjoint):
    """Run EFT including signed running masses by accumulated positive exponents."""
    need(200<W<G<M, "outside 200 < |M2| < |M3| < matching hierarchy")
    v=(*v0,0.,0.)
    for a,b,w,g in ((200.,W,0,0),(W,G,1,0),(G,M,1,1)):
        def rhs(p):
            return (*lower(p[:5],w,g,loops,adjoint),6*w*p[1],9*g*p[2])
        v=evolve(v,2*LOOP*log(b/a),rhs,n)
    return v[:5],exp(v[5]),exp(v[6])


def middle(v0,M,X,n,loops):
    """Top-only MSSM from M to X. Last three entries track log E, F and R."""
    def rhs(v):
        x,y,z,h=v[:4]
        return (*upper(v[:4],loops),-6*h,-6.6*x,(.6*x+3*y-3*h)/2)
    v=evolve((*v0,0.,0.,0.),2*LOOP*log(X/M),rhs,2*n)
    return v[:4],*(exp(a) for a in v[4:])


def unif(v):
    """Dimensionless super-GUT leg. Time here is ln(Q/Q0)/(16*pi^2)."""
    G,Y,P,J=v[:4]
    need(max(G,Y,P,J)<4*pi and min(G,Y,P,J)>0, "high coupling outside comparison")
    aH=3*Y+48*(P-G)/5
    aS=P+21*J/5-10*G
    return (-6*G*G,2*Y*(9*Y+24*P/5-96*G/5),2*P*(aH+aS),6*J*aS)


def unif_soft(v, radiative):
    """Leading universal-mediation equations or their one-loop soft extension."""
    G,Y,P,J,U,D,S,T,T12,F,At,Ah,As,Bs=v[:14]
    mg=-3*LOOP*G if radiative else 0.
    r=G*mg
    r2=r*mg
    t=6*Y*(U+2*T+At*At)
    a=P*(U+D+S+Ah*Ah)
    h=48*a/5
    g10=-144*r2/5
    g5=-96*r2/5
    return (*unif(v),t+h+g5,h+g5,42*J*(3*S+As*As)/5+2*a-40*r2,t+g10,g10,g5,
            2*(9*Y*At+24*P*Ah/5+96*r/5),2*(3*Y*At+53*P*Ah/5+21*J*As/5+98*r/5),
            6*(P*Ah+21*J*As/5+10*r),4*(P*Ah+21*J*As/5+10*r),
            3*Y+48*(P-G)/5,2*(P+21*J/5-10*G))


def supergut(X,g5,top,lh,ls,init,n,radiative):
    s=LOOP*log(INPUT/X)
    local=(g5**2,top,lh**2,ls**2)
    hi=evolve(local,s,unif,n)
    start=(*hi,*init,1.,1.,0.,0.,0.,-1.,0.,0.)
    back=evolve(start,-s,lambda z:unif_soft(z,radiative),n)
    return hi,back[4:14],exp(back[14]),exp(back[15]),max(abs(x-y) for x,y in zip(back,local))


def soft(hs,E,F):
    U,D,S,T=hs[:4]
    z=(E-1)*(U+2*T)
    f=(F-1)*(U-D)/11
    u=U+z/2+f/2
    d=D-f/2
    f1=(1+f/6,1-2*f/3,1+f/3,1-f/2,1+f)
    f3=(T+z/6+f/6,T+z/3-2*f/3,1+f/3,1-f/2,T+f)
    return u,d,tuple((a,a,b) for a,b in zip(f1,f3))


def mssm_soft(v,coeff,loops):
    """Time ascending ln Q/(8*pi^2). Actual integration X to M.
    U,D,Q3,U3,Ttrace,At,deltaB and three common gauge-gaugino integrals.
    """
    x,y,z,Y,U,D,Q,Uc,H,A=v[:10]
    m1,m2,m3=(LOOP*c*g for c,g in zip(coeff,(x,y,z)))
    gx,gy,gz=x*m1,y*m2,z*m3
    j,k,l=gx*m1,gy*m2,gz*m3
    q=x*H
    top=Y*(U+Q+Uc+A*A)
    w=3*j/5+3*k
    return (*upper(v[:4],loops),3*top+.3*q-w,-.3*q-w,top+.1*q-j/15-3*k-16*l/3,
            2*top-.4*q-16*j/15-16*l/3,6.6*q,6*Y*A+13*gx/15+3*gy+16*gz/3,
            3*Y*A+3*gx/5+3*gy,j,k,l)


def soft_init(high,hs):
    U,D,S,T,T12,F,At,Ah,As,Bs=hs
    return (*high,U,D,T,T,U-D,At,0.,0.,0.,0.)


def soft_data(out,hs):
    """Reconstruct the other sfermions from trace and three integrals."""
    U,D,S,T,T12,F=hs[:6]
    u,d,Q,Uc,H,at,db,j,k,l=out[4:]
    f=(H-U+D)/11
    q0=T12+f/6-j/15-3*k-16*l/3
    u0=T12-2*f/3-16*j/15-16*l/3
    d0=F+f/3-4*j/15-16*l/3
    l0=F-f/2-3*j/5-3*k
    e=f-12*j/5
    sf=((q0,q0,Q),(u0,u0,Uc),(d0,)*3,(l0,)*3,(T12+e,T12+e,T+e))
    return u,d,sf,at,db


def determinant(u,d,x,b):
    return (u+x*x)*(d+x*x)-b*b


def rootq(eps,S,As=0.,Bs=-1.):
    """Stable near-unity branch of the soft adjoint equation."""
    a=As-Bs-eps*S
    b=1-eps*As
    return 2*a/(b+sqrt(b*b+8*eps*a))


def bilinear(m,X,g5,lh,ls,x,b,R,Z,ZS,hs,init,db):
    """Neutral-product convention as in U17. x=-mu_A4/m."""
    V=X/(5*g5)
    r=3*lh/ls
    eps=m/(ls*V)
    S=hs[2]
    Ah,As,Bs=hs[7:]
    q=rootq(eps,S,As,Bs)
    core=(1+eps*q)*(2*q*q-As*q+S)
    xX=x/R
    bX=b/R-db*xX
    b0=Ah-As+Bs
    cm=(bX-b0*xX+r*core)/(3*Z)
    rho=(xX+r*q)/Z-cm
    Delta=3*cm/(r/(eps*Z)+rho+cm)
    rI=r*ZS/Z
    qi=rootq(eps*ZS,init[2])
    xi=rho+cm-rI*qi
    bi=2*xi-3*rho-rI*(init[2]-1+(1-qi)**2)
    return dict(rho=rho,gm=cm,q=q,r=r,eps=eps,x_X=xX,b_X=bX,B_H=b0+Delta,Delta=Delta,
                r_I=rI,x_I=xi,b_I=bi,trace_I=init[0]+init[1]+2*xi*xi,
                det_I=determinant(init[0],init[1],xi,bi),
                det_X=determinant(hs[0],hs[1],xX,bX),
                V=V,M_HC=5*lh*V,M_Sigma=5*ls*V)


def ratio_sf(sf,scale):
    return tuple(tuple(x/scale**2 for x in row) for row in sf)


A4=(6.6,1.,-3.)


def transfer_eno(g5,hs,BH):
    """ENO (36)-(38) in units of m*g_i^2/(16*pi^2). Zero gauge-kinetic operator."""
    As,Bs=hs[8:10]
    M5=-3*LOOP*g5**2
    return (-3-10*M5+10*(As-Bs)+.4*BH,
            -3-6*M5+6*As-4*Bs,
            -3-4*M5+4*As-Bs+BH)


def anomaly(hat,L,coeff):
    bare=tuple(LOOP*c*y for c,y in zip(coeff,hat))
    matched=tuple(LOOP*(c+q*L)*y for c,y,q in zip(coeff,hat,(.6,1.,0.)))
    return bare,matched


def fit_beta(v,sf,mu,ma,binom,winom,qcd,at):
    def residual(t):
        return sum(quartic(v,t,sf,mu,ma,binom,winom,qcd,at))-v[4]
    lo,hi=1.25,9.
    need(residual(lo)<0<residual(hi), "no quartic bracket")
    for j in range(45):
        md=(lo+hi)/2
        if residual(md)<0:
            lo=md
        else:
            hi=md
    return (lo+hi)/2


def solve(m=5.8e5,lh=.57,ls=.71,X=1.e16,g5=None,*,init=(.805,1.195,1.,1.195),
          sign=1,mt=172.69,as5=.118,mh=125.1,boundary=None,mz=91.1876,
          scale=1.,n=24,lowloops=3,midloops=2,qcd=True,adjoint=True,
          transfer="a4",massloops="bare",massrun=True,tol=3.e-11,max_iter=36,seed=None):
    """Solve a coupled reduced point; no minimization over m, lh, ls.
    g5=None takes g2(X) at the switch. init=initial soft squares (Hu,Hd,Sigma,10_3)/m^2.
    Optional boundary=(g1^2,g2^2,g3^2,yt^2,lambda) at 200 GeV, in MS.
    Supersymmetric soft inputs are squared. A2 remainder at INPUT is an output.
    """
    M=m*scale
    need(0<m and 0<M<X<INPUT and min(lh,ls,*init)>0 and sign in (-1,1), "inputs")
    need(lowloops in (1,2,3) and midloops in (1,2) and type(n) is int and n>=4,"orders")
    need(massloops in ("bare","matched","light"), "internal gaugino choice")
    need(transfer in ("a4","soft","eno","eno0"), "transfer")
    radiative=transfer in ("soft","eno")
    v0=boundary if boundary is not None else weak(mt,as5,mh)
    if seed is None:
        sf=((1.,1.,.77),(1.,1.,.55),(1.,)*3,(1.,)*3,(1.,1.,.9))
        t,mu,ma,W,G=(3.,sign*.58,1.15,(.0049 if sign==1 else .001)*m,.024*m)
        coeff,at=A4,0.
    else:
        t,mu,ma,W,G,sf,coeff,at=seed
    zeta=.5*(mz/m)**2
    for step in range(1,max_iter+1):
        low,ew,eg=below(v0,W,G,M,n,lowloops,adjoint)
        if not massrun:
            ew=eg=1.
        sfm=ratio_sf(sf,scale)
        hat=match_gauge(low,sfm,mu/scale,ma/scale)
        L=Lratio(t,mu,ma)
        bare,signed=anomaly(hat,L,coeff)
        inside={"bare":bare,"matched":signed,"light":(0.,0.,0.)}[massloops]
        loopmass=tuple(x/scale for x in inside)
        tt=top_terms(low,t,sfm,mu/scale,ma/scale,*loopmass,at/scale)
        y0=low[3]*(1+sum(tt))**2*(1+t**-2)
        start=(*hat,y0)
        high,E,F,R=middle(start,M,X,n,midloops)
        unif_g=sqrt(high[1]) if g5 is None else g5
        high_I,highsoft,Z,ZS,drift=supergut(X,unif_g,high[3],lh,ls,init,n,radiative)
        if radiative:
            down=evolve(soft_init(high,highsoft),2*LOOP*log(M/X),
                        lambda v:mssm_soft(v,coeff,midloops),2*n)
            u,d,new_sf,new_at,db=soft_data(down,highsoft)
            drift=max(drift,max(abs(a-b) for a,b in zip(down[:4],start)))
        else:
            u,d,new_sf=soft(highsoft,E,F)
            new_at,db=0.,0.
        need(min(min(row) for row in new_sf)>0, "tachyonic soft square")
        beta=fit_beta(low,sfm,mu/scale,ma/scale,*loopmass[:2],qcd,at/scale)
        xx=(d-beta**2*u)/(beta**2-1)-zeta
        yy=u+d+2*xx
        need(xx>0 and yy>0, "imaginary Higgs-sector mass")
        next_mu=sign*sqrt(xx)
        next_ma=sqrt(yy)
        b=-ma**2*t/(1+t*t)
        inv=bilinear(m,X,unif_g,lh,ls,-mu,b,R,Z,ZS,highsoft,init,db)
        new_coeff=transfer_eno(unif_g,highsoft,inv["B_H"]) if transfer.startswith("eno") else A4
        gaugino=(m*signed[0],m*signed[1]*ew,m*signed[2]*eg)
        new_W,new_G=abs(gaugino[1]),abs(gaugino[2])
        dif=max(max(abs(a-b) for a,b in zip(coeff,new_coeff)),abs(at-new_at),abs(t-beta),abs(mu-next_mu),abs(ma-next_ma),abs(1-new_W/W),abs(1-new_G/G),
                max(abs(a-b) for r,s in zip(sf,new_sf) for a,b in zip(r,s)))
        if dif<tol:
            break
        t,mu,ma,W,G,sf=beta,next_mu,next_ma,new_W,new_G,new_sf
        coeff,at=new_coeff,new_at
    else:
        raise RuntimeError("coupled iteration failed")
    terms=quartic(low,t,sfm,mu/scale,ma/scale,*loopmass[:2],qcd,at/scale)
    return dict(m=m,M=M,X=X,g5=unif_g,lh=lh,ls=ls,init=init,mu=mu,ma=ma,t=t,L=L,
                b=b,zeta=zeta,u=u,d=d,sf=sf,highsoft=highsoft,E=E,F=F,R=R,Z=Z,ZS=ZS,
                boundary=v0,low=low,top_terms=tt,start=start,high=high,high_I=high_I,
                mass_bare=bare,mass_matched=signed,mass_step=gaugino,run=(ew,eg),
                q_terms=terms,d_lambda=sum(terms)-low[4],
                d_ew=(u+mu**2-ma**2/(1+t*t)-zeta*(1-t*t)/(1+t*t),
                      d+mu**2-ma**2*t*t/(1+t*t)+zeta*(1-t*t)/(1+t*t)),
                det=determinant(u,d,mu,b),drift=drift,dif=dif,iterations=step,
                transfer=transfer,at=at,coeff=coeff,dB=db,midloops=midloops,
                seed=(t,mu,ma,W,G,sf,coeff,at),**inv)


def tune(wino=2800.,rho=0.,knob="ls",m=580000.,lh=.57,ls=.71,
         init=(.805,1.195,1.,1.195),**kw):
    """Refit m and one other real control. Target is a signed running wino in GeV.
    knob in ls,lh,U,D,S,T. Other soft inputs stay fixed.
    Local damped secant iteration, fails explicitly outside a converged neighborhood.
    """
    knobs=dict(zip("UDST",init),lh=lh,ls=ls)
    need(knob in knobs and wino!=0, "fit target")
    a,b=m,knobs[knob]
    seed=kw.pop("seed",None)

    def point(a,b):
        ks=dict(knobs)
        ks[knob]=b
        return solve(m=a,lh=ks["lh"],ls=ks["ls"],init=tuple(ks[i] for i in "UDST"),
                     seed=seed,**kw)

    def gap(out):
        W=out["mass_step"][1]
        need(W/wino>0, "signed wino branch")
        return log(W/wino),out["rho"]-rho

    r=point(a,b)
    f,g=gap(r)
    seed=r["seed"]
    eps=.0001
    fx,gx=gap(point(a*exp(eps),b))
    fy,gy=gap(point(a,b+eps))
    p,q,u,v=(fx-f)/eps,(fy-f)/eps,(gx-g)/eps,(gy-g)/eps
    for _ in range(16):
        if max(abs(f),abs(g))<2.e-10:
            return r
        need(abs(p*v-q*u)>1.e-8, "singular fit")
        dx,dy=(q*g-f*v)/(p*v-q*u),(u*f-p*g)/(p*v-q*u)
        scale=max(1.,abs(dx)/.45,abs(dy)/.12)
        dx,dy=dx/scale,dy/scale
        a,b=a*exp(dx),b+dy
        r=point(a,b)
        seed=r["seed"]
        h,k=gap(r)
        rf=(h-f-p*dx-q*dy)/(dx*dx+dy*dy)
        rg=(k-g-u*dx-v*dy)/(dx*dx+dy*dy)
        p,q,u,v=p+rf*dx,q+rf*dy,u+rg*dx,v+rg*dy
        f,g=h,k
    raise RuntimeError("no converged local fit")


CASES={
    "P":dict(m=5.8e5,lh=.57,ls=.71,init=(.805,1.195,1.,1.195),sign=1,knob="ls",rho=0.),
    "U":dict(m=2.5e6,lh=1.05,ls=1.04,init=(1.,)*4,sign=-1,knob="ls",rho=1.21),
    "M":dict(m=3.7e6,lh=.11,ls=.95,init=(.65,.65,.65,1.30),sign=-1,knob="T",rho=.545)}


def benchmark(case="P",transfer="a4",**kw):
    """Local refit around a named example. Keyword arguments override the preset."""
    return tune(transfer=transfer,**{**CASES[case],**kw})


if __name__=="__main__":
    from argparse import ArgumentParser
    from json import dumps

    ap=ArgumentParser(description=__doc__)
    ap.add_argument("--case",choices=tuple(CASES),default="P")
    ap.add_argument("--transfer",choices=("a4","soft","eno0","eno"),default="a4")
    ap.add_argument("--fixed",action="store_true",help="use fixed inputs, output the wino and A2 remainder")
    for name in ("m","lh","ls","X","g5","mt","mh","as5","wino","rho"):
        ap.add_argument("--"+name,type=float)
    ap.add_argument("--n",type=int,default=24)
    args={k:v for k,v in vars(ap.parse_args()).items() if v is not None}
    params={**CASES[args.pop("case")],**args}
    if params.pop("fixed"):
        if "wino" in args or "rho" in args:
            ap.error("fixed mode outputs both wino and rho")
        del params["rho"],params["knob"]
        out=solve(**params)
    else:
        out=tune(**params)
    print(dumps(out,indent=2,allow_nan=False))
