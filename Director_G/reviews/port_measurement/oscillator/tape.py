"""Independent integer trace-purity bound and exact Kraus-space checks for the latch."""
from fractions import Fraction as Q
from math import isqrt
import json
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.linalg import expm
from latch_check import build,operators,check
D=26
N=8192
def full():
    # Assemble the full Liouvillian over integer units of 1/1074.
    H,J=operators(0)
    H=H.toarray().astype(np.int64)
    I=np.eye(D,dtype=np.int64)
    Y=-1074*(np.kron(H,I)-np.kron(I,H))
    X=Y*0
    for j in J:
        for v,c in [(j,537),(j.T,1)]:
            a=v.toarray().astype(np.int64)
            B=a.T@a
            X+=c*(2*np.kron(a,a)-np.kron(B,I)-np.kron(I,B))
    depth=[10+min(k//4,2)+min(k%4,2) if k<16 else 25-k for k in range(D)]
    p=np.subtract.outer(depth,depth).ravel()
    t=(p[None,:]-p[:,None])%4
    check(not np.any(X[t%2!=0]) and not np.any(Y[t%2==0]),'real frame')
    G=X*((t==0).astype(int)-(t==2).astype(int))+Y*((t==1).astype(int)-(t==3).astype(int))
    L,_=build(1,0,1/537)
    z=(-1j)**(p%4)
    check(abs(L.toarray()*1074*z[None,:]*z[:,None].conj()-G).max()<1e-10,'assembly')
    return csr_matrix(G)
def algebra():
    # Constructs local matrix units in the Kraus algebra, then attaches the stem.
    h,jumps=operators(0)
    # K differs by nonzero factors on the adjacency and diagonal damping only.
    H=h.toarray().astype(np.int64)
    E=np.eye(D,dtype=np.int64)
    def unit(i,j):return np.outer(E[:,i],E[:,j])
    def step(P,dst):
        # P projects onto the current slice, dst is the sum of slices already found.
        return (E-dst)@(H@P-P@H)@P
    local=[]
    for arm,J in enumerate(jumps):
        u=J.toarray().astype(np.int64)
        p=[None,None,u.T@u,u@u.T]
        adj={ (3,2):u }
        for k in [2,1]:
            edge=step(p[k],sum(p[k:]))
            adj[k,k-1]=edge.T
            p[k-1]=edge@edge.T
        a={}
        for i in range(4):
            e=p[i];a[i,i]=e
            for l in range(i+1,4):
                e=adj[l,l-1]@e
                a[l,i]=e;a[i,l]=e.T
        local.append(a)
    units={(4*i+k,4*j+l):v@w for (i,j),v in local[0].items() for (k,l),w in local[1].items()}
    C=sum(units[i,i] for i in range(16))
    for i in range(16,26):
        u=0 if i==16 else i-1
        v=step(units[u,u],C)
        for k in range(i):
            units[i,k]=v@units[u,k]
            units[k,i]=units[i,k].T
        units[i,i]=v@v.T
        C+=units[i,i]
    check(len(units)==676 and all(np.array_equal(a,unit(i,j)) for (i,j),a in units.items()),'all units')
    return len(units)
def run():
    G=full()
    # Round Taylor terms, bounding the Frobenius error of the 676 x 676 superoperator.
    U=1<<39;M=24
    a=np.eye(D*D,dtype=np.int64)*U
    b=a.copy()
    rowmax=int(abs(G).sum(axis=1).max())
    check(125*rowmax*3*U+1024*1074*M<2**63,'integer range')
    for j in range(1,M+1):
        den=1024*1074*j
        a=((125*(G@a))+den//2)//den
        check(int(abs(a).max())<=3*U,'coefficient cap')
        b+=a
    # ||G dt / 1074||_2 <= 2, propagation factor exp(2) < 8.
    # Each term contributes <=338. Last residual <= 2 ||a||_F / (M+1).
    err=8*(338*M+(2*676*int(abs(a).max())+M)//(M+1))
    square=sum(int(v)**2 for v in b.ravel())
    norm=isqrt(square)+1
    lo=Q((norm-1-err)**2,U**2*676)
    hi=Q((norm+err)**2,U**2*676)
    check(norm-1>err,'lower')
    purity=np.linalg.norm(expm(G.toarray()*(125/(1024*1074))),'fro')**2/676
    check(float(lo)<purity<float(hi),'purity replay')
    upper=Q((hi*10**6).__ceil__(),10**6)
    def bits(p):
        k=p.numerator.bit_length()-p.denominator.bit_length()
        return k+int(p>2**k)
    exact=bits(Q(676**N))
    approximate=bits(Q(99,100)**2/upper**N)
    mixed=bits(Q(99,100)**2/upper**N)/2
    # Outside the largest eigenvalue, total mass is at least 0.03461.
    # Compute the tail by an integer recurrence, avoiding floating-point CDFs.
    k=323
    check(upper<Q(96539,100000)**2 and lo>Q(1,2),'spectral cap')
    term=96539**N
    total=term
    for j in range(1,k):
        term,left=divmod(term*(N-j+1)*3461,j*96539)
        check(not left,'exact binomial')
        total+=term
    tail=1-Q(total,100000**N)
    cap=Q(k,N)**k*Q(N-k,N)**(N-k)
    check(tail>Q(1028,100000),'tail lower')
    robust=bits((Q(1028,100000)-Q(1,100))/cap)
    data=dict(matrix_units=algebra(),steps=N,rowmax=rowmax,unit=U,degree=M,error_units=err,
      squared_integer_sum=str(square),lower=str(lo),upper=str(hi),purity=purity,
      rounded_upper=str(upper),exact_qubits=exact,purity_only_lower=approximate,
      mixed_purity_only_lower=int(np.ceil(mixed)),mixed_exact_lower=(exact+1)//2,
      tail_min=float(tail),min_events=k,one_percent_lower=robust,mixed_one_percent_lower=(robust+1)//2)
    print(data)
    Path('tape.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':run()
