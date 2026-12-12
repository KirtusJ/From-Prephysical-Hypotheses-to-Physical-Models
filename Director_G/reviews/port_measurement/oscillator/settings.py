"""Spin versus one oscillator. Use the second mode only through a partial trace."""
import json
import numpy as np
from scipy.special import erf
from evolve import basis,check,evolve
from verify import witness

def sign_momentum(C):
    n=len(C);j=np.arange(n)
    u=basis(np.array([0.]),n)[:,0]
    d=np.sqrt(2*j)*np.roll(u,1)
    diff=j[:,None]-j
    mat=(np.outer(d,u)-np.outer(u,d))/np.where(diff==0,1,diff)
    # Momentum representation phases, then evaluate X by opposite parities.
    V=(-1j)**j[:,None]*C
    return -float(np.vdot(V,mat@V).real)
def blurred(C,sig,N):
    # Momentum sign detector with independent Gaussian additive noise.
    p=(np.arange(N)+.5-N/2)*32/N
    A=basis(p,len(C)).T@((-1j)**np.arange(len(C))[:,None]*C)
    return -float((erf(p/(np.sqrt(2)*sig))@(abs(A)**2).sum(1))*32/N)
def trial(C):
    A=sign_momentum(C);B=witness(C,200)
    result=[]
    for sig in [0.,.05,.1,.15,.2]:
        x=A if sig==0 else blurred(C,sig,2048)
        if sig:check(abs(x-blurred(C,sig,4096))<2e-10,'momentum integration')
        z=B*np.exp(-50*sig**2)
        result.append(dict(sigma=sig,X=x,Z=float(z),sum_sq=float(x*x+z*z),
                           dephased=float(x*x),linear=float(3*x+z)))
    return result
if __name__=='__main__':
    out={}
    for g in [0,2]:
        C=np.load(f'coeff{g}.npy')[80]
        fine=trial(C);small=trial(evolve(52,36,g)[0][80])
        err=max(abs(r['sum_sq']-s['sum_sq']) for r,s in zip(fine,small))
        check(err<1.e-6 and fine[2]['sum_sq']>1.04 and fine[-1]['sum_sq']>0,'stability')
        if g==0:
            for r in fine:
                check(abs(r['X']-erf(5/np.sqrt(1+2*r['sigma']**2)))<2e-12,'known sign response')
        out[g]=dict(rows=fine,cutoff_delta=err)
        print(g,err,[round(r['sum_sq'],7) for r in fine],fine[2])
    open('settings.json','w').write(json.dumps(out,indent=2)+'\n')
