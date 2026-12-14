"""Construct actual reply kernels from simulated pulse data, then replay the
joint sign distribution by direct enumeration. Float diagnostics only.
No imports from the certificate or verification scripts.
"""
from itertools import product,combinations
from pathlib import Path
import csv
import numpy as np
def need(t,s):
    if not t:raise ArithmeticError(s)
with Path(__file__).with_name('cross_schedule.csv').open() as f:
    raw=np.array([list(map(int,r[2:])) for r in list(csv.reader(f))[1:]],dtype=int)
pulse=raw[:,4:]
v=raw[8:,:4]
d=raw[:8,:4]@v.T
k=abs(v).sum(1)
target=d/np.sqrt(k)
Q=np.eye(4)[[1,0,3,2]]
H=np.array([[0,0,0,0],[0,3,1,0],[0,1,1,0],[0,0,0,2]])
J=np.diag([1,-1,-1,1])
def evolve(A):
    val,vec=np.linalg.eigh(A)
    return (vec*np.exp(-1j*val))@vec.T.conj()
def words(lam,b):
    z=np.broadcast_to(np.eye(4),(36,4,4)).copy()
    t=np.zeros(36,dtype=int)
    for x,sign in zip(pulse.T,[1,1,-1,1,-1,1],strict=True):
        F=np.array([evolve(H*j/1000) for j in x-10-t])
        z=evolve(.02*H+b*sign*lam*np.pi/2*Q)@F@z
        t=x+10
    z=np.array([evolve(H*j/1000) for j in 8000-t])@z
    need(abs(z.conj().transpose(0,2,1)@z-np.eye(4)).max()<1e-12,'unitaries')
    return z
plus=np.array([1,1,2j,2j])/np.sqrt(10)
minus=J@plus
sg=(-1,1)
def law(W,pol,other=minus):
    out=np.zeros((8,28,2,2))
    for i,(s,a) in enumerate(zip(sg,[other,plus],strict=True)):
        need(abs(Q@a-s*a).max()<1e-13,'initial sign')
        for l,r in pol:
            state=W[r][None,8:]@(W[l][:8,None]@a[:,None])
            for j,t in enumerate(sg):
                proj=((np.eye(4)+t*Q)/2)@state
                out[:,:,i,j]+=(abs(proj)**2).sum(axis=(-1,-2))/(2*len(pol))
    need(abs(out.sum(axis=(-1,-2))-1).max()<1e-12,'mass')
    return out
# f is odd, so specify it on the eight masks with first component +1.
# Enumerate vertices of the cube section by solving for four components
# while fixing the other four at signed endpoints.
R=np.array(list(product(sg,repeat=4)),dtype=float)
A=R[8:].T/8
corners=R.T
basis=[]
for free in combinations(range(8),4):
    j=list(free)
    b=sorted(set(range(8))-set(j))
    if abs(np.linalg.det(A[:,j]))>1e-8:
        basis.append((j,b,np.linalg.inv(A[:,j]),A[:,b]@corners))
def response(x):
    for j,b,inv,values in basis:
        sols=inv@(x[:,None]-values)
        ok=np.flatnonzero(abs(sols).max(axis=0)<=1+1e-12)
        if len(ok):
            g=np.empty(8)
            g[j]=sols[:,ok[0]].clip(-1,1)
            g[b]=corners[:,ok[0]]
            f=np.concatenate((-g[::-1],g))
            need(abs(f).max()<=1 and abs(f@R/16-x).max()<1e-12,'reply')
            return f
    raise ArithmeticError('no reply')
def decode(C):
    F=np.zeros((2,28,16))
    for o in [0,1]:
        for j in range(28):
            F[o,j]=response(7.5*(C-target)[o::2,j])
    return F
def replay(F,blind=False):
    joint=np.zeros((8,28,2,2))
    retain=15/(13*np.sqrt(k)*np.where(k==2,5/6,2/3))
    for row in range(8):
        i,o=divmod(row,2)
        # Negative control: remove the row dependence of both sign records.
        sa=R[:,0] if blind else (-1)**o*R[:,i]
        sb=R[:,0] if blind else R[:,i]
        for a,s in enumerate(sg):
            for b,t in enumerate(sg):
                joint[row,:,a,b]+=2/15*((1+t*F[o])/2)@(sb==s)/16
                for j in range(4):
                    if j==i:continue
                    reply=np.sign(np.outer(v[:,i],R[:,i])+np.outer(v[:,j],R[:,j]))*retain[:,None]
                    joint[row,:,a,b]+=13/45*((1+t*reply)/2)@(sa==s)/16
    need(joint.min()>=0 and abs(joint.sum(axis=(-1,-2))-1).max()<1e-12,'decoder mass')
    return joint
def corr(P):return np.sum(P*np.outer(sg,sg),axis=(-1,-2))
def score(P):return np.sum(corr(P)*d*np.where(k==2,6,1))/384
count=0
common=[(1,1),(-1,-1)]
for lam in [.99,1.,1.01]:
    W={b:words(lam,b) for b in sg}
    for pol in [common]+([[p] for p in product(sg,repeat=2)] if lam==1 else []):
        actual=law(W,pol)
        F=decode(corr(actual))
        match=replay(F)
        de=abs(corr(match)-corr(actual)).max()
        dj=abs(match-actual).max()
        need(de<1e-12,'product')
        if pol==common:need(dj<1e-12,'joint')
        else:need(dj>1e-4,'fixed polarity contrast')
        control=score(replay(F,True))
        need(control<2/3 and score(match)>2/3,'precommit control')
        print(lam,pol,'product',format(de,'.3g'),'joint',format(dj,'.3g'),'precommitted',round(float(control),6))
        count+=1
    if lam==1:
        adverse=law(W,common,np.array([1,-1,0,0])/np.sqrt(2))
        q=replay(decode(corr(adverse)))
        need(abs(corr(q)-corr(adverse)).max()<1e-12 and abs(q-adverse).max()>1e-6,'unequal-state contrast')
        print('Unmatched sign states, maximum joint discrepancy',round(float(abs(q-adverse).max()),8))
need(count==7,'scope')
print('PASS 1568 product cells and 2688 raw probabilities in the symmetric pooled cases')
