"""U16. Exact small-sector, radial-energy and cosmological checks."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations
from math import ceil, comb, factorial, floor, isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U16_Monopoles"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def row(name, *values):
    return "U16 "+name+" "+" ".join(map(str,values))+" ."


def enclosure(lo, hi, scale):
    a,b = floor(lo*scale),ceil(hi*scale)
    need(a <= lo*scale <= hi*scale <= b and b-a <= 1, "constant enclosure")
    return a,b


def atan_pair(k):
    # Alternating sums through the negative term, then through the next positive one.
    lo = sum(F((-1)**n,(2*n+1)*k**(2*n+1)) for n in range(60))
    return lo, lo+F(1,121*k**121)


def constants():
    a,b = atan_pair(2)
    c,d = atan_pair(3)
    # atan(1/2)+atan(1/3) = pi/4
    pi = 4*(a+c),4*(b+d)
    lo = sum(F(3**n,factorial(n)) for n in range(64))
    hi = lo+F(3**64,factorial(64))*F(65,62)
    decay = 1/hi,1/lo
    return pi,decay


def balanced(n, size):
    # The nearest integer block to its mean is the unique minimizer up to permutations.
    t,r = divmod(n,size)
    return (size-r)*t*t+r*(t+1)**2, comb(size,r)


def charges():
    y = (F(-1,3),)*3+(F(1,2),)*2
    c = (F(1,3),F(1,3),F(-2,3),0,0)
    t = (0,0,0,F(1,2),F(-1,2))
    q = tuple(i+j for i,j in zip(y,t))
    magnetic = tuple(i+j for i,j in zip(q,c))
    need(magnetic == (0,0,-1,1,0), "primitive loop")
    need(sum(i*i for i in y) == F(5,6), "hypercharge level")
    need(any(i.denominator > 1 for i in q), "pure EM control")
    need(all((3*i).denominator == 1 for i in q), "pure EM")
    for n in range(-6,7):
        for i,j in combinations(range(5),2):
            # Roots e_i-e_j, ten weights e_i+e_j, and both fundamental signs.
            for charge in (magnetic[i]-magnetic[j],magnetic[i]+magnetic[j],
                           magnetic[i],-magnetic[j]):
                need((n*charge).denominator == 1,"Dirac integrality")
        a,u = balanced(-n,3)
        b,v = balanced(n,2)
        pure = int(all((n*i).denominator == 1 for i in y))
        em = int(all((n*i).denominator == 1 for i in q))
        yield row("flux",n,a+b,u*v,a+n*n,u,pure,em)


def integral(m,n):
    # Integral of t^(2n)/(1+t^2)^m over the positive axis, divided by pi.
    j = m-1-n
    return F(factorial(2*n)*factorial(2*j),
             2*4**(m-1)*factorial(n)*factorial(j)*factorial(m-1))


def radial(pi):
    potential = sum((F(int(i in (2,3)))-F(2,5))**2 for i in range(5))/16
    a = sum(c*integral(4,n) for n,c in ((1,6),(2,2),(3,F(1,2))))
    b = F(3,2)*integral(3,1)
    c = potential*integral(2,1)
    need((a,b,c) == (F(21,64),F(3,32),F(3,160)), "trial integrals")
    out = [row("integrals",0,*[int(320*t) for t in (a,b,c)])]
    for j in range(6):
        f2 = 400*potential*5**4*(1-F(j*j,25))**2
        need(f2.denominator == 1, "scaled potential")
        out.append(row("potential",j,int(f2)))
    return out,(a,b,c)


def radiation(pi):
    # H^3/s for T=1e15 and gS=g*=228.75. Independent true-value
    # enclosure uses a much finer square-root interval than the guest.
    den = 4*2435**3
    def bracket(d):
        root = isqrt((61*10**(2*d))//24)
        return F(root,10**d),F(root+1,10**d)
    r0,r1 = bracket(32)
    lo,hi = pi[0]*r0/den,pi[1]*r1/den
    a,b = bracket(8)
    pl,ph = enclosure(*pi,10**8)
    rad = floor(pl*a*10**11/den),ceil(ph*b*10**11/den)
    need(rad[0] <= lo*10**19 <= hi*10**19 <= rad[1] <= rad[0]+12, "horizon")
    return rad


def expected():
    results = list(charges())
    pi,decay = constants()
    energy, (a,b,c) = radial(pi)
    results.extend(energy)
    dec = enclosure(*decay,10**10)
    results.append(row("constants",0,*enclosure(*pi,10**12),*dec))
    R = F(4,3)
    for j in (1,2,4):
        m = a/R+b*R+c*R**3*F(j,2)**2
        results.append(row("mass",j,*enclosure(m*pi[0],m*pi[1],10**8)))

    R = F(3,2)
    m = a/R+b*R+c*R**3/4
    sp2 = F(2435**2,200**2*103)
    need((m*pi[1])**2 < sp2 < F(25,16), "cutoff control")
    sp = isqrt(floor(sp2*10**16))
    results.append(row("cutoff",0,*enclosure(m*pi[0],m*pi[1],10**8),sp,sp+1))

    M = 2*10**17
    planck = 2435*10**15
    TR = 10**9
    H = 10**11
    s0 = 2891
    budget = F("0.1200")*F("1.053672e-5")/s0
    beta = 4*budget/(3*TR)
    ymax = budget/M
    y = enclosure(ymax,ymax,10**35)
    results.append(row("budget",0,*enclosure(budget,budget,10**18),*y,
                       *enclosure(beta,beta,10**27)))
    coeff = 4*F("1.4e-16")/(F("1.5e-3")*29979245800*s0)
    results.append(row("local",0,*enclosure(pi[0]*coeff,pi[1]*coeff,10**35)))
    rad = radiation(pi)
    results.append(row("radiation",0,*rad,
                       floor(F(y[0]*10**9,rad[1])),ceil(F(y[1]*10**9,rad[0]))))
    gmag,drag = 40,60
    stop = F(M,TR*(gmag*drag)**2)
    root_limit = F(3,20)
    # I_R bound, with gS/sqrt(g*) <= 20, monotone gS varying by <= exp(6).
    need(stop>1 and F(TR,M)<root_limit**10 and
         (2*pi[1]*20/45)**2*90 < 27**2, "capture rate")
    cap = 27*12*gmag**2*F(planck,M)*root_limit
    need(cap < 10**6, "post-reheating integral")
    results.append(row("capture",0,floor(stop),
                       int((root_limit**10*F(M,TR)-1)*20**10),
                       int((10**6-cap)*4000)))

    seed = F(H*TR,4*planck**2)
    l,r = enclosure(seed,seed,10**27)
    fractions = (F(1),F(1,100),F(1,10**6))
    first = {}
    for n in range(16):
        lo,hi = seed*decay[0]**n,seed*decay[1]**n
        scale = 10**(n+27)
        need(l <= lo*scale <= hi*scale <= r <= l+12, "dilution interval")
        flags = []
        for f in fractions:
            if hi + F(3,10**41) < ymax*f:
                flags.append(1)
                first.setdefault(f,n)
            else:
                need(lo > ymax*f, "indeterminate threshold")
                flags.append(0)
        results.append(row("seed",n,l,r,*flags))
        l = floor(F(l*dec[0],10**9))
        r = ceil(F(r*dec[1],10**9))
    need([first[f] for f in fractions] == [8,9,12], "integer crossings")
    need(0 < 1/ymax-1/seed and seed/(1+seed*10**26) > ymax, "survival criterion")
    need(3*planck**2*H**2 < pi[0]**2*10*(5*10**14)**4/30, "temperature ceiling")
    need(F(45,2)*F(25,7)**3/pi[0]**4 < 11 and
         11*decay[1]**32 < F(3,10**41), "thermal guard")
    results.append(row("guard",0,22*7**3*157**4-45*25**3*50**4,
                       3*2**32-11*10**9,625*10000-2435**2))
    return results+["U16 fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U16 ")]


def check(receipt, data, reference, source):
    need(all(receipt[k] == v for k, v in PINS.items()), "configuration")
    need(receipt["application"] == APP and receipt["qemu_reaped"] is True, "run")
    need(receipt["source"] == source and receipt["serial"] == digest(data), "digest")
    text = data.decode(errors="replace")
    need("UEFI v" in text and "display: Bochs, 1920x1080" in text, "boot")
    need(receipt["kernel"]+" (measured; equal" in text, "kernel")
    starts = re.findall(r"starting Research \(\d+ bytes, SHA-256 ([0-9a-f]{64})\)", text)
    need(starts == [receipt["elf"]], "ELF")
    need(text.count("Research ended") == 1 and "Research ended DONE: exit 0 " in text
         and "ended FAULT" not in text and "KERNEL STOPPED:" not in text, "exit")
    rows = payload(data)
    need(rows == receipt["payload"] and len(rows) == len(reference), "payload")
    need(rows == reference, "mass, charge or yield")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = 2
        for i in range(first, len(fields)-1):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U16 fail 0", "U16 fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    rows = expected()
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    check(receipt,data,rows,source)
    rejected = 0
    for old, new in changes(rows, receipt["elf"]):
        need(old != new and data.count(old.encode()) == 1, "mutation")
        altered = data.replace(old.encode(), new.encode(), 1)
        edited = dict(receipt, serial=digest(altered), payload=payload(altered))
        try:
            check(edited, altered, rows, source)
        except RuntimeError:
            rejected += 1
        else:
            raise RuntimeError("mutation accepted")
    print(f"PASS U16 | {len(rows)} records | 13 windings | 16 seed levels | "
          f"{rejected} mutations rejected")


if __name__ == "__main__":
    main()
