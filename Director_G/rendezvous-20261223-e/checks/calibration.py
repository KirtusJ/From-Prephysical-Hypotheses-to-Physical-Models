"""Paired simulation. Exact population means or new independent shots at each gate.
One calibration and one optional reference acquisition per trial, reused at all gates.
"""
from math import log, sqrt, exp
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import PI,H,W,require
from readout import C

R,K=10000,32
seed=24122601
rng=np.random.default_rng(seed)
C=np.array(C,float)
p=np.array(PI,float)
ref=C@p
h=.25
r=(1+exp(-h))/2
u=r*np.exp(-h*(rng.random((R,1))+np.arange(K)))[:,:,None]
def dev(lines):
    a,b=np.array(lines,float).T
    return (1-exp(-h))/(h*r)*u*(a+u*b)
def norm(x):
    return np.abs(x).max(axis=-1)
def flips(g,rad=0):
    last=np.zeros(len(g),dtype=int)
    total=last.copy()
    for s in np.where(np.abs(g)>rad,np.sign(g),0).T:
        total+=last*s<0
        last=np.where(s==0,last,s)
    return total
def draw(x,n,shape=None):
    if n==0:
        return x
    k=rng.multinomial(n,x,size=shape)
    require(k.min()>=0 and np.all(k.sum(-1)==n),"sampling")
    return k/n
def span_error(m,mat):
    # Independent alternative analysis, same 0.05 budget for this rule alone.
    # Invert two-sided Bernoulli Bernstein. See Notes.md.
    if not m:
        return np.zeros((R,1))
    l=log(2*(9+6*K+3)/.05)/m
    b=l*(np.abs(1-2*mat)+1/3)
    eta=(b+np.sqrt(b*b+2*l*(1+2*l)*mat*(1-mat)))/(1+2*l)
    # Sum of the largest two entry radii per row bounds its range.
    return np.sort(eta,axis=2)[:,:,1:].sum(axis=2).max(axis=1)[:,None]
def eps(n):
    return sqrt(log(2*(9+6*K+3)/.05)/(2*n)) if n else 0.

d,e=dev(H),dev(W)
truth=norm(d)-norm(e)
hot,warm=(x@C.T for x in (p+d,p+e))
require(np.all(flips(truth)==4) and np.all(flips(norm(hot-ref)-norm(warm-ref))==2),"phase control")
print("NumPy",np.__version__,"seed",seed,"trials",R,"0 means exact means")
print("M n reference | raw_flips_mean raw4 all32_right any_cert_flip cert4 band_misses | alternate_histogram_0_to_4_or_NA alternate_misses")
for m in (1000,50000,5000000,0):
    mat=np.stack([draw(C[:,j],m,R) for j in range(3)],axis=2) if m else np.broadcast_to(C,(R,3,3))
    require(np.all(np.linalg.det(mat)>.5),"stop on ill-conditioned trial, do not drop it")
    inv=np.linalg.inv(mat)
    kt=np.ptp(inv,axis=2).max(axis=1)[:,None]
    it=inv.transpose(0,2,1)
    a=eps(m)
    span=span_error(m,mat)
    require(np.all(kt*span<1),"alternate inconclusive")
    require(np.all(2*kt*a<1),"vacuous bound")
    for n in ((0,1000,50000,10**6,10**14,10**15) if m==50000 else (0,)):
        y1,y2=draw(hot,n),draw(warm,n)
        bath=draw(ref,n,R)[:,None,:] if n else ref
        for how in ("theory","matched"):
            if how=="theory":
                x,z=(norm(y@it-p) for y in (y1,y2))
                band=2*kt*(eps(n)+a)
            else:
                x,z=(norm((y-bath)@it) for y in (y1,y2))
                band=kt*(4*eps(n)+2*a*(x+z))/(1-2*kt*a)
            g=x-z
            raw=flips(g)
            # Fixed numerical slack is only for this floating-point experiment.
            cert=flips(g,band+1e-13)
            failures=np.any(abs(g-truth)>band+1e-13,axis=1)
            extra="NA"
            if how=="matched":
                alt=kt*(4*eps(n)+span*(x+z))/(1-kt*span)
                altcount=flips(g,alt+1e-13)
                miss=np.any(abs(g-truth)>alt+1e-13,axis=1)
                require(np.all((altcount<=4)|miss),"alternate count")
                extra=" ".join(str(v) for v in np.bincount(altcount,minlength=5))+" | "+str(miss.sum())
            print(m,n,how,f"{raw.mean():.4f}",(raw==4).sum(),
                  ((truth*g>0).all(axis=1)).sum(),(cert>0).sum(),(cert==4).sum(),failures.sum(),extra)
            require(np.all((cert<=4)|failures),"invalid count lower bound")
            if m==n==0:
                require(np.all(cert==4),"positive control")
print("PASS")
