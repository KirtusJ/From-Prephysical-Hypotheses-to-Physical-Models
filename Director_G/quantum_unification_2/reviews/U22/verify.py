"""U22 guest comparison, exclusion proof constants and host checks.
Use --full to run stress tests and all six interval certificates as well.
"""
import hashlib
import json
import re
from fractions import Fraction as F
from math import floor, ceil, exp, sqrt, isqrt, log, pi
from runpy import run_path
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U22_Joint"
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


def exp_pair(x):
    """Rational enclosure on [0,3]."""
    need(0<=x<=3,"exp argument")
    y=F(1)
    for j in range(32,0,-1):
        y=1+x*y/j
    return y,y+F(1,10**20)


def power_hi(x,num,den):
    """Upper approximation to x**(num/den), rounded upward on grid 1e-10."""
    s=10**10
    y=F(ceil(x*s),s)**num
    lo,hi=0,4*s
    need(F(4)**den>=y and x>=0,"root range")
    while hi-lo>1:
        m=(lo+hi)//2
        if m**den*y.denominator>=y.numerator*s**den:
            hi=m
        else:
            lo=m
    return F(hi,s)


def log_pair(x):
    """Positive rational x >= 1. Reduce to [1,2], then bound an odd series."""
    def poly(t):
        y=(t-1)/(t+1)
        return 2*sum((y**j/j for j in range(1,64,2)),F(0))
    n=0
    while x>=2:
        n+=1
        x/=2
    need(1<=x<=2,"positive log")
    lo=poly(F(x))+n*poly(F(2))
    scale=10**10
    return F(floor(lo*scale),scale),F(ceil((lo+F(n+1,10**30))*scale),scale)


def mass_strip():
    """Comparison for an entire thermal-mass strip, independent of the GM proof."""
    a,b=F(".0063325"),F(".0063326")
    need(a<1/(16*F("3.14160")**2) and 1/(16*F("3.14159")**2)<b,"loop")
    # Low-energy sufficient box for 0 <= Delta b2 <= .25.
    x,y,z,h,l=map(F,(".5",".45","1.6","1.1",".2"))
    second=12*z+(F(35,6)+F(64,3))*y+9*x/10
    third=(h*(147*h/16+7*z+729*y/32+593*x/160)+l*(3*l+3*y/2+3*x/10)
           +81*z*z+324953*y*y/1728+5597*x*x/1600+39*y*z+x*z/5+873*x*y/160)
    need(a*(12*F(".4")+35*F(".33")/6-3*h/2)>b*b*third and
         b*second+b*b*third<F(".25"),"beta box")
    v,w=log_pair(F(4))
    need(F(4,25)*v>F(".2218"),"minimum L")
    radius=F(5,12)*w+log_pair(F(100))[1]
    need(F(1,3)-radius>F("-4.86") and F(1,3)+radius<F("5.52"),"gauge logs")
    need(1/(1/F(".420")+2*a*F(35,12)*log_pair(F(14))[0])<F(".404"),"wino step")
    out=[]
    for n,target in ((F(".84"),F("2.8")),(F(".93"),F("3.1"))):
        high=1/F(".416")+2*b*(F(11,6)*log_pair(5000*n)[1]+
                                     F(4,3)*log_pair(F("15.5"))[1])
        rate=12*a*log_pair(n*10**6/3100)[0]/high
        lower=1000*n*a*F("1.2218")*exp_pair(rate)[0]/(high+2*b*F("4.86"))
        need(lower>target,"positive branch")
        out.append(float(lower))
    n=F("1.08")
    low=1/F(".420")+2*a*(F(19,12)*log_pair(5000*n)[0]+F(4,3)*log_pair(F(14))[0])
    rate=12*b*F(".404")*log_pair(n*10**6/2800)[1]
    upper=1000*n*b*F(".8582")*exp_pair(rate)[1]/(low-2*b*F("5.52"))
    need(upper<F("2.8"),"negative branch")
    print("Wino strip, TeV",*out,float(upper))


def constants():
    """Outward bounds for the unsplit exclusion. See the analytic proof."""
    hi=F(".021")
    lo=F(".019")
    P0=F(88,7)
    for a,b,k,l,c,cap in ((F("21.2"),F("18.424"),24,53,F("14.976"),F(".098")),
                          (F("25.2"),F("28.2"),1,3,F("15.288"),F(".092"))):
        def den(t,i):
            return 1+P0*a*(exp_pair(b*t)[i]-1)/b

        peak=den(hi,1)
        need(peak<exp_pair(a*cap)[0],"integrated logistic")
        need(hi*P0*exp_pair(b*hi)[1]/den(hi,0)<F(".05"),"time-weighted logistic")
        total=F(0)
        for i in range(128):
            ratio=peak/den(hi*(127-i)/128,0)
            total+=power_hi(ratio,k,l)/exp_pair(c*lo*i/128)[0]
        total*=hi/128
        if k==24:
            need(F(72,53)*(1-1/peak)<F("1.2"),"B ceiling")
            need(18*F(".28")*total<F(".133"),"A ceiling")
            need(F(".28")*power_hi(peak,k,l)/F(".867")<F(".83"),"Y ceiling")
            need(exp_pair(18*F(".008"))[0]>1/F(".867"),"Y integral")
        else:
            need(a*(1-1/exp_pair(b*lo)[0])/b>F(".37"),"C lower")
            need(F("28.8")*total*power_hi(1/F(".867"),1,3)<F(".74"),"B quadratic")

    # High-scale comparison in the W norm.
    M=3*F(".47")*F(".00634")
    At,Ah,As=map(F,(".0034",".0035",".0053"))
    need(M<F(".009"),"M5")
    need(all(k*hi*M*F(".47")<cap for k,cap in
             ((F("38.4"),At),(F("39.2"),Ah),(60,As))),"trilinear ceilings")
    need(F("9.6")*F("39.2")/20<F("38.4") and 6*F("39.2")/20<60 and
         6*F("38.4")*hi*F(".83")+F("8.4")*60/20<F("39.2"),"first exit")
    w=(24*F(".008")*At**2+32*F(".098")*Ah**2+42*F(".092")*As**2+
       225*hi*F(".47")*F(".009")**2)
    need(w*w<5*F(".00015")**2 and w*w<24*F(".00007")**2,"high scalar errors")

    # One-loop soft transport below the switch, including sign and trace.
    need(-3+10*F(".009")+10*(1+As/3)+F(".4")*(-1+Ah+F(".001"))<F("6.72")
         and 1+6*F(".009")+10*As/3<F("1.08")
         and 3-4*F(".009")-3*As-Ah-F(".001")>F("2.94"),"ENO ranges")
    mm=(F(".0215"),F(".0035"),F(".0162"))
    need(all(F(".00634")*c*x<m for m,c,x in zip(mm,(F("6.72"),F("1.08"),3),
                                                (F(".5"),F(".5"),F(".85")))),"M_i")
    need(F(16,3)*F("2.94")*F(".4")**2>
         (F(13,15)*F("6.72")+3*F("1.08"))/4,"At nonnegative")
    a=At+F(".31")*F(16,3)*F(".85")*mm[2]
    need(a<F(".0263") and exp_pair(F(".72"))[0]>1/F(".49"),"downward At and Y")
    need(3*F(".12")*a+F(".31")*(F(".3")*mm[0]+F("1.5")*mm[1])<F(".014"),"B shift")
    low_d=F(".00015")+F(".31")*(F(".15")*F(".0003")+F(".3")*mm[0]**2+
                                 F("1.5")*mm[1]**2)
    low_u=low_d+F(".255")*(F(".00045")+a*a)+F(".31")*F(16,3)*F(".85")*mm[2]**2
    need(low_d<F(".00025") and low_u<F(".001"),"low scalar errors")
    need(exp_pair(F("9.6")*F(".47")*hi)[1]<F("1.1"),"Z cap")
    need(F(".133")/22+F(".00025")+F(".000001")<F(".0064"),"d lower")


def envelope(B):
    return (B-1+F(169,144)*(F(".255")*(3-B)+F(".235")*F(".133"))
            +F(25,144)*F(".00025")+F(169,144)*F(".001"))


def sqrt_below(u):
    return F(isqrt(u.numerator*10**26//u.denominator),10**13)


def mesh():
    """Use exact fractions and finer square-root enclosures than the guest."""
    need(envelope(F(89,200))<F(1,4) and envelope(F(6,5))<1,"B domain")
    term={}
    for j in range(20,300):
        z=F(".37")*F(j,200)**2
        term[j]=F(3,4)*(z-z*z/2+z**3/6-z**4/24)-F(".00011")
    count=0
    for g in range(89,240,10):
        low,i0,j0=F(20),None,None
        for i in range(g,min(g+10,240)):
            A,B=F(i,200),F(i+1,200)
            u=sqrt_below(A/F(".74"))
            f=envelope(B)
            rhs=(F("2.0035")*(sqrt_below(f)+F(1,10**13))
                 -(1-B-F(".0064")+f)/F("2.9"))/F("1.03")
            for j,v in term.items():
                gap=u*600*(5*A/24+v)/(j+1)-rhs
                if gap<low:
                    low,i0,j0=gap,i,j
                count+=1
        need(low>F(".0056"),"universal separation")
        yield 1,g,i0,j0,floor(10000*low)
    need(count==42280,"rectangles")


def grid(r):
    hs=r["highsoft"]
    nums=(r["m"]/1.e6,r["t"],r["mu"],r["ma"],r["u"],r["d"],r["start"][1],r["run"][0],
          r["g5"]**2,r["R"],r["Z"],hs[2],hs[7],hs[8],r["dB"],r["r"],r["rho"])
    return tuple(round(x*1e8) for x in nums)


def detached(model,sign):
    """Submitted illustrative numbers as independent low inputs only."""
    m=1.e6
    t,mu,ma=2.2,float(sign),1.
    W,G=2800.,20000.
    L=2*t*mu/(1+t*t)
    sf=((1.,)*3,)*5
    for _ in range(12):
        v,ew,eg=model["below"](model["weak"](),W,G,m,32,3,True)
        hat=model["match_gauge"](v,sf,mu,ma)
        bare,matched=model["anomaly"](hat,L,model["A4"])
        W,G=m*matched[1]*ew,-m*matched[2]*eg
    gap=sum(model["quartic"](v,t,sf,mu,ma,*bare[:2]))-v[4]
    need(W>4700 if sign==1 else W<820,"equal-mass benchmark")
    return (sign,L,m*matched[1],W,G,gap)


def independent_thresholds(model,r):
    """Direct x_QU form for the unequal-stop limit, and a direct log quotient."""
    x=r["sf"][0][2]
    y=r["sf"][1][2]
    a=sqrt(x/y)
    z=a*a
    d=z-1
    p=log(a)
    l=log(x)
    vals=(2*a*p/d,6*z*(-2*d+(1+z)*2*p)/d**3,
          2*a*(-5*d+(1+4*z)*2*p)/3/d**2,2*a*(d-2*p)/d**2,
          3*a*(1-z*z+4*z*p)/(-d)**3)
    need(all(abs(u-v)<1.e-10 for u,v in zip(vals,model["stop_functions"](p))),"Eq. (69)")
    k0=3+4*p+8*p*p+6*l*l-4*(1+3*p)*l
    k1=12*a*p/d*(2*l-1)-16*a*(z-2)*p*p/(d*d)
    k2=(6*z*(5+z)*p/d**3+4*z*(z*z-4*z-5)*p*p/d**4
        -10*z/d**2+12*z*(1-(z+1)*p/d)*l/d**2)
    mix=(r["at"]-r["mu"]/r["t"])**2/sqrt(x*y)
    g,h=r["low"][2:4]
    strong=-g*h*h/(64*pi**4)*(k0+mix*k1+mix*mix*k2)
    need(abs(strong-r["q_terms"][-1])<1.e-13,"Eq. (34)")
    t,mu,ma=r["t"],r["mu"],r["ma"]
    L=mu*(2*t/(1+t*t))*ma**2*log((mu/ma)**2)/(mu**2-ma**2)
    need(abs(L-r["L"])<1.e-13,"L")
    zeta=r["zeta"]
    det=-zeta*(ma*ma+zeta)*((1-t*t)/(1+t*t))**2
    need(abs(det-r["det"])<2.e-12,"EW determinant")
    S=r["highsoft"][2]
    ah,a,bs=r["highsoft"][7:]
    need(abs(bs+1-2*a/3)<1.e-12,"soft invariant")
    core=(1+a/3)**2-S-(1+a/3-r["q"])**2
    bp=(2+ah-a/3)*r["x_X"]-3*r["rho"]*r["Z"]+r["r"]*core
    need(abs(bp-r["b_X"])<1.e-11,"GM bilinear")
    k2=r["coeff"][1]
    ref=1+(18*r["g5"]**2/(16*pi*pi)+10*a/3 if r["transfer"]=="eno" else 0)
    need(abs(k2-ref)<1.e-12,"ENO transfer")
    raw=r["m"]*r["start"][1]*(k2+L)/(16*pi*pi*1000)
    step=raw*r["run"][0]
    need(abs(step-2.8)<2.e-9,"signed target")
    return (r["rho"],L,k2,raw,step,step*L/(k2+L))


def reference(model):
    yield from mesh()
    for j,case in enumerate(("P","U","M")):
        for i,mode in enumerate(("a4","eno")):
            r=model["benchmark"](case,mode,n=32,tol=2.e-13)
            need(max(abs(r["d_lambda"]), *map(abs,r["d_ew"]))<2.e-12,"coupled residuals")
            need(.5<abs(r["mu"])<r["ma"]<2. and r["det_I"]>0 and r["det_X"]>0,"boxes")
            need(abs(r["rho"]-model["CASES"][case]["rho"])<3.e-10,"remainder")
            need((case=="P")==bool(r["L"]>0),"sign")
            need(r["mass_step"][0]>2800 and r["mass_step"][2]<-2800,"hierarchy")
            vals=independent_thresholds(model,r)
            yield (2,2*j+i,*grid(r)[:4],*(round(a*1e4) for a in vals))
            if i==0:
                s=model["solve"](m=r["m"],ls=r["ls"],lh=r["lh"],init=r["init"],n=24,
                                 sign=model["CASES"][case]["sign"],transfer="eno")
                print("Fixed soft inputs",case,"strict M2",round(s["mass_step"][1],2),
                      "rho",round(s["rho"],6))
                need((s["mass_step"][1]>3100)==(case!="P"),"change of transfer")


STRESS={
    "mt_lo":dict(mt=172.19),"mt_hi":dict(mt=173.19),
    "as_lo":dict(as5=.117),"as_hi":dict(as5=.119),
    "mh_lo":dict(mh=125.0),"mh_hi":dict(mh=125.2),
    "X_lo":dict(X=.8e16),"X_hi":dict(X=1.2e16),
    "M_lo":dict(scale=.8),"M_hi":dict(scale=1.25),
    "wino_lo":dict(wino=2600.),"wino_hi":dict(wino=3100.),
    "m2_match":dict(massloops="matched"),"m2_light":dict(massloops="light"),
    "no_QCD":dict(qcd=False),"2loop":dict(lowloops=2),"1loopMSSM":dict(midloops=1),
    "mass_window":dict(init=(.645,.645,.645,1.40),lh=.23,ls=1.08,knob="T",rho=-.125),
    "high_X":dict(init=(.645,.645,.645,1.43),lh=.66,ls=1.37,knob="lh",rho=0.,X=6.e16),
    "heavier_D":dict(init=(.801,1.14,1.,1.199),lh=.58)}


def stress(model):
    for case in ("P","U","M"):
        for mode in ("eno0","soft"):
            out=model["benchmark"](case,mode,n=20)
            need(abs(out["mass_step"][1]-2800)<2.e-6 and abs(out["mu"])>.5,
                 "transfer decomposition")
            print("Refit",case,mode,round(out["m"],3))
    print("case m lh ls t mu ma L det_I T_I x_I gm")
    for name,opts in STRESS.items():
        r=model["benchmark"]("P","eno",n=16,**opts)
        need(abs(r["rho"]-opts.get("rho",0.))<3.e-10,"stress remainder")
        need(abs(r["mass_step"][1]-opts.get("wino",2800.))<2.e-6,"stress target")
        need((r["mu"]<.5)==(name=="mt_lo"),"stress window")
        if name in ("mass_window","high_X"):
            upper=.645+r["x_I"]**2+abs(r["b_I"])
            need(.64<upper<1.44 and .5<abs(r["x_I"])<2 and r["init"][3]<1.44,"heavy proxy")
            if name=="high_X":
                need(.5<r["gm"]<2 and .5<r["mu"]<2 and r["M_Sigma"]<model["INPUT"],"high proxy")
        print(name,*(f"{r[k]:.6f}" for k in ("m","lh","ls","t","mu","ma","L","det_I")),
              f"{r['init'][3]:.6f}",f"{r['x_I']:.6f}",f"{r['gm']:.6f}",flush=True)


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U22 ")]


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
    changes = [("U22 fail 0", "U22 fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="include stress tests and interval proof")
    args=parser.parse_args()
    model=run_path(str(HERE/"coupled.py"))
    mass_strip()
    constants()
    for s in (1,-1):
        print("Detached",*detached(model,s))
    out=list(reference(model))
    need(len(out)==22,"row count")
    rows=["U22 "+" ".join(map(str,r)) for r in out]+["U22 fail 0"]
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print(f"PASS U22 | {len(out)} numeric records | {n} mutations rejected",flush=True)
    if args.full:
        stress(model)
        run_path(str(HERE/"certificate.py"),run_name="__main__")


if __name__=="__main__":
    main()
