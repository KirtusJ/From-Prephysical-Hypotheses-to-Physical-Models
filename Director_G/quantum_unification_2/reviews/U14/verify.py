"""U14. Exact controls for seesaw ambiguity in gauge combinations. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from math import isqrt, prod
from itertools import combinations, permutations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U14_Seesaw"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "76eb17d1509eef2d6b8e2342a8f4862bf695a33d169b2cf08c10ef492c767537",
    "source": "cfe3a7e7037262346deafd5a7ac29e2f22542f3b668b1f0b763d6db9aedf29df",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def row(a,M):
    return tuple(dot(a,col) for col in zip(*M,strict=True))


def show(*fields):
    vals = tuple(map(F,fields))
    need(all(v.denominator == 1 for v in vals), "guest scaling")
    return " ".join(str(int(v)) for v in vals)


# Inverse couplings ordered as U(1), SU(2), SU(3). Last column is the partner.
K, J = (-5,3,2), (-1,3,-2)
b = F(33,5), 1, -3
B = ((F(199,25),F(27,5),F(88,5)),(F(9,5),25,24),(F(11,5),9,14))
C = ((F(26,5),F(14,5),F(18,5),F(6,5),F(4,5)), (6,6,2,2,0), (4,4,0,0,2))
G = ((F(13,15),3,F(16,3)), (F(7,15),3,F(16,3)), (F(9,5),3,0), (F(3,5),3,0))
Z = tuple(map(F,(".31",".39",".42")))
ZTOP = tuple(map(F,(".47",".46",".58")))
KLOW = (40,95,502)
UNIT = 1/F(246**2*121*10,292)  # 10^12 GeV times 10^-4 eV / v_u^2
WEIGHTS = (((1,10,100),(4,30,200)),((1,1,1),(2,2,2)),((1,2,4),(3,4,4)))


def sweep(m,law,cap):
    """Linear program in barycentric weights and three nonnegative rays."""
    a,c = WEIGHTS[law]
    points = list({(dot(a,p),dot(c,p)) for p in permutations(m)})
    rays = [(a[i]+a[j],c[i]+c[j]) for i,j in combinations(range(3),2)]
    cut = []
    below = [y for x,y in points if x <= cap]
    if not below:
        return (0,)*6
    for x,y in points:
        if x <= cap:
            cut.extend(F(y) + F((cap-x)*v,u) for u,v in rays)
            cut.extend(F(y) + F((cap-x)*(z-y),t-x) for t,z in points if t>cap)
    mn, mx, eq = (F(min(below)), max(cut), min(cut))
    need(max(below) <= mx, "cap maximum")
    return tuple(q for value in (mn,mx,eq) for q in (value.numerator,value.denominator))


def corners():
    for k in range(8):
        p = [(ZTOP[j] if k & 2**j else Z[j])**2 for j in range(3)]
        l = [x*y for x,y in zip(row(K,B),p)]
        yield row(l,C)[:4],row(l,B)


def expected():
    rows = []
    for i,c in enumerate(zip(*C)):
        rows.append("U14 group "+show(i,*(5*x for x in c),5*dot(K,c),5*dot(J,c)))
    tests = [(KLOW,0,n) for n in (5400,5452,5453,10000,14560,51189,51190,57988)]
    tests.extend([((0,86,501),0,57988), ((40,40,40),0,57988),
                  (KLOW,1,2000), (KLOW,2,2500)])
    for i,(m,law,n) in enumerate(tests):
        rows.append("U14 cap "+show(i,law,n,*sweep(m,law,n)))
    for i,(lc,lb) in enumerate(corners()):
        rows.append("U14 corner "+show(i,*(50000*x for x in lc),*(250000*x for x in lb)))
    return rows+["U14 fail 0"]


def atan(q):
    terms = [F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(31)]
    return sum(terms[:-1]),sum(terms)


def log_ratio(q):
    # log((q+1)/(q-1)) by atanh series
    v = sum(F(2,(2*i+1)*q**(2*i+1)) for i in range(30))
    return v, v+F(2,61*q**61)/(1-F(1,q*q))


def constants():
    p,q = atan(5)
    u,v = atan(239)
    lo,hi = 16*p-4*v,16*q-4*u
    a,b0 = log_ratio(3)
    c,d = log_ratio(9)
    return (lo,hi),(3*a+c,3*b0+d)


def exp_hi(x):
    need(0 <= x <= 2, "exp domain")
    term,series = F(1),F(1)
    for j in range(1,17):
        term *= x/j
        series += term
    return series + term*x/17/(1-x/18)


def witnesses():
    (p,q),(l,h) = constants()
    need(dot(K,b)==-36 and dot(J,b)==F(12,5), "one-loop projections")
    need(row(K,C)==(0,12,-12,0,0) and
         row(J,C)==(F(24,5),F(36,5),F(12,5),F(24,5),-F(24,5)), "Yukawa")
    need(tuple(r[3]+r[4] for r in C)==(2,2,2), "partner")
    need(row(K,B)==(-30,66,12) and
         row(J,B)==(F(-174,25),F(258,5),F(132,5)), "mixing")
    need(sweep(KLOW,0,57988)==(12858,1,175242,1,11787752,101), "fixed trace")
    need(sweep(KLOW,1,2000)==(1274,1,4000,1,4000,1), "equal heavy masses")
    need(sweep(KLOW,0,5400)==(0,)*6, "infeasible cap")
    a,c = WEIGHTS[0]
    slopes = [F(c[i]+c[j],a[i]+a[j]) for i,j in combinations(range(3),2)]
    need(max(slopes)==F(34,11) and min(slopes)==F(204,101), "ray slopes")
    # Transpose orthogonality c^2-s^2=1, imaginary cross terms antisymmetric.
    # A unitary-only rotation would give the wrong diagonal c^2-s^2 here.
    def boost(base,i,j,t):
        sh = F(t,base[i]+base[j])
        ch = 1+sh
        need(ch-sh==1 and ch+sh>1, "complex orthogonal direction")
        y = list(base)
        y[i] = ch*base[i]+sh*base[j]
        y[j] = ch*base[j]+sh*base[i]
        need(sum(y)==sum(base)+2*t and max(y)<=max(base)+t, "orbit")
        return tuple(y)

    asc = boost((502,95,40),0,1,4776)
    desc = boost((95,40,502),0,2,F(7293,101))
    need(asc==(5278,4871,40), "upper extremum")
    records = [
        ((502,95,40),5452,12858, ".118064",".00057116",".00149529"),
        (KLOW,51190,103410, ".949523",".00459354",".01202585"),
        (desc,57988,F(11787752,101), "1.071649",".00518435",".01357259"),
        (asc,57988,175242, "1.609093",".00778436",".02037940"),
    ]
    for r,t,i,raw,j,shift in records:
        need(dot(a,r)==t and dot(c,r)==i,"assignment")
        I0,I1 = UNIT*l*i, UNIT*h*i
        for u,v,x,digits in (
                (I0,I1,raw,6),
                (I0*F(24,5)/(32*q**3),I1*F(24,5)/(32*p**3),j,8),
                (I0/(8*q*q),I1/(8*p*p),shift,8)):
            eps = F(1,2*10**digits)
            need(F(x)-eps < u <= v < F(x)+eps, ("rounding",x))
    for low,j,shift in ((F(12858),".00721",".01888"),
                        (F(11787752,101),".00260",".00681")):
        for log,pi in product((l,h),(p,q)):
            delta = (175242-low)*UNIT*log
            need(abs(delta*F(24,5)/(32*pi**3)-F(j))<F(".000005")
                 and abs(delta/(8*pi*pi)-F(shift))<F(".000005"), "spread")
    # Stress absence of the perturbative cap and an infeasible diagonal.
    far = boost(KLOW,1,2,10**6)
    need(dot(c,far)>10**8 and UNIT*dot(a,far)>1, "unbounded family")
    bad = (40,95,503)
    need(min(bad)>=40 and sum(bad)>=sum(KLOW)
         and 2*max(bad)-sum(bad)>2*max(KLOW)-sum(KLOW), "missing facet")
    # Two low normal-ordering illustrations. Mass units are eV here.
    for m1,m2,m3 in (tuple(F(n,10000) for n in KLOW), tuple(map(F,(".001",".00867",".0501")))):
        solar,atm = m2**2-m1**2, m3**2-m1**2
        need(F(".0000735")<solar<F(".00007466") and F(".002492")<atm<F(".002522"), "splittings")
        s,w = F(".303"),F(".0221")
        beta = (1-w)*((1-s)*m1**2+s*m2**2)+w*m3**2
        need(beta < F(".01")**2, "beta scale")
    need(exp_hi(8*10*h/(16*p*p)) < F("3.25")
         and 2368*F("3.25")<7800, "lower transport envelope")


def enclosure(x):
    scale = 10**12
    n = isqrt(x*scale**2//1)
    return F(n,scale), F(n+1,scale)


def rank_controls():
    # Exact directed square-root bounds. All angles are in the first quadrant.
    (p,q),(l,h) = constants()
    (a,c), coeff = WEIGHTS[0], (16,90,400)
    x,y,z = map(F,(".303",".0221",".546"))
    Y = tuple(F(v)**2 for v in (".000007",".001",".022"))
    need(sum(Y)<F(".001"), "lepton input")
    iso = [enclosure(t) for t in (x,y,z,1-x,1-y,1-z)]
    # h_12,h_23 in reversed order. Interval sums use all corners of each
    # monomial separately, avoiding correlations between repeated factors.
    def mon(*indices):
        return tuple(prod(iso[i][s] for i in indices) for s in (0,1))
    def bound(groups,scale):
        m = enclosure(F(scale))
        lo,hi = 0,0
        for weight,v in groups:
            t = [weight*u*w for u,w in product(v,m)]
            lo += min(t)
            hi += max(t)
        return lo,hi
    # PMNS phase pi, column order 3,2,1.
    e,f,g = Y
    left = bound([(-e,mon(1,0,4)),(f,mon(2,4,3,5)),(f,mon(2,4,0,2,1)),
                  (-g,mon(5,4,3,2)),(g,mon(5,4,0,5,1))],502*95)
    right = bound([(e,mon(0,4,3,4)),
                   (-f,mon(3,5,0,5)),(f,mon(3,5,3,2,1)),
                   (-f,mon(0,2,1,0,5)),(f,mon(0,2,1,3,2,1)),
                   (-g,mon(3,2,0,2)),(-g,mon(3,2,3,5,1)),
                   (g,mon(0,5,1,0,2)),(g,mon(0,5,1,3,5,1))],95*40)
    need(F("-.0395")<left[0]<=left[1]<F("-.0394")
         and F("-.0083")<right[0]<=right[1]<F("-.0082"), "matrix entries")

    def boost(d):
        t = F(57988-dot(a,d),a[0]+a[1])
        need(t>0, "positive boost")
        return (d[0]+t,d[1]+t,d[2]), t/(d[0]+d[1])
    equal,_ = boost((F(597,2),F(597,2),40))
    need(equal==(4908,4908,40) and dot(c,equal)==174872, "same leading log")
    for num,log,r in product(left,(l,h),(p,q)):
        delta = -12*UNIT*log**2*(2*(16-90)*num)/(16*r*r*32*r**3)
        need(F("-9.46e-9")<delta<F("-9.45e-9"), "double-log difference")
    # Trace-preserving two-angle chart at sin(u)=3/5, x=0.
    s,t = F(3,5),F(4,5)
    r,sy = boost((t*t*502+s*s*40,95,s*s*502+t*t*40))
    rho = F(c[0]+c[1],a[0]+a[1])
    du = ((c[0]-rho*a[0])-(c[2]-rho*a[2]))*2*s*t*(40-502)
    need(dot(a,r)==57988 and du==F("-48787.2"), "I derivative")
    i,j,k = coeff
    for h12,h23 in product(left,right):
        v = 2*s*s*h12-2*s*t*h23
        dx = 2*(i-j)*h12 + ((k-i)-sy*(i+j))*v
        need(F("14.5")<dx<F("14.6"), "Phi derivative")


def controls():
    witnesses()
    rank_controls()
    (p,q),(l,h) = constants()
    r,sm,s,hm,hp = map(F,(".117",".000735",".00074",".00928",".00929"))
    need(4*h/(8*p*p) < r and sm < 4*l/(128*q**4)
         and 4*h/(128*p**4) < s and hm < 4*l/(32*q**3)
         and 4*h/(32*p**3)<hp, "loop factors")
    # The gauge and trace box closes without specifying charged flavour.
    u,f,n = F(".5"),F(".001"),F(".28")
    def c_bound(profile):
        return max(dot(r0[:4],profile) for r0 in C)
    need(all(x>=0 for row0 in B+C for x in row0)
         and max(map(sum,B)) < 51 and c_bound((u,f,f,n))<=F("3.568"), "row limits")
    need(all(16*p*p*b[i]>F("3.568") for i in range(2))
         and -16*p*p*b[2]>51, "inverse-coupling monotonicities")
    for i,start in enumerate(map(F,(".34",".42"))):
        need(1/start - r*b[i] - s*51 > 1/ZTOP[i], "upper gauge")
    need(1/F(".50") + 3*r + s*F("3.568") < 1/Z[2], "lower strong")
    low = [dot(g,Z) for g in G]
    need(low[0]>6*u+f+n and low[1]>7*f+u and low[2]>7*f+n, "contraction")
    upper,lower = 4*n+f+3*u-low[3],dot(G[3],ZTOP)
    need(upper==F("1.265") and lower==F("1.662"), "proxy rates")
    for width,bottom,top in ((1,".82","1.16"),(F(1,4),".95","1.04")):
        need(exp_hi(width*r*upper)<F(top) and F(bottom)*exp_hi(width*r*lower)<1,
             "individual row bounds")
    need(exp_hi(2*r*n)<F("1.07") and 4*n<16*p*p, "mass separation")
    D, t = 7800,4776
    need(F("1.16")*UNIT*(D+11*t)<n and F("1.04")*UNIT*(D+t)<F(".053"), "proxy traces")
    need(UNIT*(F(".95")*t-F(".09")*D)>F(".014")
         and UNIT*(F(".82")*11*t-F(".34")*D)>F(".16"), "active gap")
    # Difference and negative-part bounds for z^A-z^B.
    pm = F(".337")
    need(max(ZTOP)**2 < pm and pm*s*51<1, "inverse variables")
    def change(c,tol):
        need(pm*s*(c+51*tol)<tol, "feedback gain")
    d0,d,dneg = map(F,(".00091",".00018",".0000021"))
    change(c_bound((u,f,f,n)),d0)
    w = F(".021")
    need(f+n+sum(G[0])*d0 < F(".29")
         and F(".29")*(exp_hi(6*r*u)-1)/6 < w, "up difference")
    change(c_bound((w,f,f,n)),d)
    need(max(map(sum,G))*d<F(".002")
         and r*u*(6*w+f+F(".053")+F(".002"))/4 < F(".0027"), "early up")
    need(F(".014") > 3*F(".0027")+f+F(".002")
         and F(".16") > 3*w+f+F(".002"), "positive up at contact")
    change(c_bound((0,f,f,0)),dneg)
    err = F(".000224")
    need(7*f+w+sum(G[1])*d < F(".03")
         and 7*f+n+sum(G[2])*d < F(".288")
         and 6*r*f*F(".318")<err, "charged differences")
    # Bounds on J and K in the specified finite system.
    need(sum(map(abs,row(J,B)))<85, "J mixing")
    marginal = F("9.6")*f+85*d
    lower = hm*(F("4.8")*(F(".014")/4+3*F(".16")/4)-marginal)
    avg = UNIT*(F(".34")*D+F("1.16")*34*t/4)
    upper = hp*(F("4.8")*(w/2+avg)+marginal)
    need(F(".0052")<lower<upper<F(".0096"), "J window")
    for lc,lb in corners():
        need(0<lc[0]<100 and abs(lc[1])<100 and abs(lc[2])<28
             and 12<lc[3]<28, "KC corner")
        need(lb[0]>-31 and min(lb[1:])>0
             and sum(max(x,0) for x in lb)<1000 and sum(map(abs,lb))<1300, "KB corner")
    need(128*f+31*d+1000*dneg<F(".14"), "K mixing error")
    weighted = (F(".014")*7+F(".16")*9)/32
    lower = hm*(sm*(12*weighted-F(".14")/2)-err)
    upper = hp*(s*(28*n+100*w+128*f+1300*d)/2+err)
    need(F(".0000013")<lower<upper<F(".00004"), "K window")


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
    need(s.count("starting Research (9344 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U14 ")]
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
    print("PASS U14. Seesaw orbit, fixed thresholds and gauge feedback bounds.")


if __name__=="__main__":
    main()
