"""U12. Visible states, polarized pair cuts and spectral constraints. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U12_Species"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "68200b9607ceeb91393b318ca2debd4107e7d1f16c9f09d9b520a1056edc162e",
    "source": "944fab84c49b8720b9355128586d28bb26ceb1dd204a370ee81fc6f258d08967",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


M = 2435*10**15
SHELLS = ((5,5,0),(5,4,3),(5,3,4),(5,0,5),
          (13,12,5),(13,5,12),(25,24,7),(25,7,24))


def basis(n):
    # Independent reconstruction from unbroken representations.
    light_c = 3*(6+3+1+3+2)+2*2+n
    remnant_c = (8+3+1)+(3+3)
    left_v = 8+3+1
    massive_v = 2*(3*2)
    c = light_c+remnant_c
    scalars = 2*c+massive_v
    weyl = c+2*massive_v+left_v
    bosons = 2*(c+left_v)+4*massive_v
    uv = 5*c+20*massive_v+15*left_v
    need(uv==755+5*n and bosons==2*(103+n),"Higgsing")
    return n,c+massive_v,left_v+massive_v,left_v,massive_v,scalars,weyl,bosons,uv


def massive(x):
    return 13+56*x+48*x*x


def shell(a,p,m):
    need(a*a==p*p+m*m,"on shell")
    s=4*a*a
    x=F(m*m,s)
    beta=F(p,a)
    # 3 times scalar, 12 times Dirac and 3 times vector unaveraged
    # squared stress contractions. No final-state phase factor here.
    scalar=beta**4*s*s/2
    fermion=6*beta**2*(1+8*x/3)*s*s
    tt=(12+32*x*x)*s*s/2
    tl=24*m*m*s
    ll=(1+4*x)**2*s*s/2 if m else 0
    v=2*(tt+tl+ll)/(s*s)
    need(v==(massive(x) if m else 12),"massive vector")
    if m:
        need(v!=13+(56*x+48*x*x)/13,"different massive polynomial")
    return a,p,m,scalar,fermion,tt,tl,ll


def inverse():
    # Reconstruct each chiral weight from free scalar and fermion cuts.
    data=[]
    for m in (0,3,4,5,6):
        x=F(m*m,100)
        b2=max(1-4*x,F(0))
        b=F(isqrt(b2.numerator),isqrt(b2.denominator))
        need(b*b==b2,"rational grid")
        f=(2*b**5+3*b**3*(1+8*x/3))/5
        data.append(f)
    lo=hi=checksum=0
    for n,t in enumerate(combinations_with_replacement(data,3),1):
        z=sum(t)
        for k,y in enumerate(t,1):
            lower=max(F(0),(z-k+1)/(4-k))
            upper=min(F(1),z/k)
            need(lower**2<=y**2<=upper**2,"inversion")
            lo+=int(z==k*y)
            hi+=int(z==k-1+(4-k)*y)
        checksum+=n*(125*z)**2
    return n,lo,hi,checksum


def expected():
    def line(name,t):
        need(all(x==int(x) for x in t),name)
        return "U12 "+name+" "+" ".join(str(int(x)) for x in t)
    return ([line("basis",basis(n)) for n in range(4)]+
            [line("shell",shell(*t)) for t in SHELLS]+
            [line("order",inverse()), "U12 fail 0"])


def atan_interval(q):
    # Alternating rational bounds for atan(1/q).
    z=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(12))
    return z,z+F(1,25*q**25)


def sqrt_limits(x):
    d=10**14
    z=F(x*d*d)
    a=isqrt(z.numerator//z.denominator)
    return F(a,d),F(a+1,d)


def polynomial_checks():
    # All identities here have degree at most two in x=m^2/s.
    for x in map(F, (0,F(1,12),F(1,4))):
        y=1-4*x
        need(12+32*x*x+48*x+(1+4*x)**2==massive(x),"polarizations")
        need(2*y*y+3*y*(1+8*x/3)==5*y,"chiral")
        need(y*y+6*y*(1+8*x/3)+massive(x)==20*(1+2*x),"massive vector SUSY")
        need(y*(56+96*x)-2*massive(x)==30*(1-8*x-16*x*x),"split maximum")
    # At the stationary point x=(sqrt(2)-1)/4, the polynomial
    # 13+56*x+48*x^2 reduces to 8+8*sqrt(2).
    a,b=13+F(48*3,16)-14,14-F(96,16)
    need((a,b)==(8,8),"stationary polynomial")
    need((2*(a*a+2*b*b)-4*a*b,4*a*b-a*a-2*b*b)==(128,64),"maximum squared")


def controls():
    polynomial_checks()
    l,u=atan_interval(5)
    v,w=atan_interval(239)
    pil,pih=16*l-4*w,16*u-4*v
    need(F(314159,100000)<pil<pih<F(314160,100000),"pi")
    l2,h2=sqrt_limits(2)
    top=614+96*sqrt_limits(2+h2)[1]
    bottom=614+96*sqrt_limits(2+l2)[0]
    x=F(9,100)
    need(massive(x)==F(184288,10000) and 13+(56*x+48*x**2)/13==F(134176,10000),
         "massive comparison")
    need(F(79138,100)<bottom<top<F(79139,100),"split envelope")
    need(top/(960*pil*103)<F(255,100000),"split response")
    need(F(2478,10**6)<770/(960*pih*103)<770/(960*pil*103)<F(2479,10**6),
         "degenerate response")
    for n,tag in ((103,2399276),(106,2365081)):
        need((tag*10**11)**2*n<M*M<((tag+1)*10**11)**2*n,"cutoff")
    need(103*49**2<500**2<106*49**2,"threshold jump")
    need(F(1425,100000)<1-sqrt_limits(F(103,106))[1] and
         1-sqrt_limits(F(103,106))[0]<F(1426,100000),"count effect")

    # The leading free cuts determine different spectral responses
    # despite equal low-energy seesaw kernels under a universal rescaling.
    E=10**14
    m=3*10**13
    need(2*m<E<4*m and 106*E**2<M**2,"both single masses light")
    need(F(1,m)==F(2,2*m),"seesaw scaling")
    inv=F(192,25)
    need(inv**2==15**2*(1-4*F(m*m,E*E))**3,"open increment")
    r0=inv*E**2/(960*M**2)
    need(F(4294,10**15)<r0/pih<r0/pil<F(4295,10**15),"response difference")

    # Double trace and rank-one adjoint VEV. The hypercharge generator
    # is -D/sqrt(60). Single traces evaluate with weights (Y, weak, color).
    d=(2,2,2,-3,-3)
    need(all(j*j==6-j for j in d),"minimal polynomial")
    need(sum(j*j for j in d)==30 and F(sum(j*j for j in d)**2,60)==15,"trace")
    for n in range(12):
        y=F(sum(j**(n+2) for j in d),30)
        need(2*2**n+3*(-3)**n==5*y,"K blindness")
    q=300*F((3*10**15)**2,M**2)
    need(F(1430,10**6)<q*pil<q*pih<F(1431,10**6),"double trace")
    print("Cutoffs %.7g and %.7g GeV. Split envelope %.8f. Free cut difference %.8g." %
          (M/103**0.5,M/106**0.5,top,r0/pil))


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (9192 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U12 ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    controls()
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} mutations.")
    print("PASS U12. Visible state inventory and spin-two spectral checks.")


if __name__=="__main__":
    main()
