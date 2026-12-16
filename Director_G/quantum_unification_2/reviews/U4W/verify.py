import argparse
import hashlib
import json
import re
from math import prod
from itertools import product, combinations
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U4W_Wilson"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}


def need(test, why):
    if not test:
        raise RuntimeError(why)


def digest(data):
    return hashlib.sha256(data).hexdigest()



def ambient(degree):
    if -1 in degree:
        return (-1,0,0,0,0,0)
    q=sum(i<0 for i in degree)
    def factor(i):
        # Traces on a symmetric power or its determinant-twisted dual.
        n=abs(i+1)-1
        if n%2:
            return n+1,0,0,0
        sign=(-1)**(i<0)
        return n+1,sign,sign,(-1)**(n//2)
    a,b,c,d=map(prod,zip(*(factor(i) for i in degree)))
    mult=[]
    for s,t in product((1,-1),repeat=2):
        k=a+b*s+c*t+d*s*t
        need(k>=0 and k%4==0,"character")
        mult.append(k//4)
    need(sum(mult)==a,"completeness")
    return q,a,*mult


CLASSICAL="7fd6f218bb149dea28911c2c531a838c9aef558ec610019de616316856f503a8"
SURVIVORS="d602eca96feb439997b99daeb4283c921e66d053f1563490af80703318ed1b49"
EMBEDDED=(
    (80,44,24,141,133,227,6,6,-4,-4,-4,0,0,0,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,-1,-1,-1,-1,-1,3,7,3,1,1,1,1,1,3,-7,3),
    (101,59,24,141,133,227,6,6,-4,-4,-4,0,0,0,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,-1,-1,-1,-1,-1,3,7,3,1,1,1,1,1,3,-7,3),
    (111,67,25,133,127,151,0,6,6,-4,-4,-4,0,0,1,-1,-1,-1,-1,-1,-3,-1,-1,1,1,1,1,1,3,-3,-4,2,2,2,2,2,0,6,4,-2,-2,-2,-2,-2,0,6),
    (139,93,27,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,-1,-1,-1,-1,-3,7,-3,-1,1,1,1,1,3,-1,3,7),
    (160,108,27,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,-1,-1,-1,-1,-3,7,-3,-1,1,1,1,1,3,-1,3,7),
    (185,131,30,151,141,237,-6,-4,-4,-4,6,0,0,0,-1,1,1,1,1,1,3,-3,1,-1,-1,-1,-1,-1,-3,-1,2,-2,-2,-2,-2,-4,0,6,-2,2,2,2,2,4,0,6),
)


def inputs(folder=None):
    tables=folder or HERE.parent/"U4R"
    files=[tables/"Classical.tsv",tables/"Survivors.tsv"]
    if not folder and not any(f.exists() for f in files):
        print("Standalone mode, six embedded U4R rows only")
        return EMBEDDED
    data=[]
    for path,h in zip(files,(CLASSICAL,SURVIVORS)):
        content=path.read_bytes().replace(b"\r\n",b"\n")
        need(digest(content)==h,path.name+" digest")
        data.append([r.split("\t") for r in content.decode("ascii").splitlines()])
    records=[]
    for row in data[1][1:]:
        if row[4]!="A4":
            continue
        v=data[0][int(row[1])]
        need(v[3]=="A4" and v[0]==row[2] and row[3]=="1","row label")
        records.append(tuple(map(int,row[:3]+row[5:]+v[13:45])))
    need(tuple(records)==EMBEDDED,"six selected placements")
    print("Verified both U4R tables and all six selected rows")
    return records


def add(v,w):
    return tuple(a+b for a,b in zip(v,w))


def neg(v):
    return tuple(-a for a in v)


def dot(v,w):
    n=sum(a*b for a,b in zip(v,w))
    need(n%4==0,"root pairing")
    return n//4


def roots():
    even=[tuple(s*(k==i)+t*(k==j) for k in range(8))
          for i,j in combinations(range(8),2) for s,t in product((-2,2),repeat=2)]
    odd=[p for p in product((-1,1),repeat=8) if prod(p)==1]
    out=sorted(even+odd)
    need(len(set(out))==240 and all(dot(q,q)==2 for q in out),"roots")
    return out


def branch(row):
    R=roots()
    a,b,w=(R[n-1] for n in row[3:6])
    z=row[6:14]
    X=[row[j:j+8] for j in range(14,46,8)]
    h=tuple(-s-2*i-4*j-3*k for s,i,j,k in zip(z,a,b,w))
    p=tuple(i//6 for i in h)
    chain=(a,b,p,w)
    need(all(i%6==0 for i in h) and p in R and dot(z,z)==30,"bridge")
    for i,u in enumerate(chain):
        need(all(dot(u,v)==0 for v in X),"neutral chain")
        for j,v in enumerate(chain):
            need(dot(u,v)==2*(i==j)-(abs(i-j)==1),"Cartan matrix")
    seen=Counter((tuple(dot(r,u) for u in chain),tuple(dot(r,v) for v in X))
                 for r in R)
    # Read the SU(5) highest weight of each ten, then predict the entire
    # observable branching with flux labels and no reliance on SM indices.
    tens=sorted(d for (weight,d) in seen.elements() if weight==(0,1,0,0))
    need(len(set(tens))==len(tens)==5 and not any(map(sum,zip(*tens))),"tens")
    pairs=[(i,j) for i,j in combinations(range(5),2)]
    fives=[add(tens[i],tens[j]) for i,j in pairs]
    need(len(set(fives))==10,"distinct sums")
    need(all(sum(d)%2==0 for d in tens),"even degrees")
    zero=(0,0,0,0)
    weights=[tuple((i==j)-(i==j+1) for j in range(4)) for i in range(5)]
    want=Counter()
    for i,j in pairs:
        adj=add(weights[i],neg(weights[j]))
        singlet=add(tens[i],neg(tens[j]))
        for sign in (neg,tuple):
            want[sign(adj),zero]+=1
            want[zero,sign(singlet)]+=1
            for d in tens:
                want[sign(add(weights[i],weights[j])),sign(d)]+=1
            for wt in weights:
                want[sign(neg(wt)),sign(add(tens[i],tens[j]))]+=1
    need(seen==want,"full branching")
    return tens,fives


@lru_cache(None)
def cohomology(d):
    k,n,*v=ambient(d)
    h,m,*w=ambient([x-2 for x in d])
    need(k in (-1,1,2) and h in (-1,2,3),"ambient grade")
    need(n*m==0 or k!=h,"absence of a multiplication rank")
    return tuple(tuple(v[i]*(k==q)+w[i]*(h==q+1) for i in range(4)) for q in (1,2))


def projections(k,spec):
    use=range(4)
    for eta in use:
        hist=Counter()
        for lift in product(use,repeat=5):
            if lift[0]^lift[1]^lift[2]^lift[3]^lift[4]:
                continue
            # Count by actual standard model component, including conjugates.
            sign=(eta,0,0,0,eta)
            modes=[[0]*5 for _ in range(2)]
            for (i,j),(p,q) in spec.items():
                r=lift[i]^(0 if j is None else lift[j])
                for s in (range(3) if j is None else range(3,5)):
                    modes[0][s]+=p[r^sign[s]]
                    modes[1][s]+=q[r^sign[s]]
            need(all(x-y==3 for x,y in zip(*modes)),"net families")
            hist[tuple(modes[1])]+=1
        need(sum(hist.values())==256,"all lifts")
        n=3 if k in (80,101,139,160) else 6
        if n==6:
            expected={(0,0,0,n,n):256}
        elif not eta:
            expected={(0,0,0,n,n):64,(1,1,1,n,n):192}
        else:
            expected={(0,1,1,n,n):64,(1,0,0,n,n):64,(1,1,1,n,n):128}
        need(hist==expected,"Wilson multiplicities")
        bins=[hist[q,u,u,n,n] for q,u in product(range(2),repeat=2)]
        yield 2,k,eta,*bins,n,n,min(q+u+d for q,u,e,d,l in hist),hist[0,0,0,0,1]


def reference(data):
    canonical={}
    for row in data:
        k,ordinal,case=row[:3]
        tens,fives=branch(row)
        mark=24 if case in (24,27) else 25
        standard=tens if case==mark else sorted((b,a,d,c) for a,b,c,d in tens)
        need(canonical.setdefault(mark,standard)==standard,"factor permutation")
        spec={}
        yield 0,k,ordinal,case,20,5,5,5,10,10
        ordered=[(i,None) for i in range(5)]+list(combinations(range(5),2))
        for (i,j),d in zip(ordered,tens+fives):
            h1,h2=cohomology(d)
            need(cohomology(neg(d))==(h2,h1),"equivariant Serre duality")
            chi=prod(t+1 for t in d)-prod(t-1 for t in d)
            need(all(4*(b-a)==chi for a,b in zip(h1,h2)),"descended index")
            spec[i,j]=h1,h2
            yield 1,k,i+1,0 if j is None else j+1,*d,chi//4,*h1,*h2
        yield from projections(k,spec)
    h1,h2=cohomology((0,0,2,-2))
    need(h1==h2==(0,1,1,1),"positive control")
    yield 3,240,*h1,*h2


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U4W ")]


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
    changes = [("U4W fail 0", "U4W fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    cli=argparse.ArgumentParser()
    cli.add_argument("--input-dir",type=Path,help="U4R folder containing Classical.tsv and Survivors.tsv")
    args=cli.parse_args()
    out=list(reference(inputs(args.input_dir)))
    need(len(out)==121,"row count")
    rows=["U4W "+" ".join(map(str,r)) for r in out]+["U4W fail 0"]
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print("18 Wilson choices, 4608 determinant-compatible trials, 0 target spectra")
    print(f"PASS U4W | {len(out)} numeric records | {n} mutations rejected")


if __name__=="__main__":
    main()
