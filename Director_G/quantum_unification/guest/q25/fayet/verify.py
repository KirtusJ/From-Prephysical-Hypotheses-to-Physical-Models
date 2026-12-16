"""Q25.C. Traceless FI obstruction and adjoint readback. Python 3.10+."""
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "Q25C_Fayet"
PINS = {
    "loader": "835c0c6ad6a1d65286ca1ec90ff4035637ae539d3cde1eace2b391c3b6e31d4b",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "5207a4c3c3befb65e3dfcb3b95560927b1a83ae8bee295736439f0804fef7ae4",
    "source": "c0ae277ada36badc0da780b64151f1c9b9b6354ee18cae83417d3e59adf3499f",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


V=((-2,0,1,1),(0,-1,0,1),(1,0,1,-2),(1,1,-2,0))
U=((-2,-2,2,2),(0,2,-1,-1),(1,-1,0,0),(1,1,-1,-1))
T=(24,24,24,24)
A=(-1,2,0,-1)
B=(0,1,-1,0)


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def add(u,v):
    return tuple(a+b for a,b in zip(u,v))


def scale(a,u):
    return tuple(a*b for b in u)


def mul(p,q):
    # H_i^2=0. Ambient integration after multiplying by 2 sum H_i.
    return tuple(2*sum(p[j]*q[k] for j in range(4) for k in range(4)
                       if len({i,j,k})==3) for i in range(4))


def c2(M):
    total=(0,0,0,0)
    for i,j in product(range(4),repeat=2):
        if i<j:
            total=add(total,mul(M[i],M[j]))
    return total


def project(q,M):
    return tuple(dot(q,col) for col in zip(*M))


def rank(M):
    rows=[list(map(F,row)) for row in M]
    k=0
    for j in range(len(rows[0])):
        r=next((r for r in range(k,len(rows)) if rows[r][j]),None)
        if r is None:
            continue
        rows[k],rows[r]=rows[r],rows[k]
        pivot=rows[k][j]
        rows[k]=[x/pivot for x in rows[k]]
        for i in range(k+1,len(rows)):
            rows[i]=list(add(rows[i],scale(-rows[i][j],rows[k])))
        k+=1
    return k


def certificate():
    K=V+U
    need(all(sum(row)==0 for row in K),"tree slopes")
    need(not any(map(sum,zip(*V))) and not any(map(sum,zip(*U))),"first Chern")
    need((c2(V),c2(U))==((8,16,8,8),(16,8,16,16)),"Chern pairs")
    need(add(c2(V),c2(U))==T,"Bianchi")
    d=add(c2(V),scale(F(-1,2),T))
    f=tuple(dot(v,d) for v in V)+tuple(-dot(v,d) for v in U)
    need(f==(0,-8,0,8,16,-16,8,-8),"projected corrections")
    aug=[(*v,t) for v,t in zip(K,f)]
    need((rank(V),rank(U),rank(K),rank(aug))==(3,2,3,4),"rank increase")
    need(sum(A)==sum(B)==0 and project(A,V)==(1,-3,1,1),"witness")
    need(not any(project(A+B,K)) and dot(A+B,f)==-48,"pure universal charge")
    # As a negative control, wrongly use the visible shift twice.
    wrong=tuple(dot(v,d) for v in K)
    need(not dot(A+B,wrong) and rank([(*v,t) for v,t in zip(K,wrong)])==3,
         "wrong-sign control")
    # Rational least squares. A residual perpendicular to every column
    # certifies a global minimum for unconstrained dual variables.
    h=scale(F(1,17),(10,112,34,0))
    error=add(tuple(dot(v,h) for v in K),f)
    need(not any(project(error,K)),"normal equations")
    need(dot(error,error)==F(7008,17),"best residual")
    need(rank([[0 if i==j else 8 for j in range(4)] for i in range(4)])==4,
         "local dual coordinates")
    print("Raw mixed residual per epsilon upstairs / downstairs",-48,-12)
    print("Minimum squared upstairs residual per epsilon squared",dot(error,error))


def emit(label,*values):
    return "Q25C "+label+" "+" ".join(map(str,values))


def expected():
    C=(c2(V),c2(U))
    rows=[emit("H",i,T[i],C[0][i],C[1][i]) for i in range(4)]
    choices=[q for q in product(range(-2,3),repeat=4) if sum(q)==0]
    table=[[],[]]
    kap=mul((3,4,5,6),(3,4,5,6))
    for j,q in enumerate(choices):
        for l,M in enumerate((V,U)):
            w=project(q,M)
            # Closed adjoint trace polynomial. Guest uses individual roots.
            tr2=60*dot(q,q)
            tr4=-72*dot(w,C[l])
            tree=dot(w,kap)
            loop=dot(w,C[l])-dot(w,T)//2
            rows.append(emit("P",l,j,*q,*w,tr2,tr4,tree,loop))
            table[l].append((w,tr4,tree,loop))
    total=nonzero=0
    for i,(p,x,t,l) in enumerate(table[0]):
        for j,(q,y,u,m) in enumerate(table[1]):
            if any(add(p,q)):
                continue
            total+=1
            nonzero+=int(l+m!=0)
            rows.append(emit("K",i,j,t+u,x+y,l+m))
            if choices[i]==A and choices[j]==B:
                need((t+u,x+y,l+m)==(0,3456,-48),"combined trace")
    need(tuple(map(len,table))==(85,85) and nonzero>0,"probe counts")
    rows.append(emit("N",240,len(choices),total,nonzero))
    print("Pairs canceling tree slope at every J / with nonzero correction",total,nonzero)
    return rows+["Q25C fail 0"]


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
    need(s.count("starting Research (38704 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("Q25C ")]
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
    print("Verified exact ranks, best residual and traceless generator obstruction.")


if __name__=="__main__":
    main()
