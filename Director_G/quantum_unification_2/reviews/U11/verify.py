"""U11. Matter parity, contact terms and representation checks. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from functools import cache
from math import comb, gcd
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U11_Parity"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "4a2b6d4ecfc9148d6c80e216d94336f25493e0bfb94bd2d2983a228d24169575",
    "source": "3f8c3456275c4c5bda050319e6b75a43a6e5861b55acb4d7b98d751bb704ad1e",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


TRIVIAL=(0,0,0,0,0)


def norm(p):
    return tuple(q-p[4] for q in p)


def partitions(k, width=5):
    if not k:
        yield ()
    else:
        for a in range(1, min(k,width)+1):
            for p in partitions(k-a,a):
                yield (a,)+p


def parity(perm):
    return (-1)**sum(perm[i]>perm[j] for j in range(len(perm)) for i in range(j))


@cache
def strip(lam,n):
    # Pieri. Interlacing of old and new row lengths.
    result=[]
    def go(row,left,prefix):
        if row==5:
            if not left:
                result.append(norm(prefix))
            return
        limit=left if row==0 else min(left,lam[row-1]-lam[row])
        for nadd in range(limit+1):
            go(row+1,left-nadd,prefix+(lam[row]+nadd,))
    go(0,n,())
    return result


def times_strip(a,n):
    result=Counter()
    for lam,k in a.items():
        for mu in strip(lam,n):
            result[mu]+=k
    return result


@cache
def times(lam,mu):
    # Jacobi-Trudi determinant expressed in one-row Schur functions.
    if sum(lam)<sum(mu):
        return times(mu,lam)
    length=sum(bool(i) for i in mu)
    result=Counter()
    for perm in permutations(range(length)):
        terms=[mu[i]-i+perm[i] for i in range(length)]
        if any(j<0 for j in terms):
            continue
        pieces=Counter({lam:parity(perm)})
        for n in sorted(terms,reverse=True):
            if n:
                pieces=times_strip(pieces,n)
        result.update(pieces)
    need(all(x>=0 for x in result.values()),"negative LR multiplicity")
    return +result


def multiply(a,b):
    out=Counter()
    for p,k in a.items():
        for q,j in b.items():
            for r,n in times(p,q).items():
                out[r]+=k*j*n
    return out


def sym_single(i,n):
    if i==1:
        # Sym^n(exterior^2(5)) has even column lengths.
        return Counter({(n-j,n-j,j,j,0):1 for j in range(n//2+1)})
    if i in (2,5):
        return Counter({(n,n,n,n,0):1})
    if i==3:
        return Counter({TRIVIAL:1})
    if i==4:
        return Counter({(n,0,0,0,0):1})
    # Cauchy applied to End(V). Subtract the scalar in End(V) = 1 + adj.
    out=Counter()
    for m,sign in ((n,1),(n-1,-1)):
        for part in partitions(m):
            lam=part+(0,)*(5-len(part))
            dual=norm(tuple(-v for v in reversed(lam)))
            for p,k in times(lam,dual).items():
                out[p]+=sign*k
    need(all(k>=0 for k in out.values()),"adjoint subtraction")
    return +out


@cache
def sym(i,n):
    out=Counter()
    if i<=3:
        for a in range(n+1):
            for b in range(n-a+1):
                out.update(multiply(multiply(sym_single(i,a),sym_single(i,b)),sym_single(i,n-a-b)))
    else:
        out=sym_single(i,n)
    check=0
    for lam,k in out.items():
        dim=F(1)
        for j in range(5):
            for l in range(j+1,5):
                dim*=F(lam[j]-lam[l]+l-j,l-j)
        check+=dim*k
    need(check==comb((0,30,15,3,5,5,24)[i]+n-1,n),"Weyl dimension")
    return out


def singlets():
    for n in range(5):
        for tags in combinations_with_replacement(range(1,7),n):
            out=Counter({TRIVIAL:1})
            for i,m in Counter(tags).items():
                out=multiply(out,sym(i,m))
            if out[TRIVIAL]:
                code=int("0"+"".join(map(str,tags)))
                yield code,sum(i<=3 for i in tags)%2,out[TRIVIAL]


def projected(i,j,k,sector):
    # Fixed F family. Expand epsilon(abcde) Ti(ab) Tj(cd) Tk(ef) F(f).
    rows=Counter()
    for p in permutations(range(5)):
        for f in range(5):
            if p[4]==f:
                continue
            factors=((i,p[0],p[1]),(j,p[2],p[3]),(k,p[4],f))
            q=sum((a<3)!=(b<3) for _,a,b in factors)
            if sector=="Q" and (q!=3 or f<3):
                continue
            if sector=="U" and (q!=0 or f>=3):
                continue
            sign=parity(p)*(-1)**sum(a>b for _,a,b in factors)
            key=(f,tuple(sorted((t,min(a,b),max(a,b)) for t,a,b in factors)))
            rows[key]+=sign
    return {key:x for key,x in rows.items() if x}


def rank(vectors):
    pivots={}
    for col in vectors:
        v={k:F(n) for k,n in col.items() if n}
        while v:
            p=min(v)
            if p not in pivots:
                pivots[p]={k:n/v[p] for k,n in v.items()}
                break
            c=v[p]
            for k,n in pivots[p].items():
                v[k]=v.get(k,0)-c*n
                if not v[k]:
                    del v[k]
    return len(pivots)


def contact(sector):
    indices=range(3)
    all_terms={p:projected(*p,sector) for p in product(indices,repeat=3)}
    for (i,j,k),r in all_terms.items():
        need(r==all_terms[j,i,k],"first pair")
        cycle=Counter(r)
        cycle.update(all_terms[j,k,i])
        cycle.update(all_terms[k,i,j])
        need(not any(cycle.values()),"cyclic identity")
    need(not all_terms[0,0,0] and bool(all_terms[0,0,1]), "alignment control")
    need(rank(all_terms.values())==8,"fixed-F rank")

    # Effects on pure TTTF from quadratic redefinitions of H and Hbar,
    # in bases with both nonsingular Yukawas equal to the identity.
    left=[]
    for k,l in product(indices,repeat=2):
        col=Counter()
        for i in indices:
            col.update({(l,x):n for x,n in all_terms[i,i,k].items()})
        left.append(col)
    right=[{(k,x):n for k in indices for x,n in all_terms[i,j,k].items()}
           for i,j in combinations_with_replacement(indices,2)]
    need((rank(left),rank(right),rank(left+right))==(9,6,14),"field coordinates")
    # The six C_{ii;k,k} with i!=k survive all diagonal sign choices.
    six=[{(k,x):n for x,n in all_terms[i,i,k].items()}
         for i,k in product(indices,repeat=2) if i!=k]
    need(rank(six)==6 and rank(left+right+six)==15,"six contacts modulo shifts")
    for signs in product((-1,1),repeat=3):
        need(all(signs[i]**2*signs[k]**2==1 for i,k in product(indices,repeat=2)),"signs")
    # Cycle witness in the basis U=diag(2,3,5), D=I.
    u=(2,3,5)
    def cycle(c):
        return sum(F(c.get((i,(i+1)%3),0)-c.get((i,(i-1)%3),0),u[i]) for i in indices)
    for a in indices:
        need(not cycle({(i,a):u[i] for i in indices if i!=a}),"column shift")
        need(not cycle({(a,k):1 for k in indices if k!=a}),"row shift")
    need(cycle({(0,1):2})==1,"unremovable coordinate")
    return rank(all_terms.values()),rank(left+right),rank(left+right+six)


def anomaly(n,t,f,nu,h,b):
    charges=[*t]*10+[*f]*5+list(nu)+[h,b]*5
    s1=sum(charges)
    s3=sum(a**3 for a in charges)
    mix=3*sum(t)+sum(f)+h+b
    return (s1,s3,mix), ((2*s1)%n,((n+1)*(n+2)*s3)%(6*n),mix%n)


def controls():
    q=(1,)*3
    need(anomaly(2,q,q,q,0,0)==((48,48,12),(0,0,0)),"matter parity")
    need(anomaly(2,(1,0,0),q,q,0,0)[1]==(0,0,0),"two changes")
    need(anomaly(2,(0,1,1),q,q,0,0)[1]==(0,0,1),"mixed adverse")
    need(anomaly(3,(0,0,0),(0,0,0),(1,0,0),0,0)[1][1]!=0,"pure cyclic adverse")
    t=(3,5,7)
    f=(-9,-7,1)
    nu=(15,15,15)
    h,b=-6,6
    n=30
    need(anomaly(n,t,f,nu,h,b)==((120,9720,30),(0,0,0)),"rank-one symmetry")
    need(all(j%2 for j in t+f+nu) and h%2==b%2==0 and (h+b)%n==0,"order two element")
    need(all((x+y)%n==0 for x,y in product(nu,repeat=2)),"Majorana")
    I=range(3)
    for a,c,g,want in ((t,t,h,{(0,0)}),(t,f,b,{(0,0)}),(f,nu,h,{(0,j) for j in I})):
        allowed={(i,j) for i,j in product(I,repeat=2) if (a[i]+c[j]+g)%n==0}
        need(allowed==want,"texture")
    quartic=[p for p in product(I,repeat=4) if not (sum(t[i] for i in p[:3])+f[p[3]])%n]
    need(quartic==[(0,0,0,0)],"vanishing TTTF")
    need(all((t[i]+f[j]+f[k]+nu[l])%n for i,j,k,l in product(I,repeat=4) if j!=k),
         "vanishing TFFN")
    print("For Q and U projections, fixed-F, shift and augmented ranks",
          contact("Q"),contact("U"))


def expected():
    totals=[[0,0] for _ in range(5)]
    result=["U11 tuples "+str(comb(82+4,4))]
    for code,p,m in singlets():
        result.append(f"U11 term {code} {p} {m}")
        totals[len(str(code)) if code else 0][p]+=m
    need(totals==[[1,0],[0,3],[8,3],[26,28],[125,116]],"inventory")
    result.extend(f"U11 degree {k} {v[0]} {v[1]}" for k,v in enumerate(totals))
    # The general scalar phase solution has t^10=theta^2=1.
    all_cases=sum(gcd(m,10)*gcd(m,2) for m in range(2,51))
    odd=sum((gcd(m,10)-gcd(m,5))*gcd(m,2) for m in range(2,51))
    return result+[f"U11 phases {all_cases} 0 {odd}","U11 fail 0"]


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
    need(s.count("starting Research (38336 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U11 ")]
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
    controls()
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
    print("PASS U11. Parity inventory, contact projections and symmetry controls.")


if __name__=="__main__":
    main()
