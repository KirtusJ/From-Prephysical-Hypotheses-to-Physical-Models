import hashlib
import json
import re
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = "U4B_Joint"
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



def h0(a,b,ch,fix):
    # Averaged trace via Sym powers. Sign and swap have trace zero on odd powers.
    if min(a,b)<0:
        return 0
    dim=(a+1)*(b+1)
    if not fix:
        return dim
    even=(a%2==0 and b%2==0)
    s,t=(-1)**(ch//2),(-1)**(ch%2)
    n=dim+even*(s+t+s*t*(-1)**((a+b)//2))
    need(n%4==0,"character projection")
    return n//4


def presentation():
    # The graph ideal restricts to 4X^4-dX^2+4, ell reduces to (d-k)X^3.
    A=[(2,0,0),(0,0,2),(-1,-1,0)]
    for d,k,fix in product((17,24),(0,17),(0,1)):
        target=sum(h0(a+2,b+2,c^2,fix) for a,b,c in A)
        domain=1+sum(h0(a-m,b-n,c^r,fix)
                     for a,b,c in A for m,n,r in A)
        need((d*d-64)%311!=0,"distinct orbit")
        rk=domain-1-int(d==k)
        yield (0,d,k,fix,target,domain,rk,target-rk,rk+1)
    # Section representation Sym^2 plus chi with Serre-dual chi twist.
    for c in range(4):
        count=sum(h0(a,b,t^c,1) for a,b,t in A)
        entries=[16*int(i==j and c==2) for i in (1,3) for j in range(4)]
        yield (1,c,count,*entries,count if c==2 else 0)
    yield (2,(81+1)//2,1,(81+1+1+1)//4,(81+1+1+1)//4-1)


def reduce_rows(A,n):
    A=[list(map(F,row)) for row in A]
    r=0
    for j in range(n):
        i=next((k for k in range(r,len(A)) if A[k][j]),None)
        if i is None:
            continue
        A[i],A[r]=A[r],A[i]
        A[r]=[x/A[r][j] for x in A[r]]
        for k in range(len(A)):
            if k!=r:
                A[k]=[x-A[k][j]*y for x,y in zip(A[k],A[r])]
        r+=1
    return r,A


def fp(a):
    v=F(a)
    return v.numerator*pow(v.denominator,-1,311)%311


def value(p,x):
    return sum((x**i)*a for i,a in enumerate(p))


def add(p,q):
    return tuple(a+b for a,b in zip(p,q))


def scale(p,k):
    return tuple(a*k for a in p)


def quartic(R):
    def mul(x,y):
        z=[F(0)]*7
        for i,j in product(range(4),repeat=2):
            z[i+j]+=F(x[i])*y[j]
        for k in range(6,3,-1):
            d=z[k]/R[4]
            for i in range(5):
                z[k-4+i]-=R[i]*d
        return tuple(z[:4])
    def inv(x):
        cols=[mul(x,u) for u in BASE]
        rank,rows=reduce_rows([(*row,int(i==0)) for i,row in enumerate(zip(*cols))],4)
        need(rank==4,"nonunit")
        res=tuple(row[-1] for row in rows)
        need(mul(x,res)==BASE[0],"inverse")
        return res
    def norm(x):
        rows=list(zip(*(mul(x,u) for u in BASE)))
        def det(rows):
            if not rows:
                return 1
            return sum((-1)**j*a*det([r[:j]+r[j+1:] for r in rows[1:]])
                       for j,a in enumerate(rows[0]))
        return det(rows)
    def L(p):
        return F(p[3])/R[4]
    return mul,inv,L,norm


BASE=[tuple(int(i==j) for i in range(4)) for j in range(4)]


def fibre(step):
    if step>=0:
        A=(53,-2*step,100,0)
        G=(2*step,0,8*step,0)
        K=(100,-8*step,98,0)
        R=(53,-4*step,200,-16*step,98)
    else:
        A,G,K,R=(-1,-1,-1,0),(1,0,0,0),(1,1,1,0),(-1,-2,0,1,1)
    # Double-cover branch polynomial of the (2,2) fibre.
    disc=[0]*5
    for i,j in product(range(3),repeat=2):
        disc[i+j]+=G[i]*G[j]-4*A[i]*K[j]
    need(disc[4]!=0,"branch polynomial degree")
    u,w=list(map(F,disc)),[F(i*disc[i]) for i in range(1,5)]
    while w:
        while len(u)>=len(w):
            delta=u[-1]/w[-1]
            for i,b in enumerate(reversed(w)):
                u[-1-i]-=delta*b
            while u and not u[-1]:
                u.pop()
        u,w=w,u
    need(len(u)==1,"smooth double cover")
    mul,inv,L,norm=quartic(R)
    one,z,z2,z3=BASE
    y=add(z,scale(mul(G,inv(K)),-1))
    need(not any(add(add(A,mul(y,G)),mul(mul(y,y),K))),"companion")
    need(fp(norm(add(G,scale(mul(y,K),2))))!=0,"simple fibre chart")
    need(L(z3)!=0 and L(mul(z,K))==1,"failed lift and transverse mass")
    derivative=[i*R[i] for i in range(1,5)]
    pts=[]
    for t in range(311):
        if value(R,t)%311==0:
            pts.extend([t,fp(value(y,t)),pow(value(derivative,t),-1,311)])
    need(len(pts)==12,"split simple roots")
    yield (3,step,*pts)
    xi=(2,-2,F(1,2),F(-1,2))
    def basis(i):
        r=(one,z,add(z3,scale(z2,F(R[3],R[4])-xi[i])))
        need(all(L(mul(p,add(z,scale(one,xi[i]))))==0 for p in r),"kernel basis")
        return r
    controls=[(0,0),(1,0),(0,1),(1,1)]
    controls += [(1,-1)] if step<0 else [(98,53),(98,-53)]
    for u,v in controls:
        h=add(add(one,scale(z,u)),scale(inv(z),v))
        hi=inv(h)
        lift=L(mul(z,h))
        need(not lift and fp(norm(h))!=0,"admissible unit")
        moments=[L(mul(p,mul(K,hi))) for p in (one,z,y,mul(z,y))]
        need((not any(moments))==(step<0 and u==v==1),"exceptional fibre")
        ranks=[]
        for code,i in product((3,2),range(2)):
            j=code^i
            gram=[[L(mul(mul(r,c),hi)) for c in basis(j)] for r in basis(i)]
            rank=reduce_rows(gram,3)[0]
            delta=F(u,R[4])-xi[i]*xi[j]*F(v,R[0])
            need(rank==2+bool(delta) and bool(fp(delta))==bool(delta),"rank drop")
            ranks.append(rank)
        yield (4,step,u,v,fp(norm(h)),fp(lift),*map(fp,moments),*ranks)


def payload(data):
    return [s for s in data.decode(errors="replace").splitlines() if s.startswith("U4B ")]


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
    changes = [("U4B fail 0", "U4B fail 1"), ("DONE: exit 0", "DONE: exit 1"),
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
    base = HERE/"logs"/APP
    meta = json.loads(base.with_suffix(".json").read_bytes())
    data = base.with_suffix(".serial").read_bytes()
    out = [*presentation(),*fibre(0),*fibre(8),*fibre(-1)]
    need(len(out)==33,"coverage")
    rows = ["U4B "+" ".join(map(str,r)) for r in out]+["U4B fail 0"]
    check(meta,data,rows)
    count = mutations(meta,data,rows)
    print(f"PASS U4B | {len(out)} records | 17 quartic probes | 68 ranks | {count} mutations rejected")


if __name__ == "__main__":
    main()
