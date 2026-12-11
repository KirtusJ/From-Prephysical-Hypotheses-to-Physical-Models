"""Resolve sign of the near-zero phase under specified measurement restrictions."""
import numpy as np
from scipy.linalg import schur
from wall_twist import slab

def run(n):
    W,_=slab(n)
    assert np.max(abs(W.imag))==0
    t,V=schur(W,output="complex")
    angles=np.angle(t.diagonal())
    pair=np.argsort(abs(angles))[:2]
    plus=V[:,pair[np.argmax(angles[pair])]]
    tau=max(angles[pair])
    # Real rotation plane: the conjugate is the negative-eigenphase state.
    assert np.linalg.norm(W@plus.conj()-np.exp(-1j*tau)*plus.conj())<1e-12
    assert abs(np.dot(plus,plus))<1e-7
    delta=np.outer(plus,plus.conj())-np.outer(plus.conj(),plus)
    # Best site-first measurement: trace distance after deleting offsite blocks.
    tv=sum(np.linalg.svd(delta[j:j+2,j:j+2],compute_uv=False).sum()/2
           for j in range(0,2*n,2))
    # Coherently route these two rails, retaining all unmatched outcomes.
    i,j=0,2*(n//2-1)+1
    routed=abs(delta[i,j].imag)
    p=[]
    for vec in (plus,plus.conj()):
        p.append(abs(vec[i]+1j*vec[j])**2/2)
    assert abs(abs(p[0]-p[1])-routed)<1e-12
    assert abs(delta.real).max()<1e-14
    print(n,format(tau,'.10g'),format(tv,'.9g'),format(routed,'.9g'),p,
          round(np.pi/(2*tau)))
    return tau,tv,routed
if __name__=='__main__':
    for n in (8,12,16,20,24,32,40):run(n)
