"""U32. Character traces and exact stability inequalities, independent of the guest."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
APP = "U32_Flag"
PINS = {
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "layout": "9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b",
}
LINES = ((-1,-1,0,2),(-1,0,1,0),(0,0,1,-1),(0,2,-1,-1),(2,-1,-1,0))
ARROWS = ((1,2),(1,3),(4,5),(5,1),(5,2))
ORDER = (2,3,1,5,4)
SITES = tuple(range(1,6))
REG = (1,1,1,1)
ZERO = (0,0,0,0)


def need(ok, where):
    if not ok:
        raise RuntimeError(where)


def row(label,*a):
    return "U32 "+label+" "+" ".join(map(str,a))+" ."


def add(*terms):
    return tuple(map(sum,zip(*terms)))


def scale(n,a):
    return tuple(n*x for x in a)


def line(*indices):
    return add(*(scale(1 if i>0 else -1,LINES[abs(i)-1]) for i in indices))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def trace(d):
    """Independent Kunneth trace computation with top-cohomology orientation."""
    need(sum(d)%2==0,"descent")
    if -1 in d:
        return None, ZERO
    power = tuple(abs(n+1)-1 for n in d)
    grade = sum(n<0 for n in d)
    identity = prod(r+1 for r in power)
    dihedral = int(all(r%2==0 for r in power))
    sign = swap = dihedral * (-1)**grade
    both = dihedral * (-1)**(sum(power)//2)
    raw = [identity+a*sign+b*swap+a*b*both for a,b in product((1,-1),repeat=2)]
    need(min(raw)>=0 and all(v%4==0 for v in raw),"character integrality")
    return grade, tuple(v//4 for v in raw)


def inspect():
    groups = [list(product(SITES,tuple(-j for j in SITES))),
              [(i,) for i in SITES],[(-i,) for i in SITES],
              list(combinations(SITES,2)),list(combinations([-i for i in SITES],2))]
    need(add(*LINES)==ZERO and all(sum(d)==0 for d in LINES),"zero total degree")
    total = []
    arrows = {}
    for g,labels in enumerate(groups):
        acc=ZERO
        for t in labels:
            d=line(*t)
            deg,val=trace(d)
            neg,val2=trace(add(d,(-2,)*4))
            need(deg in (None,0,1) and neg in (None,3,4),"Koszul grades")
            need((deg==0)==(g==0 and t[0]==-t[-1]),"extra endomorphism")
            need(val2==trace(scale(-1,d))[1],"Serre duality")
            if deg==1:
                acc=add(acc,val)
                if not g and val[0]:
                    arrows[-t[1],t[0]]=val[0]
        total.append(acc)
    need(total==[(14,16,16,16),ZERO,(3,3,3,3),(0,1,1,1),(3,4,4,4)],"ambient classes")
    need(arrows==dict(zip(ARROWS,(1,4,3,3,3))),"invariant arrows")
    need(all(ORDER.index(i)>ORDER.index(j) for i,j in arrows),"backward arrow")
    neutral = total[0][0]-4
    n1 = neutral+4*total[1][0]+6*total[1][1]+4*total[2][0]+6*total[2][1]
    n1 += 3*(total[3][0]+total[4][0])+2*(total[3][1]+total[4][1])
    need((neutral,n1)==(10,59),"stable gauge dimensions")
    compatible=0
    for a,b,c,d in product(range(4),repeat=4):
        twists=[a,b,c,d,a^b^c^d]
        color=trace(line(3,4))[1][c^d]
        weak=trace(line(3,4))[1][c^d^1]
        if color:
            continue
        compatible+=1
        need(c==d and weak==1,"relative Higgs lift")
        moved={(i,j):dim for i,j in product(SITES,repeat=2) if i!=j
               for dim in (trace(line(-i,j))[1][twists[i-1]^twists[j-1]],) if dim}
        need(moved==arrows,"compatible twists")
    need(compatible==64,"twist count")
    return [row("characters",i,*v) for i,v in enumerate(total)]+[row("arrows",*(arrows[a] for a in ARROWS))]


def slope(l):
    u=(2,1,l or 3,0)
    def s(t):
        if l==34:
            # (a,a,b,a) with a^2=1-t/3, ab=(3-a^2)/2
            aa=1-Q(t,3)
            ab=(3-aa)/2
            h=(aa+2*ab,aa+2*ab,3*aa,aa+2*ab)
            return tuple(dot(r,h) for r in LINES)
        J=add((1,)*4,scale(t,u))
        x=[sum(J[i]*J[j] for i,j in combinations(range(4),2) if a not in (i,j))
           for a in range(4)]
        return tuple(dot(x,r) for r in LINES)
    need(s(0)==(0,)*5,"common wall")
    a,b=s(1),s(-1)
    first=tuple((x-y)//2 for x,y in zip(a,b))
    second=tuple((x+y)//2 if l else 0 for x,y in zip(a,b))
    end=add(scale(20,first),second)
    if l==34:
        need(first==(0,-1,-1,1,1) and second==(0,)*5,"shared ray")
    if l:
        need(end==scale(400,s(Q(1,20))),"slope interpolation")
    npos=sum(x for x in end if x>0)
    need(npos<400 and not sum(first) and not sum(second),"effective-divisor bound")
    def sign(I):
        f=sum(first[i-1] for i in I)
        e=sum(end[i-1] for i in I)
        need((not f and not e) or (e and e*f>=0),"intermediate slope wall")
        return (e>0)-(e<0)
    need(sign((2,))<0 and sign((3,))<0 and sign((4,))>0 and sign((4,5))>0,"cone")
    cmp=sign((1,3))
    need(cmp=={3:1,4:-1,34:-1,0:0}[l],"wall across chambers")
    allowed=[]
    for mask in range(32):
        a,b,d,c,r=(bool(mask&(1<<i)) for i in range(5))
        criterion=(b and d and (a or r) and (c or r) and (a or cmp<0) and (c or cmp>0))
        # Generate closed sets as unions of outgoing closures.
        choices={frozenset()}
        for i in ORDER:
            I={i}
            for k in reversed(ORDER):
                if k in I:
                    I.update(y for j,(x,y) in enumerate(ARROWS) if x==k and mask&(1<<j))
            choices |= {T.union(I) for T in choices}
        stable=all(sign(I)<0 for I in choices if 0<len(I)<5)
        need(stable==criterion,"support theorem")
        if stable:
            allowed.append(mask)
    need(allowed=={0:[15,31],3:[15,23,31],4:[15,30,31],34:[15,30,31]}[l],"chambers")
    return [row("slopes",l,*(k for pair in zip(first,second) for k in pair),npos),
            row("supports",l,*allowed)]


def flows():
    ten=(1,4,5)
    matter=((2,3),(2,4),(3,5))
    H=(3,4)
    def weight(*inds):
        return tuple(inds.count(i) for i in SITES)
    up=[add(weight(i,j),scale(-1,weight(*H))) for i,j in product(ten,repeat=2)]
    down=[add(weight(i,*d,*H),(-1,)*5) for i,d in product(ten,matter)]
    mu=[add(weight(*d),scale(-1,weight(*H))) for d in (*matter,H)]
    records=[]
    for tag,tests in enumerate((up,down,mu)):
        sizes=[0]*4
        for t in tests:
            need(sum(t)==0 and -dot(t,(1,0,0,3,2))<=3,"flow height")
            # Solve incidence equations for fixed flow r along 5 -> 2.
            for r in range(t[1]+1):
                a,b,d,c=t[1]-r,t[2],-t[3],-t[3]-r-t[4]
                if min(a,b,d,c)<0:
                    continue
                need(c-a-b==t[0],"incidence")
                sizes[a+b+d+c+r]+=1
        need(sizes==[[0,0,0,0],[0,1,1,0],[1,1,1,1]][tag],"charge control")
        records.append(row("flows",tag,*sizes))
    return records


def expected():
    rows=inspect()
    for l in (34,3,4,0):
        rows+=slope(l)
    return rows+flows()+["U32 fail 0"]


def digest(data):
    return sha256(data).hexdigest()


def payload(data):
    return [line.decode("ascii") for line in data.splitlines() if line.startswith(b"U32 ")]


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
    need(rows == receipt["payload"] == reference, "character, slope, stability, charge or transcript")


def changes(rows, elf):
    for row in rows[:-1]:
        fields = row.split()
        for i in range(2,len(fields)-1):
            edited = fields.copy()
            edited[i] = str(int(edited[i])+1)
            yield row, " ".join(edited)
    yield "U32 fail 0", "U32 fail 1"
    yield "DONE: exit 0", "DONE: exit 1"
    yield elf, "0"*64


def main():
    rows = expected()
    base = HERE / "logs" / APP
    receipt = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    source = digest((HERE / (APP+".c")).read_bytes())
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
    print(f"PASS U32 | 55 ambient grades and shifts | 64 compatible markings | 2 chambers "
          f"and 1 boundary | {len(rows)} records | {rejected} mutations rejected")


if __name__=="__main__":
    main()
