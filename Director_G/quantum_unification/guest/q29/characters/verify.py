"""Q29.C. Full characters and lifted cups. Python 3.10+."""
from hashlib import sha256
from functools import lru_cache
from collections import defaultdict
from itertools import product
from math import lcm
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q29C_Characters"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "be71aaf99161bee8b2a26817ccee3ff2ea236bd35bf58cfc019ba24e8b46aad9",
    "source": "18b74f2c8f82315050bcca758a34da163563e32562b59cbf8c8b04a084e90099",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


A = (-3,-1,2,2)
B = (1,1,0,-2)
C = (1,-1,-1,1)
D = (1,1,-1,-1)
V = A,B,C,D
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
    """Native orbit sums in character (Z sign bit, X sign bit). Negative slots are dual."""
    if -1 in k:
        return
    d = [x if x>=0 else -2-x for x in k]
    need(sum(d)%2==0, "commuting lifts")
    unit = (-1)**(sum(d)//2+sum(x for x,u in zip(d,k) if u<0))
    for s in product(*(range(x+1) for x in d)):
        if unit*(-1)**sum(s)!=(-1)**(twist>>1):
            continue
        u = tuple(v-w for v,w in zip(d,s))
        if s<u or (s==u and unit*(-1)**(twist&1)==1):
            yield s,u,unit*(-1)**(twist&1)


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
    right = defaultdict(list)
    for (n,q,f),b in y.items():
        right[q].append((n,f,b))
    for (m,l,e),a in x.items():
        # The second cochain uses chart 1 after an overlap in the first.
        for n,f,b in right[l|(m&15)]:
            if (m|l)&n:
                continue
            exponent = (e[0]+f[0],e[1]+f[1],e[2]+f[2],e[3]+f[3])
            d[m|n,l,exponent] += sign(m,n)*a*b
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


# The labels 0,1,2,3 stand for ++, +-, -+, --. Addition is XOR.
@lru_cache(None)
def line(k,c):
    m = km(k,N)
    r,s = sum(x<0 for x in m),sum(x<0 for x in k)
    d,f = len(list(eig(m,c))),len(list(eig(k,c)))
    rank = 0
    if r==s and d and f:
        M = matrix(k,c,pencil(29))
        rank = d-len(list(nullspace(M)))
    return tuple((d-rank)*(r==i+1)+(f-rank)*(s==i) for i in range(4))


@lru_cache(None)
def mass_image(omega,r):
    # Representative twists A,C=omega and B,D=0. Multiply in Cech cochains.
    c = chi(km(C,D),0,omega)
    ad = chi(ka(A,D),0,r^omega)
    # Slots 1,2 in increasing order. Reversing the two degree-one
    # classes negates the ambient coefficient and preserves the rank.
    x = mul(ad,c)
    need(x==minus(mul(c,ad)), "overlap ordering")
    need(x and not delta(x), "cup cocycle")
    need(not hom(x,ka(A,C)), "ambient cup already reduced")
    out = [x.get((3,0,(-1,-1,i,j)),0) for i in range(2) for j in range(4)]
    need(any(out), "AD injects")
    return out


def check_spectra():
    for i in range(4):
        z = (0,0,0,0)
        need(line(A,i)==(0,2,0,0) and line(B,i)==(0,1,0,0), "families")
        need(line(C,i)==line(D,i)==line(km(B,D),i)==z, "acyclic")
        need(line(km(B,C),i)==(0,3,0,0), "C to B")
        need(line(km(B,A),i)==line(km(C,D),i)==(0,int(i!=0),int(i!=0),0), "links")
        need(line(ka(A,B),i)==line(ka(C,D),i)==(0,int(i!=0),int(i!=0),0), "det")
        need(line(ka(A,D),i)==(0,1,0,0) and line(ka(B,D),i)==(0,2,0,0), "D tensors")
        need(line(ka(A,C),i)==(0,0,2,0) and line(ka(B,C),i)==(0,0,1,0), "C tensors")
    count = su4 = 0
    for ta,tb,tc,td in product(range(4),repeat=4):
        w,f = ta^tb,tc^td
        if not line(km(B,A),w)[1] or not line(km(C,D),f)[1]:
            continue
        count += 1
        su4 += (w==f)
        need(line(km(B,C),tb^tc)[1]==3, "beta directions")
        tens = []
        for r in range(4):
            h = lambda k,t: line(k,r^t)[1]
            need(h(A,ta)+h(B,tb)==3, "family multiplicity")
            need(any(mass_image(f,r^ta^td^f)), "mass rank")
            bf = h(ka(B,D),tb^td)-1
            af = h(ka(A,D),ta^td)-1
            m = h(ka(A,B),w)+bf+af+h(ka(C,D),f)
            need(m==3-(r==w)-(r==f), "ten multiplicity")
            tens.append(m)
        need(sum(tens)==10 and sum(x+2 for x in tens)==18, "cover dimensions")
    need((count,su4)==(144,48), "allowed twist counts")
    print("144 linked twist lists, 48 with trivial determinant. Ten dimensions verified.")


def extension(omega,p):
    k = km(B,A)
    row, = list(nullspace(matrix(k,omega,p)))
    # Verify the normal representatives used independently in the guest.
    pin = {1:[0,0,0,1,0,0,0,0,0,0,0],
           2:[60,-79,-131,-60,79,11,180,0,0,0,0],
           3:[-180,-107,257,180,107,103,180,0,0,0,0]}
    need(row==pin[omega], "BA normal cycle")
    h = plus(*(scale(w,chi(km(k,N),j,omega,True)) for j,w in enumerate(row) if w))
    return lift(h,k)


def cup_table(omega,p):
    """Pair directly lifted classes. Normalized split radicals use y/2 and -x/2."""
    global P
    P = defining(p)
    xi = extension(omega,p)
    ain = [[lift(chi(km(A,N),j,r^omega,True),A) for j in range(2)] for r in range(4)]
    b_family = [chi(B,0,r) for r in range(4)]
    out = {}
    for tau in range(1,4):
        s = chi(ka(C,D),0,tau)
        radical,ab = {},{}
        for r in range(4):
            u = r^omega^tau
            x,y = [integrate(mul(a,mul(b_family[u],s))) for a in ain[r]]
            expected_ab = (0,-2) if tau==1 else (-2,2*(-1)**(u&1))
            need((x,y)==expected_ab, "split coefficients")
            ab[r] = (x,y)
            radical[r] = plus(scale(y//2,ain[r][0]),scale(-x//2,ain[r][1]))
        for r in range(4):
            u = r^omega^tau
            a = radical[r]
            v = minus(primitive(mul(xi,a),B))
            w = primitive(mul(a,s),ka(A,ka(C,D)))
            z = plus(mul(v,s),minus(mul(xi,w)))
            need(not diff(z), "lifted residual")
            out[tau,r] = (*ab[r],integrate(mul(radical[u],z)))
        for r in range(4):
            need(out[tau,r][-1]==out[tau,r^omega^tau][-1], "transpose")
    return out


def emit(tag,*values):
    return "Q29C "+tag+" "+" ".join(map(str,values))


def expected():
    check_spectra()
    rows = [emit("D",w,r,*mass_image(w,r)) for w in range(1,4) for r in range(4)]
    tables = {w:cup_table(w,pencil(29)) for w in range(1,4)}
    for w,table in tables.items():
        for tau in range(1,4):
            v = tuple(table[tau,r][-1] for r in range(4))
            print(f"omega={w}, native ten={tau}, determinant-trivial ten={tau^w}, radical={v}")
            for x in v:
                need((x==0)==({w,tau}=={2,3}), "rank pattern")
        for common in range(4):
            need(table[w,common][-1], "invariant rank under common twist")
    for pref in (0,15):
        for w,tau,r in product(range(1,4),range(1,4),range(4)):
            a,b,v = tables[w][tau,r]
            c,d,_ = tables[w][tau,r^w^tau]
            rows.append(emit("Y",pref,w,tau,r,a,b,c,d,v,v,v,v))
    return rows+["Q29C fail 0"]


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
    need(s.count("starting Research (77408 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q29C ")]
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
    print("PASS Q29.C full character counts and all 36 projected family blocks.")


if __name__=="__main__":
    main()
