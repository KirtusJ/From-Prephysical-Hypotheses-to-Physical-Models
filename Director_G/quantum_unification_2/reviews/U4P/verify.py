import hashlib
import json
import re
from math import prod
from itertools import product, permutations
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U4P_Pairing"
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


def det(matrix):
    n=len(matrix)
    need(all(len(row)==n for row in matrix),"determinant")
    def term(p):
        inv=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        return (-1)**inv*prod(matrix[i][j] for i,j in enumerate(p))
    return sum(term(p) for p in permutations(range(n)))


def reference():
    degrees=[(1,0,0,-3),(0,-1,2,1),(0,0,-1,1),(1,-1,-3,3),
             (-1,0,3,0),(-1,2,-1,-2)]
    need(all(sum(c)==0 for c in zip(*degrees)),"trivial determinant")
    rows=degrees[:4]+[tuple(-v for v in d) for d in degrees[4:]]
    rows.extend(tuple(i-j for i,j in zip(d,degrees[0])) for d in degrees[4:])
    expected=[(1,0),(0,0),(0,0),(0,0),(1,0),(3,0),(4,3),(0,0)]
    for j,k in enumerate(rows):
        need(not sum(k)%2,"descent")
        for shift in (0,1):
            q,n,*mult=ambient([i-2*shift for i in k])
            m=expected[j][shift]
            need(q==(shift+1 if m else -1) and mult==[m]*4,"ambient groups")
            yield 0,j,shift,q,n,*mult

    # Analytic formula for the four compatible rows. The guest contracts
    # all monomials directly, including incompatible character products.
    for rho in range(4):
        M=[]
        upstairs=[[0]*4 for _ in range(4)]
        for chi in range(4):
            a,b=divmod(chi,2)
            theta=chi^rho
            row=[-2*a,-2*(1-a),2*(-1)**(b+a*(rho%2))]
            M.append(row)
            value=row[0]+row[1]
            upstairs[chi][theta]=value
            need(Fraction(value,4)==Fraction(-1,2),"quotient trace")
            yield 1,rho,chi,theta,*row,value
        need(abs(det(upstairs))==16,"upstairs mass rank")
        minors=[det(M[:j]+M[j+1:]) for j in range(4)]
        need(all(abs(x)==16 for x in minors),"joint rank")
        yield 2,rho,sum(x!=0 for r in M for x in r),*minors

    # For each independent pair of twists there are three free twists
    # among the other four. Their last character is determined.
    yield 3,4**5,*([4**3]*16)


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U4P ")]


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
    changes = [("U4P fail 0", "U4P fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    need(len(out)==37,"row count")
    rows=["U4P "+" ".join(map(str,r)) for r in out]+["U4P fail 0"]
    check(meta,data,rows)
    n=mutations(meta,data,rows)
    print("Compatible pairs 16, joint rank 3 per singlet character, witness trace -1/2")
    print(f"PASS U4P | {len(out)} numeric records | {n} mutations rejected")


if __name__=="__main__":
    main()
