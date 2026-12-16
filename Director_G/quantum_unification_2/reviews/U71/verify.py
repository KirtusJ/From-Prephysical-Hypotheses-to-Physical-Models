"""U71. Dimension-one anomaly and boundary consistency. Standard-library diagnostics only."""
from math import exp, log, pi, sqrt
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import re

APP = "U71_Anomaly"
HERE = Path(__file__).resolve().parent
P = 2.435e18
LOOP = 1/(16*pi*pi)
# U66B centres, different truncations and input choices.
CENTERS = {
    "A": [24.27484960910735,37.115791368723606,1.9004728289025354,-0.6542356838887895,1.2515700012111666,0.24747021519650386,0.3729754082812614,0.5929715298932038,0.47194295914565876,0.5172852351544955,0.6427286831391091,1.066279886201688,1.0547153625151964],
    "E": [25.722439595239255,38.94470926109568,1.8932092039148205,-0.678480478715987,1.299790984591976,0.24764185820079151,0.37274483597088304,0.5912330538602607,0.4712699166025891,0.5141920087559195,0.642379555040716,1.1371135973590518,1.0895404053822608],
    "C": [29.56032506785202,43.75107313591363,1.8745646050239944,-0.741942929871367,1.423333177700322,0.24805447363003094,0.37219028323202563,0.5870933045280342,0.4698559220445537,0.5067868426061896,0.6415413884704193,1.3273440266025567,1.1869889864656125],
    "D": [29.409032129616367,43.3827145097814,1.8208472967798046,-0.7053359770097489,1.4131713499681136,0.24805440813873827,0.37227114518440707,0.5854560137518137,0.48075880517187775,0.49563503826383,0.6415662169067768,1.1847755544226948,0.9540554063808422],
}

def need(test, label):
    if not test:
        raise RuntimeError(label)


def plus(x,k,t):
    return tuple(a+b*t for a,b in zip(x,k))


def integrate(x,t,n,rhs):
    dt = t/n
    for _ in range(n):
        k1 = rhs(x)
        k2 = rhs(plus(x,k1,dt/2))
        k3 = rhs(plus(x,k2,dt/2))
        k4 = rhs(plus(x,k3,dt))
        dx = tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4))
        x = plus(x,dx,dt)
    return x


def middle(v,u=LOOP):
    # Time ln Q/(8 pi^2). Return also log R and log top soft suppression.
    a,b,c,y = v[:4]
    return (a*a*(6.6+u*(7.96*a+5.4*b+17.6*c-5.2*y)),
            b*b*(1+u*(1.8*a+25*b+24*c-6*y)),
            c*c*(-3+u*(2.2*a+9*b+14*c-4*y)),
            y*(6*y-13*a/15-3*b-16*c/3+u*(
                y*(-22*y+1.2*a+6*b+16*c)+2743*a*a/450+11.25*b*b
                -16*c*c/9+a*b+34*a*c/45+8*b*c)),(.6*a+3*b-3*y)/2,-6*y)


def gammas(v):
    # H, Hbar, Sigma, T3, T12, F, with 16 pi^2 removed.
    g,y,h,s = v[:4]
    return (3*y+4.8*(h-g),4.8*(h-g),h+4.2*s-10*g,3*y-7.2*g,-7.2*g,-4.8*g)


def sums(z):
    u,d,s,t = z[:4]
    return u+2*t,u+d+s,3*s


def high(v):
    # Time ln Q/(16 pi^2).
    g,y,h,s = v[:4]
    f = gammas(v)
    t,p,j = sums(f)
    return -6*g*g,2*y*t,2*h*p,2*s*j,f[0]+f[1],2*f[2]


def homogeneous(v):
    # Carry only the leading homogeneous Yukawa-log response to the input change.
    # Omitted gaugino feedback is of next logarithmic order in this difference.
    g,y,h,s = v[:4]
    t,p,j = sums(v[6:])
    a,b,c = 6*y*t,9.6*h*p,8.4*s*j
    return (*high(v),a+b,b,2*h*p+c,a,0.,0.)


def trace(z):
    u,d,s,t,j,f = z
    return .5*(u+d)+1.5*(t+2*j+f)


def solution(case,n=96,count=103):
    m,_,t,p,y,a,b,c,Y,X,g,_,rho = CENTERS[case]
    m *= 1e6
    X *= 1e16
    H = .48 if case == "D" else .68
    ell = 1.08
    r = 3*H/ell
    mid = integrate((a,b,c,Y,0.,0.),2*LOOP*log(X/m),n,middle)
    R,J = exp(mid[4]),exp(mid[5])
    span = LOOP*log(P/sqrt(count)/X)
    high_X = (g*g,mid[3],H*H,ell*ell,0.,0.)
    hi = integrate(high_X,span,n,high)
    shift = tuple(-LOOP*x for x in gammas(hi))
    back = integrate((*hi,*shift),-span,n,homogeneous)
    need(max(abs(x-y) for x,y in zip(back,high_X)) < 1e-10, "round trip")
    z = back[6:]
    Z,ZS = exp(-hi[4]),exp(-hi[5])
    rI = r*ZS/Z
    eps = m*5*g/(X*ell)
    xX = -p/R
    L = p*2*t/(1+t*t)*log((p/y)**2)/((p/y)**2-1)
    base = 1+L
    beta = LOOP*(1.8*a+25*b+24*c-6*Y)
    d0 = -2*trace(shift)
    d1 = -2*trace(z)+(1-J)*sums(z)[0]
    unit = m*LOOP*b
    gm = (xX+r)/Z-rho
    c_orig = gm-(1.1 if case == "D" else 1.)*rI/3-2*rI/3
    g5_I = hi[0]
    return dict(etaGL=g5_I*LOOP, R=R,J=J,Z=Z,ZS=ZS,rI=rI,eps=eps,
                xX=xX,gm_leading=gm,c_U67=c_orig,rho=rho,
                At_I=-sums(shift)[0],AH_I=-sums(shift)[1],As_I=-sums(shift)[2],
                w_I=-3*LOOP*g5_I, As_X=3*LOOP*gammas(high_X)[2],
                beta5_I=LOOP*(158.8*g5_I-12*hi[1]-19.6*hi[2]-42*hi[3]),
                k5_shift=-2*(trace(shift)+5*shift[2]),
                ztop_M=J*sums(z)[0],
                L=L,base=base,beta=beta,d0=d0,d1=d1,unit=unit,
                running0=unit*base, running1=unit*(base+beta),
                running2=unit*(base+beta+d0), running3=unit*(base+beta+d1))

def hidden(v=.04,gauge=.05,count=103,sign=1):
    # Finite vector term from Brignole Eq. (1). sign = -1 is an adverse variant.
    L = log(4*gauge*gauge*v*v*count) if gauge else 0.
    delta = sign*12*LOOP*gauge*gauge
    g = 1+delta*(1+L)
    p,h = v*(1+delta*L),delta/(v*g)
    f = sqrt(3*g)
    d = 4*(2/v+v)
    a,b,c = f/v,-p/(3*v*v),2*g/(v*v)
    D = (f*(h-p)-a)/(3*v**3)
    E = (g*d+p*p-delta-6*b*v)/(9*v**4)
    G = (2*g**1.5/sqrt(3)-delta/v-6*b)/(v**3)
    Cn = (12*D*v*v-f*(-h/v-2*p*h+p*p-delta))/g**1.5
    Dn = (4*g/v-2*g*(2*h-p))/g**1.5
    A = 1+d*d+3*h*h/g
    Br = sqrt(3)*Cn-d
    Bx = sqrt(3)*Dn
    gap = A-abs(Br)-1-Bx*Bx
    small = A-abs(Br)
    low = (2*small-Bx*Bx)/(.5*(small+2+sqrt((small-2)**2+4*Bx*Bx)))
    cc = ((p-v)**2+3)/g-3
    return dict(L=L,delta=delta,g=g,p=p,h=h,a=a,b=b,c=c,D=D,E=E,G=G,Cn=Cn,Dn=Dn,
                A=A,Br=Br,Bx=Bx,gap=gap,low=low,cc=cc)

class Jet(tuple):
    """Coefficients of a complex path through second order."""
    def __new__(cls,x=0,y=0,z=0):
        if isinstance(x,Jet):
            return x
        return tuple.__new__(cls,(x,y,z))

    def __add__(self,y):
        y=Jet(y)
        return Jet(*(a+b for a,b in zip(self,y)))

    __radd__=__add__

    def __neg__(self):
        return Jet(*(-a for a in self))

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return y+(-self)

    def __mul__(self,y):
        y=Jet(y)
        return Jet(*(sum(self[i]*y[n-i] for i in range(n+1)) for n in range(3)))

    __rmul__=__mul__

    def __pow__(self,n):
        if n == -1:
            a,b,c=self
            return Jet(1/a,-b/a**2,b*b/a**3-c/a**2)
        need(n in range(6),"jet power")
        return Jet(1) if not n else self*(self**(n-1))

    def __truediv__(self,n):
        return self*(F(1,n) if isinstance(n,int) else 1/n)

    def bar(self):
        return Jet(*(a.conjugate() for a in self))


def hidden_replay(v=.04,gauge=.05,count=103):
    w=hidden(v,gauge,count)
    v0=hidden(v,0,count)
    coefficients=("a","b","c","D","E","G")
    a,b,c,D,E,G=(w[i] for i in coefficients)
    need(max(abs(w[i]/v0[i]-1) for i in coefficients)<.002,"retuning bound")
    need(w["cc"]>0 and w["gap"]>2200 and w["low"]>1.06,"hidden mass")
    for p,q in [(1,0),(0,1),(1j,0),(0,1j),(1,1),(1,1j),(1j,1),(1j,1j),(2+1j,1-2j)]:
        s,x=Jet(v,p),Jet(0,q)
        ks,kx=s.bar(),x.bar()
        metric,mix=Jet(1),Jet(0)
        for alpha in (-1,.5+sqrt(3)*.5j,.5-sqrt(3)*.5j):
            t=s+alpha*x
            u=t*t.bar()*(1/v**2)-1
            l=w["L"]+u-.5*u*u
            ks+=w["delta"]/3*l*t.bar()
            kx+=w["delta"]/3*l*t.bar()*alpha
            metric+=w["delta"]/3*(l+1)
            mix+=w["delta"]/3*(l+1)*alpha
        T,J=s*x,s**3+x**3-v**3
        W=1+a*T+b*J+c*.5*T*T+D*T*J+E*.5*J*J+G/6*T**3
        Wt=a+c*T+D*J+G*.5*T*T
        Wj=b+D*T+E*J
        Fs=x*Wt+3*s*s*Wj+ks*W
        Fx=s*Wt+3*x*x*Wj+kx*W
        norm=metric*(Fs*Fs.bar()+Fx*Fx.bar())-mix*Fs*Fx.bar()-mix.bar()*Fx*Fs.bar()
        V=norm*(metric*metric-mix*mix.bar())**-1-3*W*W.bar()
        expected=w["g"]*(w["A"]*abs(p)**2+2*abs(q)**2+(w["Br"]*p*p+2*w["Bx"]*p*q).real)
        need(abs(V[0])<1e-12 and abs(V[1])<1e-10 and abs(V[2]-expected)<1e-7,
             ("hidden jet",p,q,V,expected))

class Band:
    """Outward fixed-point intervals, rational decimal constants."""
    scale = 10**23
    __slots__ = ("l","h")

    def __init__(self,l,h=None):
        if h is not None:
            self.l,self.h=l,h
        elif isinstance(l,Band):
            self.l,self.h=l.l,l.h
        else:
            t=F(str(l))*self.scale
            self.l=t.numerator//t.denominator
            self.h=-((-t.numerator)//t.denominator)
        need(self.l<=self.h,"interval order")

    def __neg__(self):
        return Band(-self.h,-self.l)

    def __add__(self,y):
        if isinstance(y,Jet): return NotImplemented
        y=Band(y)
        return Band(self.l+y.l,self.h+y.h)

    __radd__=__add__

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return (-self)+y

    def __mul__(self,y):
        if isinstance(y,Jet): return NotImplemented
        y=Band(y)
        p=(self.l*y.l,self.l*y.h,self.h*y.l,self.h*y.h)
        return Band(min(p)//self.scale,-((-max(p))//self.scale))

    __rmul__=__mul__

    def __truediv__(self,y):
        y=Band(y)
        if y.h<0: return (-self)/(-y)
        need(y.l>0,"zero denominator")
        n=self.scale**2
        return self*Band(n//y.h,-((-n)//y.l))

    def norm(self):
        return max(abs(self.l),abs(self.h))

    def __repr__(self):
        return f"[{self.l/self.scale:.10g},{self.h/self.scale:.10g}]"


def interval_log(x):
    def log_small(z):
        w=(z-1)/(z+1)
        need(2*w.norm()<=w.scale,"log range")
        s,p=Band(0),w
        for j in range(31):
            s+=2*p/(2*j+1)
            p=p*w*w
        return s+Band(-10**5,10**5)
    need(x.l>0,"log positive")
    j=0
    while x.l>=2*x.scale:
        x=x/2
        j+=1
    return log_small(x)+j*log_small(Band(2))


def eta_band():
    def atan(n):
        s=sum(F((-1)**k,(2*k+1)*n**(2*k+1)) for k in range(15))
        r=F(1,31*n**31)
        return Band(Band(s-r).l,Band(s).h)
    p=16*atan(5)-4*atan(239)
    e=Band(1)/(16*p*p)
    need(e.l>Band(.00633257).h and e.h<Band(.00633258).l,"loop bracket")
    return e


def flow(x,t,n,rhs):
    # First-exit tube and third-order Taylor remainder on each segment.
    def jet(v,slope):
        j=rhs(tuple(Jet(a,b) for a,b in zip(v,slope)))
        return tuple(p[1]/2 for p in j)
    h=t/n
    for _ in range(n):
        f=rhs(x)
        radius=[(2*y.norm()+Band(.1).h)*h.norm()//Band.scale for y in f]
        box=tuple(Band(a.l-r,a.h+r) for a,r in zip(x,radius))
        d=rhs(box)
        need(all((p*h).norm()<r for p,r in zip(d,radius)), "tube inclusion")
        q,bound=jet(x,f),jet(box,d)
        second=rhs(tuple(Jet(a,p,z) for a,p,z in zip(box,d,bound)))
        x=tuple(u+h*(s+h*(z+h*p[2]/3)) for u,s,z,p in zip(x,f,q,second))
    return x


def certify(case,n=40):
    # The displayed radii in fit66.py enclose the frozen test inputs.
    radii=(65,95,1,.72,.75,.04,.04,.15,.2,.4,.025,1.8,2.4)
    def hull(x,r):
        r=F(str(r))/10**6+F(1,10**13)
        q=Band(x)
        return Band(q.l-Band(r).h,q.h+Band(r).h)
    m,_,t,p,y,a,b,c,Y,X,g,_,_=tuple(map(hull,CENTERS[case],radii))
    X=X*10**16
    m=m*10**6
    eta=eta_band()
    T=2*eta*interval_log(X/m)
    def rhs(x):
        return middle(x,eta)[:4]
    u=flow((a,b,c,Y),T,n,rhs)
    S=eta*(interval_log(Band(P)/X)-interval_log(Band(103))/2)
    hi=flow((g*g,u[3],Band(.4624),Band(1.1664)),S,n,lambda v: high(v)[:4])
    l=p*2*t/(1+t*t)*(-2*interval_log(y/(-p)))/((p/y)*(p/y)-1)
    vals=(*hi,a,b,c,Y,l)
    for q,(lo,up) in zip(vals,boxes(case)):
        need(q.l>Band(F(lo,1000)).h and q.h<Band(F(up,1000)).l,(case,q,lo,up))
    return vals


def boxes(case):
    high=((388,391),(270,274),(557,562),(1570,1590))
    low={"A":((247,248),(372,374),(592,594),(471,473),(-963,-962)),
         "E":((247,249),(372,374),(590,592),(470,472),(-1002,-1001))}
    return high+low[case]

def transfer_A(n=128):
    v = solution("A",n)
    m,_,t,p,y,a,b,c,Y,X,g,D0,rho = CENTERS["A"]
    X *= 1e16
    m *= 1e6
    mid = integrate((a,b,c,Y,0.,0.),2*LOOP*log(X/m),n,middle)
    span = LOOP*log(P/sqrt(103)/X)
    hi = integrate((g*g,mid[3],.68**2,1.08**2,0.,0.),span,n,high)
    def scalar(v):
        _,Y,H,J,_,_,u,d,s,t = v
        j=Y*(u+2*t)
        f=H*(u+d+s)
        return (*high(v),6*j+9.6*f,9.6*f,25.2*J*s+2*f,6*j)
    S = integrate((*hi,.85,D0,1.,1.19),-span,n,scalar)[8]
    r = 3*.68/1.08
    x,Z,rI,eps = (v[k] for k in ("xX","Z","rI","eps"))
    epsI = eps*v["ZS"]
    def root(a,s=S,e=eps):
        return 2*(a-e*s)/(1+sqrt(1+8*e*(a-e*s)))
    def core(q):
        return r*(1+eps*q)*(2*q*q+S)
    q = root(1.)
    c22 = (x+r*q)/Z-rho
    bX = -x+3*Z*c22-core(q)
    ds = -3*epsI
    q2 = root(1-ds)
    f = (x+r*q2)/Z
    hX = r/eps+Z*f
    ceff = (bX+(1-ds)*x+core(q2)+ds*hX)/(3*Z)
    rho2 = f-ceff-rI
    def apply(c,k,rho):
        shift = rho+c+rI
        x2 = Z*shift-r*q2
        b2 = (-1+ds)*x2+3*Z*(c-k)-ds*(r/eps+Z*shift)-core(q2)
        return x2,b2
    xI = ceff+rho2
    bI = 2*xI-3*rho2
    need(abs(root(1-ds,1,epsI)-1)<1e-14,"adjoint K shift")
    for c,k,r3 in ((ceff,0,rho2),(xI,rho2,0)):
        x2,b2=apply(c,k,r3)
        need(abs(x2-x)+abs(b2-bX)<1e-13,"doublet inverse")
    _,old=apply(.54,1/3,xI-.54)
    det=(.85+xI*xI)*(D0+xI*xI)-bI*bI
    need(det>0 and .5<xI<2 and old-bX>1,"input trial")
    return dict(S=S,q22=q,q67=q2,delta_s=ds,c22=c22,bX=bX,ceff=ceff,rho2=rho2,
                xI=xI,bI=bI,det=det,defect=old-bX)


def replay():
    def integer(x):
        need(F(x).denominator==1,"integer guest row")
        return str(int(x))
    def row(name,values):
        return "U71 "+name+" "+" ".join(map(integer,values))
    for k in range(6):
        # Direct light-field trace, independent of heavy matching.
        matrix=((3,3,0,15,30,15),(5,5,0,15,30,15),(0,0,0,15,30,15))
        yield row("trace",[k,*(-v[k] for v in matrix)])
    for j,case in enumerate(("A","E")):
        answers=[]
        for args in product(*boxes(case)):
            g,y,p,s,a,b,c,h,l=(F(z,1000) for z in args)
            for eta in (F(633257,10**8),F(633258,10**8)):
                base=1+l
                light=eta*(9*a/5+25*b+24*c-6*h)
                delta=eta*(12*y+48*p/5-444*g/5)
                adj=eta*3*(p+21*s/5-10*g)
                answers.append((base,light,delta,adj,base+light+delta))
        need(len(answers)==1024,"box count")
        need(all((1-2*j)*r[4]>0 and r[0]+r[1]>0 for r in answers),"response signs")
        yield row("box",[j,*(q*(5*10**11) for r in zip(*answers) for q in (min(r),max(r)))])
    small=[]
    bad=[]
    v=F(1,25)
    bounds=((998900,999100),(39900,40000),(4700,4800),(180,200))
    for count in (103,114):
        for gauge in (F(1,20),):
            delta=12*eta_band()*gauge*gauge
            L=-interval_log(Band(1)/(4*gauge*gauge*v*v*count))
            g=1+delta*(1+L)
            x=(g,v*(1+delta*L),delta/(v*g),delta)
            for q,(lo,hi) in zip(x,bounds):
                need((q*10**6).l>=lo*q.scale and (q*10**6).h<=hi*q.scale,"gauge enclosure")
    for args in product(*bounds):
        g,p,h,delta=(F(x,10**6) for x in args)
        # Mixed entries from differentiating the retuned superpotential.
        Df=(h-p-1/v)/(3*v**3)
        Br=3*(12*Df*v*v+h/v+2*p*h-p*p+delta)/g
        Bx2=3*(4/v-4*h+2*p)**2/g
        def det(d,e):
            A=1+d*d+3*h*h/g
            return g*((A+Br-d-e)*(2-e)-Bx2)*10**12
        small.append(det(4*(2/v+v),1))
        bad.append(det(2*(2/v+v),0))
    need(min(small)>0>max(bad),"hidden opposite signs")
    yield row("hidden",[min(small),max(bad)])
    yield "U71 fail 0"


def signed_control():
    # Independent check of the sign in the soft RGEs. Same gauge coefficient
    # convention as ENO. Errors of the opposite sign are finite.
    g,y,h,j = v = (.41,.31,.46,1.17)
    At,Ah,As=(LOOP*s for s in sums(gammas(v)))
    w=-3*LOOP*g
    truth=tuple(LOOP*s for s in sums(gammas(high(v))))
    def soft(mass):
        return (2*(9*y*At+4.8*h*Ah-19.2*g*mass),
                2*(3*y*At+10.6*h*Ah+4.2*j*As-19.6*g*mass),
                6*(h*Ah+4.2*j*As-10*g*mass))
    need(max(abs(a-b) for a,b in zip(truth,soft(w))) < 1e-14 and
         min(abs(a-b) for a,b in zip(truth,soft(-w))) > .1,"soft source sign")
    # The dimension-one sum rules imply zero trace for homogeneous solutions.
    for a in (-7,1,5):
        H,D,S=a,-a,0
        U=F(-3*H,2)
        F10=-3*D-U
        need(3*U+F10+H+D==0 and H+D+S==0,"determinant identities")
    # Shifted adjoint K contact with general first and second derivatives.
    for k in (-2,0,11):
        z=F(k,100)
        for M in (F(2,3),F(1),F(6,5)):
            e=F(1,10**8)
            mu=1/e
            raw=mu+1+z
            B=((-1+2*z)*raw-(M+(1+z)**2))/mu
            q=1+z
            need(q+e*(2*q*q-3*z*q+M)==3*z-B,"exact shifted root")


def visible(gauge=.05,count=103):
    h=hidden(gauge=gauge,count=count)
    v=.04
    g,d,L=h["g"],h["delta"],h["L"]
    print("visible curvatures and restored masses")
    for target in (.85,CENTERS["A"][11],1.,1.19):
        k=(1-target)*g/(3*(1+d*(L+2))-(1-target)*g*d*v*v*L)
        restored=1-3*k*(1+d*(L+2))/(g*(1+k*d*v*v*L))
        need(abs(target-restored)<1e-13 and abs(k)<.07,"metric shift")
        print(k,restored)
    m,_,_,_,_,a,b,c,y,X,g5,_,_=CENTERS["A"]
    Y=integrate((a,b,c,y,0.,0.),2*LOOP*log(X*1e16/(m*1e6)),96,middle)[3]
    gam=gammas((g5*g5,Y,.68**2,1.08**2))
    z=solution("A")
    print("first-order X shifts",-3*.68/1.08*z["As_X"]/3,
          LOOP*(gam[0]+gam[1])*z["xX"])


def diagnostics():
    signed_control()
    visible()
    for case in "AE":
        vals=certify(case)
        print(case,"high inputs",*vals[:4],"L",vals[-1])
        a=solution(case,80)
        b=solution(case,160)
        need(max(abs(a[k]-b[k])/(1+abs(b[k])) for k in a)<2e-8,"step doubling")
        need(abs(b["k5_shift"]+b["beta5_I"]+30*b["etaGL"])<1e-14,"adjoint denominator")
        print(case,"centre",*(f"{k}={v:.9g}" for k,v in b.items()))
        print(case,"frozen 114 sensitivity",solution(case,80,114)["d0"])
    print("A doublets",transfer_A())
    for count in (103,114):
        hidden_replay(count=count)
        print("gauge",count,hidden(count=count))


def payload(data):
    return [x for x in data.decode(errors="replace").splitlines() if x.startswith("U71 ")]


def digest(data):
    return sha256(data).hexdigest()


def review(meta, data, reference):
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "app")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    s = data.decode(errors="replace")
    need("UEFI v" in s and "display: Bochs, 1920x1080" in s, "boot")
    need(meta["kernel"]+" (measured; equal" in s, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", s), "elf")
    need(s.count("Research ended") == 1 and "Research ended DONE: exit 0 " in s and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    need(payload(data) == meta["payload"] == reference, "integer replay")


def mutations(meta, data, result):
    tests = [("U71 fail 0", "U71 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
             (meta["elf"], "0"*64)]
    for row in result[:-1]:
        for k in range(2, len(row.split())):
            vals = row.split()
            vals[k] = str(int(vals[k]) + 1)
            tests.append((row, " ".join(vals)))
    for old, new in tests:
        need(data.count(old.encode()) == 1, "ambiguous mutation")
        changed = data.replace(old.encode(), new.encode(), 1)
        altered = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            review(altered, changed, result)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(tests)

def compare_fixture(source):
    """Optional source check, parse the literal centres without executing that file."""
    import ast
    data=ast.parse(source.read_text(encoding="utf-8-sig"))
    items=[n.value for n in data.body if isinstance(n,ast.Assign)
           and any(isinstance(t,ast.Name) and t.id=="CENTERS" for t in n.targets)]
    need(len(items)==1,"source CENTERS assignment")
    centers=ast.literal_eval(items[0])
    for key in ("A","E"):
        need(tuple(centers[key])==tuple(CENTERS[key]),"changed centre "+key)
    print("U66B signed A and E centre literals match")


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--centers",type=Path,help="optional path to the frozen signed U66B fit66.py")
    source=parser.parse_args().centers
    if source:
        compare_fixture(source)
    diagnostics()
    base = HERE/"logs"/APP
    meta = json.loads(base.with_suffix(".json").read_bytes())
    trace = base.with_suffix(".serial").read_bytes()
    ref = list(replay())
    review(meta,trace,ref)
    count = mutations(meta,trace,ref)
    print(f"PASS U71 | A and E boxes | {len(ref)-1} guest rows | {count} mutations rejected")
