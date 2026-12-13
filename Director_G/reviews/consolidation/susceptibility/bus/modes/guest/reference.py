"""Keep the two lost-mode bits, construct the six-mode state, then trace loss."""
import numpy as np
from itertools import product
def replay():
    Z=np.diag([1.,-1]);X=np.array([[0.,1],[1,0]])
    def lift(M):
        N=np.eye(4);N[1:3,1:3]=M
        return N
    A=[lift(Z),lift(X)];B=[lift((-Z+v*X)/np.sqrt(2)) for v in (1,-1)]
    operator=sum(((-1 if a==b==1 else 1)*np.kron(A[a],B[b]) for a,b in product(range(2),repeat=2)))
    out={}
    for h,u in enumerate([.5,.125]):
        for j in range(41):
            k=j/40;p,q,z=1-u,u*k,u*(1-k)
            state=np.zeros((4,4,4))
            for first,second in product(range(3),repeat=2):
                occ=[0]*3;occ[first]|=1;occ[second]|=2
                state[tuple(occ)]=np.sqrt([p,q,z][first]*[p,q,z][second])
            psi=state.reshape(16,4);rho=psi@psi.T
            assert np.isclose(np.trace(rho),1)
            S=float(np.trace(rho@operator))
            assert abs(S-(2*(p*p+q*q+z*z)+4*np.sqrt(2)*p*q))<1e-12
            out[f"{h},{j}"]=round(S*1e6)
    return out
