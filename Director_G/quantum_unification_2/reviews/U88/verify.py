"""U88. Reconstruct the threshold directions independently of the guest.
All decisions in the one-loop scan use rational arithmetic with outward endpoints."""
from functools import lru_cache
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import runpy

HERE=Path(__file__).resolve().parent
a=runpy.run_path(str(HERE.parent/"U84"/"verify.py"))
need,w,dot,W=a["need"],a["w"],a["dot"],a["PROJ"]
SM=(123,-95,-210)
LAMBDA=tuple(F(t,30) for t in SM)


def line(kind,*args):
    return "U88 "+kind+" "+" ".join(map(str,args))


def states():
    u,_=w["combinations"]()
    _,_,cases=a["experiment"]()
    out=[]
    for p,B,m,z,ok in cases:
        if not z:continue
        numbers=[u[i][1] for i in p]
        direction=[dot(x,W) for x in numbers]
        # Each coefficient vector is 180 x its unscaled contribution.
        need([sum(col) for col in zip(*numbers)]==[B]*3 and sum(direction)==0,"sum")
        out.append((len(out),B,int(ok),[u[i][0] for i in p],numbers,direction,m))
    return out


def volume(b):
    return (b[1]-b[0])*(SM[0]-SM[2])+(b[0]-b[2])*(SM[0]-SM[1])


def controls(cases):
    lines=[line("ctl",sum(W),dot(SM,W))]
    count=[0,0,0,0]
    for idx,b,ok,units,d,ts,m in cases:
        for unit,v,t in zip(units,d,ts,strict=True):
            det=volume(v)
            need(det==-t,"determinant")
            lines.append(line("unit",idx,b,*unit,*v,t,det))
        nz=sum(x!=0 for x in ts)
        P=sum(map(abs,ts))//2
        need(P==sum(x for x in ts if x>0),"capacity")
        lines.append(line("cand",ok,b,len(ts),b,b,b,sum(ts),P,gcd(*ts),nz,int(nz>0)))
        count[2*ok]+=1
        count[2*ok+1]+=int(nz>0)
    need(count==[9,9,4,4],"rank counts")
    return lines+[line("count",*count),line("fail",0)]

PINS={
    "source": "8bd67e6dc6e52a8d528607087d091b922a82a68b318fb829ffac19a4c47c84dd",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "emulator": "47d57a6072e0bb3bd98f87926eb129eb1736dfe818c67b3b81ef7ce4edd0b3cd",
    "compiler": "1fc5c404c7f90b517053eae053bb1ca39580d6e9f322302b302ab29c1a238850",
    "linker": "6233fb813c61ea464a1e0259b8c18c0a14308883118257eab1f4c6028d22514b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
    "code": "33090cc07675baa5190d9f1e84bf5176b33bcbfa9bacac522961150cdb6dbb2a",
    "variables": "ed96de34e0c58336a1f6b4b737f47e8b04edf3efd545e4e6d0558d0a88997968",
    "elf": "aa0c6bf390571f7d77c9a9c97a8ac9c199a6bef1cde81e428c6b692420606fcd",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "application": "U88_Directions"
}
SERIAL="c7075c89da7cb835ce4d72dca524b4d71714e20a87bdd1e2e0454bbc11bae1c3"


def pi_bound():
    # Alternating arctangent series in Machin's identity.
    def atan(n):
        s=sum(F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(40))
        return s,s+F(1,81*n**81)
    u,v=atan(5)
    x,y=atan(239)
    return 16*u-4*y,16*v-4*x


PI=pi_bound()


def lg(x):
    # Valid for 1<=x<=2. Positive atanh series with a geometric remainder.
    need(1<=x<=2,"argument")
    y=F(x-1,x+1)
    p=2*sum(y**k/k for k in range(1,115,2))
    return p,p+2*y**115/(115*(1-y*y))


@lru_cache(None)
def scaled(x):
    need(x>=1,"positive logs")
    n=0
    while x>2:
        n+=1
        x=F(x,2)
    a,b=lg(x)
    c,d=lg(F(2))
    low,high=(a+n*c)/(2*PI[1]),(b+n*d)/(2*PI[0])
    scale=10**38
    left=(low*scale)//1
    right=-((-high*scale)//1)
    need(0<=right-left<=2,"log enclosure")
    return F(left,scale),F(right,scale)


def vecplus(p,q):return tuple(x+y for x,y in zip(p,q,strict=True))
def times(p,t):return tuple(x*t for x in p)
def minus(p,q):return vecplus(p,times(q,-1))
def at(p,x):return p[0]+p[1]*x
def const(x):return (F(x),F(0))


@lru_cache(None)
def solve(raw,a1,a2,a3,mGmin,mGmax,mfloor,coupling):
    aa=(a1,a2,a3)
    if min(aa)<coupling:return None
    tau=180*dot(W,aa)
    t=tuple(dot(W,v) for v in raw)
    need(sum(t)==0,"common shift")
    if not any(t):
        need(tau!=0,"singular null control")
        return None
    count=len(t)
    need(count in (2,3),"multiplicity")
    ans=None
    # Subtract min(y) from all y. It preserves the slopes and the objective
    # and increases A. Enumerate which y vanishes.
    for first in range(count):
        pivot=next(j for j in range(count) if j!=first and t[j])
        free=next((j for j in range(count) if j!=pivot and j!=first),None)
        y=[const(0)]*count
        y[pivot]=const(F(tau,t[pivot]))
        if free is not None:
            y[free]=(F(0),F(1))
            y[pivot]=(y[pivot][0],F(-t[free],t[pivot]))
        a=[]
        for i in range(3):
            temp=const(aa[i])
            for j in range(count):temp=minus(temp,times(y[j],F(raw[j][i],180)))
            a.append(temp)
        T=times(minus(a[0],a[1]),1/(LAMBDA[0]-LAMBDA[1]))
        A=minus(a[0],times(T,LAMBDA[0]))
        need(a[2]==vecplus(A,times(T,LAMBDA[2])),"all three equations")
        req=[("G_min",minus(T,const(mGmin))),("G_max",minus(const(mGmax),T)),
             ("g",minus(A,const(coupling)))]
        for j,v in enumerate(y):
            req.extend([("top"+str(j),v),("floor"+str(j),minus(minus(T,v),const(mfloor)))])
        for last in range(count):
            if first==last:continue
            allreq=req+[("bottom"+str(j),minus(y[last],v)) for j,v in enumerate(y)]
            lo=F(0)
            hi=mGmax if free is not None else F(0)
            for name,(c,d) in allreq:
                if d>0:lo=max(lo,-c/d)
                elif d<0:hi=min(hi,-c/d)
                elif c<0:hi=lo-1;break
            if hi<lo:continue
            x=lo if y[last][1]>=0 else hi
            logs=tuple(at(v,x) for v in y)
            scale=at(T,x)
            slope=at(A,x)
            need(min(logs)==0 and max(logs)==logs[last],"active range")
            need(all(at(v,x)>=0 for name,v in allreq),"LP check")
            item=(max(logs),scale,slope,logs,tuple(name for name,v in req if at(v,x)==0))
            if ans is None or item<ans:ans=item
    return ans


MZ=F("91.1876")
REF=(F("59.02"),F("29.585"),F("8.475"))
GMIN=5*10**15
GMAX=12*10**18
FLOOR=1000


def decision(xp,inputs=REF,g=5,lower=GMIN,upper=GMAX,floor=FLOOR):
    raw=tuple(xp)
    p=scaled(F(lower,MZ))
    q=scaled(F(upper,MZ))
    r=scaled(F(floor,MZ))
    c=scaled(F(100))
    outer=solve(raw,*inputs,p[0],q[1],r[0],g)
    if outer is None:return "excluded",None
    inner=solve(raw,*inputs,p[1],q[0],r[1],g)
    need(inner is not None and 0<=inner[0]-outer[0]<F(1,10**30),"LP enclosure")
    if inner[0]<=c[0]:return "narrow",inner
    need(outer[0]>c[1],"ratio undecided")
    return "wide",inner




def relaxed(raw,ratio=True,lower=GMIN):
    """Outer approximation over the full continuous nuisance interval.
    Feasibility in the outer region alone is not an existence proof."""
    Tmin=scaled(F(lower,MZ))[0]
    Tmax=scaled(F(GMAX,MZ))[1]
    f=scaled(F(FLOOR,MZ))[0]
    L=scaled(F(100))[1]
    # Each row (h,s,t) encodes h+s*u+t*v >= 0.
    def cst(x):return (F(x),F(0),F(0))
    for zero in range(len(raw)):
        uv=iter([(F(0),F(1),F(0)),(F(0),F(0),F(1))])
        y=[cst(0) if j==zero else next(uv) for j in range(len(raw))]
        aa=[cst(t) for t in REF]
        for i in range(3):
            for v,z in zip(raw,y):
                aa[i]=minus(aa[i],times(z,F(v[i],180)))
        T=times(minus(aa[0],aa[1]),1/(LAMBDA[0]-LAMBDA[1]))
        A=minus(aa[0],times(T,LAMBDA[0]))
        delta=minus(vecplus(A,times(T,LAMBDA[2])),aa[2])
        req=[minus(T,cst(Tmin)),minus(cst(Tmax),T),minus(A,cst(1)),
             minus(cst(F("0.195")),delta),vecplus(cst(F("0.195")),delta)]
        for v in y:
            req.extend([v,minus(minus(T,v),cst(f))])
            if ratio:req.append(minus(cst(L),v))
        for _ in range(2):
            pos=[times(v[:-1],1/v[-1]) for v in req if v[-1]>0]
            neg=[times(v[:-1],-1/v[-1]) for v in req if v[-1]<0]
            req=[v[:-1] for v in req if v[-1]==0]+[vecplus(x,z) for x in pos for z in neg]
        if all(q[0]>=0 for q in req):return True
    return False


def run():
    cases=states()
    w["archive"](HERE,PINS,controls(cases),SERIAL)
    # A strict feasible solution at both endpoints interpolates by convexity.
    from itertools import product
    from math import pi,exp
    expected="eeeeeeewwewnw"
    need(dot(W,REF)==-F("1216.955"),"input")
    changes={}
    cnt=0
    for idx,b,ok,units,raw,t,m in cases:
        P=sum(x for x in t if x>0)
        values=[]
        if idx in (9,10):
            r=-F(t[1],t[0])
            R=(REF[0]-REF[1]+F(864,180)*180*dot(W,REF)/t[0])/(LAMBDA[0]-LAMBDA[1])
            k=(864*r-(raw[1][0]-raw[1][1]))/180/(LAMBDA[0]-LAMBDA[1])
            need(R==F(138969,31000) and k==F(8 if idx==9 else -88,155),"same capacity test")
            if idx==9:
                need((R-k*scaled(F(FLOOR,MZ))[0])/(1-k)<scaled(F(634*10**12,MZ))[0],"case 9 upper")
        for offset in (-3,0,3):
            x=(*REF[:2],REF[2]+F("0.065")*offset)
            q=abs(180*dot(W,x))/P
            values.append((q,*decision(raw,x)))
            need(values[-1][1][0]==expected[idx],"point verdict")
            # Universalize each column, keeping the same sum.
            flat=[(F(sum(c),3),)*3 for c in raw]
            need([sum(a) for a in zip(*flat)]==[b]*3,"null control")
            need(decision(flat,x,g=1)[1] is None,"zero direction")
            for g,l,h,f in product((5,1),(1,F(1,10),10),(1,F(1,10),10),(1,F(1,10),10)):
                if sum(z!=1 for z in (l,h,f))>1:continue
                variant=decision(raw,x,g,l*GMIN,h*GMAX,f*FLOOR)
                if not variant[1] is None:
                    need(variant[1][0]>=q,"capacity")
                if variant[0]!=values[-1][1]:
                    if l==1:need((idx,offset,h,f,variant[0])==(0,-3,1,F(1,10),"wide"),"floor or ceiling stress")
                    changes.setdefault((l,h,f,variant[0]),set()).add(idx)
                cnt+=1
        need(relaxed(raw)==(idx==11),"narrow continuum")
        need(relaxed(raw,False)==(expected[idx]!="e"),"unrestricted continuum")
        row=values[1]
        disp=tuple(round(2*pi*v[0],5) for v in values)
        print(idx,b,"capacity",P,"projected log lower bounds",disp,row[1])
        if row[2]:
            L,T,A,y,active=row[2]
            mass=tuple("%.7g"%(float(MZ)*exp(2*pi*(T-x))) for x in y)
            print("  central log %.7f unified inverse %.7f"%(2*pi*L,A),active,"unit masses GeV",mass)
        if idx==11:
            need(all(v[2][0]<scaled(F(100))[0] and v[2][2]>6 for v in values),"interpolation endpoints")
    need(cnt==546,"variant count")
    need(changes=={(1,1,F(1,10),"wide"):{0},(F(1,10),1,1,"wide"):{0,4,5,9},
        (10,1,1,"excluded"):{7},(F(1,10),1,1,"narrow"):{8,10,12},(10,1,1,"wide"):{11}},"decade tests")
    print("Decade changes over tested settings",changes)
    print("U88 checked",cnt,"variants and full interval feasibility classification.")
if __name__=="__main__":run()
