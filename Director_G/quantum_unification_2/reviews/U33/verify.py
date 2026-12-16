"""U33. Higgs projection and filtered extensions for U29 B. Python 3.10+."""
from hashlib import sha256
from fractions import Fraction as F
from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import prod
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP = "U33_Filtration"
PINS = {
    "loader": "9e0046b0f9c083a8f7151af7ebf61f726531fc85b20c8d2897dc22a21496e76c",
    "disk": "3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65",
    "kernel": "52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550",
    "elf": "bd64c1d67c0cc4ef8b0ccc0a8f2df4627eae306304b2367e4b9cfad82eabc616",
    "source": "099a4db6958b6263740466531d9a3b62f08f6758b7bf90f76582884ce2215fdf",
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
H=[[0,0,1,1,2],[1,1,-1,-1,-2],[-1,0,-2,0,1],[0,-1,2,0,-1]]
TA=(0,1,-1,1,0,-1,1,1)
TB=(0,0,1,-1,0,0,0,0)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def neg(x):
    return tuple(-a for a in x)


def chi(x):
    return (prod(k+1 for k in x)-prod(k-1 for k in x))//4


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
        need(d[0]==d[3],'hidden rank hypothesis')
        return 0
    need(not ambient(s,2,p) or not ambient(d,2,p),'no unspecified ranks')
    return ambient(d,1,p)+ambient(s,2,p)


def hidden(t):
    products=[dot(t,z) for z in H]
    count=Counter()
    comm=0
    for root in R:
        d=tuple(dot(root,z)//2 for z in H)
        p=dot(t,root)//2%2
        m=dynkin(root,(w,b,c))
        nm=h1(d,p)
        if not any(d):
            need(not p,'hidden projection')
            comm+=1
        if min(m)>=0 and nm:
            need(sum(m)<=1,'hidden label')
            count[dot(m,(1,2,3))]+=nm
        need(nm-h1(neg(d),p)==-chi(d),'hidden chirality')
    # At each fixed point use Q of the entire shifted element, not
    # just the affine test on the four column pairings.
    fail=[]
    for swap in (0,1,1):
        bad=0
        for bits in product(range(2),repeat=4):
            left=[dot(bits,z) for z in V]+[0,swap,swap]
            right=[dot(bits,z) for z in zip(*H)]+[0]*3
            right=add(right,[swap*i for i in t])
            bad+=((dot(left,left)+dot(right,right))//2)%2
        fail.append(bad)
    need(comm==12 and [count[i] for i in range(4)]==[15,0,4,4],'D3')
    return [*products,*fail,comm]+[count[i] for i in range(4)]


def visible():
    out=[]
    for i,j in permutations(range(5),2):
        d=add(V[j],neg(V[i]))
        z=h1(d,0)
        if z:
            need(z==ambient(d,1,0),'nonambient arrow')
            out.extend((10*(i+1)+j+1,z))
    need(out==[14,3,23,3,53,1,54,1],'arrows')
    for i,j in combinations(range(5),2):
        d=add(V[i],V[j])
        if (i,j)==(0,1):
            need(ambient(shift(d),2,1)==2 and ambient(d,2,1)==2,'weak dimensions')
        else:
            need(-1 in d,'acyclic pair over ambient')
            if j==4 or (i,j) in ((0,3),(1,2)):
                need(1 in d,'acyclic shift')
    need(all(-1 in d for d in V) and all(1 in V[i] for i in (2,3)),'singletons')
    return out


def chamber():
    # Ordinary example and corrected effective test, in units r/2.
    t=[F(19,20),F(41,37),F(1),F(1)]
    X=[4*sum(j*k for j,k in combinations(t[:i]+t[i+1:],2)) for i in range(4)]
    r=F(78,185)
    need([x-X[1] for x in X]==[3*r,0,2*r,2*r],'Kahler')
    need(4*r<12*min(t)**2,'gap')
    out=[]
    for s in (0,1,2,3):
        e=s*r/8
        x=add(X,[-2*e,2*e,-2*e,-2*e])
        mu=[dot(x,z)*2/r for z in V]
        need(all(q.denominator==1 for q in mu) and sum(mu)==0,'trace')
        arrows=[(0,3),(1,2),(4,2),(4,3)]
        ex=[]
        for n in range(1,5):
            for J in combinations(range(5),n):
                if all(v in J or u not in J for u,v in arrows):
                    ex.append(sum(mu[i] for i in J))
        out.extend((len(ex),int(max(ex)),sum(q>=0 for q in ex)))
    return out


def flatten(X,Y):
    words=list(product(range(3),repeat=2))
    u={(0,0):Y,(0,2):X,(2,0):-X,(2,2):-Y}
    def coeff(i,j,k,l):
        return 2*(X**2+Y**2)*int((i,j)==(k,l))-u.get((i,j),0)*u.get((k,l),0)
    M=[[coeff(i,j,k,l) for k,l in words] for i,j in words]
    alt=[[coeff(i,j,k,l) for j,k in words] for i,l in words]
    need(rank(M)==8 and all(dot(row,[u.get(z,0) for z in words])==0
                            for row in M+list(zip(*M))),'null')
    aa=0
    for p in (0,1):
        for q in (0,1):
            aa+=(-1)**q*u.get((p+q,2-p-q),0)
    need(aa==2*X,'charged product')
    return [rank(M),rank(alt),aa]


# Ordered Čech total complex on four copies of the two-chart cover.
# A cochain key is a four-tuple (patch, power).  Patch 2 means overlap.
base=(-4,-4,0,0)
ad=(1,2,0,-3)
bd=(1,2,-3,0)
da,db=add(base,ad),add(base,bd)
top=add(da,bd)


def insert(z,i,t):
    return z[:i]+(t,)+z[i+1:]


def acc(out,z,v):
    s=out.get(z,0)+v
    if s:
        out[z]=s
    else:
        out.pop(z,None)


def plus(*vs):
    ans={}
    for w in vs:
        for z,v in w.items():
            acc(ans,z,v)
    return ans


def negative(v):
    return {z:-c for z,c in v.items()}


def sign(z,i):
    return (-1)**sum(p==2 for p,_ in z[:i])


def delta(v,d):
    out={}
    for z,t in v.items():
        for i,(p,e) in enumerate(z):
            if p==2:
                continue
            need(e>=0 if p==0 else e<=d[i],'patch bound')
            acc(out,insert(z,i,(2,e)),t*(2*p-1)*sign(z,i))
    return out


def reduction(v,d,reverse=False):
    # 1 - projection = delta h + h delta.  On a zero-degree cochain
    # use either valid copy of each global coefficient.
    pi=v
    hv={}
    for i in (range(3,-1,-1) if reverse else range(4)):
        keep={}
        for z,t in pi.items():
            p,e=z[i]
            if p==2:
                if d[i]<e<0:
                    acc(keep,z,t)
                else:
                    j=int(e<0 or (reverse and e<=d[i]))
                    acc(hv,insert(z,i,(j,e)),(2*j-1)*t*sign(z,i))
            elif 0<=e<=d[i] and p==int(not reverse):
                for j in (0,1):
                    acc(keep,insert(z,i,(j,e)),t)
        pi=keep
    need(not delta(v,d),'closed source')
    need(plus(delta(hv,d),pi)==v,'contraction')
    return pi,hv


def hit(t,ax,A):
    # The bundle differential in z or w uses the value on patch one.
    ans={}
    for z,v in t.items():
        if z[ax]!=(1,0):
            continue
        for i in (0,1):
            for j in range(3):
                s=A[2-j if i else j]*(-1)**i
                p,q=z[0]
                r,h=z[1]
                a=((p,q+i),(r,h+j))+z[2:]
                acc(ans,insert(a,ax,(2,-1-((1+i+j)%2))),sign(z,ax)*v*s)
    return ans


def seed(X,Y):
    v={}
    for i,j,t in [(0,0,Y),(0,2,X),(2,0,-X),(2,2,-Y)]:
        for a,b in product((0,1),repeat=2):
            acc(v,((2,-1-i),(2,-1-j),(a,0),(b,0)),t)
    return v


def obstructions(X,Y,A,B,reverse):
    u=seed(X,Y)
    au=hit(u,3,A)
    bu=hit(u,2,B)
    need(not plus(hit(au,2,B),hit(bu,3,A)),'commuting transitions')
    left,H=reduction(au,da,reverse)
    right,K=reduction(bu,db,reverse)
    need(bool(left)==bool(Y*A[0]+X*A[2]),'first a')
    need(bool(right)==bool(Y*B[0]+X*B[2]),'first b')
    if left or right:
        return None
    source=plus(hit(negative(H),2,B),hit(negative(K),3,A))
    end,primitive=reduction(source,top,reverse)
    expected={}
    rho=Y*(A[1]*B[0]-A[0]*B[1])
    for s,t in product((0,1),repeat=2):
        acc(expected,((2,-1),(s,0),(2,-1-t),(2,t-2)),rho)
    need(end==expected,('second',X,Y,A,B,end,expected))
    if not end:
        need(not plus(source,delta(negative(primitive),top)),'full lift')
    return rho


def test(X,Y):
    vectors=list(product((-1,0,1),repeat=3))
    yes=nonzero=primary=seconds=total=0
    for A,B in product(vectors,repeat=2):
        t=obstructions(X,Y,A,B,False)
        if t is None:
            primary+=1
            continue
        need(obstructions(X,Y,A,B,True)==t,'chart choice')
        if t:
            seconds+=1
            total+=t*t
        else:
            yes+=1
            nonzero+=int(any(A) and any(B))
    return [X,Y,*flatten(X,Y),primary,seconds,yes,nonzero,total]


def inverse_image(M,v):
    # Square invertible rational system. Independent of any guessed vector.
    N=[[F(t) for t in row+[x]] for row,x in zip(M,v)]
    n=len(M)
    for j in range(n):
        k=next(i for i in range(j,n) if N[i][j])
        N[j],N[k]=N[k],N[j]
        N[j]=[t/N[j][j] for t in N[j]]
        for i in range(n):
            if i!=j:
                N[i]=[a-N[i][j]*b for a,b in zip(N[i],N[j])]
    x=[row[-1] for row in N]
    need(all(dot(row,x)==v[i] for i,row in enumerate(M)),'solve')
    return x


def texture_model(h,g):
    words=list(product(range(3),repeat=2))
    def entry(i,j,k,l):
        a=int(abs(i-j)==2)
        b=int(abs(k-l)==2)
        c=int(k==l and k!=1)
        return 2*int((i,j)==(k,l))+a*(g*c-(1-i)*(1-k)*(b+h*c))
    main=[[entry(i,j,k,l) for k,l in words] for i,j in words]
    alt=[[entry(i,j,k,l) for j,k in words] for i,l in words]
    for i,j,k,l in product(range(3),repeat=4):
        e=entry(i,j,k,l)
        need(not e or (not (i+j+k+l)%2 and e==entry(2-i,2-j,2-k,2-l)),'invariance')
    def kernel(d):
        return [(1-i)*(int(abs(i-j)==2)+d*int(i==j)) for i,j in words]
    need(all(not dot(row,kernel(0)) for row in main),'right kernel')
    need(all(not dot(row,kernel(h)) for row in zip(*main)),'left kernel')
    need(rank(main)==8 and rank(alt)==9,'flattenings')
    # Add a rank-one matrix in the nontrivial block to solve on
    # the trivial sector, then check directly against the original map.
    inv=[[x+kernel(h)[i]*kernel(0)[j] for j,x in enumerate(row)]
         for i,row in enumerate(main)]
    def projection(A):
        # Multiply D13 by b. Project to H^2(12 dual) via the
        # negative z and w factors, then contract the shifted lift.
        t=defaultdict(int)
        for p,q,r in product(range(2),range(3),range(2)):
            if (p+q+r)%2:
                continue
            t[p+r,q]+=(-1)**(p+r)*A[2-q if p else q]
        rhs=[t[x] for x in words]
        need(rhs==[A[0],0,A[2],0,-2*A[1],0,A[2],0,A[0]],'arrow cup')
        x=inverse_image(inv,rhs)
        need([dot(row,x) for row in main]==rhs,'trivial sector')
        traces=[]
        for e in (-1,1):
            value=sum(e**(i+j)*x[words.index((i+j,2-i-j))]
                      for i,j in product(range(2),repeat=2))
            need(value.denominator==1,'integral test trace')
            traces.append(int(value))
        return traces
    coeffs=[projection(A) for A in [(1,0,0),(0,1,0),(0,0,1)]]
    a=(1,0,-h)
    mid=(0,1,0)
    for A in (a,mid):
        need(obstructions(1,h,A,A,False)==0,'surviving direction')
    traces=projection(a)+projection(mid)
    need(traces==[-h-g,-h-g,2,-2],'traces')
    if h==0:
        need((traces[0]*traces[3]-traces[1]*traces[2])==4*entry(0,2,0,0),
             'fixed-point determinant')
    # Additional rank and fixed-point witnesses, no smoothness
    # assertion for any particular sparse rank matrix.
    if g:
        def enlarged(i,j,k,l):
            x=int(abs(i-j)==2)
            y=int(i==j and i!=1)
            return (entry(i,j,k,l)+(1 if h else 2)*(y-h*x)*int(k==l and k!=1)
                    +y*int(abs(k-l)==2))
        D=[[enlarged(i,j,k,l) for k,l in words] for i,j in words]
        E=[[enlarged(i,j,k,l) for j,k in words] for i,l in words]
        need((rank(D),rank(E))==(8,9),'augmented ranks')
        need(all(not dot(row,kernel(0)) for row in D),'augmented right')
        need(all(not dot(row,kernel(h)) for row in zip(*D)),'augmented left')
        if h:
            need(sum((2*row[0]+2*row[8]) for row in (D[0],D[8]))+
                 sum(row[0]+row[8] for row in (D[2],D[6]))==0,'mixed condition')
        for bits in product(range(2),repeat=4):
            need(enlarged(*(2*z for z in bits)),'d fixed')
            for cross in (0,1):
                total=0
                for powers in product(range(3),repeat=4):
                    q=enlarged(*powers)
                    need(not q or (not sum(powers)%2 and
                         q==enlarged(*(2-k for k in powers))),'even')
                    total+=q*(-1)**(dot(bits,powers)+cross*(sum(powers)//2))
                need(total,'j or dj fixed')

    return [h,g,entry(0,2,0,0),rank(main),rank(alt),*traces],[z[0] for z in coeffs]


def triangles():
    def block(v,y):
        return [r for r in R if tuple(dot(r,i)//2 for i in zip(*V))==tuple(v)
                and dot(r,Y)==2*y]
    k=add(V[0],V[1])
    def triangle(L,M,N):
        return sum(neg(add(i,j)) in N for i,j in product(L,M))
    for i,j in product((0,1,4),repeat=2):
        x=triangle(block(neg(V[i]),1),block(neg(V[j]),-4),block(k,3))
        need(x==(6 if {i,j}=={0,1} else 0),'up')
    for a1,b1,c1,n in [(1,2,-3,6),(6,-3,-3,2),(-4,2,2,6)]:
        x=triangle(block(neg(V[4]),a1),block(neg(add(V[2],V[3])),b1),block(neg(k),c1))
        need(x==n,'down, lepton and baryon tensors')
    for j in (0,1):
        d=neg(add(V[j],V[j+2]))
        toward=block(add(V[j+2],neg(V[1-j])),0)
        target=block(neg(k),2)
        need(any(add(e,f) in target for e in block(d,2) for f in toward),
             'extension bracket')



def extra_controls():
    # Third hidden choice, original e6-e7 on swap. Verify by direct
    # substitution at the fixed points and count the surviving roots.
    z=(0,0,0,0,0,1,-1,0)
    for bits in product(range(2),repeat=4):
        for swap in (0,1):
            l=[dot(bits,x) for x in V]+[0,swap,swap]
            r=add([dot(bits,x) for x in zip(*H)]+[0]*3,[swap*y for y in z])
            need((dot(l,l)+dot(r,r))%4==0,'first swap')
    need(sum(not dot(r,z)%4 and not any(dot(r,h) for h in H) for r in R)==4,
         'first swap roots')
    # The determinant of the two dangerous traces on the U29
    # primary plane is fixed by T_10 for a general trivial block.
    cases=0
    for z in product((-1,0,1),repeat=9):
        a,b1,c1,d,e,f,g,h,i=z
        determinant=a*(e*i-f*h)-b1*(d*i-f*g)+c1*(d*h-e*g)
        if not determinant:
            continue
        w=(b1*f-c1*e,c1*d-a*f,a*e-b1*d)
        # adj(T)_{10}, adj(T)_{20}, adj(T)_{12}, adj(T)_{22}.
        s,t,r,q=f*g-d*i,d*h-e*g,w[1],w[2]
        need((2*s-2*t)*(-4*r-4*q)-(-4*r+4*q)*(2*s+2*t)==16*d*determinant,
             'adjugate trace')
        cases+=1
    need(cases==11808,'nondegenerate blocks')


def expected():
    extra_controls()
    rows=[]
    def emit(key,values):
        rows.append('U33 '+key+' '+' '.join(map(str,values)))
    for t,z in [(TA,[0,8,8]),(TB,[0,0,0])]:
        v=hidden(t)
        need(v[4:7]==z,'fixed points')
        emit('hidden',v)
    emit('arrows',visible())
    emit('chamber',chamber())
    triangles()
    for h,g in [(1,0),(0,1),(1,1),(2,-3)]:
        emit('weak',test(h,g))
    v,coeffs=texture_model(0,0)
    need(coeffs==[0,2,1],'trivial sector witness')
    emit('texture',coeffs)
    emit('test',v)
    for h,g in [(0,1),(2,-2)]:
        emit('test',texture_model(h,g)[0])
    return rows+['U33 fail 0']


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
    need(s.count("starting Research (14120 bytes, SHA-256 "+meta["elf"]+")") == 1, "ELF")
    need(s.count("Research ended ") == 1 and s.count("Research ended DONE: exit 0 ") == 1 and
         "ended FAULT" not in s and "KERNEL STOPPED:" not in s, "exit")
    payload = [t for t in s.splitlines() if t.startswith("U33 ")]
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
    print("PASS U33. Hidden lift, stability, Higgs locus and cubic tests.")


if __name__=="__main__":
    main()
