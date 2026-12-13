"""Two balanced single-excitation launches, local Fock-space projectors."""
import numpy as np
from itertools import product
def replay():
    I=np.eye(4);Z=np.diag([1.,-1]);X=np.array([[0.,1],[1,0]])
    def full(M):
        N=I.copy(); N[1:3,1:3]=M
        return N
    A=[full(Z),full(X)]
    B=[full((-Z+sign*X)/np.sqrt(2)) for sign in (1,-1)]
    rows={}
    for j in range(41):
        d=j/40; correl=[]
        # Equal amplitudes for 2:0, 0:2, and two 1:1 ways. Common phase
        # twirl removes cross-sector terms unobservable with these analyzers.
        rho=np.zeros((16,16))
        for i in (3,6,9,12):rho[i,i]=.25
        rho[6,9]=rho[9,6]=d/4
        assert np.linalg.eigvalsh(rho).min()>-1e-12
        for a,b in product(range(2),repeat=2):
            joint=[]
            for i,(s,t) in enumerate(product([1,-1],repeat=2)):
                P=np.kron((I+s*A[a])/2,(I+t*B[b])/2)
                p=np.trace(rho@P)
                rows[f"{4*(2*a+b)+i},{j}"]=round(1e6*p)
                joint.append(p)
            assert np.isclose(sum(joint),1)
            correl.append(np.trace(rho@np.kron(A[a],B[b])))
        S=sum(correl[:3])-correl[3]
        assert abs(S-(1+(1+d)/np.sqrt(2)))<1e-12
        rows[f"16,{j}"]=round(1e6*S)
    return rows
