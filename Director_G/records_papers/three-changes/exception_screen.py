"""Floating screen for a setting-conditional multiplier exception. Supply the unpacked evidence folder. Optional exploratory computation."""
from itertools import product,combinations
import sys
from pathlib import Path
import csv
import numpy as np
def need(t,s):
    if not t:raise ArithmeticError(s)
with (Path(sys.argv[1])/'cross_schedule.csv').open() as f:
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
    for x,f,sign in zip(pulse.T,lam,[1,1,-1,1,-1,1],strict=True):
        F=np.array([evolve(H*j/1000) for j in x-10-t])
        z=evolve(.02*H+b*sign*f*np.pi/2*Q)@F@z
        t=x+10
    z=np.array([evolve(H*j/1000) for j in 8000-t])@z
    need(abs(z.conj().transpose(0,2,1)@z-np.eye(4)).max()<1e-12,'unitaries')
    return z

e=np.array([[1.,0],[1.,0],[0,1.],[0,1.]])/np.sqrt(2)
corner=list(product([.99,1.01],repeat=6))
def adj(T):return T.conj().swapaxes(-2,-1)
cells=0
for b in (-1,1):
    W=np.stack([words(f,b) for f in corner])
    V=(W[:,:8]@e)[:,None,:,None]
    B=(adj(W[:,8:])@Q@W[:,8:])[None,:,None]
    cells=cells+(adj(V)@B@V)*.5
need(cells.shape==(64,64,8,28,2,2),'shapes')
def low(M):
    return (M[...,0,0].real+M[...,1,1].real)/2-np.hypot((M[...,0,0].real-M[...,1,1].real)/2,abs(M[...,0,1]))
for a,b in [(16,3),(6,1),(1,0),(2,1)]:
    score=cells*(d*np.where(k==2,a,b)/(48*a+96*b))[None,None,:,:,None,None]
    proj=score.sum(axis=3)
    total=proj.sum(axis=2)
    print('weights',a,b,'standard minimum',low(total).min())
    for mode,rows in [('P',proj),('S',score.sum(axis=2).swapaxes(0,1))]:
        T=total if mode=='P' else total.swapaxes(0,1)
        best=[]
        for j in range(6):
            idx=np.arange(64)^(1<<(5-j))
            diff=rows[idx]-rows
            val=low(T[:,:,None]+diff)
            r,c,i=map(int,np.unravel_index(val.argmin(),val.shape))
            best.append((float(val.min()),r,c,i+1,j+1))
        print(mode,min(best),flush=True)
    # Modifying two distinct rows of the same prefix family.
    if (a,b)==(16,3):
        best=[]
        for i in range(8):
            for j in range(6):
                delta=proj[np.arange(64)^(1<<(5-j)),:,i]-proj[:,:,i]
                for l in range(i+1,8):
                    for m in range(6):
                        other=proj[np.arange(64)^(1<<(5-m)),:,l]-proj[:,:,l]
                        z=low(total+delta+other)
                        r,c=map(int,np.unravel_index(z.argmin(),z.shape))
                        best.append((float(z.min()),r,c,i+1,j+1,l+1,m+1))
        print('P x 2',min(best))
        _,r,c,i,j,l,m=min(best)
        chosen=[r]*8
        chosen[i-1]^=1<<(6-j)
        chosen[l-1]^=1<<(6-m)
        z=[]
        for p in range(8):
            if p not in (i-1,l-1):
                for f in range(6):
                    indices=chosen.copy()
                    indices[p]^=1<<(5-f)
                    h=proj[indices,c,np.arange(8)].sum(axis=0)
                    z.append((float(low(h)),p+1,f+1,indices))
        print('one more prefix change',min(z))
        t=min(z)[3]
    print('chosen pattern minimum',float(low(proj[t,20,np.arange(8)].sum(axis=0))))
