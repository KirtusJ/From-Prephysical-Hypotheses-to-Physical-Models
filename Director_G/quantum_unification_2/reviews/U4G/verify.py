"""Replay U4G character blocks exactly and certify smoothness by a second prime."""
import hashlib
import json
import re
from math import prod
from itertools import product, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U4G_Twists"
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


def comp(a):
    return tuple(2-v for v in a)


def witnesses():
    # Each polynomial is a map from exponents of x1,y1,z1,w1 to coefficients.
    binary = (5,2,4,7,4,1,2,2)
    central = dict(zip(product((0,2),repeat=4),binary+binary[::-1]))
    perturbed = central.copy()
    for a in set(permutations((1,1,0,0))):
        perturbed[a]=perturbed[comp(a)]=101
    # At z1=0 use the y coefficients U, RQ, 2U+RT.
    U={(0,0):1,(2,0):2,(0,2):3,(2,2):4,(1,1):5}
    R={(1,0):1,(0,1):1}
    Q={(0,0):1,(1,1):2}
    T={(1,0):3,(0,1):2}
    slice0={}
    for (x,w),c in U.items():
        slice0[x,0,0,w]=c
        slice0[x,2,0,w]=2*c
    for y,V in enumerate((Q,T),1):
        for (i,j),b in R.items():
            for (x,w),c in V.items():
                a=(i+x,y,0,j+w)
                slice0[a]=slice0.get(a,0)+b*c
    mixed={**slice0,**{comp(a):b for a,b in slice0.items()}}
    i=0
    for x,y,w in product(range(3),repeat=3):
        a=(x,y,1,w)
        if a<=comp(a) and sum(a)%2==0:
            i+=1
            mixed[a]=mixed[comp(a)]=i
    need(i==7,"middle slice")
    singular={(a,b,c,d):(1+(a!=b))*(1+(c!=d))
              for a,b,c,d in product((0,2),repeat=4)}
    for f in (central,perturbed,mixed,singular):
        need(all(sum(a)%2==0 and f[comp(a)]==b for a,b in f.items()),"invariance")
        yield f


def fixed(f):
    # Squared values at d-, j- and dj-fixed tuples, evaluated in characteristic zero.
    signs=list(product((1,-1),repeat=4))
    for chart in (0,1,-1):
        values=[]
        for s in signs:
            if chart==0:
                v=f.get(tuple(x+1 for x in s),0)
            else:
                v=sum(c*prod(x**e for x,e in zip(s,a))*chart**(sum(a)//2)
                      for a,c in f.items())
            values.append(v)
        need(all(values),"fixed point")
        yield values.count(0)
        yield sum(v*v for v in values)


def jacobian(f):
    # Independent prime and the OTHER partial in each pair.
    # Each 16-bit digit stores one entry over F_127. Gaussian elimination uses
    # only additions of a row times a scalar in [0,126]. Digits cannot carry.
    from itertools import product as cart
    n=600
    ones=((1<<(16*n))-1)//65535
    mask=127*ones
    def reduce127(v):
        # 128=1. Two folds suffice for input digits <= 126*127.
        v=(v&mask)+((v>>7)&mask)
        v=(v&mask)+((v>>7)&mask)
        return (v+(((v+ones)>>7)&ones))&mask
    def rev(r):
        return tuple(6-x for x in r)
    reps=[r for r in cart(range(7),repeat=4) if sum(r)%2 and r<rev(r)]
    need(len(reps)==n,"Jacobian target")
    chars={r:1<<(16*i) for i,r in enumerate(reps)}
    chars.update({rev(r):-(1<<(16*i)) for i,r in enumerate(reps)})
    pivots={}
    src=0
    for i in range(4):
        degrees=[5+int(i==j) for j in range(4)]
        deriv=[(tuple(v-int(i==j) for j,v in enumerate(a)),a[i]*c)
               for a,c in f.items() if a[i]]
        for b in cart(*(range(d) for d in degrees)):
            if sum(b)%2:
                continue
            src+=1
            if len(pivots)==n:
                continue
            row=0
            for a,c in deriv:
                unit=chars[tuple(x+y for x,y in zip(a,b))]
                row+=((-c if unit<0 else c)%127)*abs(unit)
            row=reduce127(row)
            while row:
                q=((row&-row).bit_length()-1)//16
                lead=(row>>(16*q))&127
                if q not in pivots:
                    pivots[q]=reduce127(row*pow(lead,-1,127))
                    break
                row=reduce127(row+(127-lead)*pivots[q])
    need(src==1500,"Jacobian source")
    return (n,src,len(pivots))


def rank_Q(A):
    # Fraction-free elimination, including missing pivots and rectangular blocks.
    rows=[row.copy() for row in A]
    r,previous=0,1
    for col in range(len(rows[0])):
        i=next((k for k in range(r,len(rows)) if rows[k][col]),None)
        if i is None:
            continue
        rows[i],rows[r]=rows[r],rows[i]
        pivot=rows[r][col]
        for row in rows[r+1:]:
            for j in range(col+1,len(row)):
                value,rem=divmod(pivot*row[j]-row[col]*rows[r][j],previous)
                need(rem==0,"non-integral Bareiss step")
                row[j]=value
            row[col]=0
        previous=pivot
        r+=1
    return r


def blocks(test,P,y,z):
    x,w=sorted({0,1,2,3}-{y,z})
    source=list(product(range(2),range(2),range(3),range(11)))
    target=list(product(range(4),range(4),range(9)))
    # Ambient multiplication on every monomial, before taking characters.
    active=set(target)
    matrix={}
    for col in source:
        a,b,i,j=col
        for u,c in P.items():
            if u[y]!=i:
                continue
            row=(a+u[x],b+u[w],j-u[z])
            if row in active:
                matrix[row,col]=c
    if test==2 and (y,z)==(1,2):
        # The y-dual tuple (2Q,T,-Q) at z=0 and its disjoint swap image.
        v={(0,0,0,0):2,(1,1,0,0):4,(1,0,1,0):3,
           (0,1,1,0):2,(0,0,2,0):-1,(1,1,2,0):-2}
        wv={(1-a,1-b,2-i,10-j):c for (a,b,i,j),c in v.items()}
        need(v.keys().isdisjoint(wv),"disjoint kernel supports")
        for s in (v,wv):
            need(all(sum(col)%2==0 for col in s),"even sign")
            need(all(sum(c*matrix.get((r,k),0) for k,c in s.items())==0
                     for r in target),"explicit syzygy")
    for code in range(4):
        cols=[p for p in source if p[0]==0 and sum(p)%2==code//2]
        rows=[p for p in target if p[0]<2 and sum(p)%2==code//2]
        def val(r,c):
            rev=tuple(t-u for t,u in zip((1,1,2,10),c))
            return matrix.get((r,c),0)+(-1)**code*matrix.get((r,rev),0)
        block=[[val(r,c) for c in cols] for r in rows]
        rank=rank_Q(block)
        need((len(cols),len(rows))==(33,36),"character dimensions")
        h1,h2=33-rank,36-rank
        if test==0:
            need(sum(c[2]==1 for c in cols)==h1==11,"square kernel")
        elif test==2 and (y,z)==(1,2):
            need(h1==int(code<2),"exceptional sectors")
        else:
            need(h1==0,"expected injection")
        norm=sum(v*v for row in block for v in row)
        wt=sum(i*j*v for i,row in enumerate(block,1) for j,v in enumerate(row,1))
        yield (2,test,y,z,code,33,36,rank,h1,h2,wt,norm)


def line_two():
    # Character traces (identity, sign, swap, product) by symmetric powers.
    def trace(k):
        neg=k<=-2
        n=-2-k if neg else k
        return (n+1,(-1)**neg,(-1)**neg,(-1)**(n//2))
    for grade,k in enumerate(((0,0,-4,10),(-2,-2,-6,8))):
        a,b,c,d=(prod(xs) for xs in zip(*map(trace,k)))
        for ch in range(4):
            s,t=(-1)**(ch//2),(-1)**(ch%2)
            n=a+s*b+t*c+s*t*d
            need(n%4==0 and n//4==8+3*grade+(ch==3),"line two")
            yield (3,grade,ch,n//4)


def reference():
    polynomials=list(witnesses())
    for t,P in enumerate(polynomials):
        yield (0,t,*fixed(P))
        n,m,r=jacobian(P)
        need(r==600 if t<3 else r<600,"smoothness control")
        yield (1,t,n,m,r)
    for t,P in enumerate(polynomials[:3]):
        for y,z in permutations(range(4),2):
            yield from blocks(t,P,y,z)
    yield from line_two()


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U4G ")]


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
    changes = [("U4G fail 0", "U4G fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    base=HERE/"logs"/APP
    meta=json.loads(base.with_suffix(".json").read_bytes())
    data=base.with_suffix(".serial").read_bytes()
    out=list(reference())
    need(len(out)==160,"row count")
    rows=["U4G "+" ".join(map(str,r)) for r in out]+["U4G fail 0"]
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print("Jacobian ranks",[r[-1] for r in out if r[0]==1])
    for i in range(3):
        values=[r[8] for r in out if r[0]==2 and r[1]==i]
        print("L1 input",i,"h1 multiplicities over all placements and twists",
              {a:values.count(a) for a in sorted(set(values))})
    print("L2 h1 then h2 by twist",[r[3] for r in out if r[0]==3])
    print(f"PASS U4G | 160 numeric records | 144 rational ranks | {n} mutations rejected")


if __name__=="__main__":
    main()
