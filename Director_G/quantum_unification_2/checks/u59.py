"""Two marked sources on the U52 branch. Exact rational and finite-field tests."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evidence import need, formal, payload
from u30 import dot, add
from u34 import VB, neg, mul
from u52 import X, D, FULL, A, B, char, read

O = (0,)*8
H = read('++------')
C = read('-5+3')
E = read('-5+4')
Z = neg(add(H,add(read('-1+4'),read('-2+3'))))
V = [v+(0,)*3 for v in zip(*VB)]
G = [v+w for v,w in zip(V,D)]
G.append(mul(4,V[1]+neg(D[1])))  # Delta modulo the common shift
a = O+mul(F(1,2),add(X[3],neg(X[4])))
b = O+mul(F(1,2),add(X[5],neg(X[8])))
U = (-1,1,0,0,0,0,0,0)+(0,0,1,-1,0,0,0,0)
W = b
P = 65521


def marking():
    # Verify the full character multiplicities, including one singlet
    # and the Cartan weights of the two singlet products in U58.
    for i,t in enumerate((A,B)):
        for j in (3+3*i,4+3*i,5+3*i):
            x=X[j]
            z=dot(x,t)//4
            need(abs(z)==1 and dot(x,(B,A)[i])==0,'doublet')
            pair={x,add(x,mul(-z,t))}
            if j==3:
                pair.add(read('-2+4'))
            need({v for v in FULL if char(v)==char(x)}==pair,'full character')
    for k in (3,4):
        need(add(X[k],X[5])==add(X[k+3],X[8]),'common weight')
    need([dot(z,t) for z in (a,b) for t in (U,W)]==[2,0,0,2],'markings')
    need(all(dot(v,g)==0 for v in (U,W) for g in G),'flux neutral')
    need(dot(U,O+D[2])==-2,'hidden alone')


def mass(h,r,case):
    j=(r+1)/2
    q=1-h
    weights=[19,h,h,h*(1-j),h*j,1,h*j,h*(1-j),1,q,q]
    terms=[(F(w)/4,x+O) for w,x in zip([1,1,3,13],[C,E,Z,H])]
    terms.extend((F(w)/4,O+x) for w,x in zip(weights,X))
    if case in (1,2):
        terms.extend((F(i+1),g) for i,g in enumerate(G[:3+case]))
    if case==3:
        terms.append((F(1),O+D[2]))
    return [tuple(sum(t*x[i]*x[k] for t,x in terms) for k in range(16))
            for i in range(16)]


def estimate(M):
    z=[r+(p,q) for r,p,q in zip(M,a,b)]
    piv=[]
    for c in range(16):
        i=len(piv)
        t=next((k for k in range(i,16) if z[k][c]),None)
        if t is None:
            continue
        z[i],z[t]=z[t],z[i]
        z[i]=mul(1/z[i][c],z[i])
        for k in range(16):
            if i!=k and z[k][c]:
                z[k]=add(z[k],mul(-z[k][c],z[i]))
        piv.append(c)
    need(not any(any(r) for r in z[len(piv):]),'massless residue')
    x,y=[tuple(dict(zip(piv,(r[t] for r in z))).get(i,0) for i in range(16))
         for t in (16,17)]
    need(dot(a,y)==dot(b,x),'symmetry')
    return len(piv),dot(a,x),dot(b,x),dot(b,y)


def residue(x):
    return x.numerator*pow(x.denominator,-1,P)%P


def checks():
    need(all(P%i for i in range(2,isqrt(P)+1)), 'prime')
    marking()
    rows=[]
    for i,h in enumerate([F(1,2),F(1,3),F(2,3)]):
        for n in range(-2,3):
            r=F(n,2)
            for case in range(4):
                M=mass(h,r,case)
                rk,x,y,z=estimate(M)
                need(rk==[12,13,13,12][case], 'rank')
                for v,v0 in ((U,add(mul(h,a),mul(h*r,b))),
                             (W,add(mul(h*r,a),mul(1+h,b)))):
                    col=tuple(dot(v,row) for row in M)
                    need((col==v0)==(case!=3 or v==W),'two columns')
                need(x*z>y*y and z>0,'positive response')
                if case==3:
                    need(x/z!=(1+h)/h,'adverse shift')
                else:
                    need(x/z==(1+h)/h and y/z==-r,'scale-free tests')
                    need(2*(x-z)==x*z-y*y,'inverse separation')
                rows.append([i,n,case,rk,*map(residue,(x,y,z))])
    return rows


if __name__ == '__main__':
    rows = checks()
    need(payload('U59_Response')==[' '.join(map(str,r)) for r in rows],
         'response evidence')
    n = len(formal('MarkedResponse','U59'))
    print('PASS U59.',len(rows),'guest rows and',n,'recorded Lean declarations.')
