"""U90 host tier. Python 3.10+ stdlib, no writes. Read U89 catalogue and arithmetic."""
from functools import lru_cache
from itertools import permutations
from math import log,pi
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE.parent/"U89"/"host.py"))
for name in ("SM","PARTS","A0","TMIN","TMAX","DMIN","GMIN","GMAX","FLOOR","C",
             "MZ","E","D","need","lin_solve","segments","rk","res","YLIST"):
    globals()[name] = BASE[name]
I = range(3)
H = log(2.)
G1 = (5,10,20,30)
G2 = (.5,1,2)
ORDERS = tuple(permutations(I))
LOG100 = log(100.)


def route(d,shift):
    """Physical durations map to matching durations, with matching capped at G."""
    z = shift*H
    jumps = [0]+[min(z,sum(d[j:])) for j in range(1,4)]+[0]
    return [(dt+jumps[j+1]-jumps[j],jumps[j+1]) for j,dt in enumerate(d)]


def travel(idx,o,y,d,shift,h=.35,mode="full"):
    a = A0
    correction = (0.,)*3
    low = min(a)
    peak = 0.
    seg = segments(idx,o,y,mode)
    for j,(length,z) in enumerate(route(d,shift)):
        if length > 1e-12:
            a,m,_,da,_ = rk((seg[j],),(length,),h,a)
            low = min(low,m)
            correction = tuple(x+w for x,w in zip(correction,da))
            peak = max(peak,*(abs(x/w)for x,w in zip(correction,a)))

        if j<3:
            a = tuple(a[i]-float(PARTS[idx][o[j]][i])*z/(2*pi) for i in I)
            low = min(low,*a)
            peak = max(peak,*(abs(x/w)for x,w in zip(correction,a)))
    return a,low,correction,peak


def fit(idx,o,y,shift,seed,p,h=.35,mode="full"):
    def f(d):
        a,m,da,eta = travel(idx,o,y,d,shift,h,mode)
        def value(k):
            if k=="G":
                return sum(d)
            if k=="a":
                return a[0]
            if k=="eta":
                return eta
            return d[k]
        return res(a)+tuple(value(k)-v for k,v in p)
    d = seed
    for step in range(14):
        if min(d)<-1e-7 or sum(d)>46:
            raise ArithmeticError("outside")
        d = tuple(max(0,u) for u in d)
        b = f(d)
        if max(map(abs,b))<1e-11:
            return tuple(x if x>1e-9 else 0. for x in d)
        cols = []
        for j in range(4):
            c = f([v+(1e-5 if i==j else 0) for i,v in enumerate(d)])
            cols.append([(u-v)*1e5 for u,v in zip(c,b)])
        dx = lin_solve(list(zip(*cols)),b)
        d = tuple(x-w for x,w in zip(d,dx))
    raise ArithmeticError("unresolved")


EN = runpy.run_path(str(HERE/"enclose.py"),init_globals={
    k:globals()[k] for k in ("E","D","FLOOR","MZ","GMIN","GMAX","lin_solve","need")
})
G_CUT = ("G",TMIN+1e-5)
K0 = ("G0",0)


def seed(i,z,y,rule):
    group,n = rule
    if group=="G0":
        o,x = {10:((2,0,1),13.9),11:((2,1,0),8.),12:((0,2,1),7.5)}[i]
        return o,(3,x),[TMIN-4-x,.3,3.7,x]
    if group=="G2":
        if i==10:
            if n<2:
                return None
            return (2,0,1),(3,7.),[19,1.65,4.,7.]
        if i==12:
            return (0,2,1),("a",BASE["cap"](i,y)+.002),[21,.5,4.,6.4]
        if z==1:
            if n<2:
                return None
            return (1,2,0),(3,6.72),[22,.1,2.7,6.72]
    if i==11 and (group=="G2" or n==30):
        return (2,1,0),(1,0),[22,0,2.7,6.85]
    o,x,u,w = {
        10:((2,0,1),{5:5.,10:8.5,20:11.3,30:12.55},1.4,4.),
        11:((1,2,0),{5:2.5,10:4.5,20:6.3},.4,2.8),
        12:((0,2,1),{5:1.65,10:3.85,20:5.75,30:6.65},1.,4.)}[i]
    return o,("eta",n/100-.00025),[TMIN-x[n]-u-w,u,w,x[n]]


@lru_cache(None)
def obtain(i,z,y,o,face,start):
    p = (G_CUT,face)
    d = fit(i,o,y,z,start,p,h=.20)
    u = fit(i,o,y,z,d,p,h=.10)
    a = travel(i,o,y,u,z,.10)
    b = travel(i,o,y,d,z,.20)
    err = max(BASE["distance"](u,d), BASE["distance"](a[0],b[0]), abs(a[3]-b[3]))
    need(err<1e-6,"step check")
    return u,EN["certify"](i,o,y,z,u),err


def witness(i,z,y,kind):
    plan = seed(i,z,y,kind)
    if plan is None:
        return None
    o,face,start = plan
    d,c,err = obtain(i,z,y,o,face,tuple(start))
    L,m,eta,rho,contraction,v = c
    group,n = kind
    if group=="G1":
        need(100*eta<n*D,"G1 witness")
    if group=="G2":
        need(10*rho[(0,*G2).index(n)]<3*D,"G2 witness")
    return o,face,d,L,m,eta,rho,contraction,v,err


RULES = (K0,)+tuple(("G1",n) for n in G1)+tuple(("G2",n) for n in G2)
SHIFTS = (-1,0,1)
TOP_INTERVAL = (0,.9)
CAP_CUTS = {10:5.85,11:3.61,12:6.05}
IDS = (10,11,12)


def decode(z):
    return {0:"1",-1:"1/2",1:"2"}[z]


def band(i,z,kind):
    """Sufficient lower cuts for all requested cells. A higher b* admits a superset."""
    group,n = kind
    if group=="G0":
        return {10:3.4,11:2.1,12:3.15}[i],8,False
    if group=="G1":
        if n==5:
            return {10:5.60,11:3.30,12:5.70}[i],4,False
        if n==10:
            if i==12:
                return {-1:5.35,0:5.425,1:5.47}[z],6,True
            return {10:5.21,11:2.97}[i],4,False
        if n==20:
            return {10:4.70,11:2.44,12:4.625}[i],5,i==12
        if i==10 and z>=0:
            return (4.6053,12,True) if z==0 else (4.62,8,True)
        return {10:4.33,11:2.33,12:3.87}[i],5,False
    if i==10 and n<=1:
        return None,3,False
    if i==11 and n<=1 and z==1:
        return None,8,True
    if i==12 and z==1:
        return 4.62,10,True
    return {10:5.,11:2.3,12:4.}[i],4,False


def activity(i,z,y,kind):
    """Cut above our witnesses on which any strict-slack extremum is impossible."""
    group,n = kind
    if group=="G1":
        if n==5:
            return {10:5.86,11:3.62,12:{-1:5.95,0:6.,1:6.05}[z]}[i],4,TOP_INTERVAL
        if n==10:
            return {10:5.46,11:3.3,12:5.54}[i],4,TOP_INTERVAL
        if n==20:
            if i==11:
                return {-1:2.833,0:2.875,1:2.916}[z],6,(0,.25) if y<.9 else .9
            return (4.97 if i==10 else 4.91),4,TOP_INTERVAL
        if i==10:
            return 4.66,4,TOP_INTERVAL
        if i==12:
            return (4.34 if z==-1 else 4.51),5,TOP_INTERVAL
    if group=="G2":
        if i==10 and n==2:
            return 5.67,4,TOP_INTERVAL
        if i==12:
            return {-1:4.43,0:4.55,1:4.67}[z],4,TOP_INTERVAL
    return None


@lru_cache(None)
def outer(i,y,kind,z,cut,mesh,task):
    kwargs = {}
    if task=="active":
        kwargs["force"] = EN["slack_impossible"]
    if task=="cap":
        kwargs["max_d3"] = EN["LOG"][1]
    nodes,bad = EN["cover"](i,y,kind,z,cut,mesh,limit=250,**kwargs)
    need(bad is None,f"open box {i} {z} {y} {kind} {task} {cut} {bad}")
    print("cover",i,decode(z),str(y).replace(" ",""),*kind,task,cut,mesh,nodes,flush=True)
    return nodes


def ceiling(x):
    return -(-x*10**6//D)/1e6


def compact(v):
    return ",".join("%.8f"%x for x in v)


def validate(i,z,y,kind,w):
    o,face,d,L,m,eta,rho,contraction,v,err = w
    # Check the certificate against the independent outer enclosure on the full root cube.
    u,_ = EN["prepare"](i,o,y)
    u[:4] = v
    obj = EN["case"](i,o,y,kind)
    need(EN["tighten"](u,obj,kind,z,4),"inner and outer certificates disagree")
    need(v[-1][0] > EN["shiftbox"](z)[1],"non-interior displacement")
    need(ceiling(L)<CAP_CUTS[i],"outside comparison")
    return err


def run_panels():
    panels = []
    total = 0
    worst = 0.
    print("cover ID xi y2 rule setting task cut mesh nodes")
    for i in IDS:
        outer(i,TOP_INTERVAL,K0,1,CAP_CUTS[i],4,"cap")
        for z in SHIFTS:
            for kind in RULES:
                cut,mesh,single = band(i,z,kind)
                # A negative result for G2 with b*=2 propagates to b*=1 and .5.
                widened = ("G2",1 if cut is None else 2) if kind[0]=="G2" else kind
                for y in YLIST:
                    outer(i,y if single else TOP_INTERVAL,widened,z,cut,mesh,"lower")
                    w = witness(i,z,y,kind)
                    name = f"{i} {decode(z)} {y:.2f} {kind[0]} {kind[1]}"
                    if w is None:
                        need(cut is None,"missing witness")
                        panels.append(name+" empty")
                        continue
                    total += 1
                    worst = max(worst,validate(i,z,y,kind,w))
                    o,face,d,L,m,eta,rho,contraction,v,err = w
                    act = activity(i,z,y,kind)
                    status = "open"
                    if act:
                        cap,sub,ybox = act
                        need(ceiling(L)<cap,"activity bound")
                        outer(i,ybox,widened,z,cap,sub,"active")
                        status = "binds"
                    b = ceiling(L)
                    need(cut is not None and b>cut,"crossed bounds")
                    label = "narrow" if b<LOG100 else "wide" if cut>LOG100 else "unresolved"
                    need(label!="unresolved","undecided classification")
                    guard = { "G0":int(m*10**6//D)/1e6, "G1":ceiling(eta),
                              "G2":ceiling(rho[(0,*G2).index(kind[1])]) if kind[0]=="G2" else 0}
                    panels.append("%s %s (%.4f,%.6f] %s %s %.6f %s %s %.7f"%
                                  (name,label,cut,b,status,"".join(map(str,o)),
                                   guard[kind[0]],str(face[0]),compact(d),contraction))
    need(len(panels)==216 and total==192 and worst<1e-6,"panel count or halving")
    print("\nID xi y2 rule setting status L_interval activation order guard_bound face d inclusion")
    print("\n".join(panels))
    print("216 cells, 192 nonempty, all certificate boxes retained by cover, step .20 to .10 <1e-6")


def controls():
    print("U90 independent host assessment. Natural log scales, GeV.")
    # Global bounds used in preparation and in the unconstrained (G0/G1) rate calls.
    # The reciprocal range includes zero, without assuming a prior upper bound on a.
    need(20*EN["LOG"][1]<6*D*EN["PI_LO"],"jump norm")
    for i in IDS:
        need(all(sum(p[j] for p in PARTS[i])<=20 for j in I), "universal increment")
        for o in ORDERS:
            blocks,slopes,*_ = EN["case"](i,o,TOP_INTERVAL,K0)
            for (c,q,t,_),s in zip(blocks,slopes):
                for j in I:
                    acc = EN["along"](t[j],q[j],[(0,D//5)]*3)
                    vel = EN["add"](s[j],acc)
                    need(EN["magnitude"](acc)<10*D and EN["magnitude"](s[j])<4*D,
                         "coarse derivative bound")
                    need(100*vel[1] < (-64,51,119)[j]*D,"global upper rate")
    print("Linear y2=0, zero two-loop matrix. ID U88 class L max_endpoint_change")
    for i in IDS:
        label,(L,T,g,o,d) = BASE["linear"](i)
        interior = (d[0]-1.,d[1],d[2],d[3]+1.)
        worst = 0.
        for durations in (d,interior):
            a0 = travel(i,o,0,durations,0,.16,"linear")[0]
            need(max(map(abs,res(a0)))<1e-8 and abs(sum(durations[1:-1])-L)<1e-8,"linear")
            for z in SHIFTS:
                a,m,c,e = travel(i,o,0,durations,z,.16,"linear")
                worst = max(worst,BASE["distance"](a,a0))
                need(m>5 and max(map(abs,c))<1e-9 and e<1e-9,"linear path")
                # Omitting compensation must hurt the full endpoint even when P cancels it.
                if z:
                    jumps = [r for t,r in route(durations,z)[:3]]
                    raw = [sum(r*float(PARTS[i][k][j])/(2*pi) for k,r in zip(o,jumps)) for j in I]
                    need(max(map(abs,raw))>.1,"step-sign sensitivity")
        need(worst<1e-8 and label==("narrow" if i==11 else "wide"),"U88")
        print(i,label,"%.7f"%L,"<1e-8")
        for p in ORDERS:
            b = EN["case"](i,p,.25,("G2",.001))[0]
            old = E["model"](i,p,.25,"full")[0]
            need(b==old and EN["case"](i,p,.25,("G2",0))[0]==old,"U89 rule")
            linear = EN["case"](i,p,0,K0,"linear")[0]
            for c,q,t,_ in linear:
                need(all(z==(0,0) for row in q for z in row) and all(z==(0,0) for z in t),
                     "rate zero")
    print("G2(.001) and G2(0) reproduce U89. Controls with missing compensation rejected.")
    print("Fixed G0 representative at y2=.25. ID xi reversed gauge-matrix endpoint residual")
    for i in IDS:
        for z in SHIFTS:
            o,_,d,L,m,eta,*_ = witness(i,z,.25,K0)
            a = travel(i,o,.25,d,z,.10,"reverse")[0]
            need(eta<10*D and max(map(abs,res(a)))>.01,"reverse or loose limit")
            print(i,decode(z),compact(res(a)))
    o,_,d,*_ = witness(12,1,.25,("G1",10))
    try:
        EN["certify"](12,o,.25,1,(d[0]+.001,*d[1:]))
    except ValueError as exc:
        need(str(exc)=="displaced or unresolved centre","wrong rejection")
    else:
        raise ValueError("displaced centre survived")
    print("Displaced centre rejected by fixed-point test.")


if __name__=="__main__":
    controls()
    run_panels()
    print("PASS U90 host")
