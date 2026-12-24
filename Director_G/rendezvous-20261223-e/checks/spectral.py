"""Numerical cross-check by reversible diagonalization and direct KL summation.
The grid is a regression test. Uniform phase bounds are proved separately.
"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
from law import PI,X,Y,Q,require
from readout import C

N=4096
pi=np.array(PI,float)
p=np.array([X,Y],float)
b=np.sqrt(pi)
l,v=np.linalg.eigh(np.array(Q,float)*b[None,:]/b[:,None])
require(np.max(abs(l-[-2,-1,0]))<1e-13,"spectrum")
t=.25*(np.arange(32)[None,:]+(np.arange(N)[:,None]+.5)/N)
# Analytically integrate each spectral component over the uniform gate.
factor=np.ones(3)
factor[:2]=np.expm1(l[:2]*.25)/(l[:2]*.25)
a=np.einsum("jtq,iq,kq->jtik",np.exp(t[:,:,None]*l)*factor,(p/b)@v,v*b[:,None])
require(np.max(abs(a.sum(-1)-1))<2e-14,"unit mass")
for c,count,cap in ((np.eye(3),4,.000102),(np.array(C,float),2,.005484)):
    bath=c@pi
    x=a@c.T
    delta=x-bath
    rad=abs(delta).sum(-1)/2
    g=rad[:,:,0]-rad[:,:,1]
    require(np.all((g[:,1:]*g[:,:-1]<0).sum(1)==count),"phase")
    target=np.where((g<0)[:,:,None],rad.mean(2,keepdims=True),rad)
    y=bath+delta*(target/rad)[:,:,:,None]
    adj=abs(y-bath).sum(-1)/2
    require(y.min()>.15 and np.max(abs(y.sum(-1)-1))<2e-14,"alternative")
    require(np.min(adj[:,:,0]-adj[:,:,1])>=-1e-14,"null")
    # Stable form of KL, adding the zero-sum linear correction.
    d=(x-y)/y
    kl=(y*((1+d)*np.log1p(d)-d)).sum(axis=(1,2,3))*10**6
    require(0<kl.min()<=kl.max()<cap,"KL budget")
    print("PASS",N,"phases",count,"roots bracketed, null has no negative gap to tolerance")
    print("  at n=1000000 joint KL maximum over tested phases",f"{kl.max():.5g}","below",cap)
