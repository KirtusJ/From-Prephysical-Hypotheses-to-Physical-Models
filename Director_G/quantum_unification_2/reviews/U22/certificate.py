"""U22 interval certificate for the six reduced examples.
Self-contained standard library. Run with python -IBO -X utf8 certificate.py.
"""
import math
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
model = run_path(str(HERE/"coupled.py"))["solve"].__globals__
need, loop = model["need"], model["LOOP"]
N = 10
CENTERS = {
'Pa4':(0.5786781100267135, 1.1619460954160412, 2.765524057891593,
          0.5273040902595689, 1.2140230221579211, 0.2360861989381141,
          0.38494962523028975, 0.7375446986762524, 0.5106017499173732,
          0.7076573312521689),
     'Peno':(0.5594875244164175, 1.1107677156999198, 2.779721706694854,
            0.5257174238116663, 1.2125515212055267, 0.23598845374517444,
            0.385062424090844, 0.7393928861367594, 0.5109425789862126,
            0.6941581155799228),
'Ua4':(2.6560952900127743, 4.735086014071733, 2.3233454775159323,
       -0.5303762186254618, 0.9325854176432203, 0.24067722650544413,
       0.3802472775304343, 0.6710802579931243, 0.49250290179179207,
       1.0391904473051254),
'Ueno':(2.2242390821699245, 3.9658308183071647, 2.366953731109195,
        -0.5270793182955652, 0.9278292001574465, 0.24014141861295615,
        0.380816828483307, 0.6783969238645197, 0.4944062591088686,
        1.0499592350939442),
'Ma4':(4.003969569298578, 6.923118389016765, 2.2022695844555322,
       -0.57597096019035, 1.0850085973404597, 0.2418463392251868,
       0.37869039125997067, 0.6547654898261249, 0.48854288070466373,
       1.29128269896963),
'Meno':(3.0873490458130433, 5.367140974539484, 2.257354695460055,
        -0.5815981719348686, 1.0841329309434153, 0.24104528003987818,
        0.379486138262383, 0.6649219419609527, 0.4911020260896682,
        1.3131322303751365)}


def up(x):
    return math.nextafter(x, math.inf)


def dn(x):
    return math.nextafter(x, -math.inf)


class I:
    __slots__=("l","h")
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h
        if self.h < self.l:
            raise ArithmeticError("empty interval")

    def __repr__(self):
        return f"[{self.l:.14g},{self.h:.14g}]"

    def __neg__(self):
        return I(-self.h,-self.l)

    def __add__(self,y):
        if type(y) is I:
            return I(dn(self.l+y.l),up(self.h+y.h))
        if type(y) in (float,int):
            return I(dn(self.l+y),up(self.h+y))
        return NotImplemented

    __radd__=__add__

    def __sub__(self,y):
        if type(y) is I:
            return I(dn(self.l-y.h),up(self.h-y.l))
        if type(y) in (float,int):
            return I(dn(self.l-y),up(self.h-y))
        return NotImplemented

    def __rsub__(self,y):
        return -self+y

    def __mul__(self,y):
        a,b=self.l,self.h
        if type(y) is I:
            c,d=y.l,y.h
            x1,x2,x3,x4=a*c,a*d,b*c,b*d
            return I(dn(min(x1,x2,x3,x4)),up(max(x1,x2,x3,x4)))
        if type(y) in (float,int):
            return I(dn(a*y),up(b*y)) if y>=0 else I(dn(b*y),up(a*y))
        return NotImplemented

    __rmul__=__mul__

    def inv(self):
        if self.l<=0<=self.h:
            raise ArithmeticError(f"singular {self}")
        return I(dn(1/self.h),up(1/self.l))

    def __truediv__(self,y):
        if type(y) is I:
            return self*y.inv()
        if type(y) in (float,int):
            return self*I(y).inv()
        return NotImplemented

    def __rtruediv__(self,y):
        return y*self.inv()

    def __pow__(self,n):
        need(type(n) is int,"power")
        if n<0:
            return self.inv()**(-n)
        if n==0:
            return I(1.)
        if n==1:
            return self
        k=self**(n//2)
        return k*k*self if n%2 else k*k

    def norm(self):
        return max(abs(self.l),abs(self.h))

    def inside(self,b):
        return b.l<self.l and self.h<b.h


def enclose(x):
    return x if type(x) is I else I(x)


def log1(x):
    need(x>0,"log")
    r,j=math.frexp(x)
    r=I(2*r)
    y=(r-1)/(r+1)
    z=y*y
    a=I(0.)
    for k in range(47,0,-2):
        a=I(1.)/k+a*z
    return 2*y*a+I(-1e-21,1e-21)+(j-1)*I(.6931471805599452,.6931471805599454)


def exp1(x):
    need(abs(x)<16,"exp")
    b=I(x)/16
    a=I(1.)
    for k in range(23,0,-1):
        a=1+b*a/k
    return (a+I(-1e-22,1e-22))**16


def ilog(x):
    return I(log1(x.l).l,log1(x.h).h)


def iexp(x):
    return I(exp1(x.l).l,exp1(x.h).h)


def isqrt(x):
    a,b=math.sqrt(x.l),math.sqrt(x.h)
    a,b=dn(dn(a)),up(up(b))
    need(a>0 and up(a*a)<=x.l and dn(b*b)>=x.h,"sqrt bracket")
    return I(a,b)


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),I(0.))


def unit(i,n):
    return tuple(I(float(i==j)) for j in range(n))


class D:
    """Center enclosure, whole-domain gradient, and value enclosure on that domain."""
    __slots__=("x","d","b")
    radii=None

    def __init__(self,x,d):
        self.x=enclose(x)
        self.d=tuple(d)
        if D.radii is None:  # Ordinary interval Jacobian
            self.b=self.x
        else:
            need(len(d)==len(D.radii),"gradient dimension")
            # Outward multiply and accumulate the mean-value radii.
            radius=sum((I(a.norm())*b for a,b in zip(d,D.radii)),I(0.)).h
            self.b=self.x+I(-radius,radius)

    def __add__(self,y):
        if type(y) is D:
            return D(self.x+y.x,tuple(a+b for a,b in zip(self.d,y.d)))
        return D(self.x+y,self.d)

    __radd__=__add__

    def __neg__(self):
        return D(-self.x,tuple(-a for a in self.d))

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return -self+y

    def __mul__(self,y):
        if type(y) is D:
            return D(self.x*y.x,tuple(a*y.b+b*self.b for a,b in zip(self.d,y.d)))
        return D(self.x*y,tuple(a*y for a in self.d))

    __rmul__=__mul__

    def inv(self):
        g=-(self.b.inv()**2)
        return D(self.x.inv(),tuple(a*g for a in self.d))

    def __truediv__(self,y):
        return self*y.inv() if type(y) is D else self*enclose(y).inv()

    def __rtruediv__(self,y):
        return self.inv()*y

    def __pow__(self,k):
        need(type(k) is int and k!=0,"differentiated power")
        return D(self.x**k,tuple(k*a*(self.b**(k-1)) for a in self.d))

    def __abs__(self):
        return self if self>0 else -self

    def __bool__(self):
        need(self.b.l>0 or self.b.h<0,"indeterminate truth value")
        return True

    def __lt__(self,y):
        b=y.b if type(y) is D else enclose(y)
        need(self.b.h<b.l or b.h<self.b.l,"indeterminate comparison")
        return self.b.h<b.l

    def __gt__(self,y):
        return -self < -y

    def __eq__(self,y):
        b=y.b if type(y) is D else enclose(y)
        need(self.b.h<b.l or b.h<self.b.l,"equality branch")
        return False


def log(x):
    if type(x) is D:
        return D(ilog(x.x),tuple(a/x.b for a in x.d))
    return ilog(enclose(x))


def exp(x):
    if type(x) is D:
        y=iexp(x.b)
        return D(iexp(x.x),tuple(a*y for a in x.d))
    return iexp(enclose(x))


def sqrt(x):
    if type(x) is D:
        y=2*isqrt(x.b)
        return D(isqrt(x.x),tuple(a/y for a in x.d))
    return isqrt(enclose(x))


def constant(x):
    return D(enclose(x),(I(0.),)*N)


class T:
    """Interval Taylor polynomial, truncated after the current degree."""
    __slots__=("c",)
    def __init__(self,c):
        self.c=c

    def __add__(self,v):
        if type(v) is T:
            return T([x+y for x,y in zip(self.c,v.c)])
        return T([self.c[0]+v]+self.c[1:])

    __radd__=__add__

    def __neg__(self):
        return T([-a for a in self.c])

    def __sub__(self,v):
        return self+(-v)

    def __rsub__(self,v):
        return -self+v

    def __mul__(self,v):
        if type(v) is T:
            return T([sum((self.c[k-j]*v.c[j] for j in range(k+1)),I(0.))
                      for k in range(len(self.c))])
        return T([a*v for a in self.c])

    __rmul__=__mul__

    def __truediv__(self,v):
        return self*enclose(v).inv()

    def __pow__(self,n):
        need(type(n) is int and n>=1,"polynomial power")
        a=self
        for _ in range(n-1):
            a=a*self
        return a


def taylor(x,f,order):
    a=[T([u]) for u in x]
    for j in range(1,order+1):
        y=f(a)
        for u,v in zip(a,y):
            u.c.append(v.c[j-1]/j if type(v) is T else enclose(v if j==1 else 0))
    return [u.c for u in a]



def interval_matrix(f,tube):
    radii=D.radii
    D.radii=None
    try:
        p=f([D(a,unit(i,len(tube))) for i,a in enumerate(tube)])
        return [a.d if type(a) is D else (I(0.),)*len(tube) for a in p]
    finally:
        D.radii=radii


def plus(g,h):
    return [tuple(a+b for a,b in zip(row,col)) for row,col in zip(g,h)]


def step(v,h,f,degree,check):
    starts=[p.b for p in v]
    span=I(min(0.,h.b.l),max(0.,h.b.h))
    tube=starts
    for _ in range(24):
        dy=[enclose(a) for a in f(tube)]
        trial=[a+span*b for a,b in zip(starts,dy)]
        if all(x.inside(y) for x,y in zip(trial,tube)):
            break
        tube=[a+I(-1.,1.)*(h.b.norm()*b.norm()*1.1+1e-14) for a,b in zip(starts,dy)]
    else:
        raise ArithmeticError("tube did not close")

    if check is not None:
        check(tube,dy)
    # Center trajectory, coefficients through degree-1, remainder on the tube.
    co=taylor([p.x for p in v],f,degree-1)
    re=taylor(tube,f,degree)
    tail=[]
    for row,rem in zip(co,re):
        y=rem[-1]
        for u in reversed(row):
            y=u+h.x*y
        tail.append(y)
    # Sensitivities to the initial states and to the duration. All terms use
    # the scaled segment time [0,1] with derivative h*f(state).
    A=[[p*h.b for p in row] for row in interval_matrix(f,tube)]
    k=max(sum((I(a.norm()) for a in row),I(0.)).h for row in A)
    need(k<.75,"sensitivity power series")
    need(len(A)==len(v)==len(A[0])<=24,"dimension")
    entries=[[(a,j) for j,a in enumerate(row) if a.norm()>1.e-100] for row in A]

    def mult(X,n):
        # Bound all trimmed products in each row by 24 * 1e-100 * max(|X_ij|).
        bound=I(-1.e-96,1.e-96)*max(y.norm() for row in X for y in row)
        return [tuple(sum((a*X[j][m] for a,j in row),bound)/n
                      for m in range(N)) for row in entries]

    d=[p.d for p in v]
    terms=plus(mult(d,1),[tuple(a*b for b in h.d) for a in dy])
    d=plus(d,terms)
    for j in range(2,8):
        terms=mult(terms,j)
        d=plus(d,terms)
    amax=[max(x.norm() for x in col) for col in zip(*terms)]
    err=[I(-1.,1.)*(I(k)*a/4).h for a in amax]
    return tuple(D(x,tuple(z+b for z,b in zip(row,err))) for x,row in zip(tail,d))


def flow(v,span,f,steps,degree=5,check=None):
    h=span/steps
    for _ in range(steps):
        v=step(v,h,f,degree,check)
    return v


def high(v):
    G,Y,P,J=v[:4]
    aH=3*Y+48*(P-G)/5
    aS=P+21*J/5-10*G
    return (-6*G*G,2*Y*(9*Y+24*P/5-96*G/5),2*P*(aH+aS),6*J*aS)





def residual(transfer,radii,steps,degree,verbose):
    D.radii=radii
    # Bind elementary functions only in a private copy of our U22 module.
    model.update(log=log,log1p=lambda x:log(1+x),sqrt=sqrt,exp=exp,unif=high,
                 sinh=lambda x:(exp(x)-exp(-x))/2,cosh=lambda x:(exp(x)+exp(-x))/2)
    x=[D(u,unit(i,N)) for i,u in enumerate(CENTERS[transfer])]
    case=transfer[0]
    strict=transfer[1:]=="eno"
    m,G,t,mu,ma,h1,h2,h3,y0,ls=x
    if case=="M":
        rho,h0,init,ls=.545,constant(.11),(.65,.65,.65,ls),constant(.95)
    elif case=="P":
        rho,h0,init=0.,constant(.57),(.805,1.195,1.,1.195)
    else:
        rho,h0,init=1.21,constant(1.05),(1.,)*4
    m=m*1.e6
    G=G*1.e4
    W=constant(2800.)
    M=m
    X=constant(1.e16)
    v=tuple(constant(y) for y in (*model["weak"](),0.,0.))
    a=constant(200.)
    need(200<W<G<M<X<model["INPUT"],"hierarchy")
    path=[]
    def ceiling(z,dz):
        need(min(x.l for x in z[:4])>.001 and max(x.h for x in z[:4])<2.4,"running")
        top_index=1 if len(z) in (4,16) else 3
        need(z[top_index].h<1.,"top along trajectory")
    def low_box(z,dz):
        ceiling(z,dz)
        x,y,g,h,l=z[:5]
        need(x.h<.5 and .33<y.l and y.h<.45 and .4<g.l and g.h<1.6 and
             h.h<1.1 and l.norm()<.2,"low beta box")
    need(.416<v[1]<.420,"weak input")
    for j,(b,w,g) in enumerate(((W,0,0),(G,1,0),(M,1,1))):
        def eft(z):
            return (*model["lower"](z[:5],w,g,3,True),6*w*z[1],9*g*z[2])
        span=2*loop*log(b/a)
        v=flow(v,span,eft,steps[j],degree,low_box)
        a=b
    low=v[:5]
    start=(h1,h2,h3,y0)
    def middle(z):
        x,y,_,h=z[:4]
        return (*model["upper"](z[:4],2),(.6*x+3*y-3*h)/2)
    span=2*loop*log(X/M)
    need(steps[3]==steps[6],"same MSSM grid")
    mids=[(*start,constant(0.))]
    for _ in range(steps[3]):
        mids.append(step(mids[-1],span/steps[3],middle,degree,ceiling))
    up=mids[-1]
    R=exp(up[4])
    g5=sqrt(up[1])
    s=loop*log(model["INPUT"]/X)
    # Reset the four couplings to their forward enclosures along each
    # backward segment. Equality follows from uniqueness of ODE continuation.
    upward=[(up[1],up[3],h0*h0,ls*ls)]
    need(steps[4]==steps[5],"same high grid")
    for _ in range(steps[4]):
        upward.append(step(upward[-1],s/steps[4],high,degree,ceiling))
    hi=upward[-1]
    base=(*hi,*(a if type(a) is D else constant(a) for a in (*init,1.,1.,0.,0.,0.,-1.,0.,0.)))
    end=base
    for start_high in reversed(upward[1:]):
        end=step((*start_high,*end[4:]),-s/steps[5],
                 lambda z:model["unif_soft"](z,strict),degree,ceiling)
    hs=end[4:14]
    U,H,S,T,T12,F,At,Ah,As,Bs=hs
    Z,ZS=exp(end[14]),exp(end[15])
    eps=m*5*g5/(ls*X)
    q=model["rootq"](eps,S,As,Bs)
    r=3*h0/ls
    xX=-mu/R
    gm=(xX+r*q)/Z-rho
    Delta=3*gm/(r/(eps*Z)+rho+gm)
    b0=Ah-As+Bs
    bX=b0*xX+3*gm*Z-r*(1+eps*q)*(2*q*q-As*q+S)
    qi=model["rootq"](eps*ZS,init[2])
    xI=rho+gm-r*ZS/Z*qi
    bI=2*xI-3*rho-r*ZS/Z*(init[2]-1+(1-qi)**2)
    detI=model["determinant"](init[0],init[1],xI,bI)
    detX=model["determinant"](U,H,xX,bX)
    coeff=model["transfer_eno"](g5,hs,b0+Delta) if strict else tuple(map(constant,model["A4"]))

    def down(z):
        x,y,_,h=z[:4]
        cc=z[14:17] if strict else (0.,)*3
        return (*model["mssm_soft"](z,cc,2),0.,0.,0.,3*h-.6*x-3*y)

    def stability(z,dz):
        ceiling(z,dz)
        u,d,q3,u3=z[4:8]
        soft_tube=model["soft_data"](z[:14],[a.b for a in hs])[2]
        need(all(a.l>.50 and a.h<2. for row in soft_tube for a in row),"sfermion paths")
        du,dd=dz[4:6]
        B=(bX/xX).b+z[10]
        J=xX.b**2*iexp(z[17])
        Dflat=u+d+2*J-2*isqrt(B**2*J)
        slope=(d+J)*du+(u+J)*dd+(u+d+2*J-B**2)*J*dz[17]-2*J*B*dz[10]
        path.append([a.l for a in (q3,u3,u+J,d+J,Dflat,slope)])

    soft0=model["soft_init"](up[:4],hs)
    base=tuple(a if type(a) is D else constant(a) for a in (*soft0,*coeff,0.))
    out=base
    for loc in reversed(mids[1:]):
        out=step((*loc[:4],*out[4:]),-span/steps[6],down,degree,stability)
    u,d,sf,at,db=model["soft_data"](out[:14],hs)
    hat=model["match_gauge"](low,sf,mu,ma)
    L=model["Lratio"](t,mu,ma)
    bare,matched=model["anomaly"](start,L,coeff)
    tt=model["top_terms"](low,t,sf,mu,ma,*bare,at)
    quart=sum(model["quartic"](low,t,sf,mu,ma,*bare[:2],True,at))
    ymatch=low[3]*(1+sum(tt))**2*(1+t**-2)
    zeta=.5*(91.1876/m)**2
    c=(1-t*t)/(1+t*t)
    b=-ma**2*t/(1+t*t)
    result=(m*matched[1]*exp(v[5])/W-1,
            (-m*matched[2]*exp(v[6])-G)/1.e4,quart-low[4],
            u+mu**2-ma**2/(1+t*t)-zeta*c,
            d+mu**2-ma**2*t*t/(1+t*t)+zeta*c,
            *(a-b for a,b in zip(hat,start)),ymatch-y0,(bX-b/R+db*xX)/(3*Z))
    bottom=[min(z) for z in zip(*path)]
    print(transfer,"trajectory lower bounds",*(round(x,6) for x in bottom))
    need(all(a>b for a,b in zip(bottom,(.72,.55,.12,.70,.22,1.))),"trajectory")
    need(.5<abs(xI)<1 and 0<gm<4 and detI>0 and detX>0,"GM high scale")
    need(.5<abs(mu)<ma<2. and .5<abs(xX)<2. and 0<abs(L)<2 and .1<ls<1.5,"boxes")
    if case=="M":
        need(.64<init[3]<1.44 and .64<.65+xI*xI+abs(bI)<1.44,"heavy eigenvalue")
    need(all(a>0 for q in sf for a in q),"sfermions")
    need(W<m*matched[0]<G,"bino hierarchy")
    need(0<coeff[1]<1.08 and (not strict or coeff[1]>1.),"wino coefficient")
    need(2<t<3 and L*mu>0,"angle and sign")
    need(0<g5<1 and 3*X/g5<model["INPUT"],"heavy hierarchy")
    need(hi[0]*103*loop<1,"species diagnostic")
    return result,(gm,L,xX,sqrt(up[3]),xI,detI,detX,coeff[1],As)


def inverse(J):
    n=len(J)
    j=[[.5*(a.l+a.h) for a in row]+[float(i==r) for i in range(n)]
       for r,row in enumerate(J)]
    for i in range(n):
        r=max(range(i,n),key=lambda k:abs(j[k][i]))
        j[i],j[r]=j[r],j[i]
        j[i]=[a/j[i][i] for a in j[i]]
        for k in range(n):
            if i!=k:
                j[k]=[a-j[k][i]*b for a,b in zip(j[k],j[i])]
    return [row[n:] for row in j]


RADII = {
    "P":(1.e-6,1.e-6,1.e-6,.5e-6,.5e-6,.05e-6,.05e-6,.1e-6,.15e-6,2.e-6),
    "U":(3.e-6,5.e-6,1.e-6,.5e-6,.5e-6,.02e-6,.02e-6,.08e-6,.12e-6,1.e-6),
    "M":(2.e-6,4.e-6,1.e-6,.5e-6,.5e-6,.03e-6,.03e-6,.07e-6,.14e-6,1.5e-6)}


def prove(transfer,degree=6,verbose=False):
    radii=RADII[transfer[0]]
    h=48 if transfer[0]=="U" else 16
    steps=(18,14,24,64,h,h,64)
    out,obs=residual(transfer,radii,steps,degree,verbose)
    J=[p.d for p in out]
    B=inverse(J)
    caps=[]
    for i,row in enumerate(B):
        c=dot(row,[p.x for p in out]).norm()
        err=[(float(i==j)-dot(row,col)).norm() for j,col in enumerate(zip(*J))]
        cap=((I(c)+dot(err,radii))/radii[i]).h
        caps.append(cap)
        if verbose:
            print(i,"center",c,"cap",cap,"row",[round(e,5) for e in err])
    if verbose:
        print("observables",[q.b for q in obs])
    return max(caps),obs


if __name__=="__main__":
    for transfer in CENTERS:
        cap,_=prove(transfer)
        need(cap<1.,"certificate inconclusive")
        print("PASS U22 contraction bound",transfer,cap,flush=True)
