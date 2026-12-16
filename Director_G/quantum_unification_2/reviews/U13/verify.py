import hashlib
import json
import re
import importlib.util
from fractions import Fraction as F
from math import ceil, floor, exp, factorial, log, sqrt, pi
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U13_Higgs"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()



def load_model(name,pin):
    source=HERE/(name+".py")
    need(digest(source.read_bytes().replace(b"\r\n",b"\n"))==pin,name)
    spec=importlib.util.spec_from_file_location("u13_"+name,source)
    model=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    return model


m=load_model("evolution","1582184a363d3550e41483b251073f10ab6400b2172914e2357bd36234e6a0a4")
cert=load_model("certify","01c47ad96a0cb3974c4367a283ced28fcff56e2ff0fd23bd9f38cba7b94eea80")


def analytic_checks():
    # Rational bounds using 3.1415 < pi < 22/7. Exponential partial sums
    # suffice on the two long intervals. On the short side use exp(1)<3
    # and the geometric remainder for exp(16).
    need(16*F("3.1415")**2>157 and 12<4*F("3.1415")<88/7<13,"pi")
    need(2*F(".34")**41/(41*(1-F(".34")**2))<F("1e-19"),"log remainder")
    need(sum(F("1.4")**j/factorial(j) for j in range(10))>4,"log(4)")
    need(F(".646")*F("1.529")<1,"safe branch")
    v=F(5,4)
    need(4*v*(v+1)**2/(v+2)**3>F(".73"),"derivative floor")
    for n,ratio in ((3310,220000000000),(3020,22000000000)):
        x=8*F("3.1415")**2*n/10000
        need(sum(x**j/factorial(j) for j in range(76))>ratio,"upper time")
    need(8*F(22,7)**2*F(".201")<16 and 3**16<8*10**8,"lower time")
    need(sum(F(16**j,factorial(j)) for j in range(60))
         +F(16**60,factorial(60))/(1-F(16,61))<9*10**6,"scale")
    # Gauge comparison closed by first exit from the unit cube.
    for b,row,k,lower,upper in [
            (F(33,5),(F(199,25),F(27,5),F(88,5)),F(26,5),F("6.18"),F("6.8")),
            (1,(F(9,5),25,24),6,F(".52"),F("1.33")),
            (-3,(F(11,5),9,14),4,F("-3.32"),0)]:
        need(b+sum(row)/F(157)<upper and b-k*F(12,157)>lower,"gauge bounds")
    for i,k,lim in ((".26","6.8",".63"),(".42","1.33",".52")):
        need(F(i)/(1-F(i)*F(k)*F(".331"))<F(lim),"gauge cap")
    x,y,z=map(F,(".63",".52",".86"))
    P=((16*z+6*y+6*x/5)**2/88+8*y*z+136*x*z/45+15*y*y/2+x*y+2743*x*x/450)
    need(P/157<F(".09"),"two-loop upper")
    need(13*x/15+3*y+16*z/3+16*z*z/(9*157)<F("6.71"),"two-loop lower")
    for u in (F(25,16),F(13)):
        need(12*u-F("6.71")-66*u*u/157>0,"crossing derivative")


def bound(n,cap,h,t,d):
    E=10**8
    total=0
    for j in range(n):
        a,b=F(j,10000),F(j+1,10000)
        # Integrate a rounded-down piecewise constant damping, using
        # exp(-z) <= 1/(1+z) on each step.
        p=F(13,15)/(1/F(".22")-F("6.18")*a)
        q=3/(1/F(".36")-F(".52")*a)
        r=F(16,3)/(1/F(".60")+F("3.32")*b)
        c=F(sum(floor(z*10**6) for z in (p,q,r))-d,10**6)
        need(0<c<6,"comparison monotonicity")
        total+=E
        E=ceil(E/(1+c*(b-a)))
    z=ceil(10**9*(F(6*total,10**12)+F(E,cap*10**8)))
    threshold=floor(10**9/((h/F(100))**2*(1+(10/F(t))**2)))
    need(z<threshold,"upper endpoint")
    return 0,n,cap,h,t,d,E,total,z,threshold


def crossing():
    s=0
    for i in range(400,13*256):
        u=F(i,256)
        f=u*(6*u-F("6.71")-22*u*u/157)
        s+=ceil(10**9/(256*f))
    need(s<201000000,"crossing")
    return 1,400,13*256,s


def coeffs(v,right):
    # Exact rational interpolation of the cleared sixth-degree matching
    # polynomial, with left side 0<t<1 and right side 1<t<infinity.
    x,w,z,h,l=map(F,v)
    b=3*x/5
    G=w+b
    loop=F(m.LOOP)
    def val(k):
        u=F(1,k+1) if right else F(k+1)
        c=(u-1)/(1+u)
        D=c*c
        r=G*D/8
        reg=-b*b/4-b*w/2-(F(3,4)-D/6)*w*w
        scal=-3*G*G*D*(1-D)/4+6*h*h*u*(1-u/12)+h*G*u*c*(3-c)/4
        elect=-r*(b+3*w)-(1-D)*(G*G+2*w*w)/2
        strong=-4*z*h*h*(3-2*u+u*u/6)
        f=r+loop*(reg+scal+elect)/2+loop*loop*strong-l
        need(abs(float(f)-(m.quartic(v,sqrt(1/u))-v[-1]))<1e-13,"threshold algebra")
        return f*(1+u)**4*((k+1)**6 if right else 1)
    a=[val(i) for i in range(8)]
    poly=[0]*8
    base=[1]
    for j in range(8):
        for k,bv in enumerate(base):
            poly[k]+=bv*a[0]/factorial(j)
        a=[e-d for d,e in zip(a,a[1:])]
        base=[x-j*y for x,y in zip([0]+base,base+[0])]
    need(poly[7]==0,"degree")
    signs=[int(c>0) for c in poly if c]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def box(v,t):
    """Exact list of candidates for the extrema in the mu, m_A ratio box.
    This is a box at the scalar threshold, not an inferred UV image.
    """
    x,y,z,h,l=v
    c=(1-t*t)/(1+t*t)
    G=.6*x+y
    k=m.LOOP
    base=m.quartic(v,t)
    a=(k*(6*h*h+h*G*c*(3-c)/4)/2+8*k*k*z*h*h)/t**2
    b=(-k*h*h/4-2*k*k*z*h*h/3)/t**4
    d=(m.quartic(v,t,mu=2)-base-3*a-15*b)/log(4)
    e=(m.quartic(v,t,ma=2)-base)/log(4)
    for r,s in ((.375,3.5),(.25,1),(1,.25),(1.9,.8)):
        y1=m.quartic(v,t,mu=sqrt(r),ma=sqrt(s))
        y2=base+a*(r-1)+b*(r*r-1)+d*log(r)+e*log(s)
        need(abs(y1-y2)<1e-14,"log dependence")
    roots=[.25,4.]
    if a*a>=8*b*d:
        for sign in (-1,1):
            r=(-a+sign*sqrt(a*a-8*b*d))/(4*b)
            if .25<r<4:
                roots.append(r)
    gaps=[l-m.quartic(v,t,mu=sqrt(r),ma=s) for r,s in product(roots,(.5,2.))]
    return min(gaps),max(gaps)


def corners(M):
    return [m.eft(M,mt=t,as5=s,mh=h) for t,s,h in
            product((172.39,172.99),(.117,.119),(124.9,125.3))]


def sm_check():
    v=(5*.35830**2/3,.64779**2,1.1666**2,.93690**2,.12604)
    r=m.evolve(v,2*m.LOOP*log(1.22e19/173.34),
               lambda u:m.lower(u,False,False,3,False),500)
    w=tuple(map(sqrt,r[:4]))+(r[4],)
    target=(.6154,.5055,.4873,.3825,-.0143)
    need(max(abs(a-b) for a,b in zip(w,target))<.0001,"SM long run")
    print("SM control",*[round(q,7) for q in w])


def point(i,M):
    v=m.eft(M)
    vf=m.eft(M,steps=96)
    need(max(abs(x-y) for x,y in zip(v,vf))<1.e-8,"lower step stability")
    need((coeffs(v,True),coeffs(v,False))==(1,2),"Descartes bounds")
    t=m.solve(v)
    t2=m.solve(v,.4,.6)
    need(v[-1]<m.quartic(v,.4) and v[-1]>m.quartic(v,1),"small roots")
    x,y,z,h=m.match_top(v,t)
    need(.22<x<.26 and .36<y<.42 and .6<z<.86 and h<=.72**2,"gauge envelope")
    need(t>2 and (M<1e6 or h<=.67**2),"large branch")
    xl,yl,zl,hl=m.match_top(v,t2)
    need(hl*(1+1/t2**2)>1.25**2 and (x,y,z)==(xl,yl,zl),"small branch")
    u=m.top_at(M,v,t)[3]
    uf=m.top_at(M,v,t,steps=512)[3]
    need(abs(u-uf)<1e-9,"upper step stability")
    zc,zp=m.one_loop_z(M,x,y,z)
    r1=m.top_at(M,v,t,loops=1)
    T=2*m.LOOP*log(m.HIGH/M)
    # Independent one-loop inversion and analytic gauge solution.
    for start,b,end in zip((x,y,z),(6.6,1,-3),r1[:3]):
        need(abs(start/(1-b*start*T)-end)<5e-10,"gauge solution")
    e=(zc-zp)*4*pi
    y1=e/(1/(h*(1+1/t**2))-zp)
    need(abs(y1-r1[3])<2e-9,"one-loop top solution")
    fits=[m.solve(a) for a in corners(M)]
    print("M, lambda, h_t, tree, fit, y0, yU, small branch t, y0, "
          "corner fit min/max",int(M),*[round(z,7) for z in
          (v[4],sqrt(v[3]),m.solve(v,order=0),t,sqrt(h*(1+1/t**2)),
           sqrt(u),t2,sqrt(hl*(1+1/t2**2)),min(fits),max(fits))])
    print("Additional two-loop pure top estimates",shifted(v),shifted(v,True))
    print("Alternative fits [no QCD threshold, only two-loop below M, "
          "only one-loop adjoint terms, finite EW ratios, w=0.0049]",
          *[round(a,7) for a in (m.solve(v,order=1),m.solve(m.eft(M,loops=2)),
           m.solve(m.eft(M,adjoint=False)),m.solve(v,bino=.009,wino=.0028),
           m.solve(m.eft(M,w=.0049)))])
    ts=(2,2.2,2.5,3,4,5)
    gaps=[v[4]-m.quartic(v,z) for z in ts]
    if M in (1.5e5,3.5e5,1.e6):
        for j in (ts[:3] if M==1.e6 else ts[3:]):
            a=box(v,j)
            c=[box(u,j) for u in corners(M)]
            print("M, t, gap, box, corner boxes",int(M),j,
                   *[round(k,7) for k in (v[4]-m.quartic(v,j),*a,
                            min(w[0] for w in c),max(w[1] for w in c))])
    return (2,i,*(round(1.e8*x) for x in v),int(t*1000),int(t2*1000),
            *(round(1.e5*x) for x in gaps))


def pure_top2(v,t,literal=False):
    # Pardo Vega and Villadoro Eq. (21) at Q=M, mu=m_A=M, A_t=0.
    # Test both the heavy-doublet projection and the printed Y_t convention.
    K=-.1953256
    X=-1/t
    Y=1/t if literal else t
    u=X*X
    s2=1/(1+u)
    top=9-16*u+6.5*u*u-.5*s2*u**3
    extra=(-6.5+60*K+pi*pi+u*(15-24*K)-25*u*u/4-X*Y*(12+64*K)
           +X**3*Y*(4+16*K)-Y*Y*(3+16*K)+u*Y*Y*(14/3+24*K)
           +u*u*Y*Y*(-19/12-8*K))
    raw=(top+(1-s2)*extra)/s2
    if not literal:
        calc=(6-16*K+(19/6+148*K+pi*pi)*u+(-1/12-48*K)*u*u-u**3/4)
        need(abs(raw-calc)<1e-12,"pure top threshold")
    return 1.5*m.LOOP**2*v[3]**3*raw


def shifted(v,literal=False):
    def gap(t):
        return m.quartic(v,t)+pure_top2(v,t,literal)-v[-1]
    a,b=1.,10.
    need(gap(a)<0<gap(b),"shifted fit")
    for _ in range(48):
        x=(a+b)/2
        if gap(x)<0:
            a=x
        else:
            b=x
    return b


def strong_control(M):
    nominal=m.weak()
    results=[]
    for a in (.117,.119):
        v=list(m.weak(as5=a))
        v[2]=nominal[2]
        for lo,hi,w,g in ((200,.0028*M,0,0),(.0028*M,.026*M,1,0),(.026*M,M,1,1)):
            v=m.evolve(v,2*m.LOOP*log(hi/lo),lambda u:m.lower(u,w,g,3,True),24)
        fixed=m.solve(v)
        varied=m.solve(m.eft(M,as5=a))
        results.append((fixed,varied))
    print("Alpha_s refits with g3 fixed or varied at 200 GeV",results)
    return tuple(abs(a-b) for a,b in zip(*results))


def stresses():
    fixed,full=strong_control(1.e6)
    need(.053<fixed<.055 and .133<full<.135,"strong input control")
    v=m.eft(1.e6)
    nominal=v[4]-m.quartic(v,2.2)
    fd=(m.eft(1.e6,mh=125.2),m.eft(1.e6,mh=125.0))
    slope=((fd[0][4]-m.quartic(fd[0],2.2))-(fd[1][4]-m.quartic(fd[1],2.2)))/.2
    print("At 1 PeV t=2.2, gap, local slope per GeV, linearized gap scale",
          nominal,slope,nominal/slope)
    print("Pure top corrections 2.2",pure_top2(v,2.2),pure_top2(v,2.2,True))
    print("t with 125.065 GeV",m.solve(m.eft(1.e6,mh=125.065)))
    print("finite top match with gluino ratio -0.026",
          sqrt(m.top_at(1.e6,v,2.2,gluino=-.026,wino=.0028,bino=.009)[3]))
    for target in (2.2,2.5,3.):
        def gap(M):
            e=m.eft(M)
            return e[-1]-m.quartic(e,target)
        lo,hi=1.e5,1.e7
        need(gap(lo)>0>gap(hi),"scale bracket")
        for _ in range(29):
            mid=sqrt(lo*hi)
            if gap(mid)>0:
                lo=mid
            else:
                hi=mid
        print("scale crossing",target,lo,hi)
    need(v[4]-m.quartic(v,2.2,at=-1.49)>0>v[4]-m.quartic(v,2.2,at=-1.51),
         "At stress")


def reference():
    analytic_checks()
    sm_check()
    yield bound(3310,12,72,12,90000)
    yield bound(3020,12,67,10,90000)
    yield bound(3310,1,72,20,590000)
    yield crossing()
    for i,M in enumerate(m.CASES):
        yield point(i,M)
    stresses()


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U13 ")]


def check(meta, data, rows):
    need(all(meta[k] == v for k, v in PINS.items()), "configuration")
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "run")
    need(meta["source"] == digest((HERE/(APP+".c")).read_bytes()), "source")
    need(meta["serial"] == digest(data), "serial")
    serial = data.decode(errors="replace")
    need("UEFI v" in serial and "display: Bochs, 1920x1080" in serial, "display")
    need(meta["kernel"]+" (measured; equal" in serial, "kernel")
    need(re.fullmatch("[0-9a-f]{64}", meta["elf"]) and
         re.search(r"starting Research \(\d+ bytes, SHA-256 "+meta["elf"]+r"\)", serial),
         "program")
    need(serial.count("Research ended") == 1 and "Research ended DONE: exit 0 " in serial
         and "ended FAULT" not in serial and "KERNEL STOPPED:" not in serial, "exit")
    need(payload(data) == meta["payload"] == rows, "component mismatch")


def mutations(meta, data, rows):
    changes = [("U13 fail 0", "U13 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
               (meta["elf"], "0"*64)]
    for row in rows[:-1]:
        for j in range(1, len(row.split())):
            fields = row.split()
            fields[j] = str(int(fields[j])+1)
            changes.append((row, " ".join(fields)))
    for old, new in changes:
        need(data.count(old.encode()) == 1, "ambiguity")
        changed = data.replace(old.encode(), new.encode(), 1)
        revised = dict(meta, serial=digest(changed), payload=payload(changed))
        try:
            check(revised, changed, rows)
        except RuntimeError:
            continue
        raise RuntimeError("mutation accepted")
    return len(changes)


def main():
    out=list(reference())
    cert.certificate(m)
    need(len(out)==10,"row count")
    print("Integer controls",out[:4])
    rows=["U13 "+" ".join(map(str,r)) for r in out]+["U13 fail 0"]
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print(f"PASS U13 | {len(out)} numeric records | {n} mutations rejected")


if __name__=="__main__":
    main()
