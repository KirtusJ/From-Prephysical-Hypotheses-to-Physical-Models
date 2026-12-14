"""Check both stages of the late-sign protocol and the communication lower bound."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polarities import check, product, combinations, cols, v, arb, acb_mat, propagators, pauli, radius, H, Q
from fractions import Fraction as F
import numpy as np
R=list(product((-1,1),repeat=4))
def sg(n):return (n>0)-(n<0)
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
# Each pair has two orientations. Missing axes and tie cases are included.
for i in range(4):
    for sign in [-1,1]:
        for w in cols:
            d=w[i]*sign
            k=sum(map(abs,w))
            trials=[(sign*z[i],sg(w[i]*z[i]+w[j]*z[j])) for j in range(4) if j!=i for z in R]
            beta=F(5,6) if k==2 else F(2,3)
            check(sum(a for a,b in trials)==sum(b for a,b in trials)==0,'biased baseline')
            check(F(sum(a*b for a,b in trials),48)==d*beta,'baseline')
            check(k*(F(13,15)*beta)**2>=1,'thinning')
print('PASS fair marginals and raw products in all 224 baseline cells')
# Verify three reply types by summing over the 16 possible shared masks.
for f,goal in [(lambda z:z[0],(16,0,0,0)),
     (lambda z:sg(2*z[0]+sum(z[1:])),(12,4,4,4)),
     (lambda z:sg(sum(z[:3])),(8,8,8,0))]:
    check(all(f(z)==-f(tuple(-i for i in z)) for z in R),'odd')
    check(tuple(sum(z[j]*f(z) for z in R) for j in range(4))==goal,'vertices')
for n in (2,4):
    check(sum(abs(sum(z[:n])) for z in R)==(16 if n==2 else 24),'necessary cuts')
print('PASS response vertices and necessary inequalities')
# Enumerate all deterministic strategies on the sender side. Receiver chooses
# the best sign independently for each incoming message and column.
signs=np.array(list(product((-1,1),repeat=8)),dtype=np.int64)
D=np.array(v[:8],dtype=np.int64)@np.array(cols,dtype=np.int64).T
weights=np.array([6]*12+[1]*16,dtype=np.int64)
cap=abs(signs@D)@weights
check(int(cap.max())==192,'zero communication')
print('PASS no-message maximum',int(cap.max()),'of 384 over',len(signs),'first-output maps')
codes=np.array(list(product(range(3),repeat=8)),dtype=np.int64)
M=sum(np.abs((codes==i).astype(np.int64)@D) for i in range(3))
for a,b,top in [(6,1,256),(16,3,700),(2,1,120),(1,0,34)]:
    numer=M@np.array([a]*12+[b]*16)
    check(int(numer.max())==top,'trit bound')
    print('TRIT',a,b,top,'attained by',int((numer==top).sum()),'of',len(codes),'encoders')
J=acb_mat([[j*int(i==k) for k in range(4)] for i,j in enumerate([1,-1,-1,1])])
check(J*H*J==H and J*Q*J==-Q,'conjugation')
# The fixed-polarity table need not have equal product means conditioned on s.
# Compress signed residuals BEFORE optimizing the common sign state.
W=propagators(1000,20)
dirs={n:[y for y in product((-1,0,1),repeat=4) if sum(map(abs,y))==n] for n in [2,4]}
best={2:arb(0),4:arb(0)}
tests=0
for l,r,s in product((-1,1),repeat=3):
    init=acb_mat([[1,0],[s,0],[0,1],[0,s]])
    for j,w in enumerate(cols):
        for off in (0,1):
            cols4=[]
            for i in range(off,8,2):
                x=pauli(W[r][8+j]*(W[l][i]*init),s)
                x[0]-=int(D[i,j])/arb(sum(map(abs,w))).sqrt()
                cols4.append(x)
            for n,L in dirs.items():
                for y in L:
                    m=[dot(y,a) for a in zip(*cols4)]
                    best[n]=best[n].max(m[0]+radius(m))
                    tests+=1
for n in (2,4):print('MAX fixed',n,best[n].str(16))
check(tests==17920 and best[2]<arb('.12375') and best[4]<arb('.17725'),'fixed signs')
print('PASS',tests,'directional bounds')
