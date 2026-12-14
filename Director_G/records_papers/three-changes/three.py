"""Adverse challenge outside the paper's shared-error box.
Run python -IBO -X utf8 three.py /path/to/unpacked/evidence
Uses independently checked box12 and the pinned schedule, not the floating screen.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from box12 import *
from fractions import Fraction as F
# Exact trit and qubit bounds at the new weights.
def limits(a,b):
    den=48*a+96*b
    price=[a*i+b*j for i,j in zip([0,6,10,12,12],[0,12,16,18,24])]
    top=max(sum(price[h] for h in L) for L in product(range(5),repeat=3) if sum(L)<=8)
    check(top==34*a+52*b,'trit')
    q=2*(a*F(16727,1000)+b*F(2744,100))/den
    print('weights',a,b,'trit',top,den,'qubit ceiling',q,'trit ceiling',F(top,den))
    return F(top,den),q
t,q=limits(53,10)
check(q<t<F(662672,1000000),'ceilings')
bad=(-100,100,-100,100,-100,-100)
U=list(prepare(bad))
for row,j in [(1,4),(5,5),(6,2)]:
    v1=list(bad)
    v1[j-1]*=-1
    U[row-1]=prepare(tuple(v1))[row-1]
# Matrix per cell. Sum the signed cell operators without pre-grouping by row.
Z=[[compress(u,m) for u in U] for m in suffix(bad)]
def operator(a,b):
    return sum((z*int(dots[i,j])*(a if j<12 else b)
        for j,col in enumerate(Z) for i,z in enumerate(col)),acb_mat(2,2))/(48*a+96*b)
for a,b in [(6,1),(16,3),(1,0),(2,1),(53,10)]:
    M=operator(a,b)
    lo,hi=eig(M)
    print(a,b,fmt(lo),fmt(hi))
    if (a,b)==(16,3):check(lo<arb('0.662848')<arb(175)/264,'R fails at its own minimum')
    if (a,b)==(6,1):check(lo<arb('0.66576')<arb(2)/3,'S fails at its own minimum')
    if (a,b)==(1,0):check(lo>arb('.697779')>arb(16727)/24000,'A')
    if (a,b)==(2,1):check(lo>arb('.633731')>arb(5)/8,'B')
    if (a,b)==(53,10):check(lo>arb('.662672'),'common convex exclusion')
# One common state witnesses the failure of both score tests.
a1=acb_mat([[5],[acb(-1,-2)]])
s0,r0=[(adj(a1)*M*a1)[0,0].real/30 for M in (operator(6,1),operator(16,3))]
check(arb('.66576879015')<s0<arb('.66576879016')<arb(2)/3,'S at common state')
check(arb('.66285772193')<r0<arb('.66285772194')<arb(175)/264,'R at common state')
check(eig(operator(53,10))[0]>arb('.66268844')>arb(387)/584+arb('.000017'),'new score margin')
print('positive sector vector (5,-1-2i)/sqrt(30), S R',fmt(s0),fmt(r0))
# Use every signed direction for the upper certificates.
D=6000000
Y=np.array([y for y in product((-1,0,1),repeat=8) if any(y)],dtype=np.int64)
n=abs(Y).sum(axis=1)
h=sum(abs(Y[:,i]+Y[:,j]) for i,j in edges)
def quant(x):
    v=round(float(x*D))
    check(abs(x*D-v)<1 and abs(v)<=D+1,'round')
    return v
check((25*D)**2<2**63 and len(Y)==6560,'range')
for j,col in enumerate(Z):
    z=Y@np.array([[quant(x) for x in coeff(t)] for t in col],dtype=np.int64)
    sq=(z[:,1:]**2).sum(1)
    for den,m in [(6,0),(24,57 if j<12 else 45)]:
        room=h*(D//den)+(D//100*m)*(Y@dots[:,j])-z[:,0]-n*(3+D//1000)
        check((room>0).all() and (room*room>=sq).all(),'decoder')
print('PASS signed comparisons',28*2*len(Y),'one sector. Other by symmetry.')
