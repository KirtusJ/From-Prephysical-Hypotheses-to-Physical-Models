"""U4N. Enumerate arbitrary hidden allocations and visible gauge algebras."""
from hashlib import sha256
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from itertools import combinations, product
from functools import lru_cache
from io import StringIO
from math import isqrt, prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U4N_Color"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


TABLE = "45b66c4598c303ab6dea479c8e1740976ebf459b30ccb169c4c7e64445098457"
ZERO=(0,0,0,0)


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



def degree(p,v):
    a,b,c,d,e,f,g,h=p
    return tuple((a*i+b*j+c*k+d*l+e*m+f*n+g*o+h*q)//4 for i,j,k,l,m,n,o,q in v)


def gram(rows):
    return tuple(degree(p,rows) for p in rows)


def cross(a,b):
    i,j,k=a
    r,s,t=b
    return (j*t-k*s,k*r-i*t,i*s-j*r)


def det(x):
    return dot(x[0],cross(x[1],x[2]))


def adj(x):
    a,b,c=x
    return tuple(zip(cross(b,c),cross(c,a),cross(a,b)))


def transpose(x):
    return tuple(zip(*x))


def mult(a,b):
    return tuple(linear(row,b) for row in a)


def bilinear(x,m,y):
    return dot(linear(x,m),y)


def neg(x):
    return tuple(-i for i in x)


def minus(x,y,scale=1):
    return tuple(add(a,b,-scale) for a,b in zip(x,y))


def matrix(p,q,r,x,y,z):
    return ((p,x,y),(x,q,z),(y,z,r))


def display(g):
    return (g[0][0],g[1][1],g[2][2],g[0][1],g[0][2],g[1][2])


def lift(g,h):
    last=neg(linear(h,g))
    return tuple(r+(x,) for r,x in zip(g,last))+(last+(-dot(h,last),),)


def columns(t,h):
    return t+(neg(linear(h,t)),)


def cap(g):
    return tuple(-2*sum(g[i][j] for i,j in combinations(range(4),2) if k not in (i,j)) for k in range(4))


def marked(full):
    return all(sum(row)%2==0 for row in full) and sum(map(sum,full))%8==0


def slope(G,B):
    # U4K test with a positive determinant cleared. No fitting or rounding.
    c=tuple(k-12 for k in cap(B))
    v=linear(c,B)
    e=det(G)*dot(v,c)-bilinear(v[:3],adj(G),v[:3])
    need(e>=0,"residual")
    return e


def psd(g):
    return (all(g[i][i]>=0 for i in range(3)) and
            all(g[i][i]*g[j][j]>=g[i][j]**2 for i,j in combinations(range(3),2)) and det(g)>=0)


def strict(g):
    return g[0][0]>0 and g[0][0]*g[1][1]>g[0][1]**2 and det(g)>0


def rank(g):
    if det(g):
        return 3
    if any(g[i][i]*g[j][j]>g[i][j]**2 for i,j in combinations(range(3),2)):
        return 2
    return int(any(any(row) for row in g))


def project(g,z,k):
    # Scaled Schur remainder in the three column coordinates.
    d=det(k)
    return minus(tuple(tuple(d*t for t in r) for r in g),
                 mult(mult(transpose(z),adj(k)),z))


def cases(data):
    groups=defaultdict(list)
    for r in data:
        groups[r[0]].append(r)
    need(len(data)==140 and set(groups)==set(range(1,125)),"input size")
    for idx in sorted(groups):
        group=groups[idx]
        row=group[0]
        need(all(len(t)==30 and t[:25]==row[:25] for t in group),"case alignment")
        g=matrix(*row[2:5],*row[6:9])
        h=row[9:12]
        z=tuple(row[i:i+3] for i in (13,17,21))
        z4=tuple(row[i:i+4] for i in (13,17,21))
        total=lift(g,h)
        need(row[12]==1 and min(h)>0 and sum(h)+1>2*max(h)
             and total[-1][-1]==row[5] and strict(g) and marked(total)
             and cap(total)==(24,)*4,"total Gram")
        need(len(set(z))==3 and all(neg(z0) not in z for z0 in z)
             and all(not (dot(v,h+(1,)) or sum(v)%2) for v in z4),"degree constraints")
        angles=[]
        for u in product((-1,0,1),repeat=3):
            k=matrix(2,2,2,*u)
            if not strict(k):
                # A nonzero kernel relation on roots must annihilate the degrees.
                need(not psd(k) or any(any(r) for r in mult(adj(k),z)), "singular angle")
                continue
            s=project(g,z,k)
            if psd(s):
                need(det(s)>0 and det(s)%det(k)**2==0,"feasible joint determinant")
                angles.append((u,det(s)//det(k)**2))
        need(sorted(angles)==sorted((r[25:28],r[28]) for r in group),"all consistent products")
        yield idx,row[1],g,h,z,tuple(matrix(2,2,2,*u) for u,_ in angles)


def allocations(g,z,k):
    d=det(k)
    s=project(g,z,k)
    def off(i,j,p,q):
        m=isqrt(p*q)
        u=isqrt((s[i][i]-p*d)*(s[j][j]-q*d))
        return range(max(-m,-((u-s[i][j])//d)),min(m,(u+s[i][j])//d)+1)
    for p,q,r in product(*(range(0,s[i][i]//d+1,2) for i in range(3))):
        for a,b,c in product(off(0,1,p,q),off(0,2,p,r),off(1,2,q,r)):
            b0=matrix(p,q,r,a,b,c)
            if psd(b0) and psd(minus(s,b0,d)):
                yield b0


def scale_matrix(g,d):
    need(all(g[i][j]%(d[i]*d[j])==0 for i in range(3) for j in range(3)), "integral lift")
    return tuple(tuple(g[i][j]//(d[i]*d[j]) for j in range(3)) for i in range(3))


def scale_images(t,d,h):
    return columns(tuple(tuple(c*x for x in p) for c,p in zip(d,t)),h)


def unscale(z,d):
    need(all(a%k==0 for v in z for a,k in zip(v,d)),"degree half sum")
    return tuple(tuple(a//k for a,k in zip(v,d)) for v in z)


def face(v,mask):
    return sum((1<<i) for i,r in enumerate(SIMPLE) if mask&(1<<i) and not dot(v,r))


def chamber(g):
    for a in shell(g[0][0],255):
        f=face(a,255)
        for b in shell(g[1][1],f):
            if dot(a,b)!=4*g[0][1]:
                continue
            for c in shell(g[2][2],face(b,f)):
                if dot(a,c)==4*g[0][2] and dot(b,c)==4*g[1][2]:
                    yield (a,b,c)


@lru_cache(None)
def hidden(g):
    # First exact point suffices and also certifies rank-deficient hidden blocks.
    x=next(chamber(g),None)
    need(x is not None and gram(x)==g,"hidden realization")
    return x


@lru_cache(None)
def short(g):
    need(strict(g),"visible block lost rank")
    pool=[]
    p,q,r,t,u,v=display(g)
    for i,j,k in product(range(-6,7),range(-6,7),range(-4,5)):
        n=p*i*i+q*j*j+r*k*k+2*(t*i*j+u*i*k+v*j*k)
        if 0<n<=24:
            pool.append((n,(i,j,k)))
    pool.sort()
    a=pool[0][1]
    b=next(x for _,x in pool if any(cross(a,x)))
    c=next(x for _,x in pool if abs(det((a,b,x)))==1)
    t=(a,b,c)
    inv=adj(t)
    inv=tuple(neg(x) for x in inv) if det(t)<0 else inv
    need(mult(inv,t)==((1,0,0),(0,1,0),(0,0,1)),"basis")
    return mult(mult(t,g),transpose(t)),t,inv


@lru_cache(None)
def system(pos):
    # Connected root components give irreducibles. Determine the Dynkin
    # type from the rank and root count in this rank-at-most-five setting.
    left=set(pos)
    factors=[]
    while left:
        x=min(left)
        left.remove(x)
        group=[x]
        for v in group:
            rest={a for a in left if dot(v,a)}
            group.extend(sorted(rest))
            left.difference_update(rest)
        s=set(group)
        simple=[a for a in s if not any(add(a,b,-1) in s for b in s)]
        n=len(simple)
        need(1<=n<=5 and all(pair(a,b) in (0,-1) for a,b in combinations(simple,2)), "simple roots")
        if len(group)==n*(n+1)//2:
            factors.append("A"+str(n))
        else:
            need(n in (4,5) and len(group)==n*(n-1),"Dynkin")
            factors.append("D"+str(n))
    return "+".join(sorted(factors)) or "0"


def witness(pos):
    first=None
    for a,b in combinations(pos,2):
        if not dot(a,b):
            continue
        if dot(a,b)>0:
            b=neg(b)
        first=a,b
        for c in pos:
            if not dot(c,a) and not dot(c,b):
                return a,b,c
    return first or ()


GRAMS=set()


@lru_cache(None)
def visible(g):
    GRAMS.add(g)
    ans=[]
    for t in chamber(g):
        pts=defaultdict(list)
        for p in ROOTS:
            pts[degree(p,t)].append(p)
        pos=tuple(p for p in pts[(0,0,0)] if NUM[p]>120)
        ans.append((t,dict(pts),pos))
    return ans


def matches(a,z,k,h,d):
    g,m,iv=short(scale_matrix(a,d))
    targets=mult(unscale(z,d),transpose(m))
    for t,pts,pos in visible(g):
        found=None
        for r,s,u in product(*(pts.get(v,()) for v in targets)):
            if pair(r,s)==k[0][1] and pair(r,u)==k[0][2] and pair(s,u)==k[1][2]:
                found=r,s,u
                break
        if found is None:
            continue
        image=scale_images(mult(iv,t),d,h)
        need(gram(image)==lift(a,h) and gram(found)==k and
             all(degree(r,image[:3])==v for r,v in zip(found,z)),"visible realization")
        kind=system(pos)
        roots=witness(pos)
        yield kind,image,found,roots


def census(original):
    stats=Counter()
    failures=Counter()
    certs={}
    placements=[]
    incidences=Counter()
    rows=[]
    types=Counter()
    class_size=defaultdict(set)
    bygram=defaultdict(Counter)
    joints=Counter()
    for idx,num,g,h,z,angles in cases(original):
        d=(1,2,1) if h==(7,6,1) else (1,1,1)
        need(h in ((3,3,1),(7,6,1),(1,1,1)),"known relation")
        gates=Counter()
        for k in angles:
            for b in allocations(g,z,k):
                gates["total"]+=1
                full=lift(b,h)
                if not marked(full):
                    continue
                gates["marked"]+=1
                a=minus(g,b)
                good=slope(g,full)==0
                gates["residual"]+=slope(g,full)
                y=scale_images(hidden(scale_matrix(b,d)),d,h)
                need(gram(y)==full,"hidden Gram")
                c=tuple(j-12 for j in cap(full))
                need(good==(not any(linear(c,y))),"rank-three U4K control")
                count=0
                allk=set()
                for kind,x,r,roots in matches(a,z,k,h,d):
                    count+=1
                    allk.add(kind)
                    level=max(1,len(roots))
                    types[kind,good]+=1
                    class_size[idx,good].add(kind)
                    key=idx,good,kind
                    certs.setdefault(key,(num,display(k)[3:],x,y,r,roots,display(b)))
                    placements.append((idx,num,good,kind,display(k)[3:],x,y,r,roots,display(b)))
                    gates["orbits"]+=1
                    if good:
                        gates["compatible"]+=1
                    for grade in range(1,level+1):
                        for filt in range(int(good)+1):
                            joints[idx,grade,filt]+=1
                if count:
                    gates["real"]+=1
                    for x in allk:
                        incidences[idx,good,x]+=1
                else:
                    failures[rank(b)]+=1
                if good:
                    gates["slope"]+=1
                    gates["exact"]+=bool(count)
                if not rank(b):
                    need(count==0,"visible-only obstruction")
        rows.append((idx,num,gates))
        stats.update(gates)
        for j in range(1,4):
            for u in range(2):
                bygram[num][j,u]+=int(joints[idx,j,u]>0)
    print("flow",stats,"failure by hidden rank",failures,"witnesses",len(certs))
    print("types by filter",types)
    print("by Gram",[(k,[v[j,u] for j in range(1,4) for u in range(2)]) for k,v in bygram.items()])
    for j in range(1,4):
        for u in range(2):
            print("grade",j,"one-loop",u,sum(joints[i,j,u]>0 for i in range(1,125)),
                  "orbits",sum(joints[i,j,u] for i in range(1,125)))
    print("short",short.cache_info(),"visible",visible.cache_info(),"hidden",hidden.cache_info())
    need((stats["total"],stats["marked"],stats["real"],stats["orbits"])==(2810,2644,2496,3642),
         "classical totals")
    need((stats["slope"],stats["exact"],stats["compatible"])==(1258,1112,1960),"slope totals")
    need(failures=={0:140,1:6,2:2},"failed allocation ranks")
    need(Counter(x[3] for x in placements)=={"0":128,"A1":728,"A1+A1":762,
         "A1+A1+A1":232,"A2":560,"A3":472,"D4":46,"A1+A2":402,
         "A1+A3":150,"A4":64,"A1+A1+A2":36,"A2+A2":36,"D5":16,
         "A2+A3":6,"A1+A4":4},"classical root systems")
    need(Counter(x[3] for x in placements if x[2])=={"0":128,"A1":648,
         "A1+A1":454,"A1+A1+A1":166,"A2":172,"A3":198,"D4":16,
         "A1+A2":108,"A1+A3":70},"one-loop root systems")
    need([[sum(joints[i,j,u]>0 for i in range(1,125)),sum(joints[i,j,u] for i in range(1,125))]
          for j in range(1,4) for u in range(2)]==
         [[124,3642],[124,1960],[120,1792],[102,564],[96,714],[58,178]],"color and weak counts")
    return rows,placements,joints

def select(placements):
    picked={}
    for item in placements:
        i,_,good,kind,_,x,y,_,w,bb=item
        # Prefer the highest grade, then the smallest semisimple rank,
        # then less total squared length on the hidden side.
        s=(len(w),-sum(int(c) for c in kind if c.isdigit()),-sum(pair(t,t) for t in y))
        for mode in range(1+int(good)):
            key=i,mode
            if key not in picked or s>picked[key][0]:
                picked[key]=s,item
    need(len(picked)==248,"complete witnesses")
    return [picked[i,mode][1] for i in range(1,125) for mode in range(2)]


def coordinate_rows(placements):
    for i,n,good,kind,_,x,y,r,w,bb in select(placements):
        yield (i,*(NUM[p] for p in r+w),*(0,)*(3-len(w)),*(t for v in x[:3]+y[:3] for t in v))


def array(data):
    return "".join("{"+",".join(map(str,row))+"},\n" for row in data)


def packed(raw,placements):
    one={r[0]:r[:25] for r in raw}
    return ("static const int cases[124][25]={\n"+array(one.values())+"};\n"
            "static const int examples[248][55]={\n"+array(coordinate_rows(placements))+"};\n")


def table(placements,full=False):
    labels=("case","gram","slope","algebra","rs","rt","st","B11","B22","B33","B12","B13","B23")
    tags="V1 V2 V3 V4 H1 H2 H3 H4 R S T a b c".split()
    head=labels+tuple("2"+s+"_"+str(j+1) for s in tags for j in range(8))
    yield "\t".join(head)
    for i,n,good,kind,products,x,y,r,w,bb in placements:
        if not full and (not good or len(w)<3):
            continue
        vectors=x+y+r+w+((0,)*8,)*(3-len(w))
        row=(i,n,int(good),kind,*products,*bb,*(t for v in vectors for t in v))
        need(len(row)==len(head),"export format")
        yield "\t".join(map(str,row))


def canonical(rows):
    # Move each vector to dominance under the remaining simple reflections.
    base=list(reversed(range(8)))
    def signed(x,j):
        if j>=2:
            return x[j-1]-x[j-2]
        return (x[0]+x[1]) if j else dot(x,SIMPLE[0])
    def reflect(x,j):
        if j>=2:
            return x[:j-2]+(x[j-1],x[j-2])+x[j:]
        if j==1:
            return (-x[1],-x[0])+x[2:]
        return add(x,SIMPLE[0],-pair(x,SIMPLE[0]))
    out=[]
    while rows:
        v,*tail=rows
        for _ in range(121):
            bad=next((j for j in base if signed(v,j)<0),None)
            if bad is None:
                break
            v=reflect(v,bad)
            tail=[reflect(x,bad) for x in tail]
        else:
            raise RuntimeError("dominance")
        out.append(v)
        base=[j for j in base if not signed(v,j)]
        rows=tail
    return tuple(out)


def audit_bases():
    flip=(1,0,2)
    n=0
    for g in sorted(GRAMS):
        x=tuple(tuple(g[i][j] for j in flip) for i in flip)
        image={canonical((a,b,c)) for b,a,c in chamber(x)}
        expected={v for v,p,r in visible(g)}
        need(image==expected,"change of short basis")
        n+=len(image)
    need(len(GRAMS)==394,"basis count")
    print("PASS reversed first two short generators",len(GRAMS),"reduced Grams",n,"images")


def audit_fixed(items,path):
    f=Path(path)
    if f.is_dir():
        f=f/"HiddenFlux.tsv"
    data=f.read_bytes().replace(b"\r\n",b"\n")
    need(sha256(data).hexdigest()=="d2edefe4877e81978042670040a88585f3300d24cb6597e50c153c486b8adb7a",
         "fixed comparison digest")
    fixed={}
    for raw in data.splitlines()[1:]:
        row=tuple(map(int,raw.split()))
        w=row[5:8]
        fixed[row[0]]=(row[2:5],tuple(2*w[i]*w[j] for i,j in
                                  ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))))
    cases=set()
    counts=Counter()
    for i,n,good,kind,products,x,y,r,w,b in items:
        if fixed[i]==(products,b):
            need(not w and good,"previous allocation")
            cases.add(i)
            counts[kind]+=1
    need(len(cases)==124 and counts=={"0":34,"A1":123,"A1+A1":60,"A1+A1+A1":23},
         "U4L restriction")
    print("PASS U4L restriction",sum(counts.values()),counts)


def root_choices(record):
    """All ordered (R,S,T) with the same ordered degrees and inner products."""
    _,_,_,_,u,v,_,r,_,_=record
    by_degree=defaultdict(list)
    for p in ROOTS:
        by_degree[degree(p,v)].append(p)
    for trial in product(*(by_degree[degree(t,v)] for t in r)):
        if display(gram(trial))[3:]==u:
            yield trial


def gauge_roots(record):
    """Every doubled visible root before discrete projection."""
    return tuple(p for p in ROOTS if not any(degree(p,record[5])))



def inputs(path=None):
    file=Path(path) if path is not None else HERE.parents[1]/"catalogue"/"Obstructions.tsv"
    if file.is_dir():
        file=file/"Obstructions.tsv"
    data=file.read_bytes().replace(b"\r\n",b"\n")
    need(sha256(data).hexdigest()==TABLE,"input hash")
    return [tuple(map(int,l.split())) for l in data.splitlines()[1:]]


def placements(path=None):
    """Each tuple (case, gram, passes_U4K, type, products, V, H, marks, subgroup, B)
    gives one visible Weyl orbit per compatible split and ordered products.
    All four V and H columns, the three marks and subgroup roots are doubled.
    B is the hidden leading Gram as (11,22,33,12,13,23). Only one hidden
    embedding, choice of marks and subgroup witness per visible orbit is given.
    """
    with redirect_stdout(StringIO()):
        return census(inputs(path))[1]


def expected(raw,records,items):
    info={i:(g,len(angles)) for i,_,g,h,z,angles in cases(raw)}
    examples=select(items)
    prime={"0":1,"A1":2,"A2":3,"A3":5,"A4":7,"D4":11,"A5":13,"D5":17}
    rows=[]
    for i,n,gates in records:
        g,angle=info[i]
        fields=[i,angle,gates["total"],gates["marked"],gates["slope"],gates["residual"]]
        for item in examples[2*i-2:2*i]:
            _,_,good,kind,_,v,y,_,w,_=item
            pos=tuple(p for p in ROOTS[120:] if not any(degree(p,v)))
            s=0
            for p in pos:
                s=(251*s+NUM[p])%1000000007
            need(system(pos)==kind,"component graph")
            fields.extend((slope(g,gram(y)),len(pos),max(1,len(w)),
                           prod(prime[j] for j in kind.split("+")),s))
        rows.append("U4N case "+" ".join(map(str,fields)))
    return rows


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U4N ")]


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
    need(rows == reference, "allocation or centralizer")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = 3
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U4N fail 0", "U4N fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    parser=ArgumentParser()
    parser.add_argument("--catalogue",type=Path,default=None)
    parser.add_argument("--audit-bases",action="store_true")
    parser.add_argument("--fixed",type=Path,default=None,help="U4L HiddenFlux.tsv or catalogue directory")
    args=parser.parse_args()
    raw=inputs(args.catalogue)
    records,items,_=census(raw)
    if args.fixed:
        audit_fixed(items,args.fixed)
    if args.audit_bases:
        audit_bases()
    need(packed(raw,items) in (HERE/(APP+".c")).read_text(encoding="ascii"),"embedded examples")
    need("\n".join(table(items))+"\n"==(HERE/"Placements.tsv").read_text(encoding="ascii"),"portable table")
    rows=expected(raw,records,items)
    rows.append('U4N fail 0')
    need(len(rows) == 125, 'coverage')
    check(receipt, data, rows, source)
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
    print(f"PASS U4N | 125 records | 248 witnesses | 178 exported orbits | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
