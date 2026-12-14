"""One-angle test on a reported optical covariance. Integer arithmetic.

J. DiGuglielmo, On the Experimental Generation and Characterization
of Entangled States of Light (2010), section 8.2.1, p. 92, matrix
immediately preceding (8.8). Vacuum covariance I, order q1,p1,...,p4.
The two halves are the two sides. Data here are estimates printed to
four decimals. The analysis does not reconstruct any of the raw samples.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import argparse,json,hashlib
def need(x,n):
    if not x:raise RuntimeError(n)
url='https://edocs.tib.eu/files/e01dh10/631951679.pdf'
pdf_hash='5e6df0f079fc1ea932e3f73edc21f687243b3b243b5e46519708ac32f9f59231'
D=10000
U=[
    [15905,1034,10342,-3472,3327,-235,-5476,-4164],
    [1034,19752,2119,-8267,-3137,-1324,1041,-507],
    [10342,2119,19359,-4295,3175,-1596,-4034,-5643],
    [-3472,-8267,-4295,28163,-1010,5862,-3493,-3483],
    [3327,-3137,3175,-1010,11656,-2195,-3070,-4764],
    [-235,-1324,-1596,5862,-2195,24249,-10790,6791],
    [-5476,1041,-4034,-3493,-3070,-10790,19172,-5221],
    [-4164,-507,-5643,-3483,-4764,6791,-5221,21324]]
# One rational witness of our own, at cosine -5/13 and sine 12/13.
H=[
    [200,0,0,0],
    [27,7,-145,9],
    [-6,-27,83,32],
    [84,21,-27,31],
    [25,-15,-152,-11],
    [69,-90,-22,-41],
    [191,-56,-24,-40],
    [104,5,40,87]]

def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def tr(a):return sum(r[i] for i,r in enumerate(a))
def T(a):return [list(col) for col in zip(*a,strict=True)]
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def mm(a,b):
    cols=T(b)
    return [[dot(r,c) for c in cols] for r in a]
def sp(a,b):return sum(dot(r,c) for r,c in zip(a,b,strict=True))
def scale(a,s):return [[s*x for x in r] for r in a]
def plus(*args):return [[sum(col) for col in zip(*rows,strict=True)] for rows in zip(*args,strict=True)]
def kron(a,b):return [[x*y for x in r for y in u] for r in a for u in b]
def block(a,b):
    return [r+[0]*len(b) for r in a]+[[0]*len(a)+r for r in b]
def skew(c,s):return [[0,0,-c,s],[0,0,-s,-c],[c,s,0,0],[-s,c,0,0]]

I=eye(4)
J=skew(1,0)
K=skew(-5,12)  # multiply the second polar by 13
W=kron(eye(2),[[0,1],[-1,0]])
A=kron([[1,0],[0,0]],W)
B=kron([[0,0],[0,1]],W)
def pencil(y,a,b,c,s,den):
    # det(uI+L) is the fourth power of the monic polynomial p(u,c).
    return plus(kron(I,scale(y,den)),kron(J,scale(a,-den)),kron(skew(c,s),scale(b,-1)))
def mul_sparse(L,B):
    rows=[]
    for row in L:
        ans=[0]*len(B)
        for v,r in zip(row,B,strict=True):
            if v:ans=[x+v*w for x,w in zip(ans,r,strict=True)]
        rows.append(ans)
    return rows
def coeffs(L):
    n=len(L)//4
    need(T(L)==L and 4*n==len(L),'real symmetric')
    pk=[]
    H=L
    out=[1]
    for k in range(1,n+1):
        pk.append(tr(H))
        # Newton identities on one of four copies, descending coefficients.
        u=sum((-1)**j*p*out[k-1-j] for j,p in enumerate(pk))
        need(u%(4*k)==0,'multiplicity')
        out.append(u//(4*k))
        if k<n:H=mul_sparse(L,H)
    return out

def bareiss(a):
    # Used only at nonsingular test shifts with positive leading pivots.
    a=[r[:] for r in a]
    n=len(a)
    prev=1
    for k in range(n-1):
        d=a[k][k]
        need(d>0,'pivot')
        for i in range(k+1,n):
            for j in range(k+1,n):
                q=d*a[i][j]-a[i][k]*a[k][j]
                need(q%prev==0,'exact division')
                a[i][j]=q//prev
        prev=d
    return a[-1][-1]

def at(a,x):return sum(u*x**j for j,u in enumerate(a))
def check_interp(L,cs,den,x):
    for u in [2,7]:
        s=sum(at(r,x)*u**(8-i) for i,r in enumerate(cs))
        need(bareiss(plus(L,scale(eye(32),den*u)))==den**32*s**4,'independent determinant')
def least(v):
    a,b,c=v
    plus=F(1 if b<=0 else -1)
    x=-b/(2*c) if c>0 and abs(b)<2*c else plus
    return at(v,x),x

@lru_cache(None)
def angle(shift=F(0),alpha=F(1)):
    need(alpha>=0,'nonnegative scale')
    k=D*shift.denominator*alpha.denominator
    y=plus(scale(U,k//D),scale(eye(8),int(k*shift)))
    a,b=scale(A,int(k*alpha)),scale(B,int(k*alpha))
    m,z,p=[coeffs(pencil(y,a,b,c,s,1)) for c,s in [(-1,0),(0,1),(1,0)]]
    rows=tuple((F(v,k**i),F(r-l,2*k**i),F(r+l-2*v,2*k**i)) for i,(l,v,r) in enumerate(zip(m,z,p,strict=True)))
    minima=[least(row) for row in rows]
    if shift==0 and alpha==1:
        for c,s,d in [(-5,12,13),(3,4,5)]:
            check_interp(pencil(U,scale(A,D),scale(B,D),c,s,d),rows,d*D,F(c,d))
    return rows,minima,all(x>=0 for x,_ in minima)
def edge(lo,hi,add=True):
    def inside(n):
        return angle(F(n,10**12))[2] if add else angle(F(0),F(n,10**12))[2]
    need(inside(lo)!=add and inside(hi)==add,'bracket')
    while hi>lo+1:
        m=(lo+hi)//2
        if inside(m)==add:hi=m
        else:lo=m
    return [str(F(n,10**12)) for n in (lo,hi)]
def wit():
    R=scale(H,F(1,200))
    def cmp(M):return mm(mm(T(R),M),R)
    q=tr(cmp(scale(U,F(1,D))))
    energy=tr(cmp(block([r[:4] for r in U[:4]],[r[4:] for r in U[4:]])))/D
    cost=sp(J,cmp(A))+sp(scale(K,F(1,13)),cmp(B))
    norm=sp(R,R)
    need(mm(J,T(J))==I and mm(K,T(K))==scale(I,169),'two polars')
    need(cost-q>norm*F(57,100000) and energy<F(621,100),'explicit certificate')
    # Rounding each independent entry to nearest at the printed precision.
    delta=F(7,10000);E=F(63,10)
    need(cost-q-F(4,D)*norm>delta and energy+F(4,D)*norm<E,'rounded margins')
    return dict(cost=str(cost),sum_of_variances=str(q),norm_squared=str(norm),
        energy=str(energy),gap=str(cost-q),rounding_gap=str(cost-q-F(4,D)*norm),
        uniform_gap=str(delta),uniform_energy=str(E),echo_lower=str(delta**3/(27648*E**3)))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    need(U==T(U) and len(U)==8 and len(H)==8,'dimensions')
    rows,mins,ok=angle()
    need(not ok and mins[-1][0]<0 and all(v>0 for v,x in mins[:-1]),'single failure')
    need(all(at(row,c)>0 for row in rows for c in (-1,0,1)),'coarse checks all pass')
    need(at(rows[-1],F(-5,13))<0,'interior phase')
    # Bound the two reference eigenvalues at the ends by shifting the matrix.
    ends=[]
    for c,n in ((1,1532254),(-1,212807)):
        for j in (0,1):
            p=angle(F(-n-j,10**8))[0]
            need(all(at(row,c)>0 for row in p)==(j==0),'endpoint bracket')
        ends.append([str(F(n+i,10**8)) for i in (0,1)])
    # Two-mode vs two-mode parties, four real directions each.
    # Edge on the isotropic noise ray and on the simultaneous CCR scaling ray.
    root=edge(599109000,599110000)
    alpha=edge(999292000000,999293000000,False)
    need(F(root[0])>F(4,D) and F(root[1])<F(6,D),'rounding and controls')
    need(angle(F(4,D))[2] is False and angle(F(6,D))[2] is True,'noise controls')
    cert=wit()
    report=dict(source=url,source_sha256=pdf_hash,
        transcription_sha256=hashlib.sha256(json.dumps(U,separators=(',',':')).encode()).hexdigest(),
        convention='descending in shift, ascending in phase cosine',
        polynomial=[[str(a) for a in row] for row in rows],
        endpoint_minima=ends,det_min_at=str(mins[-1][1]),
        det_min_value=str(mins[-1][0]),noise=root,common_ccr_scale=alpha,readout=cert)
    if args.save:args.save.write_text(json.dumps(report,indent=2)+'\n',encoding='utf8',newline='\n')
    print('PASS printed 8x8 optical matrix, two noise margins, three coarse angles fooled, two determinant controls')
if __name__=='__main__':main()
