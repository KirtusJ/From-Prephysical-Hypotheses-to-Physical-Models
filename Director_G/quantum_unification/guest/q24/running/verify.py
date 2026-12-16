"""Q24.C. Exact one-loop supersymmetric running checks. Python 3.10+."""
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from math import lcm
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q24C_Running"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "10f1811fed099912d59c468ff93046402b908106278084b91d3c481d90f4e703",
    "source": "0847d6924611ceffc3250692af861eb02e5ba28166f45ae7d53b769c1ad5b6fa",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


N,M=11,10
dl,dr=N*(N-1)//2,M*(M-1)//2
ds=N*(N+1)//2-1
index_s=2*N-(N-2)
cas_s=F(dl*index_s,ds)
bL,bR=3*(N-2)-M-index_s,3*(M-2)-N-3*F(16,8)
# Independent group and projection calculations, all quantities rational.
X=F(4*ds,N)
S=2*M
C=2*(F(N-2,4)+1-F(2,N))
A=S+2*X
U=2*cas_s+2*(N-1)
V=2*(M-1)
al,ar=2*bL,2*bR
p=F(2*U,al)+F(2*V,ar)


def certificate():
    need((bL,bR,cas_s)==(4,7,11),"gauge or tensor normalization")
    need((X,S,A,C,U,V)==(F(260,11),20,F(740,11),F(135,22),42,18),
         "one-loop factors")
    # Free trace removal from the symmetric projector.
    for i,j in product(range(N),repeat=2):
        a=sum(2*((i==j)+(i==k and j==k))-F(4,N)*(i==k and j==k)
              for k in range(N))
        need(a==X*(i==j), "projector")
    need((F(2*U,al),F(2*V,ar),p)==(F(21,2),F(18,7),F(183,14)),"integrating factor")
    need(F(2*(N-1),al)+F(2*(M-1),ar)==F(53,14),"X mass")
    need(4*cas_s/al==F(11,2),"S mass")
    # Logarithmic derivative of h/(L+R), bounded independently of L/R.
    need(2*A/10-min(2*U-al,2*V-ar)==-F(94,11), "inward")
    # In the rho perturbation test require h,q<=L/4, 1<=L/R<=3.
    need(ar-al>0 and ar-3*al<0 and (A+C)/2-2*U+al==-F(1729,44)
         and 6*(S+C)/4-12*cas_s+al==-F(3731,44), "perturbed cone")
    # Saddle of the rescaled flow in (L,R/L,h/L).
    B=2*U-al+2*V*F(al,ar)
    r=B/(2*A)
    need(B==F(676,7) and r==F(1859,2590) and
         al*(p-1)/(2*A)==r, "critical direction")
    # Equal-rate exact integral at 1+k*t=d^14. d=2 is beyond the
    # supercritical pole, so use only the sign of the denominator.
    k=al*2590
    critical=k*(p-1)/(2*A)
    need(k==ar*1480 and critical==1859, "common rate")
    for d,h0 in product((F(1),F(101,100),F(2)),(1858,1859,1860)):
        I=(1-d**(-169))/(k*(p-1))
        denom=F(1,h0)-2*A*I
        if h0==1859:
            need(d**(-183)/denom==F(h0)/d**14,"critical orbit")
        elif h0<1859:
            need(0<d**(-183)/denom<critical/d**14, "subcritical orbit")
        if h0==1860 and d==2:
            need(denom<0, "missed pole")
    print("Gauge b",bL,bR,"Yukawa A",A,"rho term",C,"critical h/L",r)


def integers(tag,*args):
    need(all(int(t)==t for t in args), "nonintegral output")
    return "Q24C "+tag+" "+" ".join(map(str,map(int,args)))


def expected():
    norms=[2]*dl+[k*(k+1) for k in range(1,N)]
    D=lcm(*norms)
    need(D==27720 and len(norms)==ds, "basis")
    rows=[integers("S",dr*dr,16*dr),
          integers("G",0,dl,N-2,M,0,index_s,bL),
          integers("G",1,dr,M-2,N,6,0,bR)]
    for i in range(N):
        rows.append(integers("X",i,D*X,N*X,N-1,M-1))
    for i,norm in enumerate(norms):
        rows.append(integers("T",i,norm,2*cas_s*norm,S,C*D*D*norm,22*C))
    for h in (1858,1859,1860):
        L,R=2590,1480
        slope=2*(A*h-U*L-V*R)
        relative=slope+al*L
        need(slope<0 and relative==2*A*(h-1859),"negative initial slopes")
        rows.append(integers("F",L,R,h,11*slope,11*relative))
    return rows+["Q24C fail 0"]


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
    need(s.count("starting Research (172560 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q24C ")]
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
    print("Verified both invariant regions, critical ratio and gauge and Yukawa coefficients.")


if __name__=="__main__":
    main()
