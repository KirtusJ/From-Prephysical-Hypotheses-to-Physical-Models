"""Outward enclosures for the central mixed-order equation.
The binary64 boundary values, loop constant and scalar coefficients in
evolution.py define the ODE. Each interval operation is expanded by one
representable value on each side, assuming IEEE-754 round-to-nearest.
"""
from math import inf, nextafter


class I:
    __slots__=("a","b")
    def __init__(self,l,h):
        self.a=nextafter(l,-inf)
        self.b=nextafter(h,inf)
    def __repr__(self):
        return f"[{self.a!r},{self.b!r}]"
    def __neg__(self):
        return I(-self.b,-self.a)
    def __add__(self,o):
        return I(self.a+o.a,self.b+o.b) if isinstance(o,I) else I(self.a+o,self.b+o)
    __radd__=__add__
    def __sub__(self,o):
        return I(self.a-o.b,self.b-o.a) if isinstance(o,I) else I(self.a-o,self.b-o)
    def __rsub__(self,o):
        return I(o-self.b,o-self.a)
    def __mul__(self,o):
        if isinstance(o,I):
            x,y,z,w=self.a*o.a,self.b*o.b,self.b*o.a,self.a*o.b
            return I(min(x,y,z,w),max(x,y,z,w))
        return I(self.a*o,self.b*o) if o>=0 else I(self.b*o,self.a*o)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==2:
            return self*self
        if n==3:
            return self*self*self
        if n==4:
            p=self*self
            return p*p
        raise ValueError(n)
    def __truediv__(self,o):
        if isinstance(o,I):
            return self*o.recip()
        if o<=0:raise ValueError(o)
        return I(self.a/o,self.b/o)
    def recip(self):
        if self.a<=0:raise ValueError(self)
        return I(1/self.b,1/self.a)

def join(X,Y):
    return tuple(I(min(e.a,f.a),max(e.b,f.b)) for e,f in zip(X,Y))

def leg(m,X,dt,n,w,g):
    D=(4.5,3.5,7.55,12,3)
    X=tuple(x.recip() for x in X[:3])+X[3:]
    h=dt/n
    pad=[I(-d,d)*h for d in D]
    for i in range(n):
        T=tuple(x+b for x,b in zip(X,pad))
        C=tuple(e.recip() for e in T[:3])+T[3:]
        a,b,c,t,z=m.rates(C,w,g,3,True)
        f=(-a,-b,-c,C[3]*t,z)
        for d,p in zip(D,f):
            if not -d<p.a<=p.b<d:
                raise ValueError((i,d,p,X,f))
        em=h*t
        if em.b>=0:raise ValueError("top sign")
        ex=I((1+em).a,(1-em).recip().b)
        X=tuple(x+h*p for x,p in zip(X[:3],f[:3]))+(X[3]*ex,X[4]+h*z)
        Y=tuple(x.recip() for x in X[:3])+X[3:]
        yield Y,C


def duration(m,num,den):
    # 2*LOOP*log(num/den) via log(2) and 20 terms in log((1+a)/(1-a)).
    def estimate(n,d):
        a=I(n-d,n-d)/(n+d)
        p=a
        s=I(0,0)
        for j in range(20):
            s=s+p*2/(2*j+1)
            p=p*a*a
        if not 0<=a.b<.34:
            raise ValueError("atanh argument")
        return s+I(0,1e-19)  # 2*.34^41/(41*(1-.34^2)) < 1e-19
    k=0
    while num>2*den:
        den*=2
        k+=1
    return (estimate(2,1)*k+estimate(num,den))*2*m.LOOP


def end(m,X,d,n,w,g):
    for A,T in leg(m,X,d,n,w,g):
        pass
    return A


def boxes(m,X):
    # M from 0.1 to 10 PeV moves the first threshold by a factor 100.
    X=end(m,X,duration(m,7,5),14,0,0)
    dt=duration(m,100,1)/24
    s=duration(m,65,7)
    r=duration(m,500,13)
    for block in range(24):
        leg1=list(leg(m,X,dt,6,0,0))
        X=leg1[-1][0]
        C=leg1[0][1]
        for _,tube in leg1[1:]:
            C=join(C,tube)
        A=end(m,C,s,72,1,0)
        yield end(m,A,r,144,1,1)


def test(m,A,t):
    x,w,z,h,l=A
    b=3*x/5
    G=w+b
    loop=I(m.LOOP,m.LOOP)
    c=(1-t*t)/(1+t*t)
    D=c*c
    u=(t*t).recip()
    r=G*D/8
    reg=-b*b/4-b*w/2-(3/4-D/6)*w*w
    scal=-3*G*G*D*(1-D)/4+6*h*h*u*(1-u/12)+h*G*u*c*(3-c)/4
    elect=-r*(b+3*w)-(1-D)*(G*G+2*w*w)/2
    strong=-4*z*h*h*(3-2*u+u*u/6)
    f=r+loop*(reg+scal+elect)/2+loop*loop*strong-l
    Y=h*(1+loop*(-2*z/3+15*w/16+37*b/144+5*h*u/8))**2
    return f,Y


def need(ok,msg):
    if not ok:
        raise RuntimeError(msg)


def branch(m,j,A):
    x,w,z,h,l=A
    b=3*x/5
    G=w+b
    k=I(m.LOOP,m.LOOP)
    need(l.a>.014 and h.a>0,"lower")
    for v,lo,hi in ((x,.22,.26),(w*(1+k*w/3)**2,.36,.42),
                    (z*(1+k*z/2)**2,.60,.86)):
        need(lo<v.a<=v.b<hi,"matched gauges")
    # B D + C D(1-D) + K u + J u c(3-c), with positive B,K,J.
    B=G*(1-k*(b+3*w)/2)/8+k*w*w/12
    C=-3*k*G*G/8
    K=k*(3+8*k*z)*h*h
    J=k*h*G/8
    need(min(B.a,K.a,J.a)>0 and C.b<0,"coefficients")
    need((25*B/169+K-l).b<0,"near unity")
    need((73*(B+C)/100-K-5*J/2).a>.03,"monotonicity")
    t=I(2,2) if j<12 else I(1.5,1.5)
    f,Y=test(m,A,t)
    g,_=test(m,A,I(8,8))
    U=Y*(1+(t*t).recip())
    need(f.b<-.002 and g.a>.001 and U.b<.646,"fit and safe initial top")
    return f.b,g.a,U.b


def benchmark(m,X):
    for a,b,w,g in ((14,1,0,0),(65,7,1,0),(500,13,1,1)):
        X=end(m,X,duration(m,a,b),384,w,g)
    x,w,z,h,l=X
    t=I(11,11)/5
    nominal,_=test(m,X,t)
    need(nominal.b<-.0061,"benchmark sign")
    b=3*x/5
    G=w+b
    k=I(m.LOOP,m.LOOP)
    c=(1-t*t)/(1+t*t)
    c4=2*c*c-1
    c8=2*c4*c4-1
    D=c*c
    L=G*D/4
    p=(1-D)/4
    beta=2*L*(b+3*w)-b*b-(5-8*p)*w*w-2*b*w
    a=(k*(6*h*h+h*G*c*(3-c)/4)/2+8*k*k*z*h*h)/(t*t)
    b2=(-k*h*h/4-2*k*k*z*h*h/3)/(t**4)
    d=k*(beta/2-D*(b*b+w*w)/6)/2
    e=k*(261*x*x+630*x*w+1325*w*w-4*c4*(9*x*x+90*x*w+175*w*w)
         -9*c8*(3*x+5*w)**2)/9600
    # Both logs lie in [-1.4,1.4]. Check the whole rectangle crudely.
    shift=a*I(-.75,3)+b2*I(-1,15)+(d*I(-1.4,1.4)+e*I(-1.4,1.4))
    need((nominal+shift).b<-.0025,"ratio rectangle")
    # Recover the dependence of log(r) on the same squared mass ratio.
    def logr(n,d):
        if n<d:
            return -logr(d,n)
        return duration(m,n,d)/I(m.LOOP,m.LOOP)/2
    gains=[]
    for j in range(64):
        t0=64+15*j
        t1=t0+15
        R=I(t0,t1)/256
        S=I(logr(t0,256).a,logr(t1,256).b)
        gains.append(a*(R-1)+b2*(R*R-1)+d*S+e*I(-1.4,1.4))
    fine=nominal+I(min(g.a for g in gains),max(g.b for g in gains))
    need(fine.b<-.005 and fine.a>-.0086,"profile sign")
    return nominal,nominal+shift,fine


def certificate(m):
    initial=tuple(I(e,e) for e in m.weak())
    out=[branch(m,j,A) for j,A in enumerate(boxes(m,initial))]
    print("Worst interval f(lo), f(hi), U(lo)",
          max(a for a,b,c in out),min(b for a,b,c in out),max(c for a,b,c in out))
    print("Certified f at 1 PeV and t=2.2, coarse and refined ratio boxes",*benchmark(m,initial))
