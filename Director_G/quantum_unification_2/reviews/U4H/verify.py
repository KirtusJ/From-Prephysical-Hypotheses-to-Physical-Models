"""U4H exact rank replay. Jacobian and receipt checks adapted from U4G."""
import argparse
from collections import Counter
import hashlib
import json
import re
from math import prod
from itertools import product, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U4H_Descent"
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


DEGREES = [
    (-10,-2,3,3),
    (-8,-2,2,6),
    (-7,-3,4,4),
    (-7,-2,0,1),
    (-7,-2,2,5),
    (-6,-2,2,4),
    (-5,-2,2,3),
    (-5,-1,0,2),
    (-4,-3,0,1),
    (-4,-2,1,1),
    (-4,-2,2,2),
    (-4,0,0,10),
    (-3,-3,2,4),
    (-3,-2,1,2),
    (-3,0,0,9),
    (-2,-2,0,2),
    (-2,-2,1,5),
    (-2,-1,-1,2),
    (-2,-1,0,3),
    (-2,0,0,8),
    (-1,-1,0,4),
    (-1,0,0,7),
]
WEIGHTS = (6,3,1,60,7,20,104,209,70,67,53,1,207,156,12,117,107,223,964,27,199,96)
MARKS = """
QRR QHR QJR QJR QRR QRH QRG GRQ RRQ RHQ RQJ RQJ RQR RQH QGG GUG
GUG GHG GQG GJG GJG GHG QGR GRU GRH GRR URG RRG QRG RHG VVK VKF
VHK VIK VKN VKR VKN VKG HKF IKF KNF KRF KNF KGF QQJ QQJ QQJ QQJ
QUU QUU QUU QUU UUQ UUQ UUQ UUQ MSS MSS MSS MSS SSS SSS SSS SSS
SSS SSM SSS SSM SSS SSS SSM SSM MSS MSS SSS SSS SSS SSM SSS SSM
MSS MSS MSS MSS MSS MSS MSS MSS MSS MSS MSS MSS SSM SMS SSM SMS
SMS SSM SSM SMS SSM SSM MSS MSS MSS MSS MSS MSS MSS MSS MSS MSS
MSS MSS SSM SSM SSM SSM SSM SSM SSM SSM SSM MSS
""".split()

PINS_TSV = {
    "RootIndex.tsv": "ca1a577a916e279b2cc971a6b03788e6afd5b727e6faf6f8236d65c3d1e0cf16",
    "Obstructions.tsv": "45b66c4598c303ab6dea479c8e1740976ebf459b30ccb169c4c7e64445098457",
}


def catalogue(folder):
    def load(name):
        body = (folder/name).read_bytes().replace(b"\r\n", b"\n")
        need(digest(body) == PINS_TSV[name], "unexpected catalogue hash for "+name)
        return [list(map(int, line.split())) for line in body.decode("ascii").splitlines()[1:]]
    all_lines = load("RootIndex.tsv")
    need(len(all_lines) == 1224, "catalogue size")
    lines = [r for r in all_lines if r[0] == 3]
    need([tuple(r[1:5]) for r in lines] == DEGREES, "degree projection")
    need(tuple(r[5] for r in lines) == WEIGHTS, "marked pair counts")
    triples = load("Obstructions.tsv")
    need(len(triples) == 140, "product tests")
    cases = {}
    for r in triples:
        need(cases.setdefault(r[0], r[:25]) == r[:25], "same marks within each case")
    need(sorted(cases) == list(range(1, 125)), "case labels")
    codes = ["".join(chr(65+DEGREES.index(tuple(sorted(r[i:i+4]))))
                     for i in (13,17,21)) for _, r in sorted(cases.items())]
    need(codes == MARKS, "marked degree pattern labels")
    print("Both pinned tables checked.")


def witnesses():
    # Each polynomial is a map from exponents of x1,y1,z1,w1 to coefficients.
    binary = (5,2,4,7,4,1,2,2)
    central = dict(zip(product((0,2),repeat=4),binary+binary[::-1]))
    perturbed = central.copy()
    for a in set(permutations((1,1,0,0))):
        perturbed[a]=perturbed[comp(a)]=101
    b = (2,3,5,7,11,13,17,19)
    square = dict(zip(product((0,2),repeat=4), b+b[::-1]))
    singular={(a,b,c,d):(1+(a!=b))*(1+(c!=d))
              for a,b,c,d in product((0,2),repeat=4)}
    for f in (central,perturbed,square,singular):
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


def rank(M,p):
    basis={}
    for v in M:
        while v:
            i=min(v)
            if i not in basis:
                a=pow(v[i],-1,p)
                basis[i]={j:x*a%p for j,x in v.items()}
                break
            a=v[i]
            for j,x in basis[i].items():
                y=(v.get(j,0)-x*a)%p
                if not y: v.pop(j,None)
                else: v[j]=y
    return len(basis)


def extra_prime(f):
    # Independent sparse column elimination for the square witness mod 103.
    vectors = []
    for axis in range(4):
        for b in product(*(range(5+int(i==axis)) for i in range(4))):
            if sum(b)%2:
                continue
            v = Counter()
            for a,z in f.items():
                if not a[axis]:
                    continue
                r = tuple(a[i]+b[i]-int(i==axis) for i in range(4))
                rev = tuple(6-u for u in r)
                v[min(r,rev)] += (1 if r<rev else -1)*a[axis]*z
            vectors.append({k:t%103 for k,t in v.items() if t%103})
    n = rank(vectors,103)
    need(len(vectors) == 1500 and n == 598, "prime discrepancy")
    return (600,len(vectors),n)


def ambient(k):
    """Dimension by character via traces, including the determinant factors."""
    if -1 in k:
        return -1,(0,0,0,0)
    grade = sum(x<0 for x in k)
    m = [abs(x+1)-1 for x in k]
    n = prod(a+1 for a in m)
    if any(a%2 for a in m):
        tr = tj = trj = 0
    else:
        tr = tj = (-1)**grade
        trj = (-1)**(sum(m)//2)
    out = tuple((n+a*tr+b*tj+a*b*trj)//4 for a,b in product((1,-1), repeat=2))
    need(sum(out)==n, "ambient character traces")
    return grade,out


def square_floor(k):
    """Add positive source excesses after splitting into exponent parities."""
    dimensions = [tuple(abs(x+1-b)-1 for x in k) for b in (2,0)]
    out = [0]*4
    for r in product((0,1),repeat=4):
        t = tuple((x+y)%2 for x,y in zip(k,r))
        if r>t:
            continue
        for sign in (1,-1):
            def weight(m):
                dim = prod((v+2-x)//2 for v,x in zip(m,r))
                if r!=t:
                    return dim
                fixed = int(all((v//2)%2==x for v,x in zip(m,r)))
                return (dim+sign*fixed)//2
            ch = 2*(sum(r)%2)+int(sign<0)
            out[ch] += max(0, weight(dimensions[0])-weight(dimensions[1]))
    return tuple(out)


def characters(deg):
    top = tuple(abs(v+1)-1 for v in deg)
    out = [[] for _ in range(4)]
    for i in product(*(range(n+1) for n in top)):
        rev = tuple(x-y for x,y in zip(top,i))
        if i>rev:
            continue
        out[2*(sum(i)%2)].append((i,rev))
        if i!=rev:
            out[2*(sum(i)%2)+1].append((i,rev))
    return out


def blocks(k,P):
    """Sparse multiplication using each polynomial monomial on a projected source."""
    source = characters(tuple(a-2 for a in k))
    target = characters(k)
    steps = [(tuple(x if a>0 else -x for x,a in zip(e,k)),p) for e,p in P.items()]
    for code,(s,t) in enumerate(zip(source,target)):
        labels = {i:h for h,(i,_) in enumerate(t)}
        matrix = [[0]*len(s) for _ in t]
        for j,(i,rev) in enumerate(s):
            for a,sgn in ((i,1),(rev,(-1)**code)):
                for d,p in steps:
                    b = tuple(x+y for x,y in zip(a,d))
                    if b in labels:
                        matrix[labels[b]][j] += p*sgn
        yield matrix


def checksum(old,values):
    for x in values:
        old = (257*old + 500+x) % 1000000007
    return old


def central_control(f):
    """On the exceptional placement the square tensor has two swap-even nulls,
    one on each side. Check the flattening matrices used in the explanation."""
    pairs = list(product((0,2), repeat=2))
    for j in range(1,4):
        axes = (0,j)+tuple(sorted({1,2,3}-{j}))
        matrix = [[f[tuple((a+b)[axes.index(i)] for i in range(4))]
                   for b in pairs] for a in pairs]
        need(rank_Q(matrix)==(3 if j==1 else 4), "central flattening")
        if j==1:
            for rows in (matrix, list(zip(*matrix))):
                # The generator is even under reversing both bits.
                u = [r[0]+r[3] for r in rows]
                v = [r[1]+r[2] for r in rows]
                need(rank_Q([[a,b] for a,b in zip(u,v)])==1, "even null")


def reference():
    forms = list(witnesses())
    central_control(forms[0])
    for t,f in enumerate(forms):
        yield (0,t,*fixed(f))
        # At t=2 a nonzero full minor exists at 127 despite the 103 deficit.
        # For tests 0, 1 and 3 independently compute at 127 and compare
        # to the guest's 103 result, with no presumption of rank invariance.
        sig = extra_prime(f) if t==2 else jacobian(f)
        need(sig[-1]==(600,600,598,456)[t], "Jacobian rank")
        yield (1,t,103,*sig)
    alternate = jacobian(forms[2])
    need(alternate[-1]==600, "square Jacobian at 127")
    yield (1,2,127,*alternate)

    floors,variable,added = {},set(),set()
    summary = Counter()
    for i,k in enumerate(DEGREES,1):
        need(tuple(sorted(k))==k and sum(k)%2==0, "ordering or lift")
        need(prod(x+1 for x in k)-prod(x-1 for x in k)==12, "index")
        a,b = ambient(tuple(x-2 for x in k))
        c,d = ambient(k)
        need(a in (-1,2,3) and c in (-1,1,2), "wrong ambient grades")
        placements = sorted(set(permutations(k)))
        char = chr(64+i)
        pairs = []
        for s,t in zip(b,d):
            r = s if a==c==2 else 0
            h1 = (t if c==1 else 0)+(s if a==2 else 0)-r
            h2 = (t if c==2 else 0)+(s if a==3 else 0)-r
            need(h2==h1+3, "per-character index")
            pairs.extend((h1,h2))
        yield (2,i,*k,len(placements),a,c,*b,*d,*pairs)
        floors[char] = min(pairs[::2])
        if a!=c:
            tag = "always extra" if floors[char] else "always clean"
            need(all(p>0 for p in pairs[::2]) or not any(pairs[::2]), "mixed twist status")
            if floors[char]:
                added.add(char)
        else:
            tag = "variable"
        summary[tag,0] += 1
        summary[tag,1] += len(placements)
        summary[tag,2] += WEIGHTS[i-1]
        if a!=c:
            continue
        variable.add(char)
        lower = square_floor(k)
        need(min(lower)>0, "square obstruction")
        floors[char] = min(lower)
        for test,P in enumerate(forms[:3]):
            series, hashes = [[] for _ in range(4)], [0]*4
            for p in placements:
                for ch,M in enumerate(blocks(p,P)):
                    need((len(M),len(M[0]))==(d[ch],b[ch]), "projected dimensions")
                    r = rank_Q(M)
                    h = b[ch]-r
                    if test==1:
                        need(h==0, "all-placement injection")
                    elif test==2:
                        need(h==lower[ch], "sharp parity obstruction")
                    else:
                        # Extra central kernel iff signs split as --++ or ++--
                        # for rows 3,11,13, with one affected character on row 11.
                        split = (p[0]<0)==(p[1]<0)
                        exception = split and (i in (3,13) or (i==11 and ch==2))
                        need(h==lower[ch]+int(exception), "central jump")
                    series[ch].append(h)
                    flat = (x for col in zip(*M) for x in col)
                    hashes[ch] = checksum(checksum(checksum(hashes[ch],p),flat),[r])
            for ch,s in enumerate(series):
                yield (3,i,test,ch,len(s),min(s),max(s),sum(s),
                       len(s)*b[ch]-sum(s),hashes[ch])

    need(len(MARKS)==124 and all(len(v)==3 for v in MARKS), "case count")
    need(not any(c in added for c in "".join(MARKS)), "extra generic pairs in marks")
    summary_expected = {"always clean":(11,192,2268), "variable":(8,144,401),
                        "always extra":(3,36,40)}
    for tag,values in summary_expected.items():
        need(tuple(summary[tag,j] for j in range(3))==values, "class count")
    nvar = Counter(sum(c in variable for c in case) for case in MARKS)
    low = Counter(sum(floors[c] for c in case) for case in MARKS)
    need(nvar == {0:36,1:72,2:15,3:1}, "triple partition")
    need(low == {0:36,1:6,2:56,3:10,4:1,6:14,9:1}, "square floors")
    yield (4,*[nvar[x] for x in range(4)])
    for e,n in sorted(low.items()):
        yield (5,e,n)


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U4H ")]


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
    changes = [("U4H fail 0", "U4H fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalogue", type=Path,
                        help="directory with RootIndex.tsv and Obstructions.tsv")
    args = parser.parse_args()
    public = HERE.parent.parent / "catalogue"
    if args.catalogue:
        catalogue(args.catalogue)
    elif public.is_dir():
        catalogue(public)
    else:
        print("Standalone projection only. Use --catalogue DIR to check both source tables.")
    base = HERE/"logs"/APP
    meta = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    out = list(reference())
    count = sum(r[4] for r in out if r[0]==3)
    need(count == 1728 and len(out)==135, "completeness")
    rows = ["U4H "+" ".join(map(str,r)) for r in out]+["U4H fail 0"]
    check(meta,data,rows)
    n = mutations(meta,data,rows)
    print("Marked case counts by number of square obstructions 0,1,2,3",
          next(r[1:] for r in out if r[0]==4))
    print(f"PASS U4H | {len(out)} records | {count} rational ranks | {n} mutations rejected")


if __name__=="__main__":
    main()
