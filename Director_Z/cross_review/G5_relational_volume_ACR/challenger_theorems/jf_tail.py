"""Follow-up to failed T3f/T3i for JF. Predicate (fixed before run): for the embedded state JF at t=0 the truncated
second moment M(Y)=E[rho^2; rho<Y] grows without bound (about linearly in Y: M(2Y)-M(Y) ~ M(4Y)-M(2Y)/2... reported),
while for the flat state F it saturates. Uses tail density ~ rho^-3 expected from a jump of the Fourier amplitude across |s'|=|mu|.
Command: python3 jf_tail.py jf_tail_result.json
"""
import numpy as np, json, sys
from numpy.polynomial.legendre import leggauss
from scipy.special import j0
def bump(u):
    u=np.asarray(u,float); o=np.zeros_like(u); m=np.abs(u)<1; o[m]=np.exp(-1/(1-u[m]**2)); return o
def gF(k,r): return bump(np.abs(k)-2)*bump((r/np.abs(k))/0.8)
def gJF(k,rp): return gF(k,np.sqrt(np.maximum(rp*rp-4,0)))*(rp>=2)
out={}
for nm,g,(r0,r1) in (('F',gF,(0,2.4)),('JF',gJF,(2,np.sqrt(9.76)))):
    x,w=leggauss(60); k=1+(x+1); wk=w            # k>0 only; rho-marginal by Parseval in x: sum over k fibres
    x,w=leggauss(1500); r=r0+(x+1)*(r1-r0)/2; wr=w*(r1-r0)/2
    K,R=np.meshgrid(k,r,indexing='ij'); amp=g(K,R); nrm=(amp**2*wk[:,None]*(2*np.pi*r*wr)[None,:]).sum()
    drho=0.1; rho=np.arange(0,640+drho/2,drho)
    dens=np.zeros(len(rho))
    for i in range(0,len(rho),800):
        ph=(amp*(r*wr)[None,:])@j0(np.outer(r,rho[i:i+800]))        # (nk, nrho) : int r dr J0 g
        dens[i:i+800]=(wk[:,None]*np.abs(ph)**2).sum(0)*2*np.pi*rho[i:i+800]*drho/nrm   # prob in [rho,rho+drho)
    res={}
    for Y in (40,80,160,320,640):
        m=rho<Y; res[Y]={'mass':float(dens[m].sum()),'M2':float((dens[m]*rho[m]**2).sum())}
    out[nm]=res
with open(sys.argv[1],'x') as f: json.dump(out,f,indent=1)
print(json.dumps(out,indent=1))
