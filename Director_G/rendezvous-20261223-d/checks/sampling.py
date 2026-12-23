"""Synthetic experiments only. Independently prepared arms. Same trajectory within an arm where indicated."""
import sys
from pathlib import Path
from math import sqrt, log, exp
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import F, H,W,PI,Q,prob,best,require
from clock import box

R=20000
PI0=np.array(PI,dtype=float)
z=np.array([float(s) for s,y in best()])
p=np.array([[prob(a,t) for t,y in best()] for a in [H,W]],dtype=float)
require(np.allclose(p.sum(-1),1,atol=2e-16,rtol=0),"unit mass")
P=np.tile(PI0[:,None],(1,3))
A=P-np.eye(3)-np.array(Q,dtype=float)

def kernel(t):
    u=exp(-t)
    return P+(np.eye(3)-P)*u+(u*u-u)*A

def draw(rng,n,probs,size=None):
    a=rng.multinomial(n,probs,size=size)
    require(np.all(a.sum(axis=-1)==n) and a.min()>=0,"draw support")
    return a

def follow(rng,n):
    # Vector of state counts for R independent runs per preparation.
    trials=[draw(rng,n,p[:,0],(R,2))]
    for j in range(1,5):
        k=kernel(log(z[j-1]/z[j]))
        require(np.allclose(p[:,j-1]@k.T,p[:,j],atol=1e-15,rtol=0),"Markov update")
        counts=sum(draw(rng,trials[-1][:,:,i],k[:,i]) for i in range(3))
        trials.append(counts)
    return np.stack(trials,axis=2)/n

def contrasts(samples,reference):
    distances=np.max(np.abs(samples-reference),axis=3)
    return distances[:,0]-distances[:,1]

def count(g,rad):
    # Ignore undecided points. Count alternating, confidently signed observations.
    prev=np.zeros(len(g),dtype=int)
    c=prev.copy()
    for col in g.T:
        s=np.where(np.abs(col)>rad,np.sign(col),0)
        c+=(s*prev<0)
        prev=np.where(s!=0,s,prev)
    return c

def show(tag,n,g,rad):
    raw=count(g,0)
    robust=count(g,rad)
    print(f"{tag:12} {n:16d} {raw.mean():.4f} {(raw==4).sum():5d} {(robust>=1).sum():5d} {(robust==4).sum():5d}")

def main():
    rng=np.random.Generator(np.random.PCG64(232612))
    print("Numpy",np.__version__,"experiments per row",R)
    print("design        n per arm/time   rawMean  raw4  band>=1 band4 (last three in counts)")
    for n in [1000,10**6,10**9,10**12,10**13,10**14,10**15]:
        data=draw(rng,n,p,(R,2,5))/n
        # Sanity check generator behavior at large n against marginal binomial moments.
        standardized=(data-p)*np.sqrt(n/(p*(1-p)))
        require(np.max(abs(standardized.mean(axis=0)))<.055 and
                np.max(abs(standardized.var(axis=0)-1))<.08,"binomial moments")
        radius=2*sqrt(log(1200)/(2*n))
        show('separate',n,contrasts(data,PI0),radius)
        bath=draw(rng,n,PI0,R)[:,None,None,:]/n
        show('shared-bath',n,contrasts(data,bath),4*sqrt(log(1320)/(2*n)))
        if n<=10**6 or n>=10**13:
            # The same paths are read at all times. Across paths each marginal is iid.
            show('same-paths',n,contrasts(follow(rng,n),PI0),radius)
        if n in [1000,10**6,10**14]:
            null=draw(rng,n,p[0],(R,2,5))/n
            show('equal-arms',n,contrasts(null,PI0),radius)
    print("Combined: forward gates width .25, step .25, random phase per experiment, known reference")
    h=.25
    ratio,scale=box(h)
    k=32
    # 32 starts in [0,8). Random independent time for each new snapshot within each gate.
    u=ratio*np.exp(-(rng.random((R,1))+np.arange(k))*h)
    for q in [0,.004,.005]:
        M=np.array([[1-q,q,0],[q,1-q,0],[0,0,1.]])
        gtrue=[]
        data=[]
        for arm in (H,W):
            a,b=np.array(arm,dtype=float).T
            probs=(PI0+scale*u[:,:,None]*(a+u[:,:,None]*b))@M.T
            gtrue.append(np.max(np.abs(probs-PI0@M.T),axis=2))
            data.append(probs)
        pop=gtrue[0]-gtrue[1]
        print("q",q,"noiseless counts 0..4",*np.bincount(count(pop,0),minlength=5))
        for n in [1000,10**6,10**14,10**15]:
            distances=[np.max(abs(draw(rng,n,x)/n-PI0@M.T),axis=2) for x in data]
            show("grid",n,distances[0]-distances[1],2*sqrt(log(12*k/.05)/(2*n)))
    print("PASS")

if __name__=='__main__':
    main()
