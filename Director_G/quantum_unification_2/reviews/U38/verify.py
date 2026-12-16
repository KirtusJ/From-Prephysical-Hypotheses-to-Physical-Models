"""U38. Centralizer and pushforward tests for nearby visible B deformations. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter
from math import prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U38_Slice"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "f590123ca990eeaa7e351fddfc21efa20b0dbb01df10fc665ed9d34b7b07bc6f",
    "source": "5760d7c9516a89aa32f5da24a71eb5c342d44eee7ffe18a0317cc6e0d44e20b4",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


def rank(H):
    M=[[F(v) for v in row] for row in H]
    r=0
    for j in range(len(H[0])):
        k=next((i for i in range(r,len(M)) if M[i][j]),None)
        if k is None:
            continue
        M[r],M[k]=M[k],M[r]
        for i in range(r+1,len(M)):
            if M[i][j]:
                z=M[i][j]/M[r][j]
                M[i]=[x-z*y for x,y in zip(M[i],M[r])]
        r+=1
    return r


V=[[-1,-1,0,2],[-1,-1,2,0],[0,1,-1,0],[0,1,0,-1],[2,0,-1,-1]]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def neg(x):
    return tuple(-a for a in x)


def roots8():
    # Doubled coordinates.
    r=set()
    for i,j in combinations(range(8),2):
        for s,t in product((2,-2),repeat=2):
            r.add(tuple(s if x==i else t if x==j else 0 for x in range(8)))
    for n in range(0,9,2):
        for I in combinations(range(8),n):
            r.add(tuple(-1 if i in I else 1 for i in range(8)))
    need(len(r)==240 and {dot(x,x) for x in r}=={8},'roots')
    return r


R=roots8()
a=(1,1,1,1,1,-1,-1,1)
b=(0,0,0,0,0,0,2,-2)
c=(0,0,0,0,0,0,2,2)
Y=(-1,-1,-1,-1,-1,-5,0,0)


def dynkin(r,base):
    z=tuple(dot(r,t) for t in base)
    need(all(i%4==0 for i in z),'Dynkin')
    return tuple(i//4 for i in z)


def ambient(d,j,parity):
    if -1 in d or sum(t<0 for t in d)!=j:
        return 0
    sizes=[abs(t+1) for t in d]
    count=0
    for u in product(*(range(n) for n in sizes)):
        if (j+sum(u))%2:
            continue
        v=tuple(n-i-1 for i,n in zip(u,sizes))
        if u<v or (u==v and (j+parity)%2==0):
            count+=1
    return count


def shift(d):
    return tuple(i-2 for i in d)


def h1(d,p):
    s=shift(d)
    need(not ambient(s,1,p),'lower term')
    if sorted(d)==[-2,-2,2,2]:
        need(d[0]==d[1],'P rank hypothesis')
        return p
    need(not ambient(s,2,p) or not ambient(d,2,p),'no unspecified ranks')
    return ambient(d,1,p)+ambient(s,2,p)




Q6=add(Y,tuple(i*3//2 for i in c))
def qm(x): return dot(x,Q6)//2
def deg(r): return tuple(dot(col,r)//2 for col in zip(*V))
def chiR(r):return dynkin(r,(c,))[0]%2
def dim(r):return h1(deg(r),chiR(r))
A={r for r in R if dynkin(r,(a,b))==(0,0)}
B={r for r in R if dynkin(r,(a,b))==(1,0)}
h=(1,1,-1,-1,-1,-1,-1,-1)
A1=(-2,0,0,2,0,0,0,0)
B1=(0,-2,2,0,0,0,0,0)
C=(0,0,2,0,-2,0,0,0)
D=(0,0,0,2,-2,0,0,0)
g=(-1,-1,-1,-1,2,-2,0,0)
def reach(v,S):
    seen={v}
    while set2:={add(t,r)for t in seen for r in S if add(t,r) in B}-seen:
        seen|=set2
    return seen
def close(S):
    seen=set(S)
    while set2:={add(t,r)for t,r in combinations(seen,2) if add(t,r) in R}-seen:
        seen|=set2
    return seen

X=neg(add(h,A1));Y1=neg(add(h,B1));Z=add(X,neg(B1))
S=[A1,B1,C,D,h,neg(h),X,Y1,Z]

M={r for r in A if dynkin(r,(c,))==(0,)}
T={r for r in A if not qm(r)}
U={r for r in B if qm(r)==4}
W={r for r in B if qm(r)==-2}


def grade(r):
    return dot(g,r)//2


def roots():
    need({r for r in R if not any(deg(r)) and not chiR(r)}==
         {x for y in (a,b,add(a,b),c) for x in (y,neg(y))},'parallel')
    need(all(sum(deg(r))==0 for r in R),'wall')
    e=[tuple(2*(j==i)*(1 if i<5 else -1)for j in range(8))for i in range(6)]
    need({add(i,neg(j))for i,j in permutations(e,2)}==M,'six lines')
    extra=[add(e[5],neg(e[i]))for i in (0,1,4)]
    need({r:dim(r)for r in M if dim(r)}==dict(zip(S[:4]+extra,[3,3]+[1]*5)),'sixth')
    need({r:dim(r)for r in T if dim(r)}==dict(zip(S,[3,3]+[1]*7)),'neutral')
    need(Counter(grade(r)for r in T)=={0:24,3:8,-3:8},'D5')
    need(rank(S[:5])==5 and rank(S)==5,'Cartan')
    need(len(B)==27 and len(U)==10 and len(W)==16,'color')
    need(all((qm(r)==4 or qm(r)==-2) for r in B if dim(r)+dim(neg(r))),'charges')
    need(all(dim(r)==dim(neg(r))==0 for r in B if not any(deg(r))),'flat')
    return [len(R),sum(dim(r) for r in R),sum(h1(deg(r),0)for r in R),
            sum(not any(deg(r))and not chiR(r)for r in R),sum(not any(deg(r))for r in R),
            len(M),sum(dim(r) for r in M),len(T),sum(dim(r)for r in T),
            sum(h1(deg(r),0)for r in T),len(B),len(U),len(W)]


def coupling():
    branch=close(S[:6])
    need(branch==set(S[:6]+[neg(X),neg(Y1),neg(Z)]),'branch')
    need({r for r in branch if dim(neg(r))}=={h,neg(h),neg(X),neg(Y1),neg(Z)},'F terms')
    need(all(add(i,j)not in R for i in [C,D] for j in branch),'central C, D')
    need(min(grade(r)for r in U)==-2 and max(grade(r) for r in U)==4,'up grades')
    for k,idx in [(-2,0),(4,1)]:
        part=[r for r in U if grade(r)==k]
        need(len(part)==1 and dim((part[0],neg(part[0]))[idx])==1,'up extremes')
    out=[len(close(S)),len(branch)]
    for rs in [U,W]:
        src={r for r in rs if dim(r)}
        dst={r for r in rs if dim(neg(r))}
        need(len(src)==len(dst)==3 and not src&dst,'colored groups')
        out+= [sum(len(reach(r,L)&dst)for r in src)
               for L in (S,S[:6],(h,neg(h)))]
        links={(r,i,add(r,i))for r in src for i in S[:6] if add(r,i) in dst}
        need(all(i==(h if rs is U else neg(h))for r,i,t in links),'direct Higgs')
        need(len({r for r,i,t in links})==len(links)==len({t for r,i,t in links}),'matching')
    need(out==[20,9,2,2,2,9,1,1],'paths')
    return out


def factor():
    # F and its reordered dual from the -3 neutral roots.
    L=close({r for r in S if grade(r)==0})
    N={r for r in T if grade(r)==-3}
    P={r for r in W if grade(r)==1}
    I={r for r in W if grade(r)==-2}
    F1=[D,add(D,Z),add(D,X),add(D,neg(A1))]
    F2=[C,add(C,Z),add(C,Y1),add(C,neg(B1))]
    need(len(L)==12 and L|N==close(S) and N==set(F1+F2),'Levi and radical')
    need(len(N)==len(P)==len(I)==8,'down grades')
    Q=[]
    m=neg(V[4])
    for i,f in enumerate((F1,F2)):
        degree=[V[3-i],neg(V[2+i]),neg(V[1-i]),V[i]]
        q=neg(add(degree[0],degree[3]))
        r=next(x for x in P if deg(x)==neg(V[i]))
        pairs=[add(r,add(x,neg(f[0])))for x in f]
        need(set(pairs)<=P,'Q')
        Q.append(pairs)
        for family,d,s in [(f,m,0),(pairs,q,1)]:
            need({add(x,neg(y))for x,y in permutations(family,2)}==L,'A3')
            need([deg(x)for x in family]==[add(d,k)for k in degree],'line degrees')
            need([chiR(x)for x in family]==[s,1-s,1-s,s],'Wilson')
            need([dim(x)for x in family]==[1,0,0,0],'source')
    need(P==set(Q[0]+Q[1]),'Q partition')
    images=[]
    row=[len(L),len(N),len(P),len(I)]
    for f,qs in product([F1,F2],Q):
        targets=[add(x,y)for x,y in product(f,qs)if add(x,y) in R]
        need(set(targets)<=I,'-2 image')
        row.append(len(targets))
        images.append(set(targets))
        if len(targets)==12:
            need(all(add(x,y) not in R for x,y in zip(f,qs)),'wedge diagonal')
            need(set(Counter(targets).values())=={2},'wedge multiplicity')
        else:
            need(len(set(targets))==1 and all(not dim(neg(r))for r in targets),'acyclic')
    need(images[0]==images[3] and set.union(*images)==I,'image')
    return row

def hdim(d,i):
    return prod(abs(t+1)for t in d) if sum(t<0 for t in d)==i else 0


def project():
    # Up on the cover, all factors of y degree +/-1 push to rank two.
    P=[]
    for d in [V[3],neg(V[2]),neg(V[1]),V[0]]:
        need(abs(d[1])==1,'fiber')
        P.append(tuple(d[i]+d[1]-1 for i in (0,2,3)))
    q,m=(1,0,-1),(-2,1,1)
    K=add(q,m)
    E={(i,j):4*hdim(add(P[j],neg(P[i])),1)for i,j in permutations(range(4),2)}
    need({k for k in E if E[k]}=={(0,2),(2,3),(3,1)},'triangular')
    out=[E[0,2],E[2,3],E[3,1]]
    for k in (q,m):
        groups=[(j,t,2*hdim(add(a,k),t))for j,a in enumerate(P)
                for t in range(4) if hdim(add(a,k),t)]
        need(groups==[(0,1,4)],'source cohomology')
        out.append(groups[0][2])
    need(all(hdim(add(P[1],neg(P[0])),t)==0 for t in range(4)),'unique lift')
    def Eline(i):
        return (i,-2,0)
    def cup(i,j):
        return hdim(add(K,add(Eline(i),Eline(j))),2)
    # Scalar controls of the proof with the effective summands at 0,1.
    need(hdim(add(K,add(P[0],P[0])),2)==0,'split square')
    for i in (0,1):
        need(not hdim(add(P[1],neg(Eline(i))),1),'section lift')
        need(not hdim(add(K,add(P[0],Eline(i))),2),'mixed wedge')
        for j in (0,1):
            need(not cup(i,j),'positive square')
    out.extend([cup(0,0),cup(1,1),cup(-1,-1)])
    need(out[-1]==4,'negative control')
    return out


def polar():
    edges=((0,3),(1,2),(4,2),(4,3))
    good=0
    supports=set()
    bad=0
    cuts=0
    for a0,b0,c0,d0 in product(range(-4,5),repeat=4):
        m=[dot(v,(a0,b0,c0,d0))for v in V]
        f=[m[0],m[1],-m[2]-m[1],-m[3]-m[0]]
        need(m[4]==f[2]+f[3] and f[0]+2*f[3]==f[1]+2*f[2],'flow')
        if min(f)<0:
            bad+=1
            continue
        good+=1
        supports.add(sum(1<<i for i,v in enumerate(f) if v))
        for mask in range(1,31):
            sign=[(mask>>i)&1 for i in range(5)]
            into=[v*(sign[j]-sign[i])for v,(i,j) in zip(f,edges)]
            if min(into)<0:
                continue
            need(dot(sign,m)==-sum(into),'slope')
            cuts+=int(sum(into)>0)
    need(len(supports)==10,'faces')
    d=(1,-2,0,0)
    need([dot(v,d)for v in V]==[1,1,-2,-2,2],'ray')
    return [good,bad,len(supports),sum(1<<k for k in supports),cuts]


def transverse():
    g1=(0,0,1,0,0,0,-1,0,0)
    M0=[[2*int(i==j)-x*y for j,y in enumerate(g1)]for i,x in enumerate(g1)]
    M1=[[2*int(i==j)for j in range(9)]for i in range(9)]
    J=sum(z*z for z in g1)**2
    # Primary projection with dual indices in x,w (or x,z).
    prim=[]
    for l in range(3):
        v=[[0,0],[0,0]]
        for (i,j),p in product([(0,2),(2,0)],(0,1)):
            if i-p not in (0,1) or (2-j if p else j)!=l:
                continue
            v[i-p][(1+p+j)%2]+=g1[3*i+j]*(-1)**p
        prim.append(sum(y*y for row in v for y in row))
    need(prim==[0,0,2],'primary')
    return [rank(M0),rank(M1),J,dot(g1,g1),*prim,rank(S[:5])]


def expected():
    checks=[roots,coupling,factor,project,polar,transverse]
    return ['U38 '+f.__name__+' '+' '.join(map(str,f()))for f in checks]+['U38 fail 0']


def read_guest():
    base = ROOT/"logs"/APP
    raw = base.with_suffix(".serial").read_bytes()
    meta = json.loads(base.with_suffix(".json").read_text(encoding="utf8"))
    payload = check_receipt(meta,raw)
    trials = [("qemu_reaped", False),("elf","0"*64),("source","0"*64),
              ("kernel","0"*64),("serial","0"*64),("payload",payload[::-1])]
    for key,value in trials:
        try:
            check_receipt({**meta,key:value},raw)
        except ValueError:
            continue
        raise ValueError("damaged receipt accepted")
    return payload


def check_receipt(meta, raw):
    need(meta["application"] == APP and meta["qemu_reaped"] is True, "receipt")
    need(all(meta[k] == v for k,v in PINS.items()), "guest inputs")
    need(sha256((ROOT/(APP+".c")).read_bytes()).hexdigest() == meta["source"], "source")
    need(sha256(raw).hexdigest() == meta["serial"], "serial")
    s = raw.decode()
    need(s.count(meta["kernel"]+" (measured; equal") == 1, "kernel")
    need(s.count("starting Research (266456 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U38 ")]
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
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} payload and 6 receipt mutations.")
    print("PASS U38. Wilson action, centralizers, quark blocks, projection and slopes.")


if __name__=="__main__":
    main()
