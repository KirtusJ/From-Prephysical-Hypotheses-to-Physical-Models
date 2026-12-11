"""Direct exterior-power check of joint total-charge measurement on a 2x4 torus."""
from itertools import combinations
import numpy as np
from charge_reads import Pump,histogram

def verify():
    model=Pump(2,4)
    occ=np.array(list(combinations(range(8),4)))
    counts=np.repeat(model.wall,2)[occ].sum(axis=1)
    total=counts[:,None]+counts[None,:]
    coeff=np.linalg.det(model.start[:,occ,:])
    psi=coeff[0,:,None]*coeff[1,None,:]
    S=np.repeat(np.eye(8)[None,:,:],2,axis=0)
    for t in range(7):
        S=model.at(model.momenta+np.pi*(t+.5)/7)[:,:8]@S
    lifts=[np.linalg.det(u[occ[:,None,:,None],occ[None,:,None,:]]) for u in S]
    ds,p,*_=histogram(model,7,1)
    oracle=np.zeros_like(p)
    for n in np.unique(total):
        amp=lifts[0]@(psi*(total==n))@lifts[1].T
        for end in np.unique(total):
            oracle[end-n]+=np.sum(abs(amp[total==end])**2)
    assert np.max(abs(oracle-p))<1e-12
    print("Maximum two-sector Fock-space discrepancy:",np.max(abs(oracle-p)))

if __name__=='__main__':
    verify()
