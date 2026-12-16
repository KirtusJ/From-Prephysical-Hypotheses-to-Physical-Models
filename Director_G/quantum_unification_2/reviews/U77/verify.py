"""U77. High input, matched Higgs Hessian and remote D-flat checks, standard library."""
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import re

APP = "U77_Curvature"
HERE = Path(__file__).resolve().parent


def need(test,label):
    if not test:
        raise RuntimeError(label)


class Jet(tuple):
    """Coefficients of a path through third order."""
    def __new__(cls,x=0,y=0,z=0,w=0):
        if isinstance(x,Jet):
            return x
        return tuple.__new__(cls,(x,y,z,w))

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
        if not isinstance(y,Jet):
            return Jet(*(a*y for a in self))
        return Jet(*(sum(self[i]*y[n-i] for i in range(n+1)) for n in range(4)))

    __rmul__=__mul__

    def __truediv__(self,n):
        return self*F(1,n)


@lru_cache(maxsize=256,typed=True)
def bounds(v,scale):
    if isinstance(v,int):
        return v*scale,v*scale
    t=F(str(v))*scale
    return t.numerator//t.denominator,-((-t.numerator)//t.denominator)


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
            self.l,self.h=bounds(l,self.scale)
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


def flow(x,t,n,rhs,save):
    # First-exit tube and fourth-order Taylor remainder on each segment.
    def jet(v,slope):
        j=rhs(tuple(Jet(a,b) for a,b in zip(v,slope)))
        return tuple(p[1]/2 for p in j)
    h=t/n
    for _ in range(n):
        f=rhs(x)
        radius=[(2*y.norm()+Band(.1).h)*h.norm()//Band.scale for y in f]
        box=tuple(Band(a.l-r,a.h+r) for a,r in zip(x,radius))
        save.append(box)
        d=rhs(box)
        need(all((p*h).norm()<r for p,r in zip(d,radius)), "tube inclusion")
        q,bound=jet(x,f),jet(box,d)
        def cubic(v,one,two):
            t=rhs(tuple(Jet(a,p,z) for a,p,z in zip(v,one,two)))
            return tuple(w[2]/3 for w in t)
        r,c=cubic(x,f,q),cubic(box,d,bound)
        j=rhs(tuple(Jet(a,p,z,k) for a,p,z,k in zip(box,d,bound,c)))
        x=tuple(u+h*(s+h*(z+h*(k+h*p[3]/4))) for u,s,z,k,p in zip(x,f,q,r,j))
    return x


def root(v):
    a=Band(v)
    need(a.l>=0,"square root")
    return Band(isqrt(a.l*Band.scale),isqrt(a.h*Band.scale)+1)


def bracket(a,b):
    return Band(Band(a).l,Band(b).h)


def between(x,a,b,label):
    need(Band(a).h<x.l and x.h<Band(b).l,(label,x,a,b))


def high(v):
    G,Y,P,J,U,D,S,T,Z,K=v
    top=-6*Y*(U+2*T)
    pair=-P*(U+D+S)
    a=-3*Y+9.6*(G-P)
    b=-P-4.2*J+10*G
    return [6*G*G,Y*(38.4*G-18*Y-9.6*P),2*P*(a+b),6*J*b,
            top+9.6*pair,9.6*pair,2*pair-25.2*J*S,top,Z*a,2*K*b]

def low(v):
    a,b,c,Y,Q,E=v
    return [-13.2*a*a,-2*b*b,6*c*c,Y*(26*a/15+6*b+32*c/3-12*Y),
            Q*(.6*a+3*b-3*Y),-12*E*Y]


def higgs(u,d,x,b):
    a,c=u+x*x,d+x*x
    t=a+c
    return t,a*c-b*b,(t+root((a-c)*(a-c)+4*b*b))/2


def trajectory(h,ell,n=72,test=False,echo=False,count=103,center=False):
    m=Band(10**6)
    X=Band(6*10**15)
    g,y,t,s,T0=map(Band,(.635,.54,2.4,.82,1.15))
    eps=eta_band()
    ds=interval_log(Band(2435)/6/root(count))*eps
    dt=interval_log(X/m)*eps
    zeta=Band(91.1876)*Band(91.1876)/(2*m*m)
    upper,lower=[],[]
    H=(g*g,y*y,h*h,ell*ell,s,s,Band(1),T0,Band(1),Band(1))
    G,Y,P,J,U,D,S,T,Z,K=flow(H,ds,n,high,upper)
    a,b,c,Y0,R,E=flow((G,G,G,Y,Band(1),Band(1)),dt,n,low,lower)
    r=3*root(P/J)
    W=U+2*T
    trace=(U-D)*(a/G-1)
    u,d=U+(E-1)*W/2+trace/22,D-trace/22
    x=-root((d-t*t*u)/(t*t-1)-zeta)
    yy=u+d+2*x*x
    b0=-t*yy/(1+t*t)
    xX,bX=x/R,b0/R
    delta=r*(2*K-1-S)
    xI=(xX-r*(K-1))/Z
    bI=(bX-delta)/Z
    lam=(2*xI-bI)/3
    TI,detI,eI=higgs(s,s,xI,bI)
    TX,detX,eX=higgs(U,D,xX,bX)
    tau=6*root(K)/(5*root(G)*2435)
    if echo:
        print("h,ell",h,ell)
        print("X",root(G),root(Y),root(P),root(J),U,D,S,T,Z,K,delta)
        print("I",xI,bI,TI,detI,eI,lam,tau)
        print("match",xX,bX,TX,detX,eX)
        print("low",x,b0,root(yy),u,d,R,E)
    lim=delta-bX-2*Z
    if center:
        vals=[Z,K,S,delta,-xI,-bI,TI,eI,-xX,-bX,detX,-x,-b0,root(yy)]
        def milli(v):
            a,b=((x*1000+Band.scale//2)//Band.scale for x in (v.l,v.h))
            need(a==b,("round",v))
            return a
        return [milli(v) for v in vals]
    if not test:
        return lam
    # All lower tubes must have decreasing determinant and positive D-flat
    # coefficient. The tree origin itself has a negative determinant at m.
    hist=[]
    for box in lower:
        G1,G2,G3,Yt,Rt,Et=box
        d1,_,_,_,dR,dE=low(box)
        ti=(U-D)*(G1/G-1)
        dti=(U-D)*d1/G
        ut,dt=U+(Et-1)*W/2+ti/22,D-ti/22
        du,dd=dE*W/2+dti/22,-dti/22
        xt,bt=Rt*xX,Rt*bX
        dx,db=dR*xX,dR*bX
        aa,cc=ut+xt*xt,dt+xt*xt
        dA,dC=du+2*dx*xt,dd+2*dx*xt
        Tt,dett,e=higgs(ut,dt,xt,bt)
        deriv=dA*cc+aa*dC-2*bt*db
        flat=Tt+2*bt
        Q3=T+(Et-1)*W/6+ti/66
        U3=T+(Et-1)*W/3-2*ti/33
        hist.append((deriv,flat,e,Tt,Q3,U3,xt,bt,dA+dC+2*db))
    ranges=[Band(min(v.l for v in col),max(v.h for v in col)) for col in zip(*hist)]
    if echo:
        print("all lower",*ranges)
    for z,lo,hi in zip(ranges,(-5,.25,.9,.91,.8,.57,-.72,-.45,-5.5),(-2,1,1.28,1.75,1.08,1.08,-.58,-.3,-2.5)):
        between(z,lo,hi,"lower arc")
    for box in upper:
        for y in box:
            between(y,.18,1.61,"upper flow")
    for z,lo,hi in [(root(P),.7,1.03),(root(J),.61,.84),(xI,-1.04,-.83),
                    (bI,-2.30,-2.05),(TI,3,3.8),(eI,3.78,3.97),
                    (detI,-3,-.68),(xX,-.68,-.59),(bX,-.39,-.31),
                    (detX,.39,.59),(root(yy),.96,1.05),(tau,.00074,.00081),
                    (delta,1.52,1.59),(lim,.05,.25)]:
        between(z,lo,hi,"assignment")
    if h.l<Band.scale:
        need(lam.l<0<lam.h,"constant GM")
        lam=Band(0)
    else:
        between(lam,.19,.21,"contact")
    if echo:
        print("matched bilinear slack",lim)
    if count==103:
        key=(.3279693,.55460346,.39473853,.428434,.549121,1.029313,.60230,.37774)
        if h.l>Band.scale:
            key=(.28356364,1.03557817,.68016997,.209771,.315337,1.044434,.669985,.31967)
        for value,base in zip((G,Y,P,J,U,D,T,-xX,-bX),(.42737676418,*key)):
            need((value-base).norm()<Band(.00001).l,"U78 interface")
    remote(tau,ell,h,xI,lam,echo)
    return ranges


def remote(tau,ell,h,c,lam,echo):
    # Dimensionless Planck coordinates. Equal Higgs soft entries at I.
    v,k=Band(.04),Band(.06)
    omega=Band(1)/(2435*10**9)
    Z=1-k*v*v
    C=c-lam*v*v
    R=Band(2)/v+v
    W0=1+v*v/3+(4*R+2+v*v)*v*v/18
    def state(r):
        # Direct traces in terms of the SU(4)-symmetric diagonal expectation.
        A=(r+3)/4
        p=root(5*A*(3*A-1)*ell/h)
        z=tau*p
        f=10*A*A-20*A*A*A-5
        w=tau*tau*tau*(ell*f-h*p*p*(3-4*A))+omega*W0
        return A,p,z,w,r+(Z-C)*w/(tau*h)
    left=state(Band(0))
    right=state(Band(.00004))
    need(left[-1].h<0<right[-1].l,"AdS bracket")
    r=bracket(0,.00004)
    A,p,z,w,_=state(r)
    nr=2*(Z-C)*z*z-v*v
    whidden=root(3)*(1+(1+v*v)/3)/v
    fermion=omega*whidden/((1+2*(k-lam)*z*z)*(-w))
    between(fermion,0,.02,"hidden AdS fermion")
    between(nr,-.002,0,"K at second stationary point")
    between(-w/omega,4000,10000,"AdS scale")
    between(-w/tau,0,.000005,"small AdS corrections")
    between(z,0,.002,"Higgs expectation")
    between(root(20)*A*tau,0,.003,"adjoint expectation")
    # Rigid chiral masses in V units, canonical Higgs metric.
    a=(1-6*A)*ell
    b=4*h*p/root(10*Z)
    d=h*r/Z
    min_singlet=(b*b-a*d)/root(a*a+2*b*b+d*d)
    between(min_singlet,.5,3,"two uneaten singlets")
    between((1+2*A)*ell,1.3,3,"unbroken adjoint")
    between((3+A)*h/Z,2.7,6,"remaining four")
    between(Band(.635)*root(8*Z*p*p/5),1,2,"diagonal vector")
    between(Band(.635)*5*A,2,3,"off-diagonal vector lower")
    correction=(-w/tau)*(2+2*(Z-C)*(Z-C)*z*z/Z)
    between(correction,0,.00002,"chiral mass perturbation")
    # D-flat configuration with the original hidden expectation held fixed.
    z=left[2]
    wstar=left[3]-omega*(W0-1)
    q=omega/(-wstar)
    between(q,0,.00025,"fixed hidden scale")
    # Cross metric bound 2*|k-lam|*v*z, hidden correction 2*|k-lam|*z^2.
    need((2*(k-lam)*z*z).norm()+(2*(k-lam)*z*v).norm()<Band(.01).l,"metric")
    v1=v*(1+2*(k-lam)*z*z+q)
    ratio=(2*(1-c)*(1-c)*z*z+v1*v1+3*q*q)/Band(.99)
    between(ratio,0,.01,"fixed hidden energy")
    if echo:
        print("AdS scale factor, hidden fermion, singlet margin, fixed-Q upper",
              -w/omega,fermion,min_singlet,ratio)


def controls():
    for count,lo,hi in ((103,.746849,.7468516),(114,.7523,.7528)):
        print("species",count)
        x,y=(trajectory(Band(h),Band(.54),count=count) for h in (lo,hi))
        print("GM residual",x,y)
        need(x.h<0<y.l,"GM existence")
        trajectory(bracket(lo,hi),Band(.54),test=True,echo=True,count=count)
        trajectory(Band(1.25),Band(.82),test=True,echo=True,count=count)

def replay():
    def row(label,*values):
        return "U77 "+label+" "+" ".join(map(str,values))
    for lower in (64,80):
        cells=sum(max(0,min(144,(40000-2*p*p-100*u)//100)-lower+1)
                  for u,p in product(range(lower,145),range(50,121)))
        a=100*lower+2500
        yield row("caps",lower,cells,20000**2,(40000-a)**2,(14400-a)**2)
    for count,h in ((103,.74685),(114,.75244)):
        for h0,ell in ((h,.54),(1.25,.82)):
            vals=trajectory(Band(h0),Band(ell),count=count,n=96,center=True)
            yield row("point",count,int(F(str(h0))*100000),*vals)
    yield row("branch",*(-125+35*t*t+10*t**3 for t in range(-2,3)))
    yield "U77 fail 0"


def payload(data):
    return [x for x in data.decode(errors="replace").splitlines() if x.startswith("U77 ")]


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
    tests = [("U77 fail 0", "U77 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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


if __name__ == "__main__":
    controls()
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    trace=base.with_suffix(".serial").read_bytes()
    ref=list(replay())
    review(meta,trace,ref)
    n=mutations(meta,trace,ref)
    print(f"PASS U77 | {len(ref)-1} guest rows | {n} adverse edits rejected")
