"""Sharpness test in Sharp.md. Exact elimination in characteristic zero."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from u4s import (A,C,D,K,Z,character,invert,minus,op,plus)
from u4t import (S2,S3,S6,dimensions,elim,map46,matsT,matvec,mix,mod,solve)


def neg(d):
    return minus(Z,d)


def pair(i,j):
    return plus(D[i-1],D[j-1])


def dif(i,j):
    return minus(D[i-1],D[j-1])


def bd(d):
    return minus(d,K)


def combine(w,x):
    out={}
    for a,y in zip(w,x):
        if not y:continue
        for i,b in a.items():out[i]=out.get(i,0)+b*y
    return out


@lru_cache(None)
def aa(f,g):
    ms=list(matsT(f,g))
    c=[3,5,-1,1,1,-2,6]
    d,a,J=solve(ms,c,[1,2,3,4])
    return a,c


def wedge(f,g):
    a,c=aa(f,g)
    # 15 C ->14
    s=character(pair(1,5),g)
    d=character(neg(pair(1,4)),f)
    t=character(bd(C),f^g)
    def mult(u,b,v):
        _,j,r,h=u
        _,n,o,p=b
        _,m,l,_=v
        return int(n==m and r+l==o and h==p)
    return [[op(u,combine(t,c),v,mult) for u in s]for v in d]


@lru_cache(None)
def ne2(f,g,h):
    a,c=aa(f,g)
    im=mix(S2(f,h),a)
    piv=elim(im)[2]
    freer=[i for i in range(6) if i not in piv]
    need(piv==[0,1,2], 'pivot columns')
    order=piv+freer
    M=[[row[i]for i in order]for row in im]
    L=math.lcm(*(v.denominator for row in im for v in row))
    det,G=invert([[v*L for v in row] for row in M])
    def ker(seq):
        v=matvec([[-z for z in row[3:]]for row in G],seq)+seq
        return [v[order.index(i)] for i in range(6)]
    return im,ker


def hit(f,g,h,n):
    # n free row parameters
    im,ker=ne2(f,g,h)
    l=f^g
    V=combine(character(dif(4,2),h),ker(n))
    U=character(dif(2,6),h^l)
    W=[v for v in character(bd(dif(6,4)),l) if next(iter(v))[0]==1]
    def mult(a,b,c):
        i,_,q,s=a
        k,j,m,v=b
        _,e,_,t=c
        return int(i+k==1 and j==e and q==m and s+v==t)
    return [[op(V,u,w,mult)for u in U]for w in W]


def mainmat(f,g,x,side=0):
    a,c=aa(f,g)
    l=f^g
    BA=combine(character(A,f),a)
    VX=combine(character(bd(dif(5,6)),0),x)
    US=character(pair(4,6),l)
    b45=character(neg(pair(4,5)),l)
    b15=character(neg(pair(1,5)),g)
    def ord3(b,u,z):
        _,e,_,h=b
        _,j,r,p=u
        _,q,k,_=z
        return int(e+j==q and r==k and p==h)
    def second(alpha,ba,u,z):
        _,_,n,v=alpha
        _,d,s,t=ba
        _,j,r,p=u
        _,q,k,_=z
        if s+k!=n+r+1 or t!=v+p or q!=d+j:return 0
        return int(s<=r)-int(s>n+side)
    def multi(b,u):
        return sum(ca*cb*cu*cx*second(ia,ib,iu,ix) for ia,ca in b.items()
               for ib,cb in BA.items() for iu,cu in u.items() for ix,cx in VX.items())
    need((len(b45),len(b15),len(US))==(1,2,3),'test dimensions')
    M=[[op(b,u,VX,ord3)for u in US] for b in b45]+[[multi(b,u) for u in US]for b in b15]
    return M


def lifts():
    """Split dimensions on Y with the displayed twists."""
    dimensions()
    from u4s import mult
    for h in range(4):
        need(not any(-1 not in pair(i,j) or -1 not in bd(pair(i,j))
                     for i,j in ((1,2),(1,3),(5,3),(4,3),(4,2),(5,2),(2,3),(2,6))),"mixed")
        for i,j,dim in ((1,5,2),(4,5,1)):
            need([mult(neg(pair(i,j)),h,e) for e in range(2)]==[dim,0],"test row")
        need([mult(neg(pair(1,4)),h,e) for e in range(2)]==[0,2],"lost rows")
        need([mult(pair(1,5),h,e) for e in range(2)]==[2,0],"wedge source")
        need([mult(pair(4,6),h,e) for e in range(2)]==[3,0],"input")
    k=pair(5,6)
    src=character(bd(k),0)
    dst=character(k,0)
    from u4s import P0
    def coef(x,y):
        i,_,_,v=x
        _,j,l,_=y
        return P0.get((i,j,l,v),0)
    m=[[sum(x*coef(u,next(iter(t))) for u,x in v.items()) for v in src]for t in dst]
    need(len(src)==len(dst)==3 and elim(m)[0]==2,"56 at P0")


def flatten(m):
    return [mod(x) for row in m for x in row]


def rows():
    lifts()
    for h in range(4):
        m=map46(dif(4,6),h)
        r=elim(m)[0]
        need((len(m[0]),len(m),r)==(12,9,6),"46")
        yield [1,h,12,9,r]
    for f,g in product(range(4),repeat=2):
        a,c=aa(f,g)
        d,ai,J=solve(list(matsT(f,g)),c,[1,2,3,4])
        delta=elim([r[:13] for r in J])[1]
        need(ai==a and mod(d) and mod(delta),"joint")
        yield [0,f,g,mod(d),mod(delta)]+[mod(i)for i in a[:6]]
        w=wedge(f,g)
        z=elim(w)[1]
        need(mod(z),"wedge rank")
        yield [4,f,g]+flatten(w)+[mod(z)]
        m=mainmat(f,g,[1,0,0])
        q=mainmat(f,g,[1,0,0],1)
        z=elim(m)[1]
        need(elim(q)[1]==z and mod(z),"secondary determinant")
        need(m==q and m[0]==[2,0,0],"constant transfer")
        changed=[m[0],*[ [x+k*y for x,y in zip(v,m[0])]
                         for k,v in zip((37,-17),m[1:]) ]]
        need(elim(changed)[1]==z and changed!=m,"harmonic lift")
        if f==g==0:
            need(z==Fraction(-333912,875),"representative minor")
        yield [7,f,g]+flatten(q)+[mod(z)]
        for h in range(4):
            im,ker=ne2(f,g,h)
            for kind,m in ((2,im),(3,S3(g,h)),(6,mix(S6(f,g,h),c))):
                r,z,_=elim(m)
                need(r==(2 if kind==6 and h else 3),"cup")
                if kind==3:need(abs(z)==8,"third line")
                if kind==6 and h==0:need(abs(z)==703080,"sixth line")
                yield [kind,f,g,h]+flatten(m)+[r,mod(z)]
                if kind!=2:continue
                pars=[1,2,3]
                v=ker(pars)
                need(v[3:]==pars and not any(matvec(m,v)),"kernel")
                m=hit(f,g,h,pars)
                r,z,piv=elim(m)
                need(r==3 and mod(z),"two-step product")
                need(elim(hit(f,g,h,[0,0,0]))[0]==0,"split control")
                yield [5,f,g,h]+[mod(x) for x in v[:3]]+flatten(m)+[mod(z)]


def verify():
    table=list(rows())
    need(len(table)==308,"count")
    need(payload("U4Q_Secondary")==[" ".join(map(str,r)) for r in table],"secondary evidence")
    names=formal("SecondaryCup","U4Q")
    need(names==['closed','change_middle','change_left','change_right',
                 'indeterminacy','charts','ambiguity','rescaling','representative',
                 'correction','residual','constituents','interpolation'],"secondary statements")
    print("PASS U4Q | 308 guest rows | 16 exterior and secondary minors | 64 two-step maps")
    print("13 formal statements. Both chart choices and shifted lifts tested.")


if __name__=="__main__":
    verify()
