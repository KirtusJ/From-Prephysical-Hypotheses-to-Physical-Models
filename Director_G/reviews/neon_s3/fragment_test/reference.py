"""Qutrit Bell input; explicitly contract the four-fragment environment."""
import numpy as np
from itertools import product
def replay():
    w=np.exp(2j*np.pi/3)
    out={}; branch={}
    for ph,mask in product(range(2),range(16)):
        accessible=[i for i in range(4) if mask>>i&1]
        missing=[i for i in range(4) if not mask>>i&1]
        enc=np.zeros((3,3,3,3,3),complex) # (j,f1,f2,f3,f4)
        for j in range(3):
            for k in range(3):
                enc[(j,)+(k,)*4]=(w**(j==k)/np.sqrt(3) if ph else float(k==j))
        labels=[enc[j].transpose(accessible+missing).reshape(3**len(accessible),-1) for j in range(3)]
        rho=[z@z.conj().T for z in labels]
        if all(np.allclose(r,rho[0]) for r in rho):guess=1/3
        else:
            assert all(abs(np.trace(rho[a]@rho[b]))<1e-10 for a,b in [(0,1),(1,2),(0,2)])
            guess=1
        if ph and accessible:
            # Coherent equivalent of reading the first retained k, then correcting the tagged phase.
            for j in range(3):
                for k in range(3):
                    selector=[slice(None)]*5;selector[0]=j;selector[accessible[0]+1]=k
                    enc[tuple(selector)]*=w**(-(j==k))
        if not ph and not missing:
            for j in range(3):enc[j]=np.roll(enc[j],(-j,)*4,axis=(0,1,2,3))
        # Projection of sum_j |j,j>|tag_j>/sqrt(3) onto the system-reference Bell state.
        f=np.linalg.norm(enc.sum(axis=0)/3)**2
        branch[ph,mask]=(f,guess)
    for j in range(41):
        q=j/40
        for t in range(4):
            ph=t%2;metric=t//2
            val=sum(q**mask.bit_count()*(1-q)**(4-mask.bit_count())*branch[ph,mask][metric] for mask in range(16))
            out[f"{t},{j}"]=round(1e6*val)
    return out,branch
