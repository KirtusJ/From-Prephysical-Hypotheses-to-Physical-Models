"""Q24.A. Exact analytic mass factors versus projected component matrices."""
import hashlib
import json
import re
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "Q24A_Vacuum"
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


PRIMES = (500000003,500000009,500000041,500000057,500000069,500000071,500000077,500000089)
CASES = [(11,1,2,1,1),(11,2,4,3,4),(22,1,2,4,3),(22,4,2,2,5),(44,3,3,4,1)]


def multiply(*polys):
    out = [1]
    for p in polys:
        nxt = [0]*(len(out)+len(p)-1)
        for i,x in enumerate(out):
            for j,y in enumerate(p):
                nxt[i+j] += x*y
        out = nxt
    return out


def action_rank(indices, fields):
    # Columns of twice the compact Spin(10) action on even Fock states.
    def gamma(i,n):
        bit = 1<<(i//2)
        p = 2*(n & (bit-1)).bit_count()
        if i%2:
            p += 3 if n&bit else 1
        return n^bit, p%4

    rows = []
    for i,j in indices:
        row = [0]*(64*len(fields))
        for f,psi in enumerate(fields):
            for n,value in psi.items():
                b,p = gamma(j,n)
                c,q = gamma(i,b)
                phase = (p+q)%4
                row[64*f+2*c+phase%2] += value*(-1 if phase>=2 else 1)
        rows.append(row)
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank,len(rows)) if rows[i][col]),None)
        if pivot is None:
            continue
        rows[rank],rows[pivot] = rows[pivot],rows[rank]
        h = rows[rank]
        for i in range(rank+1,len(rows)):
            if rows[i][col]:
                row = rows[i]
                rows[i] = [h[col]*x-row[col]*y for x,y in zip(row,h)]
                d = gcd(*rows[i]) or 1
                rows[i] = [x//d for x in rows[i]]
        rank += 1
    return rank


def spin_tests():
    z = [{0:5,27:3},{3:4,29:4},{5:3,30:5}]
    need(all(n.bit_count()%2==0 for f in z for n in f), "half-spin")
    for i in range(5):
        moment = sum(c*c*(1-2*((n>>i)&1)) for f in z for n,c in f.items())
        need(moment==0, "Cartan")
    for psi in z:
        for n,b in combinations(psi,2):
            need((n^b).bit_count()!=2, "root moment")
    pairs = list(combinations(range(10),2))
    four = [(i,j) for i,j in pairs if i>=6]
    mixed = [(i,j) for i,j in pairs if i<6<=j]
    basis = [{n:1} for n in (0,3,5,6,24,27,29,30)]
    need(action_rank(four,basis)==action_rank(four,z)==3, "Spin(4) image")
    need(action_rank(mixed,z)==24 and action_rank(pairs,z)==42, "normal slice")
    for m in range(1,6):
        axes = {6,*range(m-1)}
        part = [(i,j) for i,j in pairs if (i in axes)==(j in axes)]
        need(action_rank(part,z)==len(part), "residual action")
        need(48-len(part)==[12,19,24,27,28][m-1],"branch dimension")


def rank_cases():
    def so(n):
        return n*(n-1)//2
    for r in range(11):
        broken = 100-so(r)-so(11-r)-so(10-r)
        tangent = so(r)+r*(10-r)+r*(11-r)
        need(tangent==broken, "orbit dimension")
        # c=11-r, mS=22, y=2, v=11. Tr S^2 from diagonal entries.
        trss = r*(11-r)**2+(11-r)*r*r
        yield (0,r,121*r,11*trss,175-broken,broken,175+broken)


def full_cases():
    need(len(set(PRIMES))==8 and all(500000000<p<501000000 for p in PRIMES), "prime list")
    for p in PRIMES:
        need(all(p%d for d in range(2,isqrt(p)+1)), "composite")
    need(prod(PRIMES)>2*(1024**21), "insufficient reconstruction range")
    order = set()
    for i,(v,c,y,l,r) in enumerate(CASES):
        mx,ms=2*y*c,y*v*v//(11*c)
        need(y*v*v == 11*c*ms and ms%22 == v%11 == 0, "vacuum")
        vec45=4*v*v*(l*l+r*r)
        vec10=2*l*l*(v*v+242*c*c)
        order.add((vec45>vec10)-(vec45<vec10))
        # Descending monomials. Trace and skew extension modes are zeros.
        p54=[1,-ms,-22*mx*ms]
        p1=[1,-ms,-2*mx*ms]
        p4=multiply([1,0],[1,-(ms+11*mx)],[1,0,-vec10])
        p6=multiply([1,0,0],[1,0,-vec45],p54)
        p21=multiply([1,0],p1,*([p54]*9))
        coeffs=p4[1:]+p6[1:]+p21[1:]
        need(len(coeffs)==31 and max(map(abs,coeffs))<1024**21, "coefficient size")
        need(10*4+45*6+21==331 and 10+45*2+1==56+45, "extended slots")
        # Absolute row sums for the integer matrix with opposite blocks J, 2J^t.
        large=max(40*y*v//11, 2*y*v+v*(l+r), 11*mx+2*y*v+l*v,
                  (20*ms+38*y*v)//11, ms+2*y*v, ms+y*v+11*l*c,
                  4*v*l, 4*v*r, 2*l*(v+22*c))
        need(large < 1024, "row norm")
        yield (1,i,v,c,y,l,r,10,45,1,large,l*v,-r*v,-l*v,11*l*c)
        for p in PRIMES:
            yield (2,i,p,*(x%p for x in coeffs))
    need(order=={-1,0,1}, "mass order controls")


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("Q24A ")]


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
    changes = [("Q24A fail 0", "Q24A fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    spin_tests()
    blocks = [*rank_cases(),*full_cases()]
    need(len(blocks)==56,"coverage")
    rows = ["Q24A "+" ".join(map(str,r)) for r in blocks]+["Q24A fail 0"]
    check(meta, data, rows)
    count = mutations(meta, data, rows)
    print(f"PASS Q24.A | 11 ranks, 5 full mass matrices, spin ray | {count} mutations rejected")


if __name__ == "__main__":
    main()
