"""U44. Cartan moments and weak-pair controls. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import prod
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U44_Moments"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "7a3c073682365cc0bb7173e454fc56dd702994766720e9b158db94e3daa41363",
    "source": "3d3de65ede9e12d3e00df76120e4d19a89d1b09421e002b45f0fe7e4d65c848e",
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



def det(m):
    if not m:return F(1)
    return sum((-1)**i * y * det([r[:i]+r[i+1:]for r in m[1:]])for i,y in enumerate(m[0]))


def support(t):
    X,twist,K=data[t]
    deg=lambda y:tuple(dot(y,p)//2 for p in X)
    bit=lambda y:dot(y,twist)//2%2
    k=list(map(root,K))
    need(set(k)<=R and rank(k)==len(k) and len(set(map(deg,k)))==len(k),'support')
    need(all(ambient(deg(i),1,bit(i))for i in k),'ambient directions')
    zero={r for r in R if not any(deg(r))}
    par={r for r in zero if not bit(r)}
    keep={r for r in par if not any(add(r,j) in R for j in k)}
    need(all(not dot(r,j) for r in keep for j in k),'stabilizer')
    need(all(rank(k+[r])==len(k)+1 for r in zero),'off-diagonal control')
    need((rank(list(keep))if keep else 0)==[3,1,2,3,0][t],'surviving root rank')
    l=[pad(i)for i in X]
    need(rank(k+l)-len(k)==[0,2,2,0,1][t],'orthogonal rank')
    inside=sum(1<<j for j in range(4)if rank(k+[l[j]])==len(k))
    need((inside>>(2 if t<3 else 1))&1,'loop row')
    term=det([[F(dot(i,j),4)for j in k]for i in k])
    need(term>0,'Gram')
    return [t,len(k),term,len(zero),len(par),0,len(keep),inside]


arms=[(0,1),(0,2),(3,4)]


def balance(h,x,a,b):
    # Shape X up to a common additive constant. Here a,b are FOUR TIMES the shifts.
    if h in (1,2):
        if x[0]!=x[1] or x[1]!=x[3]:
            return None
        s=x[0]-x[2]
        return ([s-a,s-a,s-a,2*(s-a)],
                [(s+b)*i for i in (3,1,2,h)])
    if x[2]!=x[3]:
        return None
    p,q=x[0]-x[3],x[3]-x[1]
    return [q-p-a,q-p-a,p,p],[p+q+b]*3+[p+2*q+2*b]*2


def moments(t,x,shift,weights):
    X,_,K=data[t]
    u=list(x)
    u[2 if t<3 else 1]+=shift
    return [2*dot(a,u)+dot(b,weights)
            for a,b in zip(zip(*map(pad,X)),zip(*map(root,K)))]


def grid(v,h):
    rows=[0]*4
    totals=[0,0]
    for u in product(range(-5,6),repeat=3):
        x=[*u,0]
        for a,b in product(range(4),repeat=2):
            ans=balance(h,x,a,b)
            if ans is None:
                rows[0]+=1
                continue
            f,g=ans
            need(not any(moments(v,x,a,f)+moments(h,x,-b,g)),'orbit residual')
            r=min(f+g)
            rows[1+(r>=0)+(r>0)]+=1
            if r>0:
                totals[0]+=sum(f)
                totals[1]+=sum(g)
    return [v,h,*rows,*totals]


def exact(v,h):
    # Unit 1/64, 3 N / c = 64. Solve for the common positive radial correction.
    d=[1,-2,0,0] if h==4 else [0,0,-1,0]
    N,K=[sum(sum(row)for row in balance(h,x,l,l))
         for x,l in [(d,0),([0]*4,1)]]
    den=4096-4*N
    leading=nonlinear=blocked=0
    for j in range(6):
        f0,g0=balance(h,[4*z for z in d],j,j)
        m=F(4096+j*K,den)
        x=[4*z*m for z in d]
        f,g=balance(h,x,j,j)
        need(not any(moments(v,x,j,f)+moments(h,x,-j,g)),'radial zero')
        need(m==1+sum(f+g)/4096,'fixed point')
        leading|=(min(f0+g0)>0)<<j
        nonlinear|=(min(f+g)>0)<<j
        if j==4:limit=f[0]*den
        x[2 if h==4 else 0]+=F(1,10**6)
        blocked+=balance(h,x,j,j) is None
    need(leading==15 and nonlinear==31 and blocked==6,'boundary sensitivity')
    return [v,h,N,K,den,leading,nonlinear,limit,blocked]


def weak():
    z=[i for i in product((-1,0,1),repeat=3) if any(i)]
    pairs=[2*i[2]**2+2*j[2]**2 for i,j in product(z,z)]
    return [pairs.count(0),sum(x>0 for x in pairs),sum(pairs)]


def orbit(v,h):
    # The root images modulo G = span D. Use twice the true roots.
    D=[pad(x)+pad(y)for x,y in zip(data[v][0],data[h][0])]
    M=[list(root(k))+[0]*8 for k in data[v][2]]+[[0]*8+list(root(k)) for k in data[h][2]]
    need(rank(M)==len(M) and rank(M+D)==10 and rank(D)==3,'orbit dimensions')
    need(all(dot(x,y)==16*(i==j)-4 for i,x in enumerate(D)
             for j,y in enumerate(D)),'hard Hessian')
    P=[tuple(16*b-sum(dot(x,y)*y[j]for y in D)for j,b in enumerate(x))for x in M]
    need(rank(P)==7,'projected rank')
    def check(x,a=0):
        f,g=balance(h,x,a,a)
        y=f+g
        j=2 if v==0 else 1
        q=D[j][:8]+list(neg(D[j][8:]))
        need(not any(2*dot(b,x)+2*a*z+dot(r,y)for b,z,r in zip(zip(*D),q,zip(*M))),
             'tree dependence')
        if not a:
            need(not any(dot(y,b)for b in zip(*P)),'projected null')
            if min(y)>0:
                need(rank([[sum(p[i]*p[j]*k for p,k in zip(P,y))for j in range(16)]
                           for i in range(16)])==7,'soft Hessian')
        return y
    if v==0:
        y=check([0,0,-1,0])
        need(min(y)>0 and sum(y[:4])==5,'A positive null')
        n=sum(y[4:])
        val=lambda u:(u-1)**5*(u+1)**n
        j={7:130974,8:126947}[n]
        need(val(F(j,100000))<1<val(F(j+1,100000)),'A bracket')
        for s in [F(j,100000),F(j+1,100000)]:
            need(min(check([0,0,-s,0],1))>0,'A endpoints')
        return
    r0=check([0,-1,0,0])
    u0=check([1,-1,0,0])
    need(rank([r0,u0])==2 and min(add(r0,u0))>0,'B kernel')
    need(add(r0,u0)==tuple(check([1,-2,0,0])),'B positive null')
    def values(r,u):
        f=check([u,-u-r-1,0,0],1)
        need(min(f)>0,'B endpoints')
        h0=add(r0,u0)
        return tuple(prod(F(a,b)**c for a,b,c in zip(f,h0,k))for k in (r0,u0))
    a,b=values(F(55203,100000),F(38071,100000))
    c,d=values(F(55205,100000),F(38069,100000))
    need(a<1<c and d<1<b,'B opposite corners')


def expected():
    rows=[]
    def put(tag,l):
        rows.append('U44 '+tag+' '+' '.join(map(str,l)))
    for t in range(5):
        put('support',support(t))
    for v,h in arms:
        orbit(v,h)
        put('grid',grid(v,h))
    for v,h in arms:
        put('exact',exact(v,h))
    put('weak',weak())
    return rows+['U44 fail 0']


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
    need(s.count("starting Research (22056 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U44 ")]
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
    print("PASS U44. Corrected moments, stabilizers and weak-pair control.")


if __name__=="__main__":
    main()
