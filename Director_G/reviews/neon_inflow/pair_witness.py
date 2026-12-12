"""Full site dephasing and a finite-time projector witness at longitudinal k=0."""
import numpy as np
from scipy.linalg import schur
from wall_twist import slab

def audit(length):
    W,_=slab(length)
    T,V=schur(W,output="complex")
    phases=np.angle(T.diagonal())
    order=np.argsort(abs(phases))
    pair=V[:,order[:2]]
    P=pair@pair.conj().T
    rho=P/2
    site=np.arange(2*length)//2
    clone=rho*(site[:,None]==site[None,:])
    assert all(np.array_equal(rho[2*j:2*j+2,2*j:2*j+2],
                              clone[2*j:2*j+2,2*j:2*j+2]) for j in range(length))
    weight=np.trace(P@clone).real
    print("width",length,"clone population",weight,"bulk gap",abs(phases[order[2]]))
    onwall=np.isin(site,[0,length-1,length//2,length//2-1])
    for ticks in (0,1,2,4,8):
        evolved=np.linalg.matrix_power(W,ticks)
        p=[np.trace((evolved@state@evolved.conj().T)[onwall][:,onwall]).real for state in (rho,clone)]
        print("near-wall",ticks,*np.round(p,7))
    for N in (2,4,8,16,32):
        power=np.eye(2*length)
        K=power.copy()
        for _ in range(1,N):
            power=power@W
            K=K+power
        K=K/N
        product=np.eye(2*length)
        for j in range(N.bit_length()-1):
            product=product@(np.eye(2*length)+np.linalg.matrix_power(W,2**j))/2
        assert np.max(abs(K-product))<1e-13
        response=abs(np.mean(np.exp(1j*phases[:,None]*np.arange(N)),axis=1))**2
        ceiling=response[order[2:]].max()
        accept=[np.trace(K@state@K.conj().T).real for state in (rho,clone)]
        assert accept[0]>ceiling
        for state,prob in zip((rho,clone),accept):
            w=np.trace(P@state).real
            assert prob<=w*accept[0]+(1-w)*ceiling+1e-12
        print("N",N,"inside,clone,outside max",*np.round([*accept,ceiling],9))
if __name__=="__main__":
    audit(20)
