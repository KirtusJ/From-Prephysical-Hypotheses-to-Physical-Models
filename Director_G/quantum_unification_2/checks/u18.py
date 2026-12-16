"""Rational restrictions, modular comparison and controls for WeakPairs.md."""
from functools import lru_cache
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from u4s import A, C, D, P0, character, invert, mult, op, plus, minus
from u4t import atvec, elim, mod
from u4q import aa, bd, combine, dif, hit, ne2, neg, pair


def tri(i,j):
    return plus(pair(i,j),D[2])


@lru_cache(None)
def tr2(f,g,o):
    # o=chi1=chi2+chi4+chi3, Y->24.
    a,c=aa(f,g)
    L=character(bd(tri(2,5)),o^f^g)
    R=character(bd(neg(tri(2,4))),o)
    Ca=combine(character(bd(C),f^g),c)
    def raw(c,b,a):
        _,n,t,p=c
        i,j,k,_=b
        l,_,_,h=a
        z=0
        for (x,s,u,w),d in P0.items():
            if s>n:z+=(x-1)*d*P0.get((1+i+l-x,1+n+j-s,t-k-u,h-p-w),0)
        return z
    return [[op(Ca,u,v,raw)for u in L]for v in R]


@lru_cache(None)
def weakmat(f,g,r,x=(1,0,0)):
    a,c=aa(f,g)
    X=combine(character(bd(dif(5,6)),0),x)
    A0=combine(character(A,f),a)
    Us=character(tri(4,6),f^r)
    Vs=character(bd(neg(tri(1,6))),r)
    W45=character(neg(tri(4,5)),f^r)
    W15=character(neg(tri(1,5)),r)
    def m1(a,u,v):
        _,d,s,t=a
        _,j,r,p=u
        _,q,_,w=v
        return int(d+j==q and s==r and p+w==t)
    def m2(b,u,x):
        _,l,z,h=b
        _,j,r,p=u
        _,q,k,_=x
        return int(l+j==q and k+z==r and p==h)
    def m3(a,u,b,x):
        _,d,s,t=a
        _,j,r,p=u
        _,_,n,v=b
        _,q,k,_=x
        if s+k!=n+r+1 or t!=v+p or q!=d+j:return 0
        need(s!=r,'absent trace pole')
        return int(s<r)-int(s>n)
    def row(u,b):
        return sum(av*uv*bv*xv*m3(ai,ui,bi,xi)for ai,av in A0.items()for ui,uv in u.items()for bi,bv in b.items() for xi,xv in X.items())
    return [[op(A0,u,v,m1)for u in Us]for v in Vs]+[[op(b,u,X,m2)for u in Us]for b in W45]+[[row(u,b)for u in Us]for b in W15]


@lru_cache(None)
def e_to_U(f,g,h,o):
    r=g^o^h
    Us=character(tri(4,6),f^r)
    G=character(dif(2,6),h^f^g)
    T=character(bd(neg(tri(2,4))),o)
    def m(e,u,t):
        i,q,k,v=e
        _,j,r,p=u
        l,_,_,w=t
        return int(i==l and j==q and k==r and w==v+p)
    return [[[op(e,u,t,m) for e in G]for u in Us]for t in T]


def F25(f,g,h,o):
    r=g^o^h
    L=character(bd(tri(2,5)),o^f^g)
    v=combine(character(dif(4,2),h),ne2(f,g,h)[1]([1,2,3]))
    w=character(neg(tri(4,5)),f^r)
    def m(a,y,z):
        i,_,r,p=a
        l,j,k,_=y
        _,q,n,t=z
        return int(i==l and r==k+n and j==q and p==t)
    return [[op(v,y,z,m)for y in L]for z in w]


def kn(M):
    k,det,p=elim(M)
    need(k==len(M) and mod(det),"first map")
    require=len(M[0])
    free=[i for i in range(require)if i not in p]
    order=p+free
    t=lcm(*(x.denominator for row in M for x in row))
    a=[[row[i]*t for i in order]for row in M]
    _,R=invert(a)
    return [[-R[order.index(i)][k+j] if i in p else int(free[j]==i)for i in range(require)]for j in range(len(free))]

def rank_witness(A,H,E):
    # Projection to the kernel gives an exact 12 or 15 row test.
    free=kn(A)
    reduced=H+[atvec(D0,y) for D0 in E for y in free]
    z,d,_=elim(reduced)
    need(z==3+3*len(free) and mod(d),"kernel restriction")
    # Rebuild the guest's different (21 row, 22 or 25 column) test.
    # Keep the integer representatives of the fixed field elements.
    # The first independent columns are taken over the prime field.
    t=len(A)
    trial=[list(map(mod,row))+[0]*(3*t) for row in H]
    for i,U in enumerate(E):
        for j,D0 in enumerate(U):
            m=list(map(mod,D0))+[0]*(3*t)
            for u in range(t):
                m[16+i*t+u]=mod(A[u][j])
            trial.append(m)
    # Independent column echelon instead of row elimination.
    cols=list(zip(*trial))
    chosen=[]
    echelon={}
    for col in cols:
        w=list(col)
        for i,x in enumerate(w):
            if not x:continue
            if i in echelon:
                w[:]=[(a-x*b)%1009 for a,b in zip(w,echelon[i])]
            else:
                chosen.append(col)
                echelon[i]=[y*pow(x,-1,1009)%1009 for y in w]
                break
        if len(chosen)==21:break
    need(len(chosen)==21,"augmented")
    d=bareiss(chosen)%1009
    need(d,"minor")
    return d


def bareiss(A):
    """Integral determinant of the selected columns, transposed."""
    m=[list(v)for v in A]
    s=div=1
    n=len(m)
    for j in range(n-1):
        i=next(i for i in range(j,n) if m[i][j])
        if i!=j:
            m[i],m[j]=m[j],m[i]
            s=-s
        for i in range(j+1,n):
            for h in range(j+1,n):
                x,r=divmod(m[j][j]*m[i][h]-m[i][j]*m[j][h],div)
                need(not r,"integer division")
                m[i][h]=x
        div=m[j][j]
    return s*m[-1][-1]


def counts():
    for i,j in [(1,2),(1,4),(2,6),(5,6)]:
        need(-1 in tri(i,j) and -1 in bd(tri(i,j)),"acyclic")
    for r in range(4):
        m=int(bool(r))
        for d,s,h0,h1 in [(tri(1,6),0,3-m,0),(tri(1,6),1,0,3+m),
                           (tri(1,5),0,m,0),(tri(1,5),1,0,m)]:
            k=bd(d) if s else d
            need([mult(k,r,e) for e in range(2)]==[h0,h1],"index")
        for i,j,s,h0,h1 in [(4,6,0,6,0),(4,5,1,0,3)]:
            k=bd(tri(i,j)) if s else tri(i,j)
            need([mult(k,r,e) for e in range(2)]==[h0,h1],"secondary index")
    # The coordinate choices are in bijection with marked lifts.
    seen=set()
    for f,g,h,o in product(range(4),repeat=4):
        v=(o,o^f^h,o^h,o^f,o^g,o^g)
        need(v[0]^v[1]^v[2]^v[3]^v[4]^v[5]==0,"determinant")
        seen.add(v)
    need(len(seen)==256,"distinct marks")


def records():
    counts()
    for f,g,h in product(range(4),repeat=3):
        H=hit(f,g,h,[1,2,3])
        a,_=aa(f,g)
        p=ne2(f,g,h)[1]([1,2,3])
        for o in range(4):
            r=g^o^h
            m=int(bool(r))
            Y=elim(tr2(f,g,o))[1]
            Z=elim(F25(f,g,h,o))[1]
            W=weakmat(f,g,r)
            T=elim(W)[1]
            need(abs(Y)==703080 and mod(Z) and mod(T),"reduced maps")
            D0=rank_witness(W[:3-m],H,e_to_U(f,g,h,o))
            yield [f,g,h,o,r,*map(mod,a[:6]),*map(mod,p[:3]),
                   mod(Y),mod(Z),mod(T),21,D0]


def validate(table):
    """Evaluate each scalar in the expected position including the minor."""
    actual=payload("U18_Weak")
    need(len(actual)==len(table)==256,"length")
    need(actual==[" ".join(map(str,r)) for r in table],"weak evidence")
    names=formal("WeakPairs","U18")
    need(names==["augmented","affine","directions","row_test","final_row",
                 "nullity","count","one","dimensions"],"weak statements")


def verify():
    table=list(records())
    validate(table)
    counts=[0,0]
    for row in table:
        counts[int(bool(row[4]))]+=1
    need(counts==[64,192],"classes")
    print("PASS U18 | 256 guest rows | 64 rank-12 and 192 rank-15 maps")
    print("Every augmented matrix has rank 21. Nine selected formal statements.")


if __name__=="__main__":
    verify()
