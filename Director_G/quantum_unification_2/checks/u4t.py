"""Reconstruct joint ranks over Q, compare to finite-field guest. See JointCycle.md."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload
from u4s import (A, B, C, D, K, P0, boundary, character, invert, minus, op,
                 ordinary, plus)


def matsT(f,g):
    """Six bundle rows and seven complex-structure rows."""
    av=character(A,f)
    ba=character(B,g)
    bb=character(minus(B,K),g)
    cv=character(minus(C,K),f^g)
    for i,b in enumerate(ba+bb[:-1]):
        fn=ordinary if i<4 else boundary
        yield [[op(a,b,c,fn) for a in av] for c in cv]
    r=bb[-1]
    for e in product([1],range(3),range(3),range(3)):
        R=minus(K,e)
        if sum(e)%2 or e>R: continue
        def tilt(a,b,c):
            _,d,j,k=a
            i,_,l,m=b
            _,n,o,p=c
            s=n+1-d
            return (2*d-s)*int((i,s,o-j-l,k-m-p) in (e,R))
        yield [[op(a,r,c,tilt) for a in av] for c in cv]

def matvec(M,y):
    return [sum(xi*yi for xi,yi in zip(x,y)) for x in M]

def atvec(M,v):
    return matvec(zip(*M),v)

def Jmatrix(ms,a,c):
    return [atvec(m,c)+matvec(m,a) for m in ms]

def S6(f,g,h6=0):
    # f=chi_A, g=chi_B, h6=chi_5+chi_6
    u=f^g
    targets=character(minus(minus(D[5],D[3]),K),h6^u)
    targets=[v for v in targets if next(iter(v))[0]==1]
    src=character(minus(minus(D[4],D[5]),K),h6)
    Cs=character(minus(C,K),u)
    def mon(c,b,a):
        _,n,o,p=c
        _,j,k,_=b
        _,l,_,v=a
        tr=0
        for (x,s,t,w),d in P0.items():
            if s<=n: continue
            s2=1-l+n+j-s
            tr+=d*(x-1)*P0.get((2-x,s2,o-t-k,v-w-p),0)
        return tr
    return [[[op(c,b,a,mon) for b in src] for a in targets] for c in Cs]

def S2(f,h2=0):
    # h2=chi_4+chi_2
    source=character(minus(D[3],D[1]),h2)
    A2=character(A,f)
    def mon(a,b,c):
        _,e,j,k=a
        i,_,r,s=b
        # dest = (-1,-1,2,4) uses the shift (-3,-3,0,2)
        x,y,_,w=c
        return int(j==r and i==x and e==y and k==w+s)
    dest=character(minus(minus(D[1],D[0]),K),h2^f)
    return [[[op(a,b,c,mon) for b in source] for c in dest]for a in A2]


def S3(g,h3):
    e=character(minus(D[0],D[2]),h3)
    w=character(minus(D[2],D[4]),h3^g)
    b=character(minus(B,K),g)[-1]
    def mon(a,b,c):
        i,_,j,k=a
        _,_,s,t=b
        x,_,n,m=c
        return int(i+x==1 and n==j+s and k==m+t)
    return [[op(a,b,c,mon) for a in e]for c in w]

def map46(k,h):
    sources=character(minus(k,K),h)
    targets=character(k,h)
    def coef(a,b):
        i,j,l,v=a
        I,J,L,V=b
        return P0.get((I-i,j-J,l-L,V-v),0)
    return [[sum(x*coef(u,next(iter(t))) for u,x in v.items()) for v in sources]for t in targets]


def mix(choices,weights):
    return [[sum(x*y for x,y in zip(w,weights)) for w in zip(*rows)]
            for rows in zip(*choices)]


def elim(a):
    """Exact rank and determinant of the first pivot columns over Q."""
    M=[[Fraction(x) for x in row] for row in a]
    r=0
    D=1
    cols=[]
    for j in range(len(M[0])):
        z=next((i for i in range(r,len(M)) if M[i][j]),None)
        if z is None:
            continue
        if z!=r:
            M[r],M[z]=M[z],M[r]
            D=-D
        d=M[r][j]
        D*=d
        for h in range(r+1,len(M)):
            q=M[h][j]/d
            M[h]=[x-q*y for x,y in zip(M[h],M[r])]
        cols.append(j)
        r+=1
        if r==len(M):
            break
    return r,D if r==len(M) else 0,cols


def mod(q):
    return q.numerator*pow(q.denominator,-1,1009)%1009


def solve(ms,c,tail):
    d,r=invert([atvec(m,c) for m in ms[:6]])
    a=[-sum(x*y for x,y in zip(row[6:],tail)) for row in r]+list(map(Fraction,tail))
    J=Jmatrix(ms,a,c)
    need(all(sum(x*y for x,y in zip(a,w[:10]))==0 for w in J[:6]),"even equations")
    return d,a,J


def dimensions():
    from math import prod
    def chi(v):
        n=prod(x+1 for x in v)-prod(x-1 for x in v)
        need(n%4==0,"free character")
        return n//4
    loc=(0,3,4)
    need([sum(chi(minus(D[i],D[k])) for i in loc) for k in (1,2,5)]==[-3,0,-9],"index block")
    need([chi(minus(D[i],D[j])) for i,j in ((2,1),(2,5),(1,5))]==[-1,-2,-16],"other arrows")
    need(sum(chi(plus(i,j)) for n,i in enumerate(D) for j in D[n+1:])==6,"color index")
    need(sum(chi(plus(D[i],D[5])) for i in loc)==0,"tensor index")
    need(chi(plus(D[2],D[5]))==3,"36 contribution")
    need(all(-1 in plus(D[i],D[j]) and 1 in plus(D[i],D[j])
             for i,j in ((1,5),(0,1),(0,2),(4,2),(3,2),(3,1),(4,1),(1,2))),"acyclic cross terms")
    even=[e for e in product(range(3),repeat=4) if not sum(e)%2 and e<=minus(K,e)]
    need((len(even),sum(e[0]==1 for e in even))==(21,7),"parameters")
    hist={}
    for r in product(range(4),repeat=6):
        if r[0]^r[1]^r[2]^r[3]^r[4]^r[5]:continue
        h=(r[3]^r[0],r[0]^r[4],r[4]^r[5])
        hist[h]=hist.get(h,0)+1
    need(set(hist.values())=={16} and len(hist)==64,"twists")


def joint():
    dimensions()
    rows=[]
    for h in range(4):
        m=map46(minus(D[3],D[5]),h)
        r=elim(m)[0]
        need((len(m[0]),len(m),r)==(12,9,6),"46 map")
        rows.append([1,h,12,9,r])
    for f,g in product(range(4),repeat=2):
        ms=list(matsT(f,g))
        need(len(ms)==13,"normal coordinates")
        c=[3,5,-1,0,1,-2,6]
        d,a,J=solve(ms,c,[1,2,3,4])
        rank,delta,_=elim([v[:13] for v in J])
        need(rank==13 and mod(delta)!=0 and mod(d)!=0,"joint rank")
        need((mod(d),mod(delta))==(
            ((597,703),(920,123),(898,246),(941,303)),
            ((976,603),(430,256),(669,389),(19,551)))[f//2][g],"residues")
        rows.append([0,f,g,mod(d),mod(delta)]+[mod(i) for i in a[:6]])
        _,_,other=solve(ms,[0,0,0,1,0,0,0],[1,2,3,4])
        need(elim(other)[0]==12,"exceptional direction")
        for h in range(4):
            for kind,m in ((2,mix(S2(f,h),a)),(3,S3(g,h)),(6,mix(S6(f,g,h),c))):
                r,z,_=elim(m)
                det=mod(z)
                need(r==(2 if kind==6 and h else 3),"cup")
                if kind==3:need(abs(z)==8,"third line")
                if kind==6 and h==0:
                    need(abs(z)==3374784,"sixth line")
                    need(elim(mix(S6(f,g,h),range(1,8)))[0]==2,"bad sixth control")
                rows.append([kind,f,g,h]+[mod(x) for v in m for x in v]+[r,det])
    return rows


def reverse_order():
    # Order R,S,C instead of C,S,R. In these terms gamma is
    # evaluated on chart one of y. Exchange the P entries in
    # one contribution. Check all monomials before projection.
    coeff={}
    for (a,s,t,u),v in P0.items():
        for (b,S,T,U),w in P0.items():
            if a+b!=2:
                continue
            for n in (0,1):
                if s>n:
                    continue
                key=n,s+S,t+T,u+U
                coeff[key]=coeff.get(key,0)+v*w*(int(b==0)-int(b==2))
    ncases=active=0
    for n,o,p,j,k,l,h in product(range(2),range(7),range(2),range(3),
                                  range(3),range(2),range(6)):
        r=0
        Y,Z,W=1-l+n+j,o-k,h-p
        for (x,s,t,u),b0 in P0.items():
            if s>n:
                r+=(x-1)*b0*P0.get((2-x,Y-s,Z-t,W-u),0)
        other=coeff.get((n,Y,Z,W),0)
        need(r==-other,"ordered chart reversal")
        if (n,o,p,j,k,l,h)==(0,0,0,1,0,0,0):
            need((r,other)==(27,-27),"orientation control")
        ncases+=1
        active+=int(r!=0)
    return ncases,active


def verify():
    rows=joint()
    need(reverse_order()==(3024,216),"raw monomials")
    need(payload("U4T_Joint")==[" ".join(map(str,r)) for r in rows],"joint evidence")
    names=formal("JointCycle","U4T")
    need(names==["wtA","wtB","wtC","transverse","absorb","onto","exact_sum",
                 "residual_pair","sharp_arithmetic"],"joint statements")
    print("PASS U4T |",len(rows),"guest rows | 16 transverse ranks | 192 cross matrices")
    print("3024 chart reversals, 216 nonzero. Critical and singular controls passed.")
    print("256 marked twists in the full six-line theorem. Nine selected formal statements.")


if __name__=="__main__":
    verify()
