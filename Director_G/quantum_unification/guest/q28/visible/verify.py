"""Q28.C. Linked visible branch, parity index and common slope certificates. Python 3.10+."""
from hashlib import sha256
from functools import lru_cache
from collections import defaultdict
from itertools import product
from math import lcm
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q28C_Visible"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "95d58da75bd1ef43f5ec1d84a10c5421cac6fbe807215cf07a0de6cb40e86004",
    "source": "5766ced9006f137f007b6cbe934f66c3a1729f6ef1eeb8f5e4ca2a6902038f6a",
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


# Unlike the guest, project to orbit sums before rational elimination.
def character(k,twist,parity):
    need(not parity or k[0]%2==0, "tau on odd first degree")
    for row in eig(k,twist):
        label = row[0][0]
        sign = (-1)**(label+int(k[0]<0))
        if not parity or sign==parity:
            yield row


@lru_cache(None)
def cohomology(a,b,op,parity):
    k = ka(V[a],tuple(op*x for x in V[b]))
    twist = TWIST[a]*(TWIST[b] if op else 1)
    m = km(k,N)
    r,s = sum(x<0 for x in m),sum(x<0 for x in k)
    x,y = list(character(m,twist,parity)),list(character(k,twist,parity))
    rank = 0
    if r==s and x and y:
        p = pencil(29)

        def coef(t,u):
            return p(tuple((i-j if d>=0 else j-i) for i,j,d in zip(t,u,k)))

        mat = [[coef(t,u)+(z*coef(t,v) if u!=v else 0) for u,v,z in x] for t,_,_ in y]
        rank = len(x)-len(list(nullspace(mat)))
    h = tuple((len(x)-rank)*(r==i+1)+(len(y)-rank)*(s==i) for i in range(4))
    return len(x),len(y),rank,h


def sector(a,b=0,op=0,parity=0):
    if not op or parity:
        return cohomology(a,b,op,parity)[-1]
    return ka(sector(a,b,op,1),sector(a,b,op,-1))


def check_characters():
    need([sector(i) for i in range(4)]==
         [(0,2,0,0),(0,1,0,0),(0,0,0,0),(0,0,0,0)], "families")
    for i,j in product((2,3),(0,1)):
        need(not sector(i,j,-1)[1], "lower triangular arrow")
    for i,j in ((0,1),(1,0),(2,3),(3,2)):
        need(sector(i,j,-1,1)[1]==1 and not sector(i,j,-1,-1)[1],
             "diagonal block singlet parity")
    need(sector(0,0,-1)==(1,0,0,1), "scalar deformations")
    need(sector(1,2,-1)[1]==3 and sector(1,3,-1)==(0,0,0,0),"beta extension")
    need(sector(0,1,1)==sector(2,3,1)==(0,1,1,0),"determinant lines")
    need([sector(i,j,1) for i,j in product((0,1),(2,3))]==
         [(0,0,2,0),(0,1,0,0),(0,0,1,0),(0,2,0,0)],"cross tensors")
    for parity,h in ((1,(0,2,1,0)),(-1,(0,1,2,0))):
        blocks = [sector(i,j,1,parity) for i,j in product((0,1),(2,3))]
        need(tuple(map(sum,zip(*blocks)))==h, "tensor parity index")
    print("Invariant H1, H2, and tau-even tensor index -1 passed.")


# The Q27.C Cech-Koszul convention is included so the family check replays locally.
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


def linked_cups():
    global P
    P = defining(pencil(29))
    # Check the explicit invariant AB* normal representative in the local bound.
    k_ab = km(A,B)
    eta = plus(*(scale(w,chi(km(k_ab,N),i,-1,True))
                 for i,w in ((5,29),(6,1),(8,58))))
    terms = {e:v for (m,j,e),v in eta.items() if j==0}
    need(terms=={(-2,-1,0,1):29,(-4,-3,0,1):-29,
                 (-2,-2,0,0):1,(-4,-2,0,2):-1,
                 (-2,-3,0,1):58,(-4,-1,0,1):-58}, "AB* generator")
    need(lift(eta,k_ab), "AB* generator lift")
    c = chi(km(C,D),0,-1)
    for j in range(3):
        beta = chi(km(B,C),j,-1)
        obstruction = mul(beta,c)
        need(obstruction and not diff(obstruction), "nonzero closed product")
        k = minus(primitive(obstruction,km(B,D)))
        need(not plus(diff(k),obstruction), "triangular curvature")
    ad = chi(ka(A,D),0,-1)
    bd = [lift(chi(km(ka(B,D),N),i,1,True),ka(B,D)) for i in range(2)]
    return [integrate(mul(mul(c,ad),u)) for u in bd]


def check_cups():
    vals = linked_cups()
    need(vals==[0,-2], "connecting map")
    # H1(AF) = kernel on AD, H1(BF) = kernel on BD.
    rank = int(any(vals))
    need(1-rank==0 and 2-rank==1, "ten losses")
    need(sector(0,1,1)[1]+(2-rank)+sector(2,3,1)[1]==3,"three tens")
    need(direct(pencil(29))==638 and direct(pencil(29),perturb=True)==638,
         "inherited rank-three coefficient")
    need(direct(pencil(0))==0, "square-member control")
    print("Three triangular primitives, two ten losses and the family entry 638 passed.")


def slopes(visible,t,shifted):
    if visible:
        return 1+16*shifted,-25-2*t+8*shifted,24+t-24*shifted,t
    return -1-3*t+16*shifted,-25-3*t-8*shifted,26+6*t-8*shifted


def graph(visible,t):
    if not visible:
        return ((2,0),(0,1))
    return ((0,1),(2,1),(3,2)) if t else ((0,1),)


def closed(mask,edges):
    return all(not mask&(1<<i) or mask&(1<<j) for i,j in edges)


def cuts(mu,edges):
    for m in range(1,(1<<len(mu))-1):
        yield m,int(closed(m,edges)),sum(x for i,x in enumerate(mu) if m&(1<<i))


def check_d():
    U = ((0,-2,1,1),(0,0,1,-1),(0,2,-2,0))
    for t in (0,F(1,4),F(1,2),1):
        for vis,shift in product(range(2),repeat=2):
            mu = slopes(vis,t,shift)
            d = (-13-2*t,-12,-25-3*t,0)
            delta = (-4,12,8,0) if vis else (4,-12,-8,0)
            vec = ka(d,tuple(z*shift for z in delta))
            need(min(vec)>=-36 and max(vec)<=0, "radius range")
            rows = V if vis else U
            need(tuple(sum(x*y for x,y in zip(r,vec)) for r in rows)==mu,"slopes")
            edges = graph(vis,t)
            upper = max(val for _,ok,val in cuts(mu,edges) if ok)
            if vis and not t:
                need(upper==0 if shift else upper>0, "split endpoint")
                continue
            need(upper<0, "closed subset")
            weights = (mu[0],-mu[0]-mu[1],mu[3]) if vis else (mu[2],-mu[1])
            rem = list(mu)
            for w,(i,j) in zip(weights,edges,strict=True):
                need(w>0, "positive")
                rem[i] -= w
                rem[j] += w
            need(not any(rem), "incidence")
            if vis and t:
                for e in edges:
                    left = [a for a in edges if a!=e]
                    need(any(ok and val>0 for _,ok,val in cuts(mu,left)), "deleted edge control")
    print("Common displacement, stability cuts, fluxes and omission controls passed.")


def emit(name,*values):
    return "Q28C "+name+" "+" ".join(map(str,values))


def expected():
    rows = []
    data = [(0,0,-1)]
    for i in range(4):
        data.append((i,0,0))
        for j in range(4):
            if i!=j:
                data.append((i,j,-1))
            if i<j:
                data.append((i,j,1))
    for p in (101,1009):
        for i,j,op in data:
            for par in ((-1,1) if op else (0,)):
                d,f,r,h = cohomology(i,j,op,par)
                rows.append(emit("H",p,i,j,op,par,d,f,r,*h))
    rows.extend(emit("T",i,v) for i,v in enumerate(linked_cups()))
    for vis,t,shifted in product(range(2),repeat=3):
        mu = slopes(vis,t,shifted)
        rows.append(emit("W",vis,t,shifted,*mu))
        rows.extend(emit("L",vis,t,shifted,*cut) for cut in cuts(mu,graph(vis,t)))
    return rows+["Q28C fail 0"]


def certificate():
    check_characters()
    check_cups()
    check_d()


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
    need(s.count("starting Research (58592 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q28C ")]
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
    print("Exact replay of Q28.C parity, cup and slope checks complete.")


if __name__=="__main__":
    main()
