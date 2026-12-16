"""Q27.C. Split ranks, ten masses and the lifted family cup product. Python 3.10+."""
from hashlib import sha256
from functools import lru_cache
from collections import defaultdict
from itertools import product, combinations
from math import lcm
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q27C_Flavour"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "3edb792418ec064de873f39d4c0e05803d9c95b2106b35e1fb41882b07029ff4",
    "source": "90cafdcadedbd2c2de3ac4c4f8ff840898db3655b38b0373c447078cf00d3c43",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


A = (-3,-1,2,2)
B = (1,1,0,-2)
C = (1,-1,-1,1)
D = (1,1,-1,-1)
V = A,B,C,D
TWIST = -1,1,-1,1
N = (2,2,2,2)
SQUARES = (2,3,5,7,11,13,17,19,19,17,13,11,7,5,3,2)
MON = [tuple(2*((b>>j)&1) for j in range(4)) for b in range(16)]
MON += [(0,1,0,1), (2,1,2,1), (0,1,1,2), (2,1,1,0)]


def ka(k,l):
    return tuple(x+y for x,y in zip(k,l,strict=True))


def km(k,l):
    return tuple(x-y for x,y in zip(k,l,strict=True))


def generic(e):
    if any(x<0 or x>2 for x in e) or sum(e)%2:
        return 0
    j = sum(x*3**i for i,x in enumerate(e))
    h = min(j,80-j)
    return 1+(h**3+2*h)%13


def pencil(t):
    p = dict(zip(MON,SQUARES+(t,)*4,strict=True))
    return lambda e: p.get(tuple(e),0)


def eig(k,twist):
    """Invariant orbit sums. Negative factors use Serre-dual monomial labels."""
    if -1 in k:
        return
    d = [x if x>=0 else -2-x for x in k]
    need(sum(d)%2==0, "commuting lifts")
    unit = (-1)**(sum(d)//2+sum(x for x,u in zip(d,k) if u<0))
    for s in product(*(range(x+1) for x in d)):
        if unit*(-1)**sum(s)!=1:
            continue
        u = tuple(v-w for v,w in zip(d,s))
        if s<u or (s==u and unit*twist==1):
            yield s,u,unit*twist


def matrix(k,twist,p):
    source = list(eig(km(k,N),twist))
    target = list(eig(k,twist))
    need(all((u<0)==(u-2<0) for u in k), "H2 sign change")

    def coefficient(r,c):
        return p([i-j if u>=0 else j-i for i,j,u in zip(r,c,k)])

    return [[coefficient(r,c)+(s*coefficient(r,d) if c!=d else 0)
             for c,d,s in source] for r,_,_ in target]


def nullspace(M):
    m = [list(map(F,row)) for row in M]
    pivots = {}
    for j in range(len(m[0])):
        r = len(pivots)
        u = next((i for i in range(r,len(m)) if m[i][j]), None)
        if u is None:
            continue
        m[u],m[r] = m[r],m[u]
        m[r] = [x/m[r][j] for x in m[r]]
        for i,v in enumerate(m):
            if i!=r and v[j]:
                m[i] = [x-v[j]*y for x,y in zip(v,m[r])]
        pivots[j] = r
    for j in range(len(m[0])):
        if j in pivots:
            continue
        v = [-m[pivots[i]][j] if i in pivots else F(i==j) for i in range(len(m[0]))]
        w = lcm(*(t.denominator for t in v))
        yield [int(t*w) for t in v]


def h1(k,twist,p):
    def h(b,i):
        return len(list(eig(b,twist))) if sum(x<0 for x in b)==i else 0

    m = km(k,N)
    need(not h(m,1), "ambient H1 source")
    return h(k,1)+(len(list(nullspace(matrix(k,twist,p))))
                   if h(m,2) and h(k,2) else h(m,2))


def ranks():
    expected = {(0,2):6,(1,2):3,(0,3):3,(2,3):1,(3,2):1}
    for p,jump in ((generic,False),(pencil(29),True)):
        if jump:
            expected.update({(0,1):1,(1,0):1})
        for i,j in product(range(4),repeat=2):
            n = h1(km(V[i],V[j]), TWIST[i]*TWIST[j], p)
            need(n==expected.get((i,j),0), ("singlets",i,j,n))
        need([h1(k,t,p) for k,t in zip(V,TWIST)]==[2,1,0,0],"families")
        tens = [h1(ka(V[i],V[j]),TWIST[i]*TWIST[j],p)
                for i,j in combinations(range(4),2)]
        need(tens==[1,0,1,0,2,1],"tens")
    need(h1(ka(C,D),1,generic)==0,"untwisted control")
    for t in (0,1):
        m = matrix(km(B,A),-1,pencil(t))
        need(all(len(r)==11 and r[3]==0 for r in m),"BA direction")
    print("Invariant cohomology, generic and special ranks, and twist control passed.")


# Cech-Koszul cochains. Keys are (overlap mask, second-chart mask, y exponents).
# Bit 16 of the first mask records the exterior generator of degree -1.
def single(k,e,normal=False):
    overlap = sum(1<<i for i,x in enumerate(k) if x<0)
    exp = tuple(-1-a if x<0 else a for a,x in zip(e,k))
    return {(overlap+normal*16,j,exp):1 for j in range(16) if not j & overlap}


def plus(*vectors):
    d = defaultdict(int)
    for v in vectors:
        for key,x in v.items():
            d[key] += x
    return {k:v for k,v in d.items() if v}


def scale(a,x):
    return {k:a*v for k,v in x.items() if v and a}


def minus(x):
    return scale(-1,x)


def defining(p):
    return plus(*(scale(p(e),single(N,e)) for e in product(range(3),repeat=4)))


def chi(k,j,t,normal=False):
    e,f,w = list(eig(k,t))[j]
    v = single(k,e,normal)
    return plus(v,scale(w,single(k,f,normal))) if e!=f else v


@lru_cache(None)
def sign(m,n):
    parity = sum((m>>(i+1)).bit_count() for i in range(5) if (n>>i)&1)
    return (-1)**parity


def mul(x,y):
    d = defaultdict(int)
    for (m,l,e),a in x.items():
        for (n,q,f),b in y.items():
            if m&n or l&n or (m&q)!=(m&15) or (l^q)&~(m|n):
                continue
            d[m|n,l|(q&~m),ka(e,f)] += sign(m,n)*a*b
    return {k:v for k,v in d.items() if v}


def delta(x):
    d = defaultdict(int)
    for (m,l,e),a in x.items():
        for i in (1,2,4,8):
            if m&i:
                continue
            d[m|i,l&~i,e] += sign(i,m)*(1 if l&i else -1)*a
    return {k:v for k,v in d.items() if v}


def split(x):
    v,w = {},{}
    for (m,l,e),a in x.items():
        (w if m&16 else v)[m&15,l,e] = a
    return v,w


P = {}
PREFERENCE = 0


def diff(x):
    _,w = split(x)
    return plus(delta(x),mul({k:a*((-1)**k[0].bit_count()) for k,a in w.items()},P))


def hom(x,k):
    """Contract one tensor factor, with projection on each previous one."""
    d = defaultdict(int)
    for (m,l,e),a in x.items():
        charts = [l]
        for j in range(4):
            i = 1<<j
            u0,u1 = e[j]>=0, e[j]<=k[j]
            side = bool(i&PREFERENCE)
            if m&i:
                if not (u0 or u1):
                    continue
                right = u1 and (not u0 or side)
                for z in charts:
                    d[m^i,z|i if right else z,e] += sign(i,m)*(1 if right else -1)*a
            elif u0 and u1 and bool(i&l)!=side:
                charts += [q^i for q in charts]
                continue
            break
    return {k:v for k,v in d.items() if v}


def lift(x,k):
    v = plus(x,minus(hom(diff(x),k)))
    need(not diff(v), ("normal lift",k))
    return v


def primitive(x,k):
    _,w = split(x)
    q = {(m|16,l,e):a for (m,l,e),a in hom(w,km(k,N)).items()}
    v,t = split(plus(x,minus(diff(q))))
    need(not t, ("normal boundary",k))
    q = plus(q,hom(v,k))
    need(diff(q)==x, ("boundary",k))
    return q


def integrate(v):
    _,y = split(v)
    need(not diff(v), "top cocycle")
    return y.get((15,0,(-1,-1,-1,-1)),0)


def direct(p,side=None,perturb=False):
    """Cup a lifted family with the CD ten, then test in the quotient by b*s."""
    global P
    P = defining(p)
    an = km(A,N)
    h = chi(an,0,-1,True) if side is None else single(an,list(eig(an,-1))[0][side],True)
    a = lift(h,A)
    ap = lift(chi(an,1,-1,True),A)
    b = chi(B,0,1)
    s = chi(ka(C,D),0,-1)
    xi = lift(chi(km(km(B,A),N),3,-1,True),km(B,A))
    if perturb:
        change = diff({(0,0,(0,0,0,0)):1})
        a = plus(a,change)
        xi = plus(xi,scale(3,change))
        s = plus(s,scale(-7,change))
    need(not any(map(diff,(a,ap,b,s,xi))), "cocycles")
    v = minus(primitive(mul(xi,a),B))
    r = primitive(mul(a,s),ka(A,ka(C,D)))
    z = plus(mul(v,s),minus(mul(xi,r)))
    need(not diff(z), "lifted obstruction")
    bs = mul(b,s)
    need(integrate(mul(a,bs))==0 and integrate(mul(ap,bs))==-2,"radical")
    return integrate(mul(a,z))


def masses(p):
    global P
    P = defining(p)
    m = matrix(km(A,D),-1,p)
    kernel = list(nullspace(m))
    s = chi(ka(C,D),0,-1)
    ad = chi(ka(A,D),0,-1)
    cd = chi(km(C,D),0,-1)
    bd = [lift(chi(km(ka(B,D),N),i,1,True),ka(B,D)) for i in range(2)]
    c = [integrate(mul(mul(cd,ad),b)) for b in bd]
    d = []
    for row in kernel:
        x = plus(*(scale(w,chi(km(km(A,D),N),j,-1,True)) for j,w in enumerate(row) if w))
        a = lift(x,km(A,D))
        d.append([integrate(mul(mul(a,s),b)) for b in bd])
    return c,d


def schlaefli():
    # Vertex coefficients, all binary faces, binary-cubic faces and final quartic.
    def add(p,q,sign=1):
        d = defaultdict(int,p)
        for e,v in q.items():
            d[e] += sign*v
        return dict(d)

    def times(p,q):
        d = defaultdict(int)
        for e,v in p.items():
            for f,w in q.items():
                d[ka(e,f)] += v*w
        return dict(d)

    def take(p,t):
        return {e[1:]:v for e,v in p.items() if e[0]==t}

    def disc(p):
        x,y,z = (take(p,i) for i in range(3))
        return add(times(y,y),times(x,z),-4)

    def det(p):
        a = take(p,0)
        b = take(p,1)
        return add(times(take(a,0),take(b,1)),times(take(a,1),take(b,0)),-1)

    vals = list(SQUARES)
    for face in product((0,1,None),repeat=4):
        n = face.count(None)
        if n<2:
            continue
        poly = {}
        for k,v in enumerate(SQUARES):
            bits = tuple((k>>i)&1 for i in range(4))
            if any(b!=a for a,b in zip(face,bits) if a is not None):
                continue
            poly[tuple(b for a,b in zip(face,bits) if a is None)] = v
        q = det(poly)
        if n==2:
            vals.append(q[()])
        if n==3:
            vals.append(disc(q)[()])
        if n==4:
            r = disc(q)
            a,b,c,d,e = [r[(i,)] for i in range(5)]
            need(a==e and b==d,"quartic")
            vals.extend((a, 2*a+2*b+c, 2*a-2*b+c, b*b-4*a*(c-2*a)))
    return vals

def slopes():
    U = ((0,-2,1,1),(0,0,1,-1),(0,2,-2,0))
    dv = (-4,12,8,0)
    du = (4,-12,-8,0)

    def apply(rows,z):
        return tuple(sum(x*y for x,y in zip(r,z)) for r in rows)

    for x in (0,1,2,3,4,F(1,3)):
        d = km(du,(x,0,x,0))
        need(apply(V,ka(d,dv))==(x,-x,0,0), "visible correction")
        need(apply(V,d)==(x-16,-x-8,24,0), "ordinary visible")
        need(apply(U,ka(d,du))==(32-x,-16-x,-16+2*x), "hidden correction")
        need(apply(U,d)==(16-x,-8-x,-8+2*x), "ordinary hidden")


def certificate():
    vals = schlaefli()
    need(len(vals)==52 and all(v%29 for v in vals), "smooth over F29")
    need(vals[-4:]==[-47,385,-5719,1862624], "quartic")
    slopes()
    ranks()
    need(direct(pencil(0))==0, "square control")
    for t in (-1,1,29):
        need(direct(pencil(t))==22*t and direct(pencil(t),perturb=True)==22*t,
             ("direct",t))
    print("P29 smoothness certificate and direct projection 638 passed.")
    c,d = masses(pencil(29))
    need(c==[0,-2] and d==[[-6786,7134],[15834,1914],[0,0]], "ten masses")
    c,d = masses(generic)
    need(c==[0,-2] and d[0][0]*d[1][1]!=d[0][1]*d[1][0], "generic masses")
    print("Ten mass pairings and shifted slopes passed.")


def expected():
    # Compare the guest's two-pole Massey coefficients with the direct
    # extension calculation on the full polynomial, changing all chart choices.
    global PREFERENCE
    rows = []
    poles = [(-1,-1,0,0),(-4,-2,0,0)]
    cd = (1,0,-1,0)
    dual = [(0,0,-2,-2),(2,0,-2,-4)]
    for i,j,k in product(range(2),repeat=3):
        powers = ka(ka(poles[i],poles[j]),ka(cd,dual[k]))
        for r,s in product(range(20),repeat=2):
            if ka(powers,ka(MON[r],MON[s]))!=(-1,)*4:
                continue
            need(i==j==k and (r>=16)!=(s>=16), "polarization")
            rows.append(f"Q27C P {i} {r} {s}")
    need(len(rows)==4, "term count")
    pairs,rows = rows,[]
    for pref in range(16):
        PREFERENCE = pref
        for pole in range(2):
            if pref==0:
                rows.extend(pairs[2*pole:2*pole+2])
            coeff = direct(pencil(1),side=pole)
            need(coeff==11, "polarized cup")
            rows.append(f"Q27C M {pref} {pole}"+4*f" {-coeff}")
    return rows+["Q27C fail 0"]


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
    need(s.count("starting Research (70840 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q27C ")]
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
    certificate()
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
    print("Verified the two-pole comparison with all 16 chart preferences.")


if __name__=="__main__":
    main()
