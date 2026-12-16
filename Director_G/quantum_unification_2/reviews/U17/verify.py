"""U17. Directed enclosures of Higgs soft running and checks of exact matching. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U17_Bilinear"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "fb73a4026f32251be222555cca4fe1003dfea486087c2443b2702e42e6ba4e4f",
    "source": "82a7351aeb23dc295e7d42b6d3c14e822ac5308b0a0ea326844e9bdda955b90d",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


# Integer endpoints in units of 10^-20. Diagnostic printing uses float only.
S = 10**20


def raw(lo,hi):
    x = object.__new__(I)
    x.lo,x.hi = lo,hi
    return x


class I:
    __slots__ = ("lo","hi")

    def __init__(self,lo,hi=None):
        a,b = F(lo),F(hi if hi is not None else lo)
        need(a<=b, "empty interval")
        self.lo = a*S//1
        self.hi = -(-b*S//1)

    def __neg__(self):
        return raw(-self.hi,-self.lo)

    def __add__(self,other):
        if isinstance(other,int):
            return raw(self.lo+S*other,self.hi+S*other)
        return raw(self.lo+other.lo,self.hi+other.hi)

    __radd__ = __add__

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return other+(-self)

    def __mul__(self,other):
        if isinstance(other,int):
            a,b = self.lo*other,self.hi*other
            return raw(min(a,b),max(a,b))
        a,b,c,d = self.lo,self.hi,other.lo,other.hi
        z = (a*c,a*d,b*c,b*d)
        return raw(min(z)//S,-(-max(z)//S))

    __rmul__ = __mul__

    def __truediv__(self,other):
        if isinstance(other,int):
            need(other>0, "denominator")
            return raw(self.lo//other,-(-self.hi//other))
        need(other.lo>0,"reciprocal")
        return self*raw(S*S//other.hi,-(-S*S//other.lo))

    def __repr__(self):
        return f"[{self.lo/S:.9g},{self.hi/S:.9g}]"

    def within(self,lo,hi):
        return F(lo)*S < self.lo <= self.hi < F(hi)*S

    def sqrt(self):
        need(self.lo>=0, "root")
        return raw(isqrt(self.lo*S),isqrt(self.hi*S)+1)


def upper(a,b):
    # Bilinear extension of the quadratic upward system. Coordinates in text.
    g,y,p,l = a[:4]
    G,Y,P,L = b[:4]
    h = 3*Y+48*(P-G)/5
    j = P+21*L/5-10*G
    out = [-6*g*G, 2*y*(9*Y+(24*P-96*G)/5), 2*p*(h+j), 6*l*j]
    if len(a)>4:
        U,D,Sigma,T = b[4:8]
        top = 6*y*(U+2*T)
        mix = 2*p*(U+D+Sigma)
        out.extend([top+24*mix/5,24*mix/5,126*l*Sigma/5+mix,top,a[8]*h,2*a[9]*j])
    return out


def lower(a,b):
    z,w,g,y,e,r = a
    Z,W,G,Y = b[:4]
    return [-66*z*Z/5,-2*w*W,6*g*G,
            2*y*((13*Z+80*G)/15+3*W-6*Y),-12*e*Y,r*(3*Z/5+3*W-3*Y)]


def coefficient(f,jet,n):
    # Taylor coefficient of degree n from the bilinear RHS.
    terms = [f(jet[j],jet[n-1-j]) for j in range(n)]
    return [sum(component)/n for component in zip(*terms)]


def solve(f,z,duration,steps,order=6):
    h = duration/steps
    interval = raw(min(0,h.lo),max(0,h.hi))
    pad = I("-.09",".09")
    history = []
    for _ in range(steps):
        candidate = [v+pad for v in z]
        tube = [u+interval*v for u,v in zip(z,f(candidate,candidate))]
        need(all(q.lo<t.lo and t.hi<q.hi for t,q in zip(tube,candidate)),
             ("existence tube",z,tube))
        # Refine the enclosure of the continuous segment before derivatives.
        for _ in range(2):
            tube = [u+interval*v for u,v in zip(z,f(tube,tube))]
        history.append(tube)
        base,rest = [z],[tube]
        for j in range(1,order):
            base.append(coefficient(f,base,j))
            rest.append(coefficient(f,rest,j))
        accum = coefficient(f,rest,order)
        for term in reversed(base):
            accum = [u+h*v for u,v in zip(term,accum)]
        z = accum
    return z,history


def atan(q):
    terms = [F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(31)]
    return sum(terms[:-1]),sum(terms)


def log_ratio(q):
    # log((q+1)/(q-1)) by atanh series
    v = sum(F(2,(2*i+1)*q**(2*i+1)) for i in range(30))
    return v, v+F(2,61*q**61)/(1-F(1,q*q))



def durations():
    p,q = atan(5)
    u,v = atan(239)
    lo,hi = 16*p-4*v,16*q-4*u
    def ln(x):
        # Only x>=1 is needed. Reduce to [1,2) and use log_ratio.
        k = 0
        while x>=2:
            k += 1
            x /= 2
        s,t = log_ratio(3)
        a,b = log_ratio((x+1)/(x-1)) if x!=1 else (0,0)
        return k*s+a,k*t+b
    # log(243.5/sqrt(103)) and log(10^10)
    a,b = ln(F(487,2)**2/103)
    l,h = ln(F(10))
    return I(a/(32*hi**2),b/(32*lo**2)), I(10*l/(16*hi**2),10*h/(16*lo**2))


def exp_hi(x):
    need(0 <= x <= 2, "exp domain")
    term,series = F(1),F(1)
    for j in range(1,17):
        term *= x/j
        series += term
    return series + term*x/17/(1-x/18)


def uniform():
    top,low = durations()
    need(top.within(".02012",".020124") and low.within(".14581",".146"), "durations")
    p,q = atan(5)
    u,v = atan(239)
    pi_hi = 16*q-4*u
    # Gauge bounds and logistic envelope.
    need(1-3*F(".146")>0, "lower strong coupling")
    need((1-1/(1+F("6.6")*F(".146")))/22<F(".023"), "trace bound")
    phi = F("6.58")
    k = F("19.6")
    need(F("21.2")*4*pi_hi*(exp_hi(k*F(".020124"))-1)/k < phi, "P envelope")
    B = F(72,53)
    H = B*phi/(1+phi)
    c = F(24,53)*F(".60")
    need(H<F("1.17928") and 1-H/3>F(".60"), "deficit cap")
    need(c*((1+phi)**2-1)/(2*phi)<B, "decreasing envelope")
    need(c*phi/(2*(1+phi))-F(".023")>F(".0949"), "weighted deficit")
    # Benchmark necessary conditions for 1<t<=11/5 and zeta<=10^-7.
    need(F(25,146)-F("1e-7")>F(".17123"), "D goal")
    need(F("1.17928")-F(".0949")*F(".086")<F("1.17123"), "A goal")
    need(1-2*(F(".17928")+F("1e-7"))>F(".6414"), "asymmetry")
    need(3-3*F(".086")-F("1.17928")>0, "positive sum")
    need(F(".6414")*F("2.977")>F("1.8288") and
         2*F(".6414")/F("1.8288")>F(".70"), "E bound")
    # Right Riemann sum of an increasing envelope.
    h = F(".146")/32
    J = sum(h*exp_hi(F(58,15)*s)*(1-2*s/3)/(1-3*s)**2
            for s in (i*h for i in range(1,33)))
    need(J<F(".355") and 1/(1+12*F(".54")*J)>F(".30"), "Y bound")
    # 1-exp(-x) >= 1-1/sum_{0..8} x^i/i! for x>=0
    def decay(x):
        term,total = F(1),F(1)
        for i in range(1,9):
            term *= x/i
            total += term
        return 1-1/total
    mindose = F(".54")*decay(F("19.2")*F(".02012"))/F("19.2")
    need(F(".60")*decay(18*mindose)>F(".089"), "contradiction")
    # Common-scale proportional assumptions.
    need((F(".8")**2+F(".25"))*F(169,89)==F("1.2")**2+F(".25"), "mass split")
    need((F(".8")+F(".25"))*F(29,21)==F("1.2")+F(".25"), "squared split")
    need((F(11,5)**2-1)/(F(11,5)**2+1)==F(48,73), "cosine")


def model(y,p,l,sign,escape=False):
    a,b = durations()
    g,t = I(".45"),I("2.2")
    # X = 10^16 GeV, m = 10^6 GeV. zeta is a tree potential parameter.
    zeta = I(F("91.2")**2/(2*10**12))
    start = [g,y,p,l]
    mid,v1 = solve(upper,start,a,16)
    end,v2 = solve(upper,mid+[I(1)]*6,-a,16)
    u0,din = I(1),I(1)
    u,d,s,h,K,G = end[4:]
    down,v3 = solve(lower,[g,g,g,y,I(1),I(1)],b,48)
    z,_,_,yl,E,R = down
    tr = u+2*h
    def soft(z,e):
        delta = (u-d)*(z/g-1)
        return (u+(e-1)*tr/2+delta/22,d-delta/22,
                h+(e-1)*tr/6+delta/66, h+(e-1)*tr/3-2*delta/33,delta)
    if escape:
        # Transport of diagonal soft data is affine.
        def image(u0,din):
            vec,_=solve(upper,mid+[u0,din,I(1),I(1),I(1),I(1)],-a,16)
            a0,b0,_,h0=vec[4:8]
            delta = (a0-b0)*(z/g-1)
            return a0+(E-1)*(a0+2*h0)/2+delta/22, b0-delta/22
        A,B = image(I(0),I(0))
        aa,bb = image(I(1),I(0))
        cc,dd = image(I(0),I(1))
        aa,bb,cc,dd = aa-A,bb-B,cc-A,dd-B
        goal = zeta*(1-t*t)/(1+t*t)
        du = -t*t/(1+t*t)+goal-A
        ddn = -I(1)/(1+t*t)-goal-B
        jac = aa*dd-cc*bb
        u0 = (du*dd-ddn*cc)/jac
        din = (aa*ddn-bb*du)/jac
        end,v2 = solve(upper,mid+[u0,din,I(1),I(1),I(1),I(1)],-a,16)
        u,d,s,h,K,G = end[4:]
        tr = u+2*h
    U,D,q,v,_ = soft(z,E)
    x = sign*((D-t*t*U)/(t*t-1)-zeta).sqrt()
    y2 = U+D+2*x*x
    bq = -t*y2/(1+t*t)
    r = 3*(p/l).sqrt()
    eps = 5*(g/l).sqrt()/10**10
    def shift(sigma,eps):
        return 2*(1-eps*sigma)/(1+(1+8*eps*(1-eps*sigma)).sqrt())
    shift_X = shift(s,eps)
    shift_in = shift(I(1),eps*G)
    xX,bX = x/R,bq/R
    shift_cost = r*(s-1+(1-shift_X)*(1-shift_X))
    residual = 2*xX-bX-shift_cost
    d0 = residual/(3*K)
    c = (xX+r*shift_X)/K-d0
    ri = r*G/K
    xi = d0+c-ri*shift_in
    bi = 2*xi-3*d0-ri*(1-shift_in)*(1-shift_in)
    mHi = (u0+din+2*xi*xi+((u0-din)*(u0-din)+4*bi*bi).sqrt())/2
    deti = (u0+xi*xi)*(din+xi*xi)-bi*bi
    detX = (u+xX*xX)*(d+xX*xX)-bX*bX
    # Check continuous lower scalar evolution using the enclosures of each step.
    B2 = bX*bX/(xX*xX)
    diag = []
    for Z,W,G3,Y,e,ratio in v3:
        U1,D1,Q1,V1,delta = soft(Z,e)
        XX = xX*xX*ratio*ratio
        Sdot = (d-u)*66*Z*Z/(5*g)
        Udot = -6*Y*e*tr+Sdot/22
        Ddot = -Sdot/22
        Xdot = 2*XX*(3*Z/5+3*W-3*Y)
        # Determinant and D-flat coefficient determined in the lower theory.
        slope = (D1+XX)*Udot+(U1+XX)*Ddot+(U1+D1+2*XX-B2)*Xdot
        flat = U1+D1+2*XX+2*bX*ratio
        diag.append([U1+XX,D1+XX,flat,Q1,V1,delta,slope])
    return {k:v for k,v in locals().items() if isinstance(v,I) or k in ("start","mid","end","down","diag","v1","v2","v3")}



def tangent(f):
    def system(a,b):
        j = len(a)//2
        x,y = a[:j],b[:j]
        dx,dy = f(a[j:],y),f(x,b[j:])
        return f(x,y)+[u+v for u,v in zip(dx,dy)]
    return system


def derivative(r):
    # Vary only Y(X) in the inverse residual, including both running legs.
    g,y,p,l = r["start"]
    a,b = durations()
    mid,_ = solve(tangent(upper),r["start"]+[I(0),I(1),I(0),I(0)],a,16)
    initial = mid[:4]+[I(1)]*6+mid[4:]+[I(0)]*6
    end,_ = solve(tangent(upper),initial,-a,16)
    du,dd,ds,dh = end[14:18]
    lower_input = [g,g,g,y,I(1),I(1)]+[I(0)]*3+[I(1),I(0),I(0)]
    out,_ = solve(tangent(lower),lower_input,b,48)
    E,R,t,z = r["E"],r["R"],r["t"],r["z"]
    dE,dR = out[-2:]
    diff = (du-dd)*(z/g-1)
    dU = du + ((du+2*dh)*(E-1)+r["tr"]*dE)/2 + diff/22
    dD = dd - diff/22
    x = r["x"]
    dx = -(dD-t*t*dU)/((-2*x)*(t*t-1))
    db = -t*(dU+dD+4*x*dx)/(1+t*t)
    q,eps = r["shift_X"],r["eps"]
    dq = -eps*ds/(1+4*eps*q)
    return (2*dx-db)/R - (2*x-r["bq"])*dR/(R*R) - r["r"]*(ds-2*(1-q)*dq)


def cases():
    r0=model(I(".65"),I(1)/16,I(1),1)
    r1=model(I(".551"),I(".25"),I(1),-1)
    r2=model(I(".552"),I(".25"),I(1),-1)
    r3=model(I(".65"),I(1)/16,I(1),1,escape=True)
    r4=model(I(".551",".552"),I(".25"),I(1),-1)
    return (r0,r1,r2,r3,r4)


def validate(r):
    def check(name,lo,hi):
        need(r[name].within(lo,hi),(name,r[name]))
    for path in ("v1","v2","v3"):
        for z in r[path]:
            need(all(v.within(0,"1.1") for v in z[:4]), "dimensionless profile")
    for z in r["v2"]:
        need(z[6].within(".55","1.1") and z[7].within(".74","1.1"),"adjoint, ten")
    for name,x in zip(("g","Y","P","L"),range(4)):
        need(r["end"][x].lo <= r["start"][x].lo <= r["end"][x].hi, ("round trip",name))
    check("eps",0,"1e-8")
    check("shift_X",".99999999",1)
    check("shift_in",".99999999",1)
    check("bi","-1.3","-.6")
    check("deti",".29",2)
    check("mHi",1,3)
    check("detX",".7",2)
    check("bX","-.7","-.4")
    check("bq","-.6","-.35")
    check("y2",".99",2)
    for x in [r["xi"],r["xX"],r["x"]]:
        need((x*x).within(".25","1.2"),"mu")
    need((r["u0"]+r["din"]+2*r["xi"]*r["xi"]).within(".25",4), "input trace")
    for U,D,flat,Q,V,delta,slope in r["diag"]:
        need(U.within(".17",2) and D.within(".82",2) and flat.within(".24",2), "diagonals")
        need(Q.within(".5",1) and V.within(".24",1) and delta.within("-.10",".10"),"stops")
        need(slope.within(-14,-3),"lower determinant")
    # Both light stationarity equations, using the exact expressions without any pole fit.
    zeta,t = r["zeta"],r["t"]
    cos2 = (1-t*t)/(1+t*t)
    for value in (r["U"]+r["x"]*r["x"]+r["bq"]/t-zeta*cos2,
                  r["D"]+r["x"]*r["x"]+r["bq"]*t+zeta*cos2):
        need(value.lo<=0<=value.hi,"stationarity")
    # Matching calculated directly with the large terms kept.
    eps,a = r["eps"],r["shift_X"]
    xr,cr = r["K"]*r["d0"], r["K"]*r["c"]
    small = 1-a-eps*(r["s"]+2*a*a)
    need(small.lo<=0<=small.hi, "shift equation")
    # Multiply by eps so the large cancellation is numerically harmless.
    raw_b = -r["r"]+eps*(2*cr-xr)+r["r"]*(1+eps*a)*a
    diff = raw_b-eps*r["bX"]
    need(diff.lo<=0<=diff.hi, "adjoint matching")


def controls():
    uniform()
    data = cases()
    for r in data:
        validate(r)
    P,A,B,H,G = data
    velocity = derivative(G)
    need(velocity.within("-1.062","-.976"), "strict decrease of residual")
    root = I(".551")+A["residual"]/(-velocity)
    need(root.within(".55133",".55137"), "mean value bracket")
    for case, table in [
        (P,{"x":(".56631",".56632"), "bq":("-.58445","-.58444"),
            "d0":(".69885",".69886"), "c":(".62100",".62102"),
            "xi":(".59120",".59121"), "residual":("2.1728","2.1729")}),
        (A,{"residual":(".000354",".000355")}),
        (B,{"residual":("-.000665","-.000664")}),
        (G,{"x":("-.571","-.564"), "c":(".886",".902"), "xi":("-.606","-.583"),
            "bq":("-.548","-.539")}),
        (H,{"jac":(".6061",".6062"), "u0":("-.20935","-.20933"),
            "din":("-.16376","-.16374"), "x":(".99999999","1.00000001"),
            "d0":(".92927",".92928"), "c":(".84715",".84716"),
            "xi":("1.04776","1.04778")})]:
        for k,t in table.items():
            need(case[k].within(*t),("table", k,case[k]))
    for r,lo,hi in [(P,"1.24556","1.24558"),(G,"1.196","1.206"),
                    (H,".99999999","1.00000001")]:
        need(r["y2"].sqrt().within(lo,hi),"pseudoscalar")
    need(((1-H["u0"])/3).within(".4031",".4032")
         and ((1-H["din"])/3).within(".3879",".3880"), "curvature escape")
    need((P["c"]+P["d0"]).within("1.3198","1.3200"),"independent bilinear escape")
    # The other orientation fails with rho=0, even for this same profile.
    need((G["residual"]-4*G["xX"]).within(2,3),"orientation")
    return data


def rounded(x):
    n=(x.lo*10000+S//2)//S
    need((2*n-1)*S<20000*x.lo<=20000*x.hi<(2*n+1)*S,"rounding")
    return n


def line(tag,*args):
    need(all(F(n).denominator==1 for n in args),"grid")
    return "U17 "+tag+" "+" ".join(str(int(n)) for n in args)


def expected(data):
    out = []
    for n,h,r4,d4,c4,A in ((8,2,3,0,4,0),(31,3,6,2,3,0),(256,3,3,3,-4,0),
                            (2048,4,12,-1,4,-1),(10000,3,6,0,4,0),(10000,3,6,0,4,1)):
        a,r,d,c = 1-F(h,n),F(r4,4),F(d4,4),F(c4,4)
        sigma = h-2*a*a
        x = d+c-r*a
        b = 2*x-3*d-r*(sigma-1+(1-a)**2+(n+a)*F(A,4))
        out.append(line("adjoint",n,h,A,sigma*n*n,4*n*x,16*n*n*b))
        if n==10000:
            if A==0: good=b
            else: need(b-good < -3750, "dangerous mismatch")
    for i in range(8):
        a = i&1
        p = F(72,53) if i&2 else 0
        w = 1 if i&4 else 0
        out.append(line("face",i,53*30*(3-3*a-p),53*48*(3-a-F(53,24)*p-w),
                        53*126*(1-w-F(5,24)*p)))
    for i,r in enumerate(data[:4]):
        for tag,names in [("upper","u d s h K G"),("lower","U D q v R"),("test","x bq residual")]:
            out.append(line(tag,i,*(rounded(r[n]) for n in names.split())))
    return out+["U17 fail 0"]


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
    need(s.count("starting Research (13352 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U17 ")]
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
    want = expected(controls())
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
    print("PASS U17. Higgs bilinear matching, scalar transport and benchmark obstruction.")


if __name__=="__main__":
    main()
