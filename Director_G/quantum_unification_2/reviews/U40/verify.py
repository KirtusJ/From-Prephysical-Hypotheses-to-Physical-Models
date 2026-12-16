"""U40. Root census, neutral cuts and HYM branch controls. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import prod, comb
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U40_Cuts"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "c9e03b7bf49fe77b867c2825cece464a8829d57f6cd1b5a9177725dc6414a086",
    "source": "5816ab5372def658c7ef7479f171aded064bc82d2b144e0a090bd54682c099c2",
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
        if d[0]!=d[1]:return 0
        return p
    need(not ambient(s,2,p) or not ambient(d,2,p),'no unspecified ranks')
    return ambient(d,1,p)+ambient(s,2,p)





V0=[[-1,-1,0,2],[-1,0,1,0],[0,0,1,-1],[0,2,-1,-1],[2,-1,-1,0]]
V1=[[-1,-1,0,2],[-1,-1,2,0],[0,1,-1,0],[0,1,0,-1],[2,0,-1,-1]]
H0=[[0,0,1,1,2],[0,1,0,1,-2],[-1,1,-1,-2,1],[1,-2,0,0,-1]]
H1=[[0,0,1,1,2],[1,1,-1,-1,-2],[-1,0,-2,0,1],[0,-1,2,0,-1]]

tV=[0]*6+[1,1]
tR=[0]*5+[1,-1,0]
tT=[0,1,-1,1,0,-1,1,1]


def root(s):
    if len(s)==8:return tuple(1 if i=='+' else -1 for i in s)
    row=[0]*8
    for x in (s[:2],s[2:]):
        row[abs(int(x))-1]=2 if x[0]=='+' else -2
    return tuple(row)


data=[
    (list(zip(*V0)),tV,['-1+2','-1+3','-4+5','-5+1']),
    (H0,tR,['-1+2','+-----+-','+---++-+','+-+-+-+-']),
    (H0,tT,['-1+2','-3-5','+---+++-','+-+-+--+']),
    (list(zip(*V1)),tV,['-1+4','-2+3','-5+3','-5+4']),
    (H1,tR,['-1-5','------++','+----+--','++--++++','++++----'])]

def pad(u):
    return list(u)+[0]*(8-len(u))


def info(t):
    X,twist,K=data[t]
    deg=lambda y:tuple(dot(y,p)//2 for p in X)
    bit=lambda y:dot(y,twist)//2%2
    k=list(map(root,K))
    need(set(k)<=R and rank(k)==len(k) and len(set(map(deg,k)))==len(k),'support')
    need(all(ambient(deg(i),1,bit(i))for i in k),'ambient directions')
    par={r for r in R if not any(deg(r))and not bit(r)}
    keep={r for r in par if not any(add(r,j) in R for j in k)}
    need(all(not dot(r,j) for r in keep for j in k),'stabilizer')
    am=[8,0,0,0,0]
    totals=0
    chars=[0]*8
    special=Counter()
    for r in sorted(R):
        d,p=deg(r),bit(r)
        for i in range(5):
            am[i]+=ambient(d,i,p)
        if sorted(d)==[-2,-2,2,2] and d[0]!=d[1]:
            special[d,p]+=1
            need(d[0]==d[2 if t in (1,2)else 3] and p==0,'hidden defect')
        n=h1(d,p)
        totals+=n
        chars=[a+b*n for a,b in zip(chars,r)]
        index=(prod(y+1 for y in d)-prod(y-1 for y in d))//4
        need(h1(neg(d),p)-n==index,'Serre index')
    need(am[0]==len(par)+8 and not any(am[3:]),'ambient')
    need(not special or (len(special)==2 and set(special.values())=={1}),'one pair')
    # Sum c2 against each cover hyperplane from the off-diagonal entries.
    delta=[-12-2*sum(dot(X[j],X[l])for j,l in combinations(range(4),2)
                      if i not in (j,l))for i in range(4)]
    q=[dot(row,delta)for row in zip(*map(pad,X))]
    need(chars==[3*i for i in q],'mixed anomaly')
    need(rank(k+[q])==rank(k),'moved projection')
    h0=8-len(k)+len(keep)
    m=rank(k+list(map(pad,X)))-len(k)
    return [t,*am[:3],totals,sum(special.values()),dot(q,q),len(keep),h0,m],q


def projection(v,h):
    D=[pad(i)+pad(j)for i,j in zip(data[v][0],data[h][0])]
    need(all(dot(x,y)==16*(i==j)-4 for i,x in enumerate(D)
             for j,y in enumerate(D)),'common Gram')
    q=info(v)[1]+info(h)[1]
    P=[]
    for x in D[:3]:
        b=list(x)
        for y in P:
            b=add(b,[F(-dot(b,y),dot(y,y))*w for w in y])
        P.append(b)
    def residual(u):
        a=u
        for b in P:
            a=add(a,[F(-dot(a,b),dot(b,b))*w for w in b])
        return a
    r=residual(q)
    need(all(not dot(r,d) for d in D) and residual(add(q,D[3]))==r,'basis ambiguity')
    return [v,h,dot(q,q),*[dot(q,x)for x in D],dot(r,r)]


def flatten(M,k):
    out=[[0]*9 for i in range(9)]
    for a,b,c,d in product(range(3),repeat=4):
        i,j,l,m=[(a,b,c,d),(a,c,b,d),(a,d,b,c)][k]
        out[3*i+j][3*l+m]=M[3*a+b][3*c+d]
    return out
u=[0,0,1,0,0,0,-1,0,0]
f0=[1,0,0,0,0,0,0,0,1]
f1=[0,0,1,0,0,0,1,0,0]
f2=[0,0,0,0,1,0,0,0,0]


def trial(t):
    return [[2*(i==j)-u[i]*u[j]+t*f1[i]*f0[j]for j in range(9)]for i in range(9)]


def franks(M):
    def tmat(A):
        return [[sum(y[i]*A[i][j]*z[j] for i,j in product(range(9),repeat=2))for y in [f0,f1,f2]]for z in [f0,f1,f2]]
    return [(rank(A),rank(tmat(A)))for A in (flatten(M,j) for j in range(3))]



def basis(d,p):
    """Signed orbits of Laurent monomials on the four projective axes."""
    B=[]
    for v in product(*(range(abs(z+1))for z in d)):
        if (sum(v)+sum(z<0 for z in d))%2:
            continue
        u=tuple(abs(z+1)-1-i for i,z in zip(v,d))
        j=(p+sum(z<0 for z in d))%2
        if v<u or (v==u and not j):
            B.append({tuple(-i-1 if a<0 else i for i,a in zip(t,d)):c
                      for t,c in [(v,1),(u,(-1)**j)]})
    return B


def pairing(a,b,c):
    return sum(x*y*z for i,x in a.items()for j,y in b.items()for k,z in c.items()
               if add(add(i,j),k)==(-1,-1,-1,-1))


def triple(u,v,w,d):
    # Compare patch zero and patch one after the y contraction.
    coeff=F(0)
    for i,j,k,a in product(u,v,w,d):
        if add(add(i,j),add(k,a))!=(-1,-1,-1,-1):
            continue
        p=F(i[1],2)-k[1]
        need(p==(F(i[1],2)-1)+(1-k[1]),'overlap')
        coeff+=p*u[i]*v[j]*w[k]*d[a]
    return coeff


def adverse(t):
    X,twist,K=data[t]
    k=list(map(root,K))
    deg=lambda r:tuple(dot(p,r)//2 for p in X)
    bit=lambda r:dot(r,twist)//2%2
    def bs(r):
        d=deg(r)
        need(sum(x<0 for x in d)==1,'overlap degree')
        return basis(d,bit(r))
    def dual(r):
        return basis(shift(neg(deg(r))),bit(r))
    u,v,w=map(root,['-1+5','+1-5','-2-5'])
    need({r for r in R if ambient(deg(r),2,bit(r))}=={u,v,w},'ambient H2')
    need(all(rank(k+[add(x,y)])==5 for x,y in product([u,v,w],repeat=2)
             if x!=neg(y)),'center characters')
    def src(target):
        nodes={target}
        while more:={add(r,neg(i))for r in nodes for i in k
                      if add(r,neg(i)) in R}-nodes:
            nodes.update(more)
        return {x for x in nodes if ambient(deg(x),1,bit(x))}
    a=add(u,neg(k[0]))
    b=add(v,neg(k[1]))
    c=add(w,neg(k[1])) if t==1 else add(w,neg(add(k[1],k[3])))
    need(a in src(u) and src(v)=={b} and src(w)=={c},'rank inputs')
    # Use first + second orbit on the first generator, first orbit on the second.
    p,q,_=bs(k[0])
    Z={**p,**q}
    need(rank([[pairing(Z,i,j)for i in bs(a)]for j in dual(u)])==3,'onto u')
    need(rank([[pairing(bs(k[1])[0],i,j)for i in bs(b)]for j in dual(v)])==1,'into v')
    if t==1:
        need(rank([[pairing(bs(k[1])[0],i,j)for i in bs(c)]for j in dual(w)])==1,'into w')
        return
    x,y=k[1],k[3]
    need(add(x,y)in R and add(y,c)in R and add(x,c)not in R,'A3 string')
    need(all(not ambient(deg(i),1,bit(i))for i in (add(x,y),add(y,c))),'indeterminacy')
    T=[[triple(i,bs(y)[0],bs(c)[0],d)for i in bs(x)]for d in dual(w)]
    need(T==[[0,0,-2],[-2,2,0]],'secondary')
    need(all(not dot(row,[1,1,0])for row in T),'kernel control')
    need(rank([[pairing(i,bs(b)[0],d)for i in bs(x)]for d in dual(v)])==3,'v injection')



def cuts():
    # Integrate x^a (1-x)^b by monomial expansion.
    def integ(a,b):
        return sum(F((-1)**i*comb(b,i),1+a+i)for i in range(b+1))
    f=[60*integ(2+j,2-j)for j in range(3)]
    g=[12600*comb(8,4+j)*integ(3+j,3-j)**2 for j in range(3)]
    dual=[(x+f[1])/5 for x in f[::2]]+[x+g[1]for x in g[::2]]
    need(dual==[1,3,109,264],'partial weights')
    for c,v in product(range(-20,50),range(-9,10)):
        fwd=dual[0]*c+dual[1]*v
        low=dual[2]*c+dual[3]*v
        need(109*fwd-low==63*v,'elimination')
    return [i for pair in zip(f,g)for i in pair]+dual+[3*dual[2]-dual[3]]


def quartic():
    def t8(v):
        tr2=-2*dot(v,v)
        tr4=2*sum(i**4 for i in v)
        return (24*tr4-6*tr2**2)//24
    count=0
    vals=[]
    for x in product(range(-3,4),repeat=3):
        y=t8(x)
        vals.append(y)
        if sum(x)==0:
            need(not y,'primitive')
            count+=1
    need(t8((1,0,0))==1 and t8((1,1,1))==-3,'control')
    return [count,max(vals)]


def compare_models(vals):
    visible,ar,at,visb,br=vals
    for a,b in product(range(4),repeat=2):
        split=[(visible[4]+h[4]+2*a,visible[1]+h[1]-3)for h in (ar,at)]
        sb=(visb[4]+br[4]+2*b,visb[1]+br[1]-3)
        def score(t):
            return t[0]+3*t[1]
        need(score(split[0])-score(sb)==38+2*(a-b),'two embeddings')
        need(score(split[1])-score(split[0])==16,'two lifts')
        def moved(rows,minimal,defect):
            nvec=sum(p[8]for p in rows)
            r=sum(p[9]for p in rows)
            if minimal:
                nchi=sum(p[8]-p[1]+p[2]-p[3]for p in rows)
            else:
                nchi=sum(p[4]-(p[1]-p[8])for p in rows)+2*defect
            return nchi-r,nvec-r
        bound=moved([visb,br],False,b)
        for j,y in enumerate((ar,at)):
            az=moved([visible,y],True,a)
            need(score(az)-score(bound)==36-2*b,'HYM bound')
            need(az[1]==16+4*j and bound[1]==14,'projected vectors')


def expected():
    rows=[]
    def put(label,numbers):
        rows.append("U40 "+label+" "+" ".join(map(str,numbers)))
    values=[info(i)[0]for i in range(5)]
    compare_models(values)
    adverse(1)
    adverse(2)
    for v in values:
        put("census",v)
    for v,h in [(0,1),(0,2),(3,4)]:
        put("projection",projection(v,h))
    put("flatten",[x for pair in franks(trial(0))for x in pair])
    put("cuts",cuts())
    put("quartic",quartic())
    return rows+["U40 fail 0"]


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
    need(s.count("starting Research (21736 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U40 ")]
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
    print("PASS U40. Matter cuts, GS projection and HYM motion.")


if __name__=="__main__":
    main()
