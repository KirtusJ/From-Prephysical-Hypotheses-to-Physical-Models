"""Arithmetic for Cycle.md. Python standard library only. Run as a script."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import formal, need, payload

K=(2,)*4
Z=(0,)*4
D=((1,0,0,-3),(0,-1,2,1),(0,0,-1,1),(1,-1,-3,3),(-1,0,3,0),(-1,2,-1,-2))
def plus(k,l):
    return tuple(x+y for x,y in zip(k,l))

def minus(k,l):
    return tuple(x-y for x,y in zip(k,l))

def data(k):
    return tuple(abs(i+1)-1 for i in k),sum(i<0 for i in k)

A=minus(D[0],D[3])
B=minus(D[4],D[0])
C=minus(D[3],D[4])

def sign(b):
    return 1-2*(b%2)


def mult(k, chi, tau):
    """chi = 2*bit(sign) + bit(swap). tau=0 positive, 1 negative."""
    m,q=data(k)
    if -1 in k:
        return 0
    if k[0]%2 or sum(k)%2:
        raise ValueError("not a simultaneous lift")
    z=0
    for a,b,f in product(range(2),repeat=3):
        e=(chi//2)*a+(chi%2)*b+tau*f+(a+b)*q+f*(k[0]<0)
        t=sign(e)
        for j,r in enumerate(m):
            c=a+f*(j==0)
            if b:
                t*=0 if r%2 else sign(c*(r//2))
            elif c%2:
                t*=1-r%2
            else:
                t*=r+1
        z+=t
    if z%8 or z<0:
        raise ValueError("character")
    return z//8


def trace(k, chi, tau):
    return sum(sign(data(v)[1]+j)*mult(v,chi,tau) for j,v in enumerate((k,minus(k,K))))

def inv(k,v):
    return tuple(r-i for r,i in zip(data(k)[0],v))

def character(k,h):
    m,q=data(k)
    J=sign(h+q)
    vec=[]
    for I in product(*(range(r+1) for r in m)):
        if (sum(I)+q)%2!=h//2:
            continue
        R=inv(k,I)
        if I==R and J==1:
            vec.append({I:1})
        if I<R:
            vec.append({I:1,R:J})
    return vec

def op(v,w,x,func):
    return sum(vi*wj*xk*func(i,j,k) for i,vi in v.items()
               for j,wj in w.items() for k,xk in x.items())

def ordinary(a,b,c):
    _,e,j,k=a
    _,_,l,m=b
    _,n,o,p=c
    return int(e==n and j+l==o and k==m+p)

def boundary(a,b,c):
    _,e,j,k=a
    i,_,l,m=b
    _,n,o,p=c
    s=n+1-e
    return (2*e-s)*P0.get((i,s,o-j-l,k-m-p),0)

x=(5,2,4,7,4,1,2,2)
P0=dict(zip(product((0,2),repeat=4),x+x[::-1]))

def cubes(a,b):
    av=character(A,a)
    ba=character(B,b)
    bb=character(minus(B,K),b)
    cv=character(minus(C,K),a^b)
    return [[[op(i,j,k,func) for i in av] for j,func in
            [(v,ordinary) for v in ba]+[(v,boundary) for v in bb]] for k in cv]


def invert(M):
    """Eliminate the first six columns over Q, returning the determinant and graph."""
    a=[[Fraction(x) for x in row] for row in M]
    det=1
    for i in range(len(a)):
        k=next(j for j in range(i,len(a)) if a[j][i])
        if i!=k:
            a[i],a[k]=a[k],a[i]
            det=-det
        pivot=a[i][i]
        det*=pivot
        a[i]=[z/pivot for z in a[i]]
        for j in range(len(a)):
            if i!=j:
                a[j]=[z-a[j][i]*y for z,y in zip(a[j],a[i])]
    need(int(det)==det and det,"determinant")
    return int(det),a


def verify():
    expect=[]
    lines=[plus(D[i],D[5]) for i in (0,3,4)]
    need(plus(plus(A,B),C)==Z,"cycle")
    need(not any(sum(i*h for i,h in zip(k,(3,3,1,1))) for k in D),"slopes")
    for j,k in enumerate([A,B,C]+lines):
        for t,src in enumerate((k,minus(k,K))):
            for h in range(4):
                pair=[mult(src,h,u) for u in range(2)]
                expect.append([0,j,t,h]+pair)
                need(sum(pair)==len(character(src,h)),"characters")
        for h in range(4):
            pair=[trace(k,h,u) for u in range(2)]
            di=[(-10,0),(-1,-6),(-7,0),(0,3),(-3,0),(-1,1) if h!=1 else (0,0)]
            need(tuple(pair)==di[j],"index")
            rev=minus(Z,k)
            need(pair==[-trace(rev,h,1-u) for u in range(2)],"Serre sign")
    for h in product(range(4),repeat=4):
        t=[h[j]^h[3] for j in range(3)]
        net=[sum(trace(k,r,u) for k,r in zip(lines,t)) for u in range(2)]
        w=3+int(t[2]!=1)
        need(net==[-w,w],"residual index")
    for f,g in product(range(4),repeat=2):
        mats=cubes(f,g)
        need(len(mats)==7,"C")
        counts=[sum(bool(x) for z in mats for row in z[l:r] for x in row)
                for l,r in ((0,4),(4,6),(6,7))]
        need(counts==[32,64,0],"supports")
        M=mats[3][:6]
        det,E=invert(M)
        need(abs(det)==((1536,8448),(5376,1536))[f//2][g//2],"minor")
        expect.append([1,f,g,32,64,det])
        for i,row in enumerate(M):
            expect.append([2,f,g,i]+row)
        for j in range(6,10):
            v=[-det*row[j] for row in E]
            need(all(x.denominator==1 for x in v),"integral cofactor")
            need(all(sum(s*t for s,t in zip(row,v))+det*row[j]==0 for row in M),"kernel")
            expect.append([3,f,g,j]+list(map(int,v)))
    # Even x, arbitrary w. Include the two reversed perturbing terms.
    vals=list(product((0,2),repeat=2))+[(0,1),(2,1)]
    rows=vals[:4]+[(1,0),(1,2)]
    def det(z):
        p={**P0,(0,1,0,1):z,(2,1,2,1):z}
        m=[[p.get((i,s,t,k),0) for i,k in vals] for s,t in rows]
        if z==0:
            need(not any(r[j] for r in m for j in (4,5)),"square locus kernel")
            m=[r[:4] for r in m[:4]]
        return invert(m)[0]
    need(det(0)==432 and det(1)==432 and det(-2)==1728,"minor for 56")
    expect.append([4,432])
    a=payload("U4S_Cycle")
    need(a==[" ".join(map(str,row)) for row in expect],"cycle evidence")
    names=formal("CyclicExtension","U4S")
    need(names==["parity","kernel_size","critical","obstruction_degree",
                 "even_index","minimal_index"],"cycle theorems")
    print("PASS U4S |",len(a),"records | 16 rank-six matrices | 64 kernel vectors")
    print("256 twist combinations. Absolute Euler indices 3 or 4. Six formal statements.")


if __name__=="__main__":
    verify()
