"""U70. Inclusion proof for the joint comparison at zero gauge insertion.

Run python -IBO -X utf8 checks/u70.py. Only the local U22 interval
primitives and three-loop polynomials are imported.
Intervals use outward-rounded binary64, never a floating comparison as
an equality test for a transcendental function.
"""
from pathlib import Path
from runpy import run_path
here=Path(__file__).resolve().parent
api=run_path(str(here.parent/"reviews"/"U22"/"certificate.py"))
I,exp,log,sqrt,need=(api[k] for k in ("I","iexp","ilog","isqrt","need"))
c=api["model"]
pi=I(3.141592653589792,3.141592653589794)
scale=8*pi*pi
e=1/(2*scale)
slack=I(-1.e-11,1.e-11)


def meet(x,y):
    if max(x.l,y.l)>min(x.h,y.h):
        raise ArithmeticError(("miss",x,y))
    return I(max(x.l,y.l),min(x.h,y.h))


def proj(v):
    x,y,z=v[:3]
    return (4*(-5*x+12*y-7*z)/15,-5*x+3*y+2*z)


def divide(x,n):
    for i in range(n):
        a=(I(x.l)*(n-i)+I(x.h)*i)/n
        b=(I(x.l)*(n-1-i)+I(x.h)*(i+1))/n
        yield I(a.l,b.h)


def initial(s,mt=I(17238,17300)/100):
    # 200 GeV gauge interpolation with the displayed decimal coefficients.
    t=mt-I(345)/2
    h=-I(3)/2
    u=1000*s-I(1179)/10
    g3=I(11525136966)/10**10*(1+(37875*u-398*t-107*u*u)/10**7+25*h/10**9)
    g2=I(64683244428)/10**11*(1+(5735*t-597*u-85*h+19*t*t)/10**8-78*t*u/10**9)
    gy=I(35885152738)/10**11*(1+(-2609*t+329*u+26*h)/10**8)
    return tuple(scale/(a+slack) for a in (5*gy**2/3,g2**2,g3**2))


def low_beta(t,w,g):
    x,y,z=t
    H=I(0.,.9001)
    A=I(-.2001,.2001)
    # Project the higher-order terms before bounding them.
    comb=(-I(112)/25*x+(100+1024*w)*y/15+(376-448*g)*z/5+6*H/5)
    higher=c["sm3"](x,y,z,H,A)
    raw=(I(41)/10+e*(44*z/5+27*y/10+199*x/50-17*H/10+e*higher[0]),
         -I(19)/6+I(4*w)/3+e*(12*z+(I(35)/6+I(64*w)/3)*y+
                              9*x/10-3*H/2+e*higher[1]),
         -7+2*g+e*((-26+48*g)*z+9*y/2+11*x/10-2*H+e*higher[2]))
    coeff=-15*x+(13+64*w)*y+(-60+96*g)*z
    hf,hk=proj(higher)
    return [a+slack for a in raw[:3]], e*(comb+e*hf)+slack, e*(coeff+e*hk)+slack


def transfer(X,dt,rate,box):
    # Interval Euler at inverse couplings, with a whole tube rate check.
    need(dt.l>=-1.e-12 and dt.h>=0,"negative duration")
    full=I(0.,dt.h)
    for outer in (True,False):
        enclosed=box if outer else tube
        result=rate(enclosed)
        v=tuple(x-dt*r for x,r in zip(X,result[0]))
        tube=tuple(scale/(x-full*r) for x,r in zip(X,result[0]))
        need(all(b.l<t.l and t.h<b.h for t,b in zip(tube,box)),("tube",tube))
    return v,result,tube

lowbox=(I(.19,.29),I(.34,.45),I(.60,1.40))
def low(X,span,w,g,n=12):
    s=span/n
    adj=ka=I(0.)
    wr=gr=I(0.)
    for _ in range(n):
        X,(_,corr,ck),q=transfer(X,s,lambda v:low_beta(v,w,g),lowbox)
        adj+=corr*s
        ka+=ck*s
        if w: wr+=6*q[1]*s/scale
        if g: gr+=9*q[2]*s/scale
    return X,adj,ka,wr,gr


def high_beta(t):
    x,y,z=t
    H=I(.17999,1.)
    b=(I(33)/5+e*(199*x/25+27*y/5+88*z/5-26*H/5),
       1+e*(9*x/5+25*y+24*z-6*H),
       -3+e*(11*x/5+9*y+14*z-4*H))
    comb=-224*x/25+56*y+136*z/5-24*H/5
    return [v+slack for v in b],e*comb+slack,e*(-30*x+66*y+12*z)+slack

midbox=(I(.19,.61),I(.33,.54),I(.30,1.1))
def mid(X,span,n=40):
    adj=ka=I(0.)
    s=span/n
    for _ in range(n):
        X,(_,corr,ck),q=transfer(X,s,high_beta,midbox)
        adj+=corr*s
        ka+=ck*s
    return X,adj,ka


def deltas():
    sl=log(I(.25,1.601))
    H=5*log(I(.5,2.)+slack)/6
    return (I(3)/5*(-H-sl*5/3),I(1)/3-H-sl,I(1)/2-sl)


def coarse():
    # Independent starting boxes. First exit is forbidden before m<=1.e7.
    initial_box=initial(I(.11699,.11901))
    big=(I(.19,.29),I(.34,.45),I(.55,1.4))
    tlog=log(I(1.e7/200))
    flow=[low_beta(big,w,g)[0] for w,g in ((0,0),(1,0),(1,1))]
    envelope=[I(min(x.l for x in p),max(x.h for x in p)) for p in zip(*flow)]
    whole=[scale/(x-I(0.,tlog.h)*r) for x,r in zip(initial_box,envelope)]
    need(all(a.inside(b) for a,b in zip(whole,big)),("broad gauge flow",whole))
    ht=tuple(scale/(scale/x-a) for x,a in zip(whole,deltas()))
    v=1/(e*ht[1]*I(1.22,2.601)*exp(6*whole[1]*I(0.,log(I(1.e7/2600)).h)/scale))
    y=-log(3*e*ht[2])/(1+9*whole[2]/scale)
    need(v.inside(I(81.43,464.28)) and y.inside(I(2.701,4.699)),
         ("running masses",v,y))
    # For g^2<=4*pi the x2 condition is strictly decreasing in g.
    need((scale/(I(.55)**2)+2*log(I(.55)/1.5)).l>230 and
         (scale/(I(.76)**2)+2*log(I(.76)/.0999)).h<150,"coarse g5")
    kk=3*log((I(1.601)+.25)/(2*sqrt(I(1.601)*.25)))
    need(kk.h<1.29,"scalar K")
    need((I(3)/5*2*log(I(16))/15).l>.221,"L minimum")
    print("Coarse m/W and log(m/G)",v,y)


def scalar_projection(n=512):
    def h(r):
        need(r.l>0 and r.h<2.5,"arithmetic-mean ratio")
        return (7*log((1+r)/2)-5*log(r))/15
    low=1.
    for f in divide(I(-.07301,.13001),n):
        r=(1-2*f/3)/(1+f)
        # z<=.24, T in [.32,1.44]. The ratio is fractional linear in T.
        r3=max(((T+I(24)/300-2*f/3)/(T+f)).h for T in (I(32)/100,I(144)/100))
        v=2*h(I(r.h))+h(I(r3))+I(3)/5*log((1-f/2)/(1+f/3))
        low=min(low,v.l)
    need(low>-.026099,("scalar projection",low))
    print("Lower bound on scalar projection",low)


def high_checks():
    # Numerical inequalities used in the analytic comparison. All statements
    # use strict slack. B is the upper coefficient in the logistic comparison.
    b=I(941)/50
    k=I(106)/5
    s0=I(15)/1000
    s1=I(24)/1000
    cap=I(12567)/1000
    d0=exp(b*s0)
    v=1+k*cap/b*(d0-1)
    need(cap.l>(4*pi).h and (log(v)/k).h<.08159 and
         (cap*d0/v).h<2.999,"integral tangent")
    need(exp(-18*s0).inside(I(.763001,.769999)) and
         exp(-18*s1).l>.649001 and
         ((1-exp(-18*s1))/3).h<.116999,"top loss")
    pe=I(366)/10000
    p0=pe+3*s0
    p1=pe+3*s1
    need((1-exp(-k*p1)).h<.90099 and
         exp(-k*p0).h<.17999,"scalar decay")
    need(exp(I(576)/125*s1).h<1.11999 and
         exp(I(576)/125*s0-I(48)/5*p0).h<.489999,"Z chord")
    # The r inequality gives h>=1.16 via the independent Phi bound.
    need((I(66)**2/10000/10*exp(I(5)/4*I(29)/10)).l>((I(116)/100)**3).h,
         "Higgs coupling lower end")
    base=(I(66)/100)**2
    need((base/(1+6*base*s1)).l>.405001 and
         (base*(1-3*base*s1)).l>.421001,"g5 evolution")
    need((I(9)/100*exp(6*p0-21*s0)).h<.11999 and
         exp(I(96)/10*s1).h<1.9999,"adjoint limits")


def measure(as5,W=I(2800.),cells=None,steps=16):
    weak=initial(as5)
    F,K=proj(weak)
    w=log(W/200)
    lowW,a,aK,_,_=low(weak,w,0,0,steps)
    delta=deltas()
    def calc(s,y,n):
        after,b,bK,r,_=low(lowW,meet(s-y,I(0.,8.)),1,0,n)
        last,ff,fK,r1,q=low(after,y,1,1,n)
        Xm=tuple(v-D for v,D in zip(last,delta))
        u=log(Xm[2]/(3*e*scale))-q
        w0=Xm[1]/(e*scale)*exp(-r-r1)
        return Xm,b+ff+a,bK+fK+aK,u,w0
    ret=[]
    lims=[]
    cells=cells or [228,335,405,470,540,600,645,675,700,720,732,741,747,
                    752,756,759,762,765,770,778,790,805,832,865,920,1000,1130,1300]
    need(cells[0]==228 and cells[-1]==1300 and
         all(a<b for a,b in zip(cells,cells[1:])),"coverage in m/W")
    for a0,b0 in zip(cells,cells[1:]):
        v=I(a0*1000.,b0*1000.)/2800
        m=v*W
        s=log(v)
        d=s+w
        y=I(2.7,4.7)
        for n in (2,3,steps,steps):
            Xm,b,bK,u,w0=calc(s,y,n)
            y=meet(y,u)
        lcap=w0/v-1
        # If L/m is too small even for the endpoint at this p and
        # m_A/m=1/2, the actual p is larger. Subintervals in p are closed.
        if lcap.h < .221:
            continue
        p=I(.5)
        for pct in range(51,201):
            bound=I(pct)/100
            a4=I(3)/5*bound*log((bound*2)**2)/((bound*2)**2-1)
            if lcap.h>=a4.l:
                break
            p=bound
        y_min=I(max(.50,(lcap*5/4).l))
        Ksf=I(0.,1.301)
        k=K+4*(w+d-y)-2+Ksf-bK
        Fm=F-26*s/15+38*w/15+56*y/15-b-I(2)/15
        span=I(0.,log(I(2.401e17)/m).h)
        g5=I(.55,.76)
        ell=I(.10,1.5)+slack
        for n in (4,7,steps*2):
            up,ub,uk=mid(Xm,span,n)
            need(150<up[1].l and up[1].h<230, 'coarse g5')
            g5=meet(g5,sqrt(scale/(up[1]-2*log(g5/ell))))
            x=exp((12*log(g5/ell)-k+uk)/36-log(I(1.e16/200)))
            span=meet(span,log(1.e16*x/m))
        for retry in range(2):
            if retry:
                ell=I(.0999999,lim.h)
                up,ub,uk=mid(Xm,span,steps*2)
                g5=meet(g5,sqrt(scale/(up[1]-2*log(g5/ell))))
                x=meet(x,exp((12*log(g5/ell)-k+uk)/36-log(I(1.e16/200))))
                span=meet(span,log(1.e16*x/m))
            f=Fm-ub+8*log(p)/5+2*log(y_min)/5-I(27)/1000
            tau=log(I(2.435e18)/sqrt(I(103))/(x*1.e16))*e
            need(tau.inside(I(.015001,.023999)) and (g5**2).h<.479999,
                 ("high limits",tau,g5))
            vB=I(196)/5*I(g5.h)**2
            E=exp(-vB*I(tau.l))
            h=sqrt(1/(E/(4*pi)+I(106)/5/vB*(1-E)))
            lim=h**3/g5**2*exp(-1.25*f)
            if lim.h<.0999999:
                break
        lims.append(lim.h)
        if lim.h<.0999999:
            continue
        r=3*g5**2/h**2*exp(1.25*f)
        ret.append((f.l,x.l,x.h,g5.l,g5.h,r.l,tau.l,tau.h,lim.h))
    return ret,lims


def archives():
    from fractions import Fraction as R
    ev=run_path(str(here/"evidence.py"))
    names=ev["formal"]("PositiveBranch","U70")
    need(len(names)==27,"formal count")
    rows=ev["payload"]("U70_Shift")
    q=10**8
    def scaled(v):
        return int(q*v)
    def multiply(x,y):
        need(0<x*y<10**18,"product range")
        return x*y//q
    def block(r):
        v=scaled((1+r)/2)
        b=multiply(v,v)
        for _ in range(5):
            b=multiply(b,scaled((1+1/r)/2))
        return b
    def ideal(r):
        return ((1+r)/2)**7/r**5
    expected=[]
    bottom=q
    for i in range(-73,130):
        a,b=R(i,1000),R(i+1,1000)
        k=(1-2*a/3)/(1+a)
        r=max((v+R(8,100)-2*a/3)/(v+a) for v in (R(32,100),R(144,100)))
        c=(1-b/2)/(1+b/3)
        need(0<k<R(5,2) and 0<r<R(5,2),"ratios")
        x,y,z=block(k),block(r),scaled(c)
        p=multiply(multiply(x,x),y)
        for _ in range(9):
            p=multiply(p,z)
        need(R(67,100)<R(p,q)<=ideal(k)**2*ideal(r)*c**9,"product")
        bottom=min(bottom,p)
        expected.append(" ".join(map(str,(i,x,y,z,p))))
    need(rows==expected and bottom==67325561,"guest scalar logs")
    need((1+I(405)/1000+(I(405)/1000)**2/2+(I(405)/1000)**3/6).l>
         (I(100)/67).h,"positive Taylor bound")
    print("PASS",len(rows),"guest rows, minimum product numerator",bottom,
          "and",len(names),"archived Lean declarations")


def regions():
    # Exact integral endpoints. The coupling coordinate is in millionths.
    strips=[(117000,117120,[2600,2650,2750,3100]),
            (117120,117500,[2600,2750,3100]),
            (117500,118000,[2600,3100]),
            (118000,118100,[2600,2650,2750,3100]),
            (118100,118300,[2600,2800,3100]),
            (118300,119000,[2600,3100])]
    prev=117000
    for a,b,points in strips:
        need(a==prev<b and points[0]==2600 and points[-1]==3100,"strip")
        prev=b
        for x,y in zip(points,points[1:]):
            need(x<y,"gap in wino interval")
            yield a,b,x,y
    need(prev==119000,"last strip")


def proof(steps=24):
    coarse()
    scalar_projection()
    high_checks()
    count=0
    for a,b,x,y in regions():
        ret,lim=measure(I(a,b)/10**6,I(x,y),steps=steps)
        count+=1
        need(lim,"no tested log cell")
        if a>=118000:
            need(not ret and max(lim)<.099499,("upper strip",a,x,lim))
        values=[]
        if ret:
            values=[fn(v) for fn,v in zip((min,min,max,min,max,min,min,max,max),zip(*ret))]
            f,xl,xh,gl,gh,r,tl,th,le=values
            need(f>2.9001 and 1.<xl<xh<2. and gl>.66001 and gh<.68999 and
                 r>18.7001 and tl>.01501 and th<.02399 and le<.26999,
                 ("undecided lower strip",a,x,values))
        # Table values are for display. No decision uses a rounded number.
        print(a,b,x,y,len(lim),len(ret),round(max(lim),7),
              *[round(v,6) for v in values],flush=True)
    need(count==12,"region count")
    print("PASS U70 continuous necessary conditions",count,"rectangles")

if __name__=="__main__":
    archives()
    proof()
