"""U20. Forward color and weak extension tests. Python 3.10+."""
from hashlib import sha256
import json
from pathlib import Path

from itertools import product
from fractions import Fraction as F
from functools import cache

ROOT = Path(__file__).resolve().parent
APP = "U20_Forward"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "bbd2d7511a15c6acfa03b194620a8fec7f696c2035e00db3267e3fe1b6e01a37",
    "source": "68454b94d84309bdab75ccacaefc883bb3d613755a96c90e3004f8c585c2e014",
}


D=[(),(1,0,0,-3),(0,-1,2,1),(0,0,-1,1),(1,-1,-3,3),(-1,0,3,0),(-1,2,-1,-2)]

def line(*ijs):
    return tuple(sum((D[abs(i)][q] if i>0 else -D[abs(i)][q]) for i in ijs) for q in range(4))

def bd(L): return tuple(a-2 for a in L)

@cache
def basis(L,c):
    q=sum(a<0 for a in L)
    t=[abs(a+1) for a in L]
    out=[]
    for x in product(*(range(a) for a in t)):
        if (sum(x)+q)%2!=c//2: continue
        y=tuple(a-1-i for a,i in zip(t,x))
        swap=(-1)**(c%2+q)
        if x<y: out.append({x:1,y:swap})
        if x==y and swap==1:out.append({x:1})
    return out

def vec(v,c):
    return {k:t*x for a,t in zip(v,c) if t for k,x in a.items()}

def cup(fun,*args):
    def atom(term):
        d=fun(*(k for k,x in term))
        if not d:return 0
        for k,x in term:d*=x
        return d
    return sum(atom(term)for term in product(*(b.items() for b in args)))

def det(a):
    n=len(a)
    if n==0:return 1
    return sum((-1)**j*d*det([r[:j]+r[j+1:]for r in a[1:]])for j,d in enumerate(a[0])if d)
# Color leading minor, chart changes add a first-row multiple.

def test(f,g,q,A,x,chart=0):
    l=f^g
    a=vec(basis(line(1,-4),f),A)
    xx=vec(basis(bd(line(5,-6)),q),x)
    r45=basis(line(-4,-5),l)
    r15=basis(line(-1,-5),g)
    u=basis(line(4,6),l^q)
    def row(y,v,z):
        i,l,h,w=y
        _,j,r,p=v
        _,m,k,_=z
        return int(m==j+l and r==k and p==w)
    def der(y,b,v,z):
        _,_,n,w=y
        _,d,s,t=b
        _,j,r,p=v
        _,m,k,_=z
        return (int(s<=r)-int(s>n+chart)) * int(m==d+j and k+s==n+r+1 and w+p==t)
    return [[cup(row,b,v,xx) for v in u] for b in r45]+[[cup(der,b,a,v,xx) for v in u]for b in r15]




def need(ok,where):
    if not ok: raise ValueError(where)

CX=(3,5,-1,1,1,-2,6)
PX=(5,2,4,7,4,1,2,2)
P=dict(zip(product((0,2),repeat=4),PX+PX[::-1]))


def mod(d):
    return (d.numerator*pow(d.denominator,-1,1009))%1009


def reduce_mat(H,left=None):
    B=[[F(x)for x in r]for r in H]
    n=len(B)
    piv=[]
    leading=1
    for i in range(len(B[0]) if left is None else left):
        r=len(piv)
        if r==n:break
        j=next((j for j in range(r,n)if B[j][i]),None)
        if j is None:continue
        if j!=r:B[r],B[j]=B[j],B[r];leading=-leading
        piv.append(i)
        leading*=B[r][i]
        B[r]=[x/B[r][i] for x in B[r]]
        for j in range(n):
            if j!=r and B[j][i]:
                B[j]=[x-B[j][i]*y for x,y in zip(B[j],B[r])]
    return B,piv,leading

def subker(G,tail):
    R,piv,d=reduce_mat(G,len(G))
    need(len(piv)==len(G) and len(R[0])==len(G)+len(tail),'pivot')
    vec=[-sum(x*y for x,y in zip(row[len(G):],tail))for row in R]+list(tail)
    need(all(not sum(x*y for x,y in zip(row,vec))for row in G),'kernel')
    return vec,d


@cache
def direction(f,g):
    c=vec(basis(bd(line(4,-5)),f^g),CX)
    A=basis(line(1,-4),f)
    B=basis(line(5,-1),g)
    BM=basis(bd(line(5,-1)),g)
    def ordinary(a,b,c):
        _,d,s,t=a
        i,_,l,m=b
        _,n,o,p=c
        return int((d,s+l,t)==(n,o,m+p))
    def shifted(a,b,c):
        _,d,s,t=a
        i,_,l,m=b
        _,n,o,p=c
        z=n+1-d
        return (2*d-z)*P.get((i,z,o-s-l,t-m-p),0)
    G=[[cup(action,a,b,c)for a in A] for action,bb in ((ordinary,B),(shifted,BM[:-1])) for b in bb]
    return subker(G,[1,2,3,4])


@cache
def adjacent(f,g,h):
    a=vec(basis(line(1,-4),f),direction(f,g)[0])
    U=basis(line(4,-2),h)
    D2=basis(bd(line(2,-1)),f^h)
    def S(a,p,b):
        _,d,s,t=a
        i,_,r,v=p
        l,y,_,w=b
        return int((d,s,t,i)==(y,r,v+w,l))
    G=[[cup(S,a,p,b)for p in U]for b in D2]
    return subker(G,[1,2,3])


def hit(f,g,h,q):
    p=vec(basis(line(4,-2),h),adjacent(f,g,h)[0])
    u=f^g^q
    H=basis(line(2,-6),u^h)
    D6=[v for v in basis(bd(line(6,-4)),u) if next(iter(v))[0]==1]
    def S(p,e,b):
        i,_,r,s=p
        j,l,k,v=e
        _,m,_,w=b
        return int((i+j,r,l,s+v)==(1,k,m,w))
    G=[[cup(S,p,e,b)for e in H]for b in D6]
    return G


# Obstruction in H^2(-56) via the dual second derivative.

def tau2(f,g,q):
    a=vec(basis(line(1,-4),f),direction(f,g)[0])
    c=vec(basis(bd(line(4,-5)),f^g),CX)
    U=[u for u in basis(bd(line(5,6)),q) if next(iter(u))[0]!=1]
    B=basis(line(-1,-6),g^q)
    def second(b,a,c,u):
        _,_,Z,W=b
        _,d,s,t=a
        _,n,o,p=c
        x,_,_,l=u
        r=l+1+t-p-W
        return P.get((x,1+n-d,o-Z-s,r),0)*(1-2*d)*(int(W<=l)-int(r<=l))
    return [cup(second,b,a,c,U[0]) for b in B]


# Ordered tensor Cech replay. x-degree positive terms are tagged by exponent, no x overlap.
# Component stores y,z,w degrees, Laurent exponents, chart state per factor.
# -1 = C^1, 0 or 1 = C^0 on that vertex, 2 = same C^0 value on both.

@cache
def times(L,R):
    k,e,t=L
    k2,e2,t2=R
    u=[]
    m=1
    for i,(a,b) in enumerate(zip(t,t2)):
        if b==-1 and t[i+1:].count(-1)%2: m=-m
        if a==2:u.append(b)
        elif b==2:u.append(a)
        elif (a,b) in ((0,-1),(-1,1)):u.append(-1)
        elif a==b and a!=-1:u.append(a)
        else:return 0,None
    return m,(tuple(a+b for a,b in zip(k,k2)),tuple(a+b for a,b in zip(e,e2)),tuple(u))


@cache
def primitive(L,order,side):
    k,e,t=L
    for i in order:
        left,right=e[i]>=0,e[i]<=k[i]
        if t[i]==-1:
            if left or right:
                j=1 if right and (not left or side==0) else 0
                m=(-1)**(t[:i].count(-1)+1-j)
                return m,(k,e,t[:i]+(j,)+t[i+1:])
        else:
            if not left or not right or t[i] not in (side,2):return 0,None
            t=t[:i]+(2,)+t[i+1:]
    return 0,None


def contract(b,a,c,u,order,side):
    _,_,Z,W=b
    _,d,s,t=a
    _,n,o,p=c
    i,_,_,j=u
    y,z,w=1+n-d,o-Z-s,1+j+t-W-p
    coeff=P.get((i,y,z,w),0)
    if not coeff:return 0
    B=((-2,1,5),(-1,Z,W),(-1,2,2))
    A=((1,3,-6),(d,s,-1-t),(2,2,-1))
    C=((-3,-8,1),(-1-n,-1-o,p),(-1,-1,2))
    Q=((2,2,2),(y,z,w),(2,2,2))
    def ev(*word):
        m=1
        stack=[]
        for token in word:
            if token=='h':
                r,t=primitive(stack.pop(),order,side)
            elif token=='*':
                v=stack.pop()
                r,t=times(stack.pop(),v)
            else:
                stack.append(token)
                continue
            if not r:return 0
            stack.append(t)
            m*=r
        k,e,t=stack[0]
        need(k==(-2,-2,2) and e==(-1,-1,j),'test exponents')
        return m*int(t[:2]==(-1,-1) and t[2] in (side,2))
    return coeff*(ev(B,A,'*','h',Q,C,'*','h','*')
                  +ev(B,A,Q,C,'*','h','*','h','*')
                  +ev(B,Q,A,C,'*','h','*','h','*')
                  +ev(Q,B,A,'*','h',C,'*','h','*')
                  +ev(Q,B,A,C,'*','h','*','h','*'))



def modular(M):
    a=[[mod(x)for x in row]for row in M]
    r=0
    d=1
    for j in range(len(a[0])):
        if r==len(a):break
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:continue
        if pivot!=r:
            d=-d
            a[pivot],a[r]=a[r],a[pivot]
        d=d*a[r][j]%1009
        v=pow(a[r][j],-1,1009)
        for i in range(r+1,len(a)):
            if not a[i][j]:continue
            z=a[i][j]*v%1009
            a[i]=[(x-z*y)%1009 for x,y in zip(a[i],a[r])]
        r+=1
    return r,d%1009


@cache
def weak(f,g,q,s):
    A=vec(basis(line(1,-4),f),direction(f,g)[0])
    X=vec(basis(bd(line(5,-6)),q),[2,3] if q else [1,0,0])
    U=basis(line(4,6,3),f^s)
    Y=basis(bd(line(-1,-6,-3)),s)
    B=basis(line(-4,-5,-3),f^s^q)
    Z=basis(line(-1,-5,-3),s^q)
    def one(a,u,b):
        return int((a[1]+u[1],a[2],a[3])==(b[1],u[2],u[3]+b[3]))
    def two(b,u,x):
        return int((b[1]+u[1],b[2]+x[2],b[3])==(x[1],u[2],u[3]))
    def three(a,u,b,x):
        return (int(a[2]<u[2])-int(a[2]>0))*int((a[1]+u[1],a[2]+x[2],a[3])==(x[1],u[2]+1,b[3]+u[3]))
    J=[[cup(one,A,u,b)for u in U]for b in Y]
    M=[[cup(two,b,u,X)for u in U]for b in B]
    N=[[cup(three,A,u,b,X)for u in U]for b in Z]
    if s and s!=q:
        # Assign both ambiguous Laurent powers of the row primitive
        # to the other chart. This can only add direct rows modulo A_R.
        def other(a,u,b,x):
            return (int(a[2]<u[2])-int(a[2]>2))*int((a[1]+u[1],a[2]+x[2],a[3])==(x[1],u[2]+1,b[3]+u[3]))
        L=[[cup(other,A,u,b,X) for u in U] for b in Z]
        need(det(J+M+L)==det(J+M+N),'weak primitive ambiguity')
    return J,M,N

@cache
def weak_action(t,u,v):
    # t=f^s, u=chi(2-6), v=chi(24R)
    E=basis(line(2,-6),u)
    U=basis(line(4,6,3),t)
    Y=basis(bd(line(-2,-4,-3)),v)
    def action(e,a,b):
        return int((e[0],e[1],e[2],e[3]+a[3])==(b[0],a[1],a[2],b[3]))
    return [[cup(action,e,a,b)for e in E] for b in Y for a in U]
# Adjoin arbitrary row multiples of the weak source matrix.

def augmented(f,g,h,q,s,H):
    J=weak(f,g,q,s)[0]
    E=weak_action(f^s,h^f^g^q,s^h^g^q)
    M=[r+[0]*3*len(J)for r in H]
    for i,r in enumerate(E):
        M.append(r+[int(i//6==k)*a[i%6]for k in range(3)for a in J])
    # Separate control. Restrict G to the rational right kernel of A_R.
    # Divide only by pivot entries which are units modulo the replay prime.
    R,piv,div=reduce_mat(J)
    need(len(piv)==len(J) and mod(div),'weak source pivots')
    compressed=H[:]
    for j in range(6):
        if j in piv: continue
        coeff=[mod(row[j]) for row in R]
        for i in range(0,18,6):
            V=E[i+j][:]
            for p,d in zip(piv,coeff):
                if d: V=[a-d*b for a,b in zip(V,E[i+p])]
            compressed.append(V)
    need(modular(compressed)[0]==3+3*(6-len(piv)),'weak restriction')
    return modular(M)


@cache
def weak_p(f,g,h,l):
    p=vec(basis(line(4,-2),h),adjacent(f,g,h)[0])
    U=basis(bd(line(2,5,3)),l^f^g)
    Y=basis(line(-4,-5,-3),l^f^g^h)
    def mul(p,u,y):
        return int((p[0],u[1],p[2],p[3])==(u[0],y[1],u[2]+y[2],y[3]))
    return [[cup(mul,p,u,y)for u in U]for y in Y]


@cache
def weak_c(l,j):
    c=vec(basis(bd(line(4,-5)),j),CX)
    U=basis(bd(line(2,5,3)),l^j)
    Y=basis(bd(line(-2,-4,-3)),l)
    def mul(c,u,y):
        i,d,k,_=u
        l,_,_,z=y
        _,n,r,p=c
        return sum((x-1)*a*P.get((1+i+l-x,1+n+d-b,r-k-t,z-p-w),0)
                   for (x,b,t,w),a in P.items() if b>n)
    return [[cup(mul,c,u,y)for u in U]for y in Y]


def weak_record(f,g,h,q,H):
    out=[]
    for s in range(4):
        J,M,N=weak(f,g,q,s)
        n=int(s!=0)
        m=int(s!=q)
        need((len(J),len(M),len(N))==(3-n,3,m),'weak counts')
        need(rank(J)==len(J),'weak source')
        l=s^g^h^q
        need(abs(det(weak_c(l,f^g)))==703080 and det(weak_p(f,g,h,l))!=0,'weak isomorphisms')
        r,d=augmented(f,g,h,q,s,H)
        need(r==21 and d!=0,'affine weak action')
        out.append(d)
        if not h and n and m:
            L=J+M+N
            t=mod(det(L))
            need(t!=0,'weak row')
            out.append(t)
    return out



@cache
def obstruction(l,q):
    c=vec(basis(bd(line(4,-5)),l),CX)
    X=basis(bd(line(5,-6)),q)
    Y=[u for u in basis(bd(line(6,-4)),l^q) if next(iter(u))[0]==1]
    def coeff(c,x,y):
        _,n,o,p=c
        _,j,k,_=x
        _,L,_,h=y
        return sum((i-1)*a*P.get((2-i,1-L+n+j-v,o-z-k,h-w-p),0)
                   for (i,v,z,w),a in P.items() if v>n)
    return [[cup(coeff,c,x,y) for x in X]for y in Y]


def wedge(f,g):
    c=vec(basis(bd(line(4,-5)),f^g),CX)
    s=basis(line(1,5),g)
    r=basis(line(-1,-4),f)
    def coeff(c,x,y):
        _,n,o,p=c
        _,_,j,w=x
        _,i,k,_=y
        return int((i,j+k,w)==(n,o,p))
    return [[cup(coeff,c,x,y)for x in s]for y in r]


def split56(q):
    s=basis(bd(line(5,6)),q)
    r=basis(line(5,6),q)
    def coef(v,y):
        _,j,k,_=next(iter(y))
        return sum(d*P.get((i,j,k,l),0)for (i,_,_,l),d in v.items())
    return [[coef(v,y)for v in s]for y in r]


def split46minus(q):
    s=basis(bd(line(4,-6)),q)
    r=basis(line(4,-6),q)
    def coef(v,y):
        e,j0,_,w=next(iter(y))
        return sum(d*P.get((e,j-j0,k,w-l),0)for (_,j,k,l),d in v.items())
    return [[coef(v,y)for v in s]for y in r]


def rank(m):
    return len(reduce_mat(m)[1])


def controls():
    counts={}
    for o,j,r,z,k,l in product(range(4),repeat=6):
        if o^j^r^z^k^l:continue
        f,g,h,q=z^o,o^k,z^j,k^l
        need(r==o^h^q,'determinant')
        t=(f,g,h,q)
        counts[t]=counts.get(t,0)+1
    need(len(counts)==256 and set(counts.values())=={4},'marked multiplicities')
    for q in range(4):
        need(rank(split56(q))==[2,2,0,0][q],'split multiplication 56')
        need(rank(split46minus(q))==6,'split multiplication 4-6')
        for l in range(4):
            C=obstruction(l,q)
            need(len(C)==3 and rank(C)==(2 if q else 3),'obstruction rank')
            need(abs(det(wedge(l,q))) in (8,24,80),'wedge map')
    for i,j in ((1,2),(1,3),(4,2),(4,3),(5,2),(5,3),(2,6),(2,3)):
        need(-1 in line(i,j) and -1 in bd(line(i,j)),'mixed pair')
    a,d=direction(0,0)
    need(mod(d)==24 and det(test(0,0,0,a,[1]))==F(-333912,875),'old control')
    need(det(test(0,0,1,[0]*10,[2,3]))==0,'dropped deformation')
    need(det(test(0,0,1,a,[0,0]))==0,'dropped class')
    need(tau2(0,0,2)[0]==F(15739,35),'new control')
    # In the q=0 overlap, use the old x and reproduce both weak stacks.
    for s,t in ((0,436),(1,192)):
        J,M,N=weak(0,0,0,s)
        need(mod(det(J+M+N))==t,'U18 overlap')
    need(rank([row[:2]for row in hit(0,0,0,1)])<3,'insufficient columns')


def expected():
    rows=[]
    for f,g,q in product(range(4),repeat=3):
        a,d=direction(f,g)
        x=[2,3] if q else [1,0,0]
        T=test(f,g,q,a,x)
        m=det(T)
        need(m==det(test(f,g,q,a,x,1)) and mod(m)!=0,'main minor')
        z=[0,0,0]
        if q in (2,3):
            z=tau2(f,g,q)
            need(mod(z[0])!=0,'second-order class')
            A=vec(basis(line(1,-4),f),a)
            C=vec(basis(bd(line(4,-5)),f^g),CX)
            U=basis(bd(line(5,6)),q)[0]
            for order,side in [((0,2,1),0),((2,1,0),1)]:
                check=[cup(lambda b,aa,c,u:contract(b,aa,c,u,order,side),b,A,C,U)
                       for b in basis(line(-1,-6),g^q)]
                need(check==z,'ordered total complex')
        row=[f,g,q,mod(m),*map(mod,z)]
        C=obstruction(f^g,q)
        for h in range(4):
            p,v=adjacent(f,g,h)
            H=hit(f,g,h,q)
            d2,d3=[mod(det([r[:2]+[r[j]] for r in H]))for j in (2,3)]
            need(mod(v)!=0 and (d2 or d3),'adjacent')
            target=[-sum(i*j for i,j in zip(r,x)) for r in C]
            R,piv,_=reduce_mat([r+[u] for r,u in zip(H,target)],16)
            e=[F(0)]*16
            for i,j in enumerate(piv):e[j]=R[i][-1]
            need(any(e) and [sum(i*j for i,j in zip(r,e)) for r in H]==target,'affine solve')
            if q:
                need(any(det([r+[s[j]] for r,s in zip(C,H)]) for j in piv),'fixed-e control')
            row+=[mod(v),d2,d3]
            if q:row+=weak_record(f,g,h,q,H)
        rows.append('U20 block '+' '.join(map(str,row)))
    return rows+['U20 fail 0']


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
    need(s.count("starting Research (33216 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U20 ")]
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
    print("PASS U20. Forward filtration, exterior pairs and second-order product.")


if __name__=="__main__":
    main()
