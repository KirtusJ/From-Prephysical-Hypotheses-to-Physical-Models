"""Q23.C. One-loop tensor and inequality checks. Python 3.10+."""
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import factorial,prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q23C_Running"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "154100a5a7c197f8f048fcc934db4198b3fccff5bfeb31ba8d929892cece1d9d",
    "source": "b31df315ee70485fe12383273fd93ed8e8d467ef26ede3fbfcc178e4bcb54045",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


N,M=11,10


def quartics(n,m):
    # beta_u and beta_v, ordered u²,uv,v²,ux,uy,vx,vy,x²,xy,y².
    a,b=6*(n-1),6*(m-1)
    return ((8*(n*m+8),16*(n+m+1),24,-a,-b,0,0,F(3,8),F(3,2),F(3,8)),
            (0,96,8*(n+m+4),0,0,-a,-b,F(3*(n-2),8),-F(3,2),F(3*(m-2),8)))


def beta(n,m):
    # Squared couplings. The index of a chiral 16 is 16/8.
    f=3*F(16,8)
    return F(22*(n-2)-m,3), F(22*(m-2)-n-4*f,3)


def poly(a,u,v,x,y):
    return sum(c*z for c,z in zip(a,(u*u,u*v,v*v,u*x,u*y,v*x,v*y,x*x,x*y,y*y)))


def certificate():
    a,b=quartics(N,M)
    D,E=beta(N,M)
    need((D,E)==(F(188,3),47),"gauge coefficients")
    # The specialized rank-one polynomial.
    w=tuple(x+y for x,y in zip(a,b))
    need(w==(944,448,224,-60,-54,-60,-54,F(15,4),0,F(27,8)),"rank one")
    # B=(60x+54y)(x+y)-(D*x²+E*y²). For x,y >=0 bound B/z².
    need((D-F(188,7),-F(376,7),E-F(188,7))==
         tuple(F(47,21)*i for i in (16,-24,9)), "gauge square")
    need(60-F(188,7)<34, "ratio upper bound")
    need(min(60-D+F(8,3),114+F(16,3),54-E+F(8,3))>=0,"ratio lower bound")
    need((w[7]-F(135,76),-F(270,76),w[9]-F(135,76))==
         tuple(F(3,152)*i for i in (100,-180,81)),"vector square")
    need(224-200==24 and 2*200*F(17,200)==34 and
         F(135,76)-F(1,4)-200*F(17,200)**2==F(309,3800),"remainder")
    # Drop the vector loop or erroneously freeze the denominator.
    data=(0,F(1,8),1,1)
    frozen=poly(w,*data)
    full=frozen+(D+E)/16
    deleted=full-w[7]-w[9]
    need((full,deleted,frozen)==(F(155,48),-F(187,48),-F(29,8)), "adverse controls")
    print("Projected derivatives, intact / vector term deleted / frozen denominator",
          full,deleted,frozen)
    # Equal ranks, x=y=g_lit²/2, t'Hooft variables of B.19.
    for n in (4,10,11,32):
        u,v=quartics(n,n)
        for f,h,L in product((0,1),repeat=3):
            args=(F(f,n*n),F(h,n),F(L,2*n),F(L,2*n))
            fu=((8+F(64,n*n))*f*f+(32+F(16,n))*f*h+24*h*h+
                (F(6,n)-6)*f*L+F(9,16)*L*L)
            hv=(F(96,n*n)*f*h+(16+F(32,n))*h*h+
                (F(6,n)-6)*h*L+(F(3,16)-F(3,4*n))*L*L)
            need(n*n*poly(u,*args)==fu and n*poly(v,*args)==hv,"equal-rank control")


def monomials():
    # Count terms of the two invariants directly from their trace sums.
    U=Counter(tuple(sorted((i,i,j,j))) for i,j in product(range(N*M),repeat=2))
    V=Counter(tuple(sorted((M*i+a,M*i+b,M*j+b,M*j+a)))
              for i,j,a,b in product(range(N),range(N),range(M),range(M)))
    return U,V


def canonical(values):
    # Relabel distinct coordinates in first-occurrence order.
    tags=dict.fromkeys(values)
    labels=dict(zip(tags,range(len(tags))))
    return tuple(labels[v] for v in values)


def expected():
    left,right=beta(N,M)
    gen=M*(M-1)//2
    rows=[f"Q23C S {gen*gen} {gen*16}",
          f"Q23C G 0 {N*(N-1)//2} {N-2} {M} 0 {3*left}",
          f"Q23C G 1 {gen} {M-2} {N} 6 {3*right}"]
    a,b=quartics(N,M)
    U,V=monomials()
    patterns=sorted({canonical(t) for t in product(range(4),repeat=4)})
    need(len(patterns)==15,"equality patterns")
    probes=set()
    for r,s in product(patterns,repeat=2):
        legs=tuple(i*M+j for i,j in zip(r,s))
        key=tuple(sorted(legs))
        factor=prod(factorial(i) for i in Counter(key).values())
        u,v=U[key]*factor,V[key]*factor
        probes.add((u,v))
        coef=tuple(4*(u*x+v*y) for x,y in zip(a,b))
        need(all(int(t)==t for t in coef),"nonintegral coefficient")
        rows.append("Q23C B "+" ".join(map(str,(*legs,u,v,*coef))))
    need((8,0) in probes and (0,4) in probes and (24,24) in probes,
         "independently separated tensor coefficients")
    return rows+["Q23C fail 0"]


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (53288 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q23C ")]
    need(payload == meta["payload"], "metadata disagreement")
    return payload


def compare(rows, want):
    need(len(rows) == len(want), "row count")
    for i,(actual, expected_row) in enumerate(zip(rows,want)):
        need(actual == expected_row, ("guest mismatch", i, actual, expected_row))


def mutations(rows):
    yield rows[:-1]
    yield rows+[rows[0]]
    yield rows[::-1]
    for i,row in enumerate(rows):
        for j,token in enumerate(row.split()):
            if token.lstrip("-").isdigit():
                fields = row.split()
                fields[j] = str(int(token)+1)
                yield rows[:i]+[" ".join(fields)]+rows[i+1:]


def main():
    certificate()
    want = expected()
    rows = read_guest()
    compare(rows,want)
    rejected = 0
    for seq in mutations(rows):
        try:
            compare(seq,want)
        except ValueError:
            rejected += 1
            continue
        raise ValueError("mutation accepted")
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} mutations.")
    print("Verified the rational bounds, gauge inputs and all component patterns.")


if __name__=="__main__":
    main()
