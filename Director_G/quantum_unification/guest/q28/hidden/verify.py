import hashlib
import json
import re
from itertools import combinations, permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q28A_Stability"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()


V = ((-3,-1,2,2),(1,1,0,-2),(1,-1,-1,1),(1,1,-1,-1))
U = ((0,-2,1,1),(0,0,1,-1),(0,2,-2,0))
DELTA = (4,-12,-8,0)
# Directed edges, then Laurent weights in y2,y3,y4. Complementary x
# exponents are fixed by the respective line differences.
A = {(0,0,-1):1,(2,0,-1):1}
G = {(-1,0,0):1,(-3,3,1):1}
B = {(0,-1,1):3,(2,-1,1):-1,(1,-2,1):-3,
     (0,-2,0):1,(2,-2,0):-3,(1,-1,0):3}
CYCLE = {(0,1):A,(1,2):B,(2,0):G}


def plus(p,q):
    return tuple(a+b for a,b in zip(p,q))


def gluing():
    # Split the Laurent discrepancy by the allowed patches in factor four.
    residual = {plus(p,q):a*b for p,a in A.items() for q,b in G.items()}
    need(len(residual)==4,"uncorrected path")
    def row(i,j,key,value):
        return [i,j,*key,value]
    a = [row(2,1,p,t) for p,t in A.items()]
    g = [row(1,3,p,t) for p,t in G.items()]
    rx = [row(2,3,p,-t) for p,t in residual.items() if p[-1]>=0]
    ry = [row(2,3,p,t) for p,t in residual.items() if p[-1]<0]
    need(len(rx)==len(ry)==2,"patch counts")
    for idx,entries in enumerate((a,g+rx,g+ry,g+[a[0],ry[0],a[1],ry[1]])):
        for entry in entries:
            yield [0,idx,*entry]
    missing = len(a)+2*len(g)
    yield [1,len(residual),0,missing,0,missing,0]


def degree(i,j):
    return tuple(a-b for a,b in zip(U[i][1:],U[j][1:]))


def wedge():
    # Verify total degree, sign, swap and strict Laurent poles independently.
    for (j,i),terms in CYCLE.items():
        k = degree(i,j)
        twist = -1 if 0 in (i,j) else 1
        for w,c in terms.items():
            need(sum(t<0 for t in k)==1,"H1 support")
            for h,q in zip(w,k):
                need((q<h<0) if q<0 else (0<=h<=q),"monomial")
            rev = tuple(q-h for h,q in zip(w,k))
            need((1-2*(sum(w)%2))==twist and terms[rev]==-twist*c,"character")
    for m in range(1,7):
        old = [j for j in range(3) if (m>>j)&1]
        (j,i), = [(a,b) for a,b in CYCLE if a in old and b not in old]
        new = [i if v==j else v for v in old]
        dest = sum(1<<k for k in new)
        coeffs = CYCLE[j,i].values()
        sign = (-1)**sum(a>b for a,b in combinations(new,2))
        yield [2,m,dest,len(coeffs),sign*sum(coeffs),sum(x*x for x in coeffs)]


def projections():
    for tag in (-1,0,4,5,8,10,32,40):
        d = (-15,-12,-28,0) if tag==-1 else (4-tag,-12,-8-tag,0)
        for loop,vis in product(range(2),repeat=2):
            if tag!=-1 and vis:
                continue
            s = plus(d,tuple(loop*(1-2*vis)*x for x in DELTA))
            columns = [sum(x*y for x,y in zip(row,s)) for row in (V if vis else U)]
            edges = ((0,1),(2,1),(3,2)) if vis else ((2,0),(0,1))
            if vis:
                a,b,c,f = columns
                weights = [a,c+f,f]
            else:
                a,b,c = columns
                weights = [c,-b]
            residual = columns.copy()
            for q,(i,j) in zip(weights,edges):
                residual[i]-=q
                residual[j]+=q
            need(not any(residual),"tree residual")
            closed = []
            for flag in product(range(2),repeat=len(columns)):
                if not all(flag) and any(flag) and all(flag[a]<=flag[b] for a,b in edges):
                    closed.append(sum(x*y for x,y in zip(columns,flag)))
            need((max(closed)<0)==(min(weights)>0),"closed sets")
            row = [3,tag,loop,vis,*columns,*weights,len(closed),max(closed)]
            if tag==-1:
                need(min(weights)>0 and max(map(abs,s))<=36,"joint witness")
                need(sum(max(x,0) for x in columns)<3*64,"effective divisor bound")
            if not vis:
                z = 1+max(0,c,-a)
                cycle = [z+a,z-c,z]
                need(min(cycle)>0 and all(columns[i]+cycle[i-1]==cycle[i] for i in range(3)),
                     "cycle residual")
                row.extend(cycle)
            yield row


def chambers():
    # Test the available directed graphs compatible with every order.
    table = {}
    for j,i in permutations(range(3),2):
        k = degree(i,j)
        if -1 in k:
            continue
        need(sum(x<0 for x in k)==1,"obstruction space")
        table[j,i] = abs((1+k[0])*(1+k[1])*(1+k[2]))
    need(table=={(0,1):3,(1,0):3,(1,2):12,(2,0):24},"ambient arrows")
    for x in (5,8,10,32,40):
        raw = (16-x,-8-x,-8+2*x)
        corrected = (32-x,-16-x,-16+2*x)
        stable = []
        for order in permutations(range(3)):
            edges = [(i,j) for i,j in table if order.index(i)>order.index(j)]
            sets = [s for s in product((0,1),repeat=3)
                    if any(s) and not all(s) and all(s[i]<=s[j] for i,j in edges)]
            if all(sum(y*z for y,z in zip(v,s))<0 for v in (raw,corrected) for s in sets):
                stable.append(order)
        need((not stable if x<=8 else (1,0,2) in stable),"chain boundary")


# Product Cech complex on (P1)^3. Labels 0,1,2 mean Ux, Uy, overlap.
def add(dst, key, c):
    if c:
        dst[key] = dst.get(key,0)+c
        if not dst[key]:
            del dst[key]


def initial():
    out = {}
    for (j,i),terms in CYCLE.items():
        k = degree(i,j)
        for w,c in terms.items():
            for p in product(*[(2,) if n<0 else (0,1) for n in k]):
                add(out,(i,j,w,p),c)
    return out


def coboundary(a):
    out = {}
    for (i,j,w,p),c in a.items():
        for l,t in enumerate(p):
            if t!=2:
                sign = (2*t-1)*(-1)**p[:l].count(2)
                add(out,(i,j,w,p[:l]+(2,)+p[l+1:]),c*sign)
    return out


def multiply(out,a,b):
    for (i,j,w,p),c in a.items():
        for (m,k,v,q),d in b.items():
            if j!=m:
                continue
            r = []
            sign = 1
            for l,(x,y) in enumerate(zip(p,q)):
                if x==y and x!=2:
                    r.append(x)
                elif (x,y) in ((0,2),(2,1)):
                    r.append(2)
                    if y==2:
                        sign*=(-1)**p[l+1:].count(2)
                else:
                    break
            if len(r)==3:
                add(out,(i,k,plus(w,v),tuple(r)),sign*c*d)


def retract(a):
    # H=sum P^(l-1) h_l, with P=1-dh-hd and the tensor sign.
    out = {}
    for (i,j,w,p),c in a.items():
        k = degree(i,j)
        prefix = [()]
        for l,t in enumerate(p):
            left,right = w[l]>=0,w[l]<=k[l]
            if t==2 and (left or right):
                target,s = (1,1) if right else (0,-1)
                sign = s*(-1)**p[:l].count(2)
                for q in prefix:
                    add(out,(i,j,w,q+(target,)+p[l+1:]),sign*c)
                break
            if t==2:  # strict pole on both sides
                prefix = [q+(2,) for q in prefix]
            elif left and right and t==0:
                prefix = [q+(a,) for q in prefix for a in (0,1)]
            else:
                break
    return out


def nonlinear(limit=6):
    # At each order solve d A_n = -sum A_i cup A_(n-i).
    blocks = [{},initial()]
    need(not coboundary(blocks[1]),"first-order cocycle")
    counts = []
    for n in range(2,limit+1):
        error = {}
        for j in range(1,n):
            multiply(error,blocks[j],blocks[n-j])
        need(error and not coboundary(error),"expected a nonzero, closed error")
        fix = {k:-v for k,v in retract(error).items()}
        need(coboundary(fix)=={k:-v for k,v in error.items()},"Maurer-Cartan residual")
        for (i,j,w,p),v in fix.items():
            need(p.count(2)==1 and v,"one-cochain")
            for y,d,b in zip(w,degree(i,j),p):
                need(b==2 or (y>=0 if b==0 else d>=y),"patch regularity")
        blocks.append(fix)
        counts.append((len(error),len(fix)))
    return counts


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q28A ")]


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
    changes = [("Q28A fail 0", "Q28A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    refs = [*gluing(),*wedge(),*projections()]
    need(len(refs)==41,"coverage")
    rows = ["Q28A "+" ".join(map(str,r)) for r in refs]+["Q28A fail 0"]
    check(meta,data,rows)
    count = mutations(meta,data,rows)
    chambers()
    print("Cycle residual and primitive sizes, orders two through six",nonlinear())
    print(f"PASS Q28.A | gluing, six wedges, 18 moment rows | {count} mutations rejected")


if __name__ == "__main__":
    main()
