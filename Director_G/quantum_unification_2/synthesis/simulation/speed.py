"""Ball arithmetic check of the S8 result with a derivative in reciprocal charge.

Uses no import from the dyadic calculation. For q>=2, bound the derivative
of the numerator-stabilized leading function in t=1/q, not the secant
quotient J used in sharp.py. Near q=1, integrate before taking signs.
"""
from itertools import product
from flint import arb as R, fmpq as Q, arb_series as S, ctx

HI=(995,1010,495,195)
LO=(1005,990,505,205)
A=((50,150),(-100,100),(995,1005),(990,1010),(495,505),(195,205))


def check(c,w):
    if not c:
        raise ArithmeticError(w)


def tiles(ends,n,center=False):
    lo,hi=ends
    radius=Q(hi-lo,2000*n)
    for i in range(n):
        mid=Q(lo,1000)+(2*i+1)*radius
        v=R(mid,radius)
        check(v.contains(mid-radius) and v.contains(mid+radius),"coverage")
        yield (v,R(mid),R(radius)) if center else v


def parameters(values):
    return [R(Q(v,1000)) for v in values]


def coords(s,z,d,physical):
    if physical:
        f=5*(1+d)/6
        return s*(f*f),z*f
    return s,z


def leading(t,s,z,m,a,tau,d,ph):
    s,z=coords(s,z,d,ph)
    k=tau*R.pi()
    mi=m*(1-d)
    mf=m*(1+d)
    u=s+z*z
    y=(u+mf*mf).sqrt()
    X=(s*t*t+(2*a+t*z)**2+(mi*t)**2).sqrt()
    P=(a*a+(m*d*t)**2).sqrt()
    c=(4*z*a+t*(u+mi*mi-4*(m*d)**2))/(X+2*P)
    return ((-k*c).exp()-(-k*y).exp())/((k*y).exp()-(-k*y).exp())


def decline(p,t,s,z,ph):
    # minus first derivative of f0 in reciprocal charge
    v=leading(S([t,1]),s,z,*p,ph)
    check(v.prec>=2 and v[1].is_finite(),"speed")
    return -v[1]


def dx(s,z,t,p,ph):
    k=p[2]*R.pi()
    m,a,_,d=p
    s,z=coords(s,z,d,ph)
    v=s+(m*(1-d))**2
    X=(t*t*v+(2*a+t*z)**2).sqrt()
    P=(a*a+(m*d*t)**2).sqrt()
    C=(4*z*a+t*(z*z+v-4*(m*d)**2))/(X+2*P)
    Y=(s+z*z+(m*(1+d))**2).sqrt()
    D=(v+z*z-4*(m*d)**2-C*((2*a*z+t*(z*z+v))/X+2*t*(m*d)**2/P))/(X+2*P)
    return D*k*(-k*C).exp()/((k*Y).exp()-(-k*Y).exp())

def velocity(ph,n,depth):
    hi=parameters(HI)
    lo=parameters(LO)
    a=Q(10647,10000)
    def diff(x,y,r):
        return dx(x,y,r,hi,ph)-a*dx(x,y,r,lo,ph)
    ns,nz,nt=n,2*n,depth
    lower=[]
    for t,r,tr in tiles((0,500),nt,True):
        bound=R(0)
        for (s,x,sr),(z,y,zr) in product(tiles(A[0],ns,True),tiles(A[1],nz,True)):
            # Degree-one Taylor enclosure in the joint cell. Linear
            # x,y terms integrate to zero. Remainder uses pure second
            # partials only via iterated one-variable Taylor rules.
            m=diff(x,y,r)
            alt=decline(hi,r,x,y,ph)-a*decline(lo,r,x,y,ph)
            check(m.overlaps(alt),"derivative consistency")
            grad=diff(x,y,S([r,1]))
            check(grad.prec>=3,"expansion order")
            ww=abs(grad[1])*tr
            ww+=abs(diff(x,y,S([t,1]))[2])*tr**2
            ww+=abs(diff(S([s,1]),z,t)[2])*sr**2
            ww+=abs(diff(x,S([z,1]),t)[2])*zr**2
            bound+=(m-ww)/(ns*nz)
        lower.append(bound.lower())
    print('Lower derivative bound before tail',min(lower))
    check(all(v>Q(1,5000) for v in lower),'speed bound')

def response(q,s,z,m,a,tau,d,ph):
    s,z=coords(s,z,d,ph)
    m1,m2=m*(1-d),m*(1+d)
    k=tau*R.pi()
    h=a*q
    x=(s+(z+2*h)**2+m1*m1).sqrt()
    y=(s+z*z+m2*m2).sqrt()
    r=(h*h+(m*d)**2).sqrt()
    # Avoid cancellation of the small neutral factor.
    if q==0:
        w=(s+z*z)*(1/(x+m1)-1/(y+m2))
        c=x-2*m*d
    else:
        w=x+2*r-y
        c=z+(s+m1*m1)/(x+z+2*h)-(2*(m*d)**2)/(r+h)
    def g(u): return 1-(-u*k).exp()
    return (-k*(c+y)).exp()*g(w)*g(y-c)/(g(2*x)*g(2*y))


def grad(f,params,i):
    v=list(params)
    v[i]=S([params[i],1])
    r=f(*v)
    check(r.prec>=2 and r[1].is_finite(),"series")
    return r[1]


def corners(ph,n=14):
    par=[next(tiles(a,1)) for a in A[2:]]
    grid=list(product(tiles(A[0],n),tiles(A[1],n*2)))
    def total(q,vals,i):
        y=lambda *v:sum(response(q,s,z,*v,ph) for s,z in grid)/len(grid)
        return grad(y,vals,i)
    weights=[(1,0,0,0,0),(22,24,24,8,12),(2,54,12,10,12)]
    for i in range(4):
        sections=[par] if i!=3 else product(
            *(tiles(ends,nsub) for ends,nsub in zip(A[2:],(1,2,1,2),strict=True)))
        for sub in sections:
            estimates=[0 if i==1 and q==0 else total(q,sub,i) for q in range(5)]
            if i==0:
                check(all(t<0 for t in estimates),"mass")
            if i!=3:
                check(estimates[1]*(-1,1,-1)[i]>0,"q=1 partial")
            for j,ws in enumerate(weights):
                sign=((-1,0,-1,1),(-1,1,-1,-1),(-1,1,-1,-1))[j][i]
                v=sum(x*y for x,y in zip(ws,estimates,strict=True))
                if sign and not v*sign>0:
                    print("unsettled",i,j,v,flush=True)
                    raise ArithmeticError("sign")
    for point,d0 in product([HI,LO],tiles(A[-1],2)):
        d=total(1,parameters(point)[:3]+[d0],3)
        check(abs(d)<Q(15,1000) if ph else d>0,"low charge")
    print("All extrema signs",len(grid),flush=True)


def monotone(ph,n=5):
    p=[next(tiles(a,1)) for a in A[2:]]
    grid=list(product(tiles(A[0],n),tiles(A[1],n*2),tiles((0,500),n*2)))
    for s,z,t in grid:
        def f(*v):return leading(t,s,z,*v,ph)
        val=f(*p)
        check(val>0,"value")
        for i in (0,2,3):
            r=grad(f,p,i)/val
            if not r<Q(-1,100):
                print(i,r,flush=True)
                raise ArithmeticError("derivative")
    print("High-charge corner signs",len(grid),flush=True)

def direct(q,s,z,m,a,tau,d,ph):
    s,z=coords(s,z,d,ph)
    h=q*a
    k=tau*R.pi()
    x=k*(s+(z+2*h)**2+(m*(1-d))**2).sqrt()
    y=k*(s+z*z+(m*(1+d))**2).sqrt()
    r=2*k*((m*d)**2+h*h).sqrt()
    return (r.exp()+(-r).exp()-(x-y).exp()-(y-x).exp())/(
        (x.exp()-(-x).exp())*(y.exp()-(-y).exp()))


def gauss(q,P,ph,n=6):
    p=parameters(P)
    def f(x,y):
        if q==None:
            return leading(R(0),x,y,*p,ph)
        return direct(q,x,y,*p,ph)
    def sixth(a):
        check(a.prec==7 and a[6].is_finite(),"sixth coefficient")
        return a[6].abs_upper()
    v=R(Q(3,5)).sqrt()
    rule=[(-v,5),(0,8),(v,5)]
    w=R(0)
    for (s,x,h),(z,y,k) in product(tiles(A[0],n,True),tiles(A[1],n,True)):
        mean=sum(i*j*f(x+u*h,y+t*k) for (u,i),(t,j) in product(rule,repeat=2))/324
        err=sixth(f(S([s,1]),z))*h**6+sixth(f(s,S([z,1])))*k**6
        w+=mean+R(0,(err*Q(46,175)).abs_upper())
    return w/(n*n)


def values(ph):
    h=gauss(None,HI,ph)
    l=gauss(None,LO,ph)
    h0=gauss(0,(*HI[:3],205),ph)
    l0=gauss(0,(*LO[:3],195),ph)
    a=(h-h0)/(l-l0)
    b=h0/l0-a
    x,y=(Q(1064633,10**6),Q(132798,10**6)) if ph else (Q(1063859,10**6),Q(119520,10**6))
    if ph:
        R1=gauss(1,(*HI[:3],200),ph)+Q(75,10**6)
        r1=gauss(1,(*LO[:3],200),ph)-Q(75,10**6)
    else:
        R1,r1=gauss(1,(*HI[:3],205),ph),gauss(1,(*LO[:3],195),ph)
    U=sum(v*gauss(i,HI,ph) for i,v in enumerate((22,24,24,8,12)))
    L=sum(v*gauss(i,LO,ph) for i,v in enumerate((2,54,12,10,12)))
    V=90*h0
    print("Endpoint values",h0,l0,h,l)
    print("Vertex",a,b,"unit gap",a*r1+b*l0-R1)
    check(0<a<x and 0<b<y and x<Q(10647,10000),"rounding")
    check(U>V and V*l>U*l0 and l>l0>0,"cone")
    check(a*r1+b*l0>R1 and r1>0,"unit separation")
    check(0<h0<Q(18,10000) and R1<Q(13,100) and h<Q(13,100),"nominal bounds")
    check(r1>Q(92,1000),"nonzero floor")
    check(l0>Q(146,100000),"neutral floor")
    H=x*U+y*V
    D=Q(49,50)*L-Q(2601,2450)*H
    e=(L.sqrt()-H.sqrt())/(L.sqrt()+H.sqrt())
    n=D/(2*D+90*(Q(2601,2450)*(x+y)-Q(49,50)))
    print("Rounded margin, error and population cutoffs",D,e,n,flush=True)
    check(D>(Q(75,1000) if ph else Q(95,1000)),"margin")
    d=Q(90,7500)
    stable=Q(49,50)*(L-d)-Q(2601,2450)*((x+Q(3,1000))*(U+d)+y*V)
    print("Weighted stability",stable)
    check(stable>(Q(26,1000) if ph else Q(45,1000)),"weighted contrast")
    check(e>(Q(222,10000) if ph else Q(227,10000)),"error")
    check(n>(Q(286,100000) if ph else Q(379,100000)),"preparation")


def main():
    ctx.prec=144
    for ph in (False,True):
        ctx.cap=3
        velocity(ph,3,3)
        ctx.cap=2
        monotone(ph)
        corners(ph)
        ctx.cap=7
        values(ph)
    print("Ball arithmetic checks passed")


if __name__=="__main__":
    main()
