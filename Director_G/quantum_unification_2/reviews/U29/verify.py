"""U29. Polynomial cancellation and the six-row test. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter, defaultdict
from math import isqrt, lcm, prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U29_Search"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "8d32147e331f8dd6e621800f421b49ebe6a9d2b03466f75aa107727af4ac980b",
    "source": "3fd5b9504c74021f5c6011c76e520d67b02bf599395035ef765e79262c8157de",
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


def egypt(R=F(1,2),base=5,n=4):
    if n==1:
        if R.numerator==1 and R.denominator>=base:yield (R.denominator,)
        return
    for i in range(max(base,int(1/R)+1),int(n/R)+1):
        for t in egypt(R-F(1,i),i,n-1):yield (i,)+t
def admissible():
    for a in egypt():
        l=lcm(*a)
        h=tuple(l//i for i in a)
        if sum(a)%4==0:yield tuple(t*2 for t in a),h

def rows(g,h,N=5):
    L=lcm(*g)
    cand=[range(-isqrt(u*(N-1)//N),isqrt(u*(N-1)//N)+1) for u in g]
    for x in product(*cand):
        if sum(x)%2 or sum(i*j for i,j in zip(x,h)):continue
        if N*sum(v*v*(L//t) for v,t in zip(x,g))<=L*(N-1):yield x
def chi(x):
    return (sum(x)+sum(prod(z) for z in combinations(x,3)))//2

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def neg(x):
    return tuple(-a for a in x)
def psd(gr):
    (a,b,c),(b,d,e),(c,e,f)=gr
    if min(a,d,f,a*d-b*b,a*f-c*c,d*f-e*e)<0:return False
    return a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b>=0
def matrix(g,V):
    return [[(g[i] if i==j else 0)-4-sum(x[i]*x[j] for x in V) for j in range(3)]for i in range(3)]
def rows_sum(V):
    return tuple(map(sum,zip(*V)))
def permute(v,p):
    return tuple(sorted(tuple(x[i] for i in p) for x in v))
def canonical(v):
    return min(permute(v,p) for p in permutations(range(4)))
def independent(g,h):
    vals=list(rows(g,h,6))
    left=defaultdict(list);right=defaultdict(list)
    for v in combinations_with_replacement(vals,3):
        j=sum(map(chi,v))
        t=rows_sum(v)
        left[(neg(t),3-j)].append(v)
        right[(t,j)].append(v)
    trials=0;accept=[]
    for k,l in left.items():
        for v,w in product(l,right[k]):
            if v[-1]>w[0]:continue
            trials+=1
            if psd(matrix(g,v+w)):accept.append(v+w)
    return trials,accept

visible = [[[-1,-1,0,2],[-1,0,1,0],[0,0,1,-1],[0,2,-1,-1],[2,-1,-1,0]],[[-1,-1,0,2],[-1,-1,2,0],[0,1,-1,0],[0,1,0,-1],[2,0,-1,-1]],[[-1,-1,0,2],[-1,2,0,-1],[2,-1,0,-1]]]
hidden_columns = [[[0,0,1,1,2],[0,1,0,1,-2],[-1,1,-1,-2,1],[1,-2,0,0,-1]],[[0,0,1,1,2],[1,1,-1,-1,-2],[-1,0,-2,0,1],[0,-1,2,0,-1]],[[1,1,2],[-2,-1,1],[2,-2,-2],[-1,2,-1]]]
Z=(0,0,0,0)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def gram(v):
    return [[dot(x,y) for y in zip(*v)] for x in zip(*v)]


def delta(V):
    norms=[dot(t,t) for t in zip(*V)]
    return tuple(sum(norms)-2*x-12 for x in norms)


def residual(V):
    # 16 times the squared distance, using the visible side.
    d=delta(V)
    z=[dot(v,d) for v in V]
    r=[dot(a,z) for a in zip(*V)]
    return 16*dot(z,z)-dot(r,r)


def signature(k):
    return sum(map(chi,k)),tuple(sorted(chi(x) for x in k))


def study(g,h):
    trials,A=independent(g,h)
    accepted=Counter()
    keep=Counter()
    patterns=Counter()
    narrow=Counter()
    nums=Counter()
    marks=Counter()
    floor=None
    reps=set()
    for v in A:
        need(h==(1,1,1,1),'unexpected ray')
        ct,p=signature(v)
        need(ct==3 and p in ((0,0,0,1,1,1),(-1,0,1,1,1,1)),'index pattern')
        need(rows_sum(v)==Z,'trace')
        r=residual(v)
        need(r>=0,'distance')
        z=v.count(Z)
        accepted[z]+=1
        patterns[p[0]!=0]+=1
        if not r:
            keep[z]+=1
            patterns[2+(p[0]!=0)]+=1
            if z:
                need(canonical(v)==canonical(visible[2]+[Z]*3),'corrected')
        if not z:
            continue
        if z<3:
            floor=r if floor is None else min(floor,r)
        w=list(v)
        w.remove(Z)
        if min(map(chi,w))<0:
            continue
        pairs=[add(a,b) for a,b in combinations(w,2)]
        if min(map(chi,pairs))<0:
            continue
        narrow[z]+=1
        marks[r]+=1
        reps.add(canonical(w))
        nums.update(tuple(sorted(x)) for x in pairs)
    if A:
        need(reps=={canonical(v) for v in visible[:2]},'colored spectrum')
        need(keep==Counter({0:112,3:4}) and floor==416,'FI survivors')
    return [*g,len(list(rows(g,h,6))),trials]+[c[i] for c in (accepted,keep,patterns)
            for i in range(4)]+[narrow[1],sum(narrow.values())-narrow[1],
            marks[608],marks[416],nums[(-2,0,0,2)],nums[(-2,-2,2,2)],floor or 0]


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
w=(0,0,0,0,0,2,-2,0)
Y=(-1,-1,-1,-1,-1,-5,0,0)


def dynkin(r,base):
    z=tuple(dot(r,t) for t in base)
    need(all(i%4==0 for i in z),'Dynkin')
    return tuple(i//4 for i in z)


def orbit():
    # Reflection in x-y takes x to y and fixes earlier roots.
    for s,n in [(R,240),({r for r in R if dot(r,a)==-4},56),
                ({r for r in R if dot(r,a)==dot(r,b)==0},72)]:
        pending=set(s)
        layer={pending.pop()}
        while layer:
            layer={x for x in pending if any(add(x,neg(y)) in R for y in layer)}
            pending-=layer
        need(not pending and len(s)==n,'transitivity')
    q=sorted(x for x in R if dynkin(x,(a,b,c))==(1,0,1))
    p={x for x in R if dynkin(x,(a,b,c))==(0,1,0)}
    need(len(q)==6 and len(p)==15,'quark weights')
    need(all(dot(i,j)==4 for i,j in combinations(q,2)),'Q Gram')
    for t in p:
        z=sorted(dot(t,i) for i in q)
        # <p,q_i> = 1/3 or -2/3 in A2 plus 2/3 or -1/3 in A5.
        need(z==[0,0,0,0,4,4],'pair projection')
    need({tuple(1 if dot(t,i) else 0 for i in q) for t in p}==
         {v for v in product((0,1),repeat=6) if sum(v)==2},'pair labels')
    need(F(4,3)-F(14,16)==F(11,24) and 30*F(11,24)<16,'charge gap')
    need(F(25,1)/(F(5,6)-F(2,16))/18==F(100,51)>F(64,33),'single gap')
    need(F(16,1)/(F(4,3)-F(14,16))/18==F(64,33),'pair gap')
    need(dot(Y,Y)==30 and {dot(Y,x)//2 for x in q}=={-5,1},'level')
    return q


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


def h1(d,parity,t,hidden):
    b=tuple(i-2 for i in d)
    need(not ambient(b,1,parity),'lower term')
    first=ambient(d,1,parity)
    if tuple(sorted(d))==(-2,-2,2,2):
        if hidden:
            need(d[0]==d[2 if t==0 else 3],'hidden flattening')
            return 0
        need(t==1 and d[0]==d[1],'special flattening')
        return parity
    need(not ambient(b,2,parity) or not ambient(d,2,parity),'unresolved rank')
    ans=first+ambient(b,2,parity)
    if not hidden:
        need(ans==first,'ambient visible')
    return ans


def components(roots):
    U=set(roots)
    out=[]
    while U:
        B={U.pop()}
        while A:={x for x in U if any(dot(x,y) for y in B)}:
            U-=A;B|=A
        out.append((len(B),rank(list(B))))
    return sorted(out)


def sector(t,hid,q):
    V=list(zip(*hidden_columns[t])) if hid else visible[t]
    tags=(w,(0,0,0,0,0,2,2,0)) if hid else (a,b,c)
    tall=Counter()
    blocks=Counter()
    comm=[]
    after=[]
    for x in R:
        d=tuple(dot(x,y)//2 for y in zip(*V))
        j=chi(d)
        p=0 if t==2 else dynkin(x,(tags[-1 if not hid else 0],))[0]%2
        if not any(d):
            comm.append(x)
            if not p:
                after.append(x)
        tall[3]+=max(-j,0)
        tall[4]+=max(j,0)
        if t==2:
            continue
        count=h1(d,p,t,hid)
        need(count-h1(neg(d),p,t,hid)==-j,'index')
        tall[5]+=count
        m=dynkin(x,tags)
        if min(m)>=0 and count:
            if hid:
                need(max(m)<=1,'hidden irrep')
                tall[6+m[0]+2*m[1]]+=count
            else:
                blocks[(*m,dot(x,Y)//2)]+=count
        if hid and abs(x[7])==1:
            tall[10+int(x[7]<0)]+=count
    tall[0]=len(R);tall[1]=len(comm);tall[2]=len(after)
    if t==2:
        need(components(comm)==([(40,5)] if hid else [(72,6)]),'case C')
    elif hid:
        need(components(comm)==[(12,3)] and components(after)==[(2,1)]*2,'hidden')
        need([tall[k] for k in [7,8,9]]==([14,10,2] if t==0 else [12,8,0]),'hidden matter')
    else:
        need(components(comm)==[(20,4)] and components(after)==[(2,1),(6,2)],'visible')
        need([tuple(-dot(r,y)//2 for y in zip(*V)) for r in q]==
             [tuple(d) for d in V]+[Z],'orientation')
        species=[(1,0,1,1),(0,1,0,-4),(0,1,0,2),(0,0,1,-3),
                 (0,0,1,3),(0,0,0,6),(0,0,0,0)]
        for i,tag in enumerate(species):
            tall[6+i]=blocks.pop(tag,0)
        need(not blocks and [tall[i] for i in range(6,12)]==[3,3,3,4,1,3],'MSSM labels')
    return [t,hid]+[tall[i] for i in range(5 if t==2 else 12 if hid else 14)]


def special():
    # Eigenspace of even, antisymmetric bidegree (2,2) polynomials.
    labels=list(product(range(3),repeat=2))
    U=(0,2)
    T=(2,0)
    u=[(x==U)-(x==T) for x in labels]
    M=[[2*int(i==j)-u[i]*u[j] for j in range(9)] for i in range(9)]
    free=[[2*int(i==j) for j in range(9)] for i in range(9)]
    n={x:i for i,x in enumerate(labels)}
    def coeff(i,j,k,l):
        return M[n[i,j]][n[k,l]]
    for r in product(range(3),repeat=4):
        need(not coeff(*r) or (sum(r)%2==0 and
             coeff(*r)==coeff(*(2-i for i in r))),'invariant')
    alternate=[[coeff(i,j,k,l) for j,k in labels] for i,l in labels]
    need(all(dot(x,u)==0 for x in M) and all(dot(x,u)==0 for x in zip(*M)),'null')
    # Complementary characters in the two external H1 factors.
    def poly(s):
        return {(0,1):1,(1,0):s}
    def pair(s,t):
        return sum(a*b*u[n[add(x,y)]] for x,a in poly(s).items()
                   for y,b in poly(t).items())
    need(pair(1,1)==pair(-1,-1)==0 and pair(1,-1)==2,'character control')
    need([rank(X) for X in (M,alternate,free)]==[8,9,9],'two flattenings')
    return [rank(M),rank(alternate),rank(free),pair(1,-1)]


def models():
    signs=[(-6,14,-11,-1,4),(1,-1,-2,2,0)]
    for t,V in enumerate(visible):
        H=list(zip(*hidden_columns[t]))
        need(all(sum(i)%2==0 for i in zip(*H)) and
             all(not sum(i) for i in zip(*V)),'E8 columns')
        need(all(not sum(i) for i in list(V)+H),'slope and descent')
        A=gram(V)
        B=gram(H)
        need(all(A[i][j]+B[i][j]==16*int(i==j)-4
             for i,j in product(range(4),repeat=2)),'polynomial')
        need([rank(A),rank(B)]==([3,3] if t<2 else [2,3]),'flux ranks')
        need([a+b for a,b in zip(delta(V),delta(H))]==[0]*4,'Bianchi')
        joint=[list(r) for r in V+H]
        axion=[r+[dot(r,delta(V) if i<len(V) else delta(H))]
               for i,r in enumerate(joint)]
        need(rank(joint)==3 and rank(axion)==(4,4,3)[t],'universal row')
        need(residual(V)==(608,416,0)[t] and residual(V)==residual(H),'distance')
        if t<2:
            S=signs[t]
            need(sum(S)==0 and all(not dot(S,k) for k in zip(*V)),'extra U1')
            need([dot(row,delta(V)) for row in V]==
                 ([0,4,4,-4,-4] if t==0 else [-4,-4,4,4,0]),'visible shifts')
        else:
            # One positive representative with epsilon=1, equal parameters a=3 away from slot 3.
            k=[F(3),F(3),F(5,2),F(3)]
            x=[4*sum(j*l for j,l in combinations(k[:i]+k[i+1:],2)) for i in range(4)]
            for W in [V,H]:
                need(all(dot(add(x,delta(W)),r)==0 for r in W),'corrected point')
    # A naive untwisted Higgs on the quotient fails the positive doublet test.
    L=add(visible[0][2],visible[0][3])
    need(h1(L,0,0,0)==0 and h1(L,1,0,0)==1,'Wilson')
    # Reject the tempting extra ray lost if the half-sum length is not tested.
    fail=[a for a in egypt() if sum(a)%4]
    need(len(fail)==20,'even lattice')




def texture(t):
    V=visible[t]
    def block(v,y):
        return [r for r in R if tuple(dot(r,i)//2 for i in zip(*V))==tuple(v)
                and dot(r,Y)==2*y]
    k=add(*V[(2 if t==0 else 0):(4 if t==0 else 2)])
    up=block(k,3)
    down=block(neg(k),-3)
    ten=(0,3,4) if t==0 else (0,1,4)
    five=((1,2),(1,3),(2,4)) if t==0 else ((0,2),(1,3),(2,3))
    def count(L,M,N):
        return sum(neg(add(i,j)) in N for i,j in product(L,M))
    need(len(up)==len(down)==2,'Higgs weights')
    for i,j in product(ten,repeat=2):
        a=count(block(neg(V[i]),1),block(neg(V[j]),-4),up)
        need(a==(6 if t and {i,j}=={0,1} else 0),'up triangle')
    for i,(j,l) in product(ten,five):
        d=neg(add(V[j],V[l]))
        a=count(block(neg(V[i]),1),block(d,2),down)
        b=count(block(neg(V[i]),6),block(d,-3),down)
        need((a,b)==((6,2) if t and (i,j,l)==(4,2,3) else (0,0)),'down triangle')


def controls():
    # Three admissible rays and the two asymmetric Gram realizations.
    rays=list(admissible())
    need([h for _,h in rays]==[(4,4,3,1),(2,2,1,1),(1,1,1,1)],'rays')
    for (g,h),k in zip(rays[:2],[1,3]):
        P=(1,1,1,1,2,0,0,0)
        Q=(1,1,-1,-1,-2,0,0,0)
        W=(-2,-2,0,0,0)+tuple(2*int(i<k) for i in range(3))
        S=tuple(-dot(h[:3],row) for row in zip(P,Q,W))
        C=(P,Q,W,S)
        need(all(sum(x)%2==0 for x in C),'even')
        need([dot(x,x)+4 for x in C]==list(g) and
             {dot(x,y) for x,y in combinations(C,2)}=={-4},'asymmetric Gram')
        T=rows_sum(C)
        need(all(x%2==0 for x in T) and sum(T)%4==0,'half sum')

    # U4S reference equation, trivial character in the xz|yw and xy|zw maps.
    t=(5,2,4,7,4,1,2,2)
    t=t+t[::-1]
    def axis(p):
        if 1 in p:
            return 0
        return t[sum((x//2)*(8>>i) for i,x in enumerate(p))]
    def trivial(perm):
        def f(u,v):
            z=u+v
            return axis([z[i] for i in perm])
        labels=[(0,0),(0,2),(1,1)]
        return rank([[f(i,j)+f(i,(2-j[0],2-j[1])) for j in labels] for i in labels])
    need((trivial((0,2,1,3)),trivial((0,1,2,3)))==(2,1),'reference special ranks')

    # A and B have no solution of the leading visible-singlet moment cone
    # with hidden sector split and positive common loop convention.
    for t,V in enumerate(visible[:2]):
        arrows=[(i+1,j+1) for i,j in permutations(range(5),2)
                if h1(add(V[j],neg(V[i])),0,t,0)]
        arrows.sort()
        need(arrows==([(1,2),(1,3),(4,5),(5,1),(5,2)] if t==0
                      else [(1,4),(2,3),(5,3),(5,4)]),'arrows')
        src=[dot(v,delta(V)) for v in V]
        need(any((u>0 and all(i!=k for i,j in arrows)) or
                 (u<0 and all(j!=k for i,j in arrows))
                 for k,u in enumerate(src,1)),'sign')



def hidden_control(t):
    H=list(zip(*hidden_columns[t]))
    F=(0,1,-1,1,0,-1,1,1)
    need(sum(F)%2==0,'toral lift')
    out=Counter()
    comm=[]
    total=pos=neg=0
    for r in R:
        d=tuple(dot(r,y)//2 for y in zip(*H))
        p=dot(F,r)//2%2
        if not any(d):
            need(not p,'fixed hidden roots')
            comm.append(r)
        m=dynkin(r,(w,b,c))
        h=h1(d,p,t,1)
        total+=h
        pos+=max(0,chi(d))
        neg+=max(0,-chi(d))
        if min(m)>=0 and h:
            need(sum(m)<=1,'higher tensor')
            out[dot(m,(1,2,3))]+=h
    need(components(comm)==[(12,3)],'D3')
    return [t,2,len(R),len(comm),len(comm),neg,pos,total]+[out[j] for j in range(4)]


def expected():
    models()
    controls()
    q=orbit()
    texture(0)
    texture(1)
    rows=[]
    def emit(k,*values):
        rows.append('U29 '+k+' '+' '.join(map(str,values)))
    for g,h in admissible():
        emit('ray',*study(g,h))
    emit('fractions',len(list(egypt())),len(list(admissible())))
    for t in range(3):
        for hid in (0,1):
            emit('roots',*sector(t,hid,q))
    for t in (0,1):
        emit('roots',*hidden_control(t))
    emit('flatten',*special())
    return rows+['U29 fail 0']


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
    need(s.count("starting Research (68432 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U29 ")]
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
    print("PASS U29. Polynomial cancellation, six-row bounds and marked spectra.")


if __name__=="__main__":
    main()
