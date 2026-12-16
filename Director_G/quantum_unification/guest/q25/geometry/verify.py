import hashlib
import json
import re
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q25A_Geometry"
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


# The first eight primes and their reverse, indexed by bits with x_1 first.
HALF = (2, 3, 5, 7, 11, 13, 17, 19)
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


def topology():
    # Künneth for RP∞ × RP∞ gives H1=(Z/2)^2, H2=Z/2.
    # Normalized bar ranks are 1,3,9,27 and d1=0. Hence d2 has
    # rank 3, d3 rank 6 with the following nonzero Smith factors.
    yield [2,2,1,2,2]
    yield [2,3,1,1,1,1,1,2]
    D = ((1,-1,0,0),(0,1,-1,0),(0,0,1,-1),(0,0,0,2))
    need(det(D)==2 and all(sum(r)%2==0 for r in D), "index")
    yield [2,4,1,1,1,2]
    # Pair against every even-sum class mod 4, without selecting generators.
    even = [k for k in product(I,repeat=4) if sum(k)%2==0]
    residues = [v for v in product(I,repeat=4)
                if all(sum(x*y for x,y in zip(k,v))%4==0 for k in even)]
    need(residues==[(0,)*4,(2,)*4], "pullback image")
    yield [3, *(sum(4**i*v[i] for i in I) for v in residues)]
    for b,E in enumerate((V,U,None)):
        if E is not None:
            need(not any(map(sum,E)) and not any(map(sum,zip(*E))),"slope or c1")
            # -sum k²/2 paired against each upstairs generator.
            c = [-sum(row[j]*row[k] for row in E for j,k in permutations(I,2)
                      if j!=i and k!=i) for i in I]
        else:
            c = [4*2*3]*4
        need(tuple(x%4 for x in c) in residues, "integrality")
        yield [4,b,*c,(c[0]-c[1])//4,(c[1]-c[2])//4,(c[2]-c[3])//4,c[3]//2]


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q25A ")]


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
    changes = [("Q25A fail 0", "Q25A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    blocks = [*geometry(),*topology()]
    need(len(blocks)==89,"coverage")
    need(all(x+y==z for x,y,z in zip(*(r[2:] for r in blocks[-3:]))), "Bianchi")
    rows = ["Q25A "+" ".join(map(str,r)) for r in blocks]+["Q25A fail 0"]
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q25.A | 81 strata, 48 fixed points, bar and descent lattices, c2 | {count} mutations rejected")


if __name__ == "__main__":
    main()
