import hashlib
import json
import re
from itertools import combinations, permutations, product
from math import gcd, prod
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q26A_Hidden"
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


# The special tetraquadric and its reverse. x_1 is the first bit.
HALF = (5, 2, 4, 7, 4, 1, 2, 2)
P = HALF + HALF[::-1]
V = ((-2,0,1,1), (0,-1,0,1), (1,0,1,-2), (1,1,-2,0))
U = ((-2,-2,2,2), (0,2,-1,-1), (1,-1,0,0), (1,1,-1,-1))
I = range(4)


def det(mat):
    n = len(mat)
    return sum((-1)**sum(a>b for a,b in combinations(p,2)) *
               prod(row[j] for row,j in zip(mat,p)) for p in permutations(range(n)))


def cayley(a):
    # Expand Cayley's three-factor degree-four polynomial in binary pairs.
    ans = [0]*5
    def term(w, indices):
        for select in product((0,1),repeat=4):
            ans[sum(select)] += w*prod(a[i][j] for i,j in zip(indices,select))
    pairs = [(i,7-i) for i in I]
    for pair in pairs:
        term(1, pair*2)
    for u,v in combinations(pairs,2):
        term(-2,u+v)
    term(4,(0,3,5,6))
    term(4,(1,2,4,7))
    return ans


def quartic(x):
    q = cayley(list(zip(x[:8],x[8:])))
    a,b,c,d,e = q
    need(a and q==q[::-1], "reciprocal quartic")
    # Independent squarefreeness test, including the leading coefficient.
    dq = [j*q[j] for j in range(1,5)]
    syl = [[0]*j+p+[0]*(7-len(p)-j) for p in (q,dq) for j in range(8-len(p))]
    need(det(syl), "quartic resultant")
    return a,b,c,sum(q),a-b+c-d+e,b*b-4*a*(c-2*a)


def value(coeffs, point):
    return sum(c*prod(point[i][s>>i&1] for i in I) for s,c in enumerate(coeffs))


def geometry():
    # Quadrics x²+y², x²−y², 2xy have three distinct characters.
    basis = [t for t in product((0,1,2),repeat=4) if t[0]^t[1]^t[2]^t[3]==0]
    need(len(basis)==21, "invariant dimension")
    for omitted in product(range(3),repeat=4):
        need(any(all(t[i]!=omitted[i] for i in I) for t in basis), "basepoint")
    sets = [((1,0),(0,1)), ((1,1),(1,1)), ((1,-1),(1,-1))]
    # P is even in every input. Squaring identifies the two signs in each
    # non-axial fixed pair. Count all projective fixed points with multiplicity.
    values = [[value(P,pt) for pt in product(pair,repeat=4)] for pair in sets]
    need(sum(map(len,values))==48 and all(all(row) for row in values), "fixed zero")
    need(values[0]==[P[int(f'{s:04b}'[::-1],2)] for s in range(16)],"vertices")
    bad = tuple(range(1,9))
    need(value(bad+bad[::-1],[(1,-1)]*4)==0, "fixed-point negative control")
    yield [0,values[1][0],values[2][0],*P]
    for j,f in enumerate(product(range(3),repeat=4)):
        x = [c for s,c in enumerate(P)
             if all(t==2 or s>>(3-i)&1==t for i,t in enumerate(f))]
        k = f.count(2)
        if k==4:
            values = quartic(x)
        elif k==3:
            values = [cayley([(v,0) for v in x])[0]]
        elif k==2:
            values = [det([x[:2],x[2:]])]
        else:
            values = [prod(x)]
        need(all(values), "face test")
        yield [1,j,k,*values]


def rank(columns):
    # Sparse fraction-free elimination over Q.
    pivots = {}
    for col in columns:
        col = {i:v for i,v in col.items() if v}
        while col:
            i = min(col)
            if i not in pivots:
                pivots[i] = col
                break
            p = pivots[i]
            r = {j:p[i]*col.get(j,0)-col[i]*p.get(j,0) for j in col.keys() | p.keys()}
            g = gcd(*r.values()) or 1
            col = {j:y//g for j,y in r.items() if y}
    return len(pivots)


def lattice(k):
    def factor(v):
        return range(v+1) if v>=0 else range(-1,v,-1)
    points = [p[::-1] for p in product(*(factor(v) for v in reversed(k)))]
    q = sum(v<0 for v in k) if points else -1
    return q,points


def reynolds(k,points,q):
    # Apply the full four-element sum on Laurent monomials.
    columns = []
    for t in points:
        column = {}
        for flip,swap in product(range(2),repeat=2):
            v = tuple(i-j for i,j in zip(k,t)) if swap else t
            s = (-1 if (flip*sum(t)+swap*q)%2 else 1)
            column[v] = column.get(v,0)+s
        columns.append(column)
    return columns


def polynomial(test):
    if test:
        pairs = []
        for b in product(range(3),repeat=4):
            j = sum(x*3**i for i,x in enumerate(b))
            if j%2==0:
                h = min(j,80-j)
                pairs.append((b,1+(h**3+2*h)%13))
        return pairs
    return [(tuple(2*(i>>j&1) for j in I),c) for i,c in enumerate(P)]


def arrow(test,j,i):
    k = tuple(x-y for x,y in zip(U[i],U[j]))
    d = tuple(x-2 for x in k)
    p,a = lattice(d)
    q,b = lattice(k)
    P0,P1 = reynolds(d,a,p),reynolds(k,b,q)
    n,m = rank(P0),rank(P1)
    r=s=0
    if p==q!=-1:
        need(p==2,"unexpected maps")
        target = set(b)
        matrix = {}
        for x in a:
            col = {}
            for term,c in polynomial(test):
                y = tuple(l+h for l,h in zip(x,term))
                if y in target:
                    col[y]=c
            matrix[x]=col
        r = rank(matrix.values())
        projected = []
        for col in P0:
            new = {}
            for x,f in col.items():
                for y,h in matrix[x].items():
                    new[y] = new.get(y,0)+h*f
            projected.append(new)
        s = rank(projected)
    upper = len(a)*(p==2)+len(b)*(q==1)-r
    lower = n*(p==2)+m*(q==1)-s
    return [2,test,j+1,i+1,p,len(a),n,q,len(b),m,r,s,upper,lower]


def classes():
    # Laurent y-exponents on the first and second pairs of projective lines.
    dual = [1,-2,-2,1]
    entries = {(-1-2*i-u,-1-2*j-u):dual[i+2*j]
               for i,j,u in product(range(2),repeat=3)}
    forms = [{(-1,-1):1,(-4,-2):1},{(0,0):1,(0,2):1},{(0,0):1,(1,1):1}]
    for h,(j,i) in enumerate(((2,0),(0,1),(0,3))):
        k = tuple(x-y-2 for x,y in zip(U[i],U[j]))
        q,points = lattice(k)
        values = {a+b:v*w for a,v in forms[h].items()
                  for b,w in (entries if h else {(0,0):1}).items()}
        need(q==2 and set(values)<=set(points),"class degree")
        for point,c in values.items():
            swapped = tuple(x-y for x,y in zip(k,point))
            need(sum(point)%2==0 and values[swapped]==c,"invariant")
        yield [3,h,*(values.get(x,0) for x in points)]
    matrix = [[P[j+4*i] for i in I] for j in I]
    need(rank([dict(enumerate(row)) for row in matrix])==3,"flattening rank")
    for j,row in enumerate(matrix):
        need(sum(a*b for a,b in zip(row,dual))==0,"common annihilator")
        yield [4,j,*row,0,0,0,0]


def moments(n):
    eps = Fraction(1,n)
    scale = (4*n)**2
    k = [192+(8*eps if i!=1 else 0) for i in I]
    FI = ((0,-8,0,8),(16,-16,8,-8))
    hidden = [eps*c for c in FI[1]]
    flows = [hidden[2]*2,-hidden[1]*2,-hidden[3]*2]
    edges = [(2,0),(0,1),(0,3)]
    need(min(flows)>0,"interior positive solution")
    charges = [{a:-1,b:1} for a,b in edges]
    need(rank(charges)==3,"moment Jacobian")
    def asint(v):
        t = scale*v
        need(t==int(t),"scale")
        return int(t)
    out = [5,n,*map(asint,k)]
    for s,lines in enumerate((V,U)):
        for i,line in enumerate(lines):
            slope = sum(t*u for t,u in zip(k,line))
            loop = eps*FI[s][i]
            matter = s*sum(c.get(i,0)*f for c,f in zip(charges,flows))
            need(slope+loop+matter==0,"all moments")
            out += list(map(asint,(slope,loop,matter)))
    yield out
    for bits in range(1,15):
        subset = {i for i in I if bits>>i&1}
        if all(i not in subset or j in subset for i,j in edges):
            slope = sum(hidden[i] for i in subset)
            need(slope<0,"stability")
            yield [6,n,bits,asint(slope)]
    need(24*eps<16,"divisor exclusion")


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q26A ")]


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
    changes = [("Q26A fail 0", "Q26A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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


def references():
    blocks = list(geometry())
    rows = [arrow(t,j,i) for t in range(2) for j in I for i in I if j!=i]
    for t in range(2):
        active = {(r[2],r[3]):r[-1] for r in rows if r[1]==t and r[-1]}
        need(((1,4) in active)==(t==0),"incoming arrow")
        need((2,4) not in active and (3,4) not in active,"generic obstruction")
        if not t:
            need(all(x in active for x in ((3,1),(1,2),(1,4))),"tree")
    blocks.extend(rows)
    blocks.extend(classes())
    for n in (4,64,256):
        blocks.extend(moments(n))
    need(len(blocks)==128,"coverage")
    return blocks


def main():
    stem = HERE / "logs" / APP
    meta = json.loads(stem.with_suffix(".json").read_bytes())
    data = stem.with_suffix(".serial").read_bytes()
    rows = ["Q26A "+" ".join(map(str,r)) for r in references()]+["Q26A fail 0"]
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q26.A | 81 strata, 24 Koszul maps, three classes, three scales | {count} mutations rejected")


if __name__ == "__main__":
    main()
