"""U4R. Net color and weak indices and simultaneous hypercharge tests."""
from hashlib import sha256
from fractions import Fraction as F
from math import gcd
from functools import reduce
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U4R_Charges"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


TABLE = "7fd6f218bb149dea28911c2c531a838c9aef558ec610019de616316856f503a8"


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def pair(v,w):
    n=dot(v,w)
    need(n%4==0, "nonintegral")
    return n//4


def add(v,w,k=1):
    return tuple(a+k*b for a,b in zip(v,w))


def linear(c,rows):
    return tuple(dot(c,col) for col in zip(*rows))


def lattice(v):
    return len(v)==8 and len({x%2 for x in v})==1 and sum(v)%4==0


def unit(i):
    return tuple(2*int(k==i) for k in range(8))


SIMPLE=((1,-1,-1,-1,-1,-1,-1,1), add(unit(0),unit(1)))+tuple(
    add(unit(i),unit(i-1),-1) for i in range(1,7))


@lru_cache(None)
def shell(n,face=0):
    # E8 shell of squared norm n in the chamber of the marked simple roots.
    ans=[]
    def visit(t,r,p):
        i=len(t)
        if i==8:
            if r==0 and not sum(t)%4 and (not face&1 or dot(t,SIMPLE[0])>=0):
                ans.append(t)
            return
        bound=isqrt(r)
        lo=-bound
        if i==1 and face&2:
            lo=max(lo,-t[0])
        if 1<=i<=6 and face&(2<<i):
            lo=max(lo,t[-1])
        for j in range(lo+(p-lo)%2,bound+1,2):
            visit(t+(j,),r-j*j,p)
    for p in (0,1):
        visit((),4*n,p)
    return tuple(ans)


ROOTS=tuple(sorted(shell(2)))
NUM={r:i for i,r in enumerate(ROOTS,1)}
need(len(NUM)==240 and set(SIMPLE)<=NUM.keys(), "E8 roots")




def blocks(roots):
    pos={p for p in roots if NUM[p]>120}
    simple=sorted(p for p in pos if not any(add(p,q,-1) in pos for q in pos))
    left=set(simple)
    out=[]
    while left:
        x=min(left)
        left.remove(x)
        cluster=[x]
        for p in cluster:
            adj=[q for q in left if dot(p,q)]
            left.difference_update(adj)
            cluster+=sorted(adj)
        edges={p:sorted(q for q in cluster if q!=p and dot(p,q)) for p in cluster}
        order=sorted(cluster)
        if max(map(len,edges.values()))<3:
            order=[min(x for x in cluster if len(edges[x])<2)]
            while len(order)<len(cluster):
                order.append(next(q for q in edges[order[-1]] if q not in order))
            name="A"+str(len(order))
        else:
            need(len(cluster)==5,"unexpected diagram")
            tip=next(p for p in cluster if len(edges[p])==1 and len(edges[edges[p][0]])==2)
            order=[tip,edges[tip][0]]
            name="D5"
        out.append((name,tuple(order)))
    return sorted(out)


def choices(roots):
    for color,chain in blocks(roots):
        if color=="A1":
            continue
        a,b=chain[:2]
        need(pair(a,b)==-1,"simple A2")
        w=tuple(p for p in roots if pair(p,a)==pair(p,b)==0)
        factors=blocks(w)
        for f,legs in factors:
            yield "root",(a,b),(legs[0],),(1,)
            if f in ("A2","A3"):
                yield "three",(a,b),legs[:2],(2,2)
            if f=="A3":
                yield "diag",(a,b),(legs[0],legs[2]),(1,1)
                yield "four",(a,b),legs,(3,4,3)
        if len(factors)==2:
            need([k for k,r in factors]==["A1","A1"],"commuting factors")
            yield "diag",(a,b),tuple(c[0] for k,c in factors),(1,1)
        else:
            need(len(factors)==1 and factors[0][0] in ("A1","A2","A3"),"commutant")


def index(p,x):
    a,b,c,d=tuple(pair(p,v) for v in x)
    n=a+b+c+d+a*b*(c+d)+(a+b)*c*d
    need(n%2==0,"index integrality")
    return n//2


def sectors(indices,order,legs,coef):
    w=linear(coef,legs)
    q=[]
    s=[]
    for p,chi in indices.items():
        if not chi:
            continue
        z=tuple(pair(p,r) for r in order)
        j=pair(p,w)
        if z==(1,0) and j in (1,3):
            q.append((p,chi if j==1 else -chi))
        if z==(0,1) and j in (0,2):
            s.append((p,chi if j==0 else -chi))
    return q,s


def rows():
    data=(HERE/"Classical.tsv").read_text(encoding="ascii").splitlines()
    need(len(data)==537,"batch")
    for seq,line in enumerate(data[1:],1):
        v=line.split("\t")
        kind=v[3]
        t=tuple(map(int,v[13:]))
        vectors=tuple(t[i:i+8] for i in range(0,len(t),8))
        need(len(vectors)==14 and v[2]=="0","placement")
        x,y=vectors[:4],vectors[4:8]
        indices={p:index(p,x) for p in ROOTS}
        roots=tuple(p for p in ROOTS if all(pair(p,r)==0 for r in x))
        need("+".join(k for k,j in blocks(roots))==kind,"gauge algebra")
        for j,choice in enumerate(choices(roots),1):
            typ,o,l,c=choice
            q,s=sectors(indices,o,l,c)
            yield seq,int(v[0]),j,kind,x,y,typ,o,l,c,q,s


def reduce_row(space,p,t):
    """Project the augmented signature a.x=b off each orthogonal row."""
    for a,b,n in space:
        m=dot(a,p)
        if m:
            d=gcd(m,n)
            u,v=n//d,m//d
            p=tuple(u*x-v*y for x,y in zip(p,a))
            t=u*t-v*b
            d=reduce(gcd,p,t)
            if d>1:
                p=tuple(x//d for x in p)
                t//=d
    return p,t


def extend(space,p,t):
    p,t=reduce_row(space,p,t)
    n=dot(p,p)
    return space+((p,t,n),) if n else None if t else space


def least(space):
    return sum(F(b*b,n) for _,b,n in space)


def solve(space):
    return tuple(sum(F(a[j]*b,n) for a,b,n in space if b and a[j]) for j in range(16))


def subsets(vec,target):
    return [s for s in range(1,1<<len(vec))
            if sum(n for j,(_,n) in enumerate(vec) if s>>j&1)==target]


def add_subset(space,ps,k,t):
    for j,(p,w) in enumerate(ps):
        if k>>j & 1:
            space=extend(space,p+(0,)*8,t)
            if space is None:
                return
    return space


def possible(rec,require_total=True):
    seq,i,j,kind,x,y,typ,o,l,c,q,s=rec
    total=sum(n for _,n in q)
    if (require_total and abs(total)!=3) or not q or not s:
        return
    space=()
    for r in o+l:
        space=extend(space,r+(0,)*8,0)
    for v,h in zip(x,y):
        space=extend(space,v+h,0)
    for target in (-3,3):
        sm=subsets(s,target)
        for a in subsets(q,target):
            u=add_subset(space,q,a,2)
            if u is None or least(u)>30:
                continue
            for b in sm:
                v=add_subset(u,s,b,-8)
                if v is None or least(v)>30:
                    continue
                for d in sm:
                    if b&d:
                        continue
                    w=add_subset(v,s,d,4)
                    if w is None:
                        continue
                    m=least(w)
                    if m>30:
                        continue
                    z=solve(w)
                    for vec,bits,val in ((q,a,2),(s,b,-8),(s,d,4)):
                        if any(dot(p,z[:8])==val and not bits>>k&1 and
                               (m==30 or not any(reduce_row(w,p+(0,)*8,val)[0]))
                               for k,(p,chi) in enumerate(vec)):
                            break
                    else:
                        yield target,a,b,d,m,z



SM=((1,0,1,1),(0,1,0,-4),(0,1,0,2),(0,0,1,-3),(0,0,0,6))


def spectrum(rec,h):
    seq,i,j,kind,x,y,typ,o,l,c,q,s=rec
    target,_,_,_,m,z=h
    need(typ=="root" and m==30 and not any(z[8:]),"saturation")
    a,b=o if target==-3 else o[::-1]
    z=tuple((2 if target==-3 else -2)*t for t in z[:8])
    need(all(int(t)==t for t in z),"half coordinates")
    zz=tuple(map(int,z))
    need(lattice(zz) and pair(zz,zz)==30,"compact level")
    w=l[0]
    need(not any(pair(v,zz) for v in x+o+l),"mass and commutation")
    # An enhanced, flux-neutral SU(5) contains the entire candidate subgroup.
    t=linear((-1,-2,-4,-3),(zz,a,b,w))
    need(all(ti%6==0 for ti in t),"bridge integrality")
    p=tuple(ti//6 for ti in t)
    need(p in NUM and tuple(pair(p,r) for r in (a,b,w))==(0,-1,-1)
         and not any(pair(p,v) for v in x),"SU(5) bridge")
    labels=Counter()
    for p in ROOTS:
        chi=index(p,x)
        if chi:
            u,v,j,t=(pair(p,r) for r in (a,b,w,zz))
            need((u,v) in [(1,0),(0,1),(1,-1),(-1,1),(-1,0),(0,-1),(0,0)]
                 and abs(j)<=1,"unexpected representation")
            if min(u,v,j)>=0:
                labels[u,v,j,t]+=chi
    return a,b,w,zz,labels



def relaxed(batch):
    """Adversarial control. Omit the total-doublet requirement on its complement."""
    rows=[]
    for rec in batch:
        seq,i,j,kind,x,y,typ,o,l,c,q,s=rec
        n=sum(a for p,a in q)
        if abs(n)==3:
            continue
        for target,_,_,_,m,z in possible(rec,False):
            need((kind,typ,m,n*target)==("A4","root",F(156,7),6),"control gate")
            # A rational extension to the norm sphere along a hidden null direction.
            t=linear((7,1),(z,(0,)*8+(19,4,1,0)+(0,)*4))
            need(all(int(r)==r for r in t) and dot(t,t)==49*30,"control norm")
            t=tuple(map(int,t))
            need(all(lattice(tuple(2*r for r in part)) for part in (t[:8],t[8:])),
                 "control compactness")
            need(not any(dot(t,v+h) for v,h in zip(x,y)) and
                 not any(dot(t[:8],p) for p in o+l),"control commutation")
            for nodes,val in ((q,1),(s,-4),(s,2)):
                need(sum(a for p,a in nodes if dot(p,t[:8])==14*val)==target,
                     "control charge")
            extra=[(F(dot(p,t[:8]),14),-target*a//3) for p,a in q if dot(p,t[:8])!=14]
            need(extra==[(F(-5,7),1)],"control exotic")
            rows.append(seq)
    need(rows==[26,38,54,65,75,83,99,110,125,135],"control count")
    return rows


def analyze():
    data=(HERE/"Classical.tsv").read_bytes().replace(b"\r\n",b"\n")
    need(sha256(data).hexdigest()==TABLE,"input identity")
    batch=list(rows())
    accepted=[]
    for k,r in enumerate(batch,1):
        for h in possible(r):
            need(sum(n for _,n in r[-2])==h[0],"orientation")
            a,b,w,z,labels=spectrum(r,h)
            want={i:-3 for i in SM}
            want.update({(v,u,j,-t):3 for u,v,j,t in SM})
            need({i:m for i,m in labels.items() if m}==want,"net spectrum")
            accepted.append((k,r,h,a,b,w,z))
    return batch,accepted


def packed(batch,hits):
    def array(name,items):
        return ("static const int "+name+"["+str(len(items))+"]["+str(len(items[0]))+"]={\n"
                +"".join("    {"+",".join(map(str,it))+"},\n" for it in items)+"};\n")
    cols=[]
    groups=[]
    for seq,i,j,kind,x,y,typ,o,l,c,q,s in batch:
        if j==1:
            cols.append(sum(x,()))
        need(len(cols)==seq,"row order")
        d=3-len(c)
        groups.append((seq,NUM[o[0]],NUM[o[1]])+tuple(NUM[p] for p in l)+(0,)*d+c+(0,)*d)
    tests=[(k,int(h[0]>0))+z for k,r,h,a,b,w,z in hits]
    need((len(cols),len(groups),len(tests))==(536,786,42),"sizes")
    return array("V",cols)+array("groups",groups)+array("tests",tests)


def tables(batch,hits):
    def join(t):
        return "\t".join(map(str,t))
    dbl=["k\tordinal\tcase\tchoice\ttype\tchi32\tchi31bar\ta\tb\tw"]
    for k,(seq,i,j,kind,x,y,typ,o,l,c,q,s) in enumerate(batch,1):
        n=sum(t for p,t in q)
        if abs(n)==3:
            need(typ=="root","regular")
            dbl.append(join((k,seq,i,j,kind,n,sum(t for p,t in s),NUM[o[0]],NUM[o[1]],NUM[l[0]])))
    fields=["k","ordinal","case","choice","type","a","b","w"]+["12Y"+str(i+1) for i in range(8)]
    survivors=[join(fields)]
    for k,r,h,a,b,w,z in hits:
        survivors.append(join((k,)+r[:4]+(NUM[a],NUM[b],NUM[w])+z))
    return {p+".tsv":"\n".join(t)+"\n" for p,t in (("Doublets",dbl),("Survivors",survivors))}


def expected(batch,hits):
    out=[]
    for k,r in enumerate(batch,1):
        q,s=(sum(n for _,n in a) for a in r[-2:])
        out.append(f"U4R pair {k} {q} {s} .")
    for k,(_,r,h,*_) in enumerate(hits,1):
        labels=spectrum(r,h)[-1]
        line=" ".join(str(labels[i]) for i in SM+((0,0,0,0),))
        out.append(f"U4R charge {k} {line} .")
    return out+["U4R fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U4R ")]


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
    need(rows == reference, "group or charge")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = 3
        for i in range(first, len(fields)-1):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U4R fail 0", "U4R fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base=HERE/"logs"/APP
    receipt=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    src=(HERE/(APP+".c")).read_bytes()
    source=digest(src)
    batch,hits=analyze()
    need(packed(batch,hits) in src.decode("ascii").replace("\r\n","\n"),"guest data")
    for name,table in tables(batch,hits).items():
        need((HERE/name).read_text(encoding="ascii")==table,"output "+name)
    rows=expected(batch,hits)
    need(len(rows)==829,"coverage")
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
    controls=relaxed(batch)
    q3=[r for r in batch if abs(sum(n for p,n in r[-2]))==3]
    need((len(q3),len({r[0] for r in q3}),len({r[1] for r in q3}))==(104,92,22),"doublets")
    need((len({k for k,*_ in hits}),len({r[0] for k,r,*_ in hits}),len({r[1] for k,r,*_ in hits}))
         ==(26,18,6),"assignments")
    print("types / rows / subgroups / Q3 rows / Q3 subgroups / accepted rows / accepted subgroups / assignments")
    for kind in sorted({r[3] for r in batch}):
        counts=[]
        for part in (batch,q3,[r for k,r,*_ in hits]):
            prs=[r for r in part if r[3]==kind]
            counts.extend((len({r[0] for r in prs}),len({(r[0],r[2]) for r in prs})))
        print(kind,*counts,len(prs))
    print("cases",sorted({r[1] for k,r,*_ in hits}))
    print("excluded controls",controls)
    print(f"PASS U4R | 829 records | 536 placements | 786 embeddings | {len(hits)} charges | {rejected} mutations rejected")


if __name__=="__main__":
    main()
