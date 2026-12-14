"""Numerical adverse checks for Articles 03 and 04. Proofs are separate."""
import numpy as np
from math import pi
def need(ok,m):
    if not ok:raise ArithmeticError(m)
def rays(n,a,b,w):
    j=np.arange(n+1)
    cap=np.minimum(np.minimum(j,n-j)*(a+b),pi/2)
    x=cap*a/(a+b) if a+b else cap*0
    y=cap-x
    need(max(abs(np.diff(x)))<=a+1e-12 and max(abs(np.diff(y)))<=b+1e-12,'calibration')
    u=np.stack([np.cos(x),np.sin(x)],axis=1)
    v=np.stack([np.sin(y),np.cos(y)],axis=1)
    M=w*u[:,:,None]*u[:,None,:]-(1-w)*v[:,:,None]*v[:,None,:]
    p=(1+np.linalg.svd(M,compute_uv=False).sum(1))/2
    q=(1+np.sqrt(np.maximum(0,1-4*w*(1-w)*np.sin(cap)**2)))/2
    need(np.max(abs(p-q))<1e-11,'trace norm')
    return p
n=0
for steps in [1,2,7,8,11,254,255]:
    for a,b in [(0,0),(0,0.25),(.003,.009),(.8,.2),(pi/4,pi/4),(pi/2,pi/2)]:
        for w in [.1,.5,.92]:
            rays(steps,a,b,w)
            n+=1
need(abs(rays(8,pi/4,pi/4,.5)[4]-.5)<1e-12 and abs(np.cos(4*pi/4)**2-1)<1e-12,'counterexample')
print('PASS trace norm sequences',n,'uncapped 1 correct 0.5')
# Four preparations on a periodic multiple of six. Through the checked times
# every change is inside this window by the radius-one cone bound.
x=np.arange(-1200,1200)
row=np.array([[(m>>(x%6))&1 for m in (38,11)] for _ in range(4)],dtype=np.uint8)
for p,(start,u,v) in zip(row,[(2,15,0),(-1,78,23),(-5,1395,470),(-5,1555,194)],strict=True):
    p[0,1220:1224]^=1
    for a,m in zip(p,[u,v]):
        for j in range(12):a[1200+start+j]^=(m>>j)&1
for t in range(1054):
    if t>=30 and t%2==0:
        k=(t-30)//2
        dep=np.flatnonzero((row!=row[0]).any(axis=(0,1)))
        need(x[dep[-1]]==-14-k,'rightmost')
        u,v=row[:,:,dep[-1]].T
        need((u^v).tolist()==[0,0,1,1] and (v if k%2==0 else 1-u).tolist()==[0,1,0,1],'decoder')
    a,b=row[:,0],row[:,1]
    row=np.stack([b,a^b^(np.roll(b,1,axis=1)|np.roll(b,-1,axis=1))],axis=1)
print('PASS nearest distinguishing pair and recovery at 512 successive delays')
