"""Exact arithmetic in Z[zeta12] (zeta^4 = zeta^2 - 1). Elements are 4-tuples of ints. No floats."""
from math import gcd
Z=(0,0,0,0); ONE=(1,0,0,0)
def add(a,b): return (a[0]+b[0],a[1]+b[1],a[2]+b[2],a[3]+b[3])
def neg(a): return (-a[0],-a[1],-a[2],-a[3])
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[0]*7
    for i in range(4):
        if a[i]:
            for j in range(4):
                p[i+j]+=a[i]*b[j]
    # x^6=-1, x^5=x^3-x, x^4=x^2-1
    p[0]-=p[6]; p[3]+=p[5]; p[1]-=p[5]; p[2]+=p[4]; p[0]-=p[4]
    return (p[0],p[1],p[2],p[3])
def scal(k,a): return (k*a[0],k*a[1],k*a[2],k*a[3])
def conj(a):  # zeta -> zeta^-1 = zeta - zeta^3 ; zeta^2 -> 1 - zeta^2 ; zeta^3 -> -zeta^3
    return (a[0]+a[2], a[1], -a[2], -a[1]-a[3])
ROOT=[ONE]
for _ in range(11): ROOT.append(mul(ROOT[-1],(0,1,0,0)))
assert mul(ROOT[11],ROOT[1])==ONE and all(conj(ROOT[j])==ROOT[(-j)%12] for j in range(12))
def order(a):
    j=ROOT.index(a); return 12//gcd(j,12)
def mmul(A,B):
    n=len(A); m=len(B[0]); k=len(B)
    out=[]
    for i in range(n):
        row=[]
        for j in range(m):
            s=Z
            for l in range(k):
                if A[i][l]!=Z and B[l][j]!=Z: s=add(s,mul(A[i][l],B[l][j]))
            row.append(s)
        out.append(row)
    return out
def dag(A): return [[conj(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]
def ident(n): return [[ONE if i==j else Z for j in range(n)] for i in range(n)]
def is_class(A):
    """D1: entries 0 or roots of unity (12th), exactly d non-zero per row and column, A*A=dI. Returns d or None."""
    n=len(A)
    for r in A:
        for e in r:
            if e!=Z and e not in ROOT: return None
    d=sum(1 for e in A[0] if e!=Z)
    if d==0: return None
    for i in range(n):
        if sum(1 for e in A[i] if e!=Z)!=d or sum(1 for r in A if r[i]!=Z)!=d: return None
    P=mmul(dag(A),A)
    for i in range(n):
        for j in range(n):
            if P[i][j]!=(scal(d,ONE) if i==j else Z): return None
    return d
