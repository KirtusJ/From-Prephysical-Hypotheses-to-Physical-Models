"""Density matrices on the 3-dimensional GHZ support and qutrit Bell code."""
from itertools import product
import numpy as np
def replay():
    w=np.exp(2j*np.pi/3)
    U=np.array([[w if j==k else 1 for k in range(3)] for j in range(3)])
    tags=U/np.sqrt(3)
    assert np.allclose(tags@tags.conj().T,np.eye(3))
    g=np.ones(3)/np.sqrt(3); ghz=np.outer(g,g); I=np.eye(3)
    bell=g # |00>, |11>, |22> correlated Bell subspace
    orbit=np.diag(U.flatten())
    encoded_basis=[np.diag(row) for row in U]
    out={}
    for n in range(25):
        v=n/24;record=v*ghz+(1-v)*I/3
        state=orbit@np.kron(ghz,record)@orbit.conj().T
        clean=orbit.conj().T@state@orbit
        reshaped=clean.reshape(3,3,3,3)
        bell_rho=reshaped.trace(axis1=1,axis2=3)
        key_rho=reshaped.trace(axis1=0,axis2=2)
        measured=np.diag(np.diag(key_rho))
        conditional=[d@record@d.conj().T for d in encoded_basis]
        # Input-independent proper marginal: trace of any missing k-register kills coherences.
        assert all(np.allclose(np.diag(d),np.ones(3)/3) for d in conditional)
        y=(1+2*v)*I/9
        assert all(np.linalg.eigvalsh(y-d/3).min()>-1e-12 for d in conditional)
        guess=sum(np.vdot(tags[j],d@tags[j]).real/3 for j,d in enumerate(conditional))
        assert abs(y.trace()-guess)<1e-12
        # Full GHZ key has three equal Schmidt coefficients across every proper cut.
        for size in range(1,4):
            m=np.zeros((3**size,3**(4-size)))
            for k in range(3):m[k*(3**size-1)//2,k*(3**(4-size)-1)//2]=1/np.sqrt(3)
            assert np.allclose(np.linalg.svd(m,compute_uv=False)[:3],np.ones(3)/np.sqrt(3))
        # Explicitly cancel the known first key, then average over remaining independent draws.
        wrong=0.
        for four in product(range(3),repeat=4):
            phase=U[:,four].prod(axis=1)*U[:,four[0]].conj()
            wrong+=abs(np.vdot(bell,phase*bell))**2/81
        vals=[np.vdot(bell,bell_rho@bell).real,wrong,guess,1/3,np.vdot(g,key_rho@g).real,np.vdot(g,measured@g).real]
        for t,a in enumerate(vals):out[f"{t},{n}"]=round(1e6*a)
    return out
