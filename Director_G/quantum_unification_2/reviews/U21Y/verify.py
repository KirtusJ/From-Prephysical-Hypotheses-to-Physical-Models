"""U21Y. Common quotient, exterior cubic and formal rank tests. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import cache
from math import prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U21Y_Support"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "0dd8c9887ea61b26fa6af14d2b10dae6edab66bd9fe3a0b512aba4caaad1609e",
    "source": "b1a0f8df4821c25fdfc61fbef2eac43aa9d50213b2e2d048bbd7c633e7753036",
}


def need(ok, why):
    if not ok:
        raise ValueError(why)


D=[(),(1,0,0,-3),(0,-1,2,1),(0,0,-1,1),(1,-1,-3,3),(-1,0,3,0),(-1,2,-1,-2)]
CASES=[(-6,),(-6,-3),(-6,3),(-2,3),(2,-6),(2,6),(-3,6),(-3,2),
       (2,),(3,),(6,),(-2,),(-3,),(-2,-6),(3,6)]


def line(*indices):
    return tuple(sum((D[abs(i)][d] if i>0 else -D[abs(i)][d]) for i in indices)
                 for d in range(4))


def bd(k):
    return tuple(x-2 for x in k)


@cache
def basis(k,c):
    # Two deck generators, with dual determinant on H^1 of a negative factor.
    q=sum(x<0 for x in k)
    t=[abs(x+1) for x in k]
    out=[]
    for x in product(*(range(z) for z in t)):
        if (sum(x)+q)%2!=c//2:
            continue
        y=tuple(z-1-i for z,i in zip(t,x))
        rev=(-1)**(c%2+q)
        if x<y:
            out.append({x:1,y:rev})
        if x==y and rev==1:
            out.append({x:1})
    return out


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


def det(M):
    if not M:
        return 1
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]])
               for j,x in enumerate(M[0]) if x)


def dims(k,c):
    out=[0]*4
    for shift,L in enumerate((k,bd(k))):
        v=len(basis(L,c))
        if v:
            need(sum(out)==0,'unexpected Koszul map')
            i=sum(x<0 for x in L)-shift
            need(0<=i<=3,'degree')
            out[i]=v
    return out


def trilinear(A,B,C,condition):
    return sum(a*b*c for x,a in A.items() for y,b in B.items() for z,c in C.items()
               if condition(x,y,z))


def affine_rank(h,l):
    P=basis(line(4,-2),h)
    E=basis(line(2,-6),h^l)
    Y=[y for y in basis(bd(line(6,-4)),l) if next(iter(y))[0]==1]
    p={k:a*v for U,a in zip(P,(0,0,0,1,2,3)) for k,v in U.items() if a}
    bad=next(u for u in P if next(iter(u))[3]==1)
    def hit(p,e,y):
        return (p[0]+e[0],p[2],e[1],p[3]+e[3])==(1,e[2],y[1],y[3])
    def image(w):
        return rank([[trilinear(w,e,y,hit) for e in E] for y in Y])
    return image(p),image(bad)


def r_block(g,f):
    x=basis(line(1,-3),f)
    y=basis(line(3,-5),g^f)
    b=next(u for u in basis(bd(line(5,-1)),g) if next(iter(u))[0]==1)
    def test(a,c,z):
        return (a[0]+z[0],a[2]+c[2],a[3])==(1,z[2],c[3]+z[3])
    return abs(det([[trilinear(u,b,v,test) for u in x] for v in y]))


def geometric():
    rows=[]
    want=[(3,0),(3,0),(2,0),(1,0),(16,0),(0,0),(0,2),(0,1),
          (0,0),(0,0),(0,3),(0,0),(0,0),(0,0),(0,3)]
    for c in range(4):
        data=[dims(line(*v),c) for v in CASES]
        need(data==[[0,i,j,0] for i,j in want],'Koszul dimensions')
        rows.append(['lines',c]+[d for vec in data for d in vec[1:3]])
        P=basis(line(4,-2),c)
        p={k:a*v for U,a in zip(P,(0,0,0,1,2,3)) for k,v in U.items() if a}
        # Four-index p_{i,b}(w) span Sym^2 w for every chosen tail.
        Q=[[p.get((i,0,z,w),0) for w in range(3)] for i,z in product(range(2),range(4))]
        need(rank(Q)==3,'tail generates quadratics')
        out=['maps',c]
        for l in range(4):
            a,b=affine_rank(c,l)
            v=r_block(c,l)
            need((a,b,v)==(3,2,8),'restricted products')
            out.extend([a,b,v])
        rows.append(out)
    return rows


def roots():
    # Integer coordinates in three fundamental weight frames, scaled by six.
    def weight(dim,i):
        return tuple(6*int(j==i)-6//dim for j in range(dim))
    def add(*args):
        return tuple(map(sum,zip(*args)))
    def neg(x):
        return tuple(-a for a in x)
    def axis(d,i):
        return tuple(a for k in (6,3,2) for a in (weight(k,i) if k==d else (0,)*k))
    simple=[tuple(axis(n,i) for i in range(n)) for n in (6,3,2)]
    V,C,A=simple
    X={add(u,neg(v)) for group in simple for u,v in permutations(group,2)}
    Q=[add(t,c,a) for t,c,a in product(V,C,A)]
    D=[add(b,d,neg(c)) for b,d in combinations(V,2) for c in C]
    H=[add(*triple,a) for triple in combinations(V,3) for a in A]
    X.update(Q+D+H+list(map(neg,Q+D)))
    need(len(X)==240 and rank(list(X))==8,'roots')
    for x,y in product(X,repeat=2):
        norm=sum(a*b for a,b in zip(x,y))
        need(norm%36==0 and (x!=y or norm==72),'norm')
        need(tuple(b-(norm//36)*a for a,b in zip(x,y)) in X,'reflection')
    def Y(x):
        return -x[5]
    quarks=[x for x in Q if Y(x)==1]
    ups=[x for x in D if Y(x)==-4]
    downs=[x for x in D if Y(x)==2]
    leps=[x for x in H if Y(x)==-3]
    hu=[x for x in H if Y(x)==3]
    sings=[add(t,neg(V[5])) for t in V[:5]]
    need(list(map(len,(quarks,ups,downs,leps,hu,sings)))==[30,15,30,20,20,5],'weight spaces')
    def count(A,B,C):
        C=set(C)
        return sum(neg(add(a,b)) in C for a,b in product(A,B))
    z=[count(quarks,ups,hu),count(quarks,downs,leps),count(sings,leps,leps),count(ups,downs,downs)]
    need(z==[120,180,60,180],'ordered triangles')
    # Require the same first internal line on the two external weights.
    for b,c in ((ups,hu),(downs,leps)):
        need(count([x for x in quarks if x[0]>0],[x for x in b if x[0]>0],c)==0,'support')
    return ['roots',len(X)]+z


def sign(w):
    if len(set(w))<len(w):
        return 0
    return (-1)**sum(x>y for x,y in combinations(w,2))


# Every term is (Dolbeault slot, exterior-index tuple), with W* indices 0..4
# and R* index 5. The E coupling replaces R* by the E covector.
def extend(v,*idx):
    return [(a,t+idx) for a,t in v]


def supported(i):
    return [(i,(0,))]


def free(i):
    return [((i+1)%3,(i+1,))]


def higgs(flag):
    if flag:
        return [((i+1)%3,(0,i+1)) for i in range(3)]
    return [((i+2)%3,((i+1)%3+1,(i+2)%3+1)) for i in range(3)]


def modes(a,b):
    left=[supported(i) if i<a else free(i) for i in range(3)]
    right=[supported(i) if i>=3-b else supported(i)+free(i) for i in range(3)]
    return left,right


def support(vectors):
    def projected(w):
        basis=sorted(set().union(*[set(x) for x in w]))
        return rank([[v.count(y) for y in basis] for v in w])
    need(projected(vectors)==len(vectors),'mode independence')
    return len(vectors)-projected([[term for term in v if 0 not in term[1]] for v in vectors])


def tensors(left,right,h):
    # Use the full six-index volume in each of the three sectors.
    def trace(x,y,z,charged=False):
        result=0
        for (i,a),(j,b),(k,c) in product(x,y,z):
            if charged:
                need(b[-1]==5,'R covector')
                indices=b[:-1]+a+c
            else:
                indices=a+b+c
            need(len(indices)==6,'fiber degree')
            result+=sign((i,j,k))*sign(indices)
        return result
    U=[extend(y,5) for y in right]
    D=[extend(y,4) for y in right]
    L=[extend(y,4,5) for y in right]
    u=extend(h,4)
    d=extend(h,5)
    up=[[trace(x,y,u) for y in U] for x in left]
    down=[[trace(x,y,d) for y in D] for x in left]
    lept=[[trace(x,y,d,True) for y in L] for x in left]
    need(down==lept and up==[[-v for v in row] for row in down],'orientation')
    need(not any(trace(x,y,z,True) for x,y,z in product(left,L,L)),'two lepton slots')
    return down


def corners():
    # One form component already suffices for split support (a,b)=(1,2).
    x=supported(0)
    y=supported(1)
    f=free(0)
    g=[(0,(1,))]
    pure=higgs(0)[:1]
    d=det(tensors([x,f,g],[f,x,y],pure))
    need(abs(d)==1,'pure Higgs')
    # One pure form slot annihilates at least one of three supported modes.
    right=[supported(i) for i in range(3)]
    left=[free(0),free(1),[(1,(2,))]]
    one=rank(tensors(left,right,pure))
    two=rank(tensors(left,right,higgs(0)[:2]))
    need(one<3 and two==3,'two form components')
    return ['forms',d,one,two]


def check_gauge_slots():
    parity_controls()
    # Ordered by species, before antisymmetry in repeated flavors.
    tokens=('Q','U','D','E','L','H','S')
    color=(1,-1,-1,0,0,0,0)
    weak=(1,0,0,0,1,1,0)
    charge=(1,-4,2,6,-3,3,0)
    allowed=[]
    for ex in combinations_with_replacement(range(7),3):
        total=lambda v:sum(v[i] for i in ex)
        if total(color)%3==0 and total(weak)%2==0 and total(charge)==0:
            allowed.append(''.join(tokens[i] for i in ex))
    need(set(allowed)=={'QUH','QDL','UDD','ELL','LHS','SSS'},'visible cubic channels')
    def chi(k):
        numerator=prod(x+1 for x in k)-prod(x-1 for x in k)
        need(numerator%4==0,'free character index')
        return numerator//4
    ee=[4,1,5]
    ff=ee+[2]
    em=sum(chi(line(i,-2)) for i in ee)
    en=sum(chi(line(i,-6)) for i in ee)
    fn=sum(chi(line(i,-6)) for i in ff)
    need((em,en,fn)==(-3,-9,-25),'step indices')
    need(10-em-1-fn-1==36,'neutral dimension under geometric inputs')
    counts={}
    for s in range(4):
        m,n=int(s!=1),int(s!=0)
        # q=1 fixes m,n. The full-rank budget concerns three matrices
        # and seventeen charged flavor directions, excluding neutral singlets.
        need(max(m,n)==1,'weak lower bound')
        need(3+3+3+2+(3+n)+m==14+m+n,'support bookkeeping')
        outside=1+(1-n)+(1-m)
        need(17-outside==14+n+m,'supported number')
        need(8-outside==(6 if s<2 else 7),'deficit')
        counts[8-outside]=counts.get(8-outside,0)+64
    need(counts=={6:128,7:128},'q=1 release counts')


def parity_controls():
    # Equivariant Euler characters at the split point, before any lift.
    def parity(K,c):
        need(K[0]%2==0,'common twist')
        ans=[0,0]
        for shift,L in enumerate((K,bd(K))):
            grade=sum(x<0 for x in L)-shift
            for orbit in basis(L,c):
                par={(x[0]+int(L[0]<0))%2 for x in orbit}
                need(len(par)==1,'first-factor parity')
                ans[par.pop()]+=(-1)**grade
        return tuple(ans)
    for s,f,g in product(range(4),repeat=3):
        chi={4:f,1:0,5:g,6:g^1,3:s^g^1}
        def total(triples):
            pieces=[parity(line(i,j,3),chi[i]^chi[j]^chi[3]) for i,j in triples]
            return tuple(map(sum,zip(*pieces)))
        m,n=int(s!=1),int(s!=0)
        need(total([(4,6),(1,6),(5,6)])==(-3-n,3+n),'ENR index')
        need(total([(4,1),(4,5),(1,5)])==(-m,3+m),'wedge-R index')
    for i,j in combinations(range(1,7),2):
        for K in (line(-i,-j),line(-i,-j,-3)):
            if K==line(-i,-j,-3) and 3 in (i,j): continue
            for shift,L in enumerate((K,bd(K))):
                if sum(x<0 for x in L)==shift:
                    need(-1 in L,'no section from either Koszul term')


def upper(a,b,t):
    return min(3-a,3-b) if t else min(3,6-a-b)


def expected():
    rows=geometric()+[roots(),corners()]
    scores={}
    for t,a,b in product(range(2),range(4),range(4)):
        x,y=modes(a,b)
        h=higgs(t)
        need(support(x)==a and support(y)==b and support([h])==t,'supported modes')
        need(support([*[extend(z,4) for z in y],h])==b+t,'supported doublets')
        M=tensors(x,y,h)
        v=rank(M)
        need(v==upper(a,b,t),'sharp rank')
        scores[t,a,b]=v
        rows.append(['rank',t,a,b,*sum(M,[]),v])
    for u,d in product(range(2),repeat=2):
        count=0
        minimum=17
        multiplicity=0
        for a,b,c,e,l in product(range(4),repeat=5):
            if min(scores[u,a,b],scores[d,a,c],scores[d,e,l])<3:
                continue
            count+=1
            # 17 flavor directions, with supported counts a,b,c,e,l,u,d.
            outside=17-a-b-c-e-l-u-d
            if outside<minimum:
                minimum=outside
                multiplicity=1
            elif outside==minimum:
                multiplicity+=1
            need(7-a-b-u>=4 and 7-e-l-d>=4 and outside>=8,'release costs')
        rows.append(['budget',u,d,count,minimum,multiplicity])
    return ['U21Y '+' '.join(map(str,r)) for r in rows]+['U21Y fail 0']


def controls():
    check_gauge_slots()
    # A minimal simultaneous change preserving two supported charged singlets.
    for a,b in ((0,3),(2,1)):
        M=tensors(*modes(a,b),higgs(0))
        need(M==[[int(i==j) for i in range(3)] for j in range(3)],'formal cure')
    # With the original shared line the three tensors vanish even if Higgs
    # support is left unrestricted.
    for t in (0,1):
        need(rank(tensors(*modes(3,3),higgs(t)))==0,'shared factor')
    need(rank(tensors(*modes(2,2),higgs(0)))==2,'deficient control')
    need(rank(tensors(*modes(0,3),higgs(1)))==0,'supported up Higgs')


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
    need(s.count("starting Research (18336 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U21Y ")]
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
    print(f"Matched {len(rows)-1} component rows and clean exit. Rejected {rejected} payload and 6 receipt mutations.")
    print("PASS U21Y. Common quotient, cubic channels and formal rank tests.")


if __name__=="__main__":
    main()
