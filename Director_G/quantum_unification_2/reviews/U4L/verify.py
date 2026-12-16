"""U4L. Root charges, centralizers, ordered orbit tests and finite re-embeddings."""
from hashlib import sha256
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations, product
from functools import lru_cache
from math import isqrt
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U4L_Centralizers"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


TABLE = "d2edefe4877e81978042670040a88585f3300d24cb6597e50c153c486b8adb7a"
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


def markinfo(row):
    v=tuple(tuple(row[i:i+8]) for i in range(33,65,8))
    roots=tuple(tuple(2*x for x in row[i:i+8]) for i in (9,17,25))
    need(len(row)==65 and len(roots)==3 and all(r in NUM for r in roots), "shape")
    need(tuple(pair(a,b) for a,b in combinations(roots,2))==row[2:5], "mark products")
    need(all(lattice(x) for x in v) and not sum(row[5:9])%2 and any(row[5:9]), "lattice")
    z=linear((1,1,1,1),v)
    need(all(i%2==0 for i in z) and lattice(tuple(i//2 for i in z)), "marked lift")
    return v,roots


def degree(p,v):
    a,b,c,d,e,f,g,h=p
    return tuple((a*i+b*j+c*k+d*l+e*m+f*n+g*o+h*q)//4 for i,j,k,l,m,n,o,q in v)


def hidden():
    h=SIMPLE[1]
    b=defaultdict(set)
    for p in ROOTS:
        b[pair(h,p)].add(p)
    need(len(b)==5 and b[2]=={h}, "hidden grading")
    for k in (0,1,-1):
        done=set()
        todo=[min(b[k])]
        while todo:
            p=todo.pop()
            if p in done:
                continue
            done.add(p)
            for a in b[0]:
                x=add(p,a,-pair(p,a))
                if x not in done:
                    todo.append(x)
        need(done==b[k], "hidden orbit")
    return [len(b[i]) for i in range(-2,3)]


def explore(v,marks,detail=False):
    d={p:degree(p,v) for p in ROOTS}
    roots=tuple(p for p in ROOTS if d[p]==ZERO and NUM[p]>120)
    k=len(roots)
    need(k<=3 and all(not dot(a,b) for a,b in combinations(roots,2)), "not A1^k")
    labels={}
    orbits={}
    sectors=defaultdict(list)
    counts=[0]*8
    for p in ROOTS:
        if d[p]==ZERO or p in labels:
            continue
        active=tuple((j,a) for j,a in enumerate(roots) if dot(p,a))
        mask=sum(1<<j for j,a in active)
        # Expand the complete orbit by independent Weyl reflections.
        orbit={p}
        for _,a in active:
            orbit|={add(x,a,-pair(x,a)) for x in orbit}
        need(len(orbit)==1<<len(active) and all(d[x]==d[p] for x in orbit), "orbit size")
        s=linear((1,)*len(orbit),orbit)
        charge=tuple(2*x//len(orbit) for x in s)
        need(all(2*x==y*len(orbit) for x,y in zip(s,charge)), "integer charge")
        need(charge not in orbits and any(charge) and all(dot(a,charge)==0 for a in roots),"centre")
        orbits[charge]=tuple(sorted(NUM[x] for x in orbit))
        sectors[d[p]].append((mask,charge))
        counts[mask]+=1
        for x in orbit:
            labels[x]=(mask,charge)
    hist=Counter(map(len,sectors.values()))
    need(len(labels)==240-2*k, "weight assignment")
    vals=[u for p in ROOTS for u in d[p]]
    for p in ROOTS:
        if p in labels:
            m,c=labels[p]
            vals.extend(c+(m,))
    chk=0
    for x in vals:
        chk=(257*chk+x+1024)%1000000007
    need(sum((1<<i.bit_count())*m for i,m in enumerate(counts))==240-2*k,"partition")
    record=[k]+[NUM[a] for a in roots]+[0]*(3-k)+counts+[hist[j] for j in range(1,5)]
    sig=[]
    for p in marks:
        m,c=labels[p]
        sig.append(1<<m.bit_count())
        record.extend((NUM[p],m,len(sectors[d[p]])))
    record.append(chk)
    if detail:
        print("positive gauge roots", roots)
        print("ordered marks",[(NUM[p],d[p],*labels[p]) for p in marks])
        print("degree | doublet mask | four times projected weight | root IDs")
        for z in sorted(sectors):
            for m,c in sorted(sectors[z]):
                print(z,m,c,orbits[c])
    return record,tuple(sorted(sig)),hist


def gram(x):
    return tuple(degree(p,x) for p in x)


def cross(a,b):
    i,j,k=a
    r,s,t=b
    return (j*t-k*s,k*r-i*t,i*s-j*r)


def det3(x):
    return dot(x[0],cross(x[1],x[2]))


def reduce3(base):
    # Find a short integral basis. Only unimodularity matters.
    pool=[]
    for i,j,k in product(range(-8,9),range(-8,9),range(-4,5)):
        p=(i,j,k)
        x=linear(p,base)
        if 0<dot(x,x)<=4*22:
            pool.append((dot(x,x),p))
    rows=[]
    for _,p in sorted(pool):
        if not rows or len(rows)==1 and any(cross(rows[0],p)):
            rows.append(p)
        elif len(rows)==2 and det3(rows+[p]):
            rows.append(p)
            break
    a,b,c=rows
    det=det3(rows)
    need(abs(det)==1, "short basis")
    inv=tuple(tuple(i*det for i in r) for r in zip(cross(b,c),cross(c,a),cross(a,b)))
    bvec=tuple(linear(x,base) for x in rows)
    need(tuple(linear(x,bvec) for x in inv)==base, "inverse")
    return gram(bvec),inv


def face(v,mask):
    return sum((1<<i) for i,r in enumerate(SIMPLE) if mask&(1<<i) and not dot(v,r))


@lru_cache(None)
def dominants(g):
    out=[]
    for a in shell(g[0][0],255):
        f=face(a,255)
        for b in shell(g[1][1],f):
            if dot(a,b)!=4*g[0][1]:
                continue
            for c in shell(g[2][2],face(b,f)):
                if dot(a,c)==4*g[0][2] and dot(b,c)==4*g[1][2]:
                    out.append((a,b,c))
    return tuple(out)


def h_for(g):
    return (7,6,1,1) if g==200 else (3,3,1,1) if g<=318 else (1,1,1,1)


def bases(v,h):
    z=linear(h,v)
    need(not any(z) and det3(gram(v[:3]))>0, "relation and rank")
    # The half sum enlarges <V1,V2,V3> by V2/2 only for (7,6,1,1).
    d=2 if h[1]==6 else 1
    b0=(v[0],tuple(i//d for i in v[1]),v[2])
    need(lattice(b0[1]) and tuple(i*d for i in b0[1])==v[1], "divisibility")
    g,inverse=reduce3(b0)
    seen=set()
    flip=(1,0,2)
    swapped=tuple(tuple(g[i][j] for j in flip) for i in flip)
    recovered={canonical((a,b,c)) for b,a,c in dominants(swapped)}
    need(recovered==set(dominants(g)), "change of short basis")
    for image in dominants(g):
        a,b,c=[linear(x,image) for x in inverse]
        b=tuple(d*i for i in b)
        q=(a,b,c,linear(tuple(-x for x in h[:3]),(a,b,c)))
        canon=canonical(q)
        need(gram(q)==gram(v) and canon not in seen, "gauge action")
        seen.add(canon)
        yield q


def test_family(data,show,print_table=False):
    jobs=defaultdict(list)
    for row in data:
        v,marks=markinfo(row)
        jobs[(gram(v),h_for(row[1]))].append((row[0],v,marks))
    counts={}
    profiles={}
    flexible={}
    decorated={}
    marked_angles=Counter()
    admitted=set()
    signatures=Counter()
    extra_shapes=[]
    choice=defaultdict(set)
    sector_hist={}
    mtypes=Counter()
    total=0
    for (_,h),entries in jobs.items():
        tested=set()
        fixed=defaultdict(list)
        free=defaultdict(list)
        joint=defaultdict(int)
        for q in bases(entries[0][1],h):
            tested.add(canonical(q))
            pts=defaultdict(list)
            for p in ROOTS:
                pts[degree(p,q)].append(p)
            positive=tuple(p for p in pts[ZERO] if NUM[p]>120)
            k=len(positive)
            profile=tuple(sorted(sum(bool(dot(p,t)) for t in positive) for p in positive))
            for idx,v,marks in entries:
                targets=(pts[degree(p,v)] for p in marks)
                # A triple in the same Weyl orbit can be moved back to
                # the literal three ordered input roots.
                possibilities=list(product(*targets))
                if not possibilities:
                    continue
                free[idx].append(profile)
                marked_angles[idx]+=len({canonical(q+t)[4:] for t in possibilities})
                chosen=[t for t in possibilities if gram(t)==gram(marks)]
                if len(chosen)!=len(possibilities):
                    extra_shapes.append((idx,len(chosen),len(possibilities)))
                if not chosen:
                    continue
                need(all(canonical(t)==canonical(marks) for t in chosen),"triple orbit")
                admitted.add(canonical(q))
                labels={canonical(q+t)[4:] for t in chosen}
                joint[idx]+=len(labels)
                need(k<=3 and profile==(1,)*k,"unexpected compatible root system")
                widths={tuple(1<<sum(bool(dot(p,t)) for t in positive) for p in triple)
                        for triple in chosen}
                need(len(widths)==len(labels),"repeated ordered type within embedding")
                if q not in sector_hist:
                    _,_,sector_hist[q]=explore(q,chosen[0])
                fixed[idx].append((profile,widths))
                choice[idx].update(widths)
                signatures.update(tuple(sorted(w)) for w in widths)
                mtypes[profile]+=1
                if idx==show:
                    print("compatible doubled columns",q,"profile",profile,"widths",widths)
                    for label in sorted(labels):
                        t=next(t for t in chosen if canonical(q+t)[4:]==label)
                        explore(q,t,True)
        total+=len(tested)
        for idx,v,marks in entries:
            need(canonical(v) in tested and fixed[idx],"listed embedding")
            counts[idx]=len(fixed[idx])
            profiles[idx]=set(x[0] for x in fixed[idx])
            flexible[idx]=tuple(sorted(free[idx]))
            need(Counter(free[idx])==Counter(x[0] for x in fixed[idx]),"new flux orbit with free products")
            decorated[idx]=joint[idx]
            if print_table:
                print(idx,counts[idx],fixed[idx],"joint",joint[idx],"free",flexible[idx])
    need((len(jobs),total,len(admitted))==(22,772,121),"orbit counts")
    need(max(max(h) for h in sector_hist.values())==5,"compatible sector multiplicity")
    need(Counter(counts.values())=={1:76,2:15,3:6,4:21,5:4,6:2},"compatible flux counts")
    need(Counter(decorated.values())=={1:76,2:11,3:10,4:21,5:4,6:2},"marked counts")
    need(mtypes=={():34,(1,):123,(1,1):60,(1,1,1):23},"incidences")
    need(Counter(map(len,choice.values()))=={1:78,2:25,3:12,4:9},"mark dimensions")
    need(sum(marked_angles.values())==268 and len({x[0] for x in extra_shapes})==16,"free marks")
    need(signatures=={(1,1,2):121,(1,2,2):40,(1,1,1):34,(1,1,4):18,
                      (1,2,4):17,(2,2,2):8,(2,2,4):6},"compatible marked sectors")
    need(Counter(tuple(sorted(map(len,p))) for p in profiles.values())==
         {(0,):6,(1,):34,(2,):24,(3,):17,(1,2):14,(0,1):14,(0,1,2):11,(1,3):3,(0,2):1},
         "rank distributions")
    print("ordered flux Grams",len(jobs),"unmarked orbits",total)
    print("compatible per row",Counter(counts.values()),"rows by possible profiles",Counter(tuple(sorted(p)) for p in profiles.values()))
    print("compatible by incidence",mtypes)
    print("distinct ordered backgrounds in union",len(admitted))
    print("max sectors at one degree across compatible placements", max(max(h) for h in sector_hist.values()))
    print("marked orbits",Counter(decorated.values()),sum(decorated.values()),signatures)
    print("free incidences",sum(map(len,flexible.values())),"free profiles",Counter(tuple(sorted(set(p))) for p in flexible.values()))
    print("cases with other angles",sorted({x[0] for x in extra_shapes}),
          "marked orbits with products free",sum(marked_angles.values()))
    print("numbers of ordered mark dimension assignments",Counter(map(len,choice.values())))
    print("root-free visible cases across all choices",sorted(i for i in profiles if profiles[i]=={()}))
    return counts,profiles


def fixed(data,show,print_table=False):
    def text(name,items):
        return "U4L "+name+" "+" ".join(map(str,items))
    yield text("hidden",hidden())
    classes={}
    counts=Counter()
    marks=Counter()
    hist=Counter()
    pos=set()
    grams=defaultdict(Counter)
    repeated=[]
    rootless=[]
    classes_by_rank=Counter()
    allocations={}
    for row in data:
        v,m=markinfo(row)
        idx=row[0]
        need(len({degree(p,v) for p in m})==3 and all(degree(p,v)!=ZERO for p in m),"mark degrees")
        roots,sig,h=explore(v,m,idx==show)
        need(max(h)<=4,"supplied degree histogram")
        rep=classes.setdefault(canonical(v),idx)
        if rep==idx:
            classes_by_rank[roots[0]]+=1
        if not roots[0]:
            rootless.append(idx)
        w=row[5:9]
        need(allocations.setdefault(rep,w)==w,"hidden assignment differs")
        for j in range(3):
            if roots[18+3*j]>1:
                repeated.append((idx,"RST"[j]))
        counts[roots[0]]+=1
        grams[row[1]][roots[0]]+=1
        hist.update(h)
        marks[sig]+=1
        pos.update(r for r in roots[1:4] if r)
        if print_table:
            print("case",idx,"Gram",row[1],"Weyl representative",rep,"gauge rank",roots[0],"mark widths",sig)
        yield text("case",[idx,rep]+roots)
    need(counts=={0:11,1:58,2:35,3:20} and len(classes)==63 and len(pos)==75,"fixed classes")
    need(classes_by_rank=={0:8,1:35,2:14,3:6},"supplied classes by rank")
    need(hist=={1:10888,2:3192,3:732,4:122},"degree counts")
    need(repeated==[(23,"T"),(24,"T"),(25,"S"),(27,"S"),(29,"S")],"mark collisions")
    print("fixed",counts,"gauge classes",len(classes),"by rank",classes_by_rank)
    print("visible rootless",rootless,"positive roots union",len(pos),"degrees",hist,"repeated",repeated)
    print("marks",marks)
    print("supplied by gram",dict(grams))
    v,m=markinfo(data[22])
    t=ROOTS[200]
    need(NUM[m[2]]==161 and t==(1,1,-1,-1,1,1,-1,-1) and degree(m[2],v)==degree(t,v)
         and gram(m[:2]+(t,))==gram(m) and explore(v,m[:2]+(t,))[1]==(1,2,2),
         "same-degree choice on 23")
    n=(1,-1,-1,1,1,-1,-1,-3)
    need(pair(n,n)==4 and all(not pair(n,p) for p in m), "mirror")
    alt=tuple(add(p,n,-pair(n,p)//2) for p in v)
    need(gram(v)==gram(alt) and all(lattice(p) for p in alt),"isometry")
    need(all(degree(p,v)==degree(p,alt) for p in m),"marks unchanged")
    roots,sig,_=explore(alt,m,show==23)
    yield text("alternate",[23,0]+roots)


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U4L ")]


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
    need(rows == reference, "root assignment")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        first = {"case":3,"alternate":3,"hidden":2}[fields[1]]
        for i in range(first, len(fields)):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U4L fail 0", "U4L fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    parser=ArgumentParser()
    parser.add_argument("--catalogue",type=Path,default=HERE.parents[1]/"catalogue"/"HiddenFlux.tsv")
    parser.add_argument("--case",type=int,choices=range(1,125),metavar="1..124")
    parser.add_argument("--table",action="store_true")
    opts=parser.parse_args()
    catalogue=opts.catalogue/"HiddenFlux.tsv" if opts.catalogue.is_dir() else opts.catalogue
    original=catalogue.read_bytes().replace(b"\r\n",b"\n")
    need(digest(original)==TABLE,"catalogue digest")
    raw=[tuple(map(int,line.split())) for line in original.splitlines()[1:]]
    code=(HERE/(APP+".c")).read_text(encoding="utf8")
    embedded=code.split("cases[124][65]={",1)[1].split("};",1)[0]
    need(raw==[tuple(map(int,s.split(","))) for s in re.findall(r"\{([0-9,\-]+)\}",embedded)],"embedded data")
    need([r[0] for r in raw]==list(range(1,125)),"row numbering")
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
    rows=list(fixed(raw,opts.case,opts.table))
    test_family(raw,opts.case,opts.table)
    rows.append('U4L fail 0')
    need(len(rows) == 127, 'coverage')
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
    print(f"PASS U4L | 127 records | 124 visible placements | {rejected} mutations rejected")


if __name__ == "__main__":
    main()
