"""Explicit local filter, its joint Kraus map, input densities and group checks."""
from itertools import permutations,product
import numpy as np
def replay():
    equal=np.eye(3).ravel()/np.sqrt(3);distinct=(1-np.eye(3)).ravel()/np.sqrt(6)
    K=np.stack([equal,distinct]); M=np.zeros((9,9))
    assert np.allclose(K@K.T,np.eye(2))
    for p in permutations(range(3)):
        U=np.eye(3)[list(p)]
        V=np.kron(U,U)
        assert np.allclose(K@V,K)
        M+=V/6
    assert np.allclose(M,K.T@K)
    W=np.kron(np.kron(K,K),np.kron(K,K))
    # Only the nine |t,t,t,t> configurations occur, where t is the local copy pair.
    projection=W[:,[t*(9**3+9**2+9+1) for t in range(9)]]
    assert np.allclose(projection.T[:,1:-1],0)
    target=np.zeros(16);target[[0,-1]]=1/np.sqrt(2)
    out={}
    for n in range(49):
        v=n/48
        support=(v*np.ones((3,3))+(1-v)*np.eye(3))/3
        filtered=projection@np.kron(support,support)@projection.T
        rate=filtered.trace()
        f=target@filtered@target/rate
        assert np.isclose(rate,(9+2*v+19*v*v)/1944)
        assert np.isclose(f,0.5+(8*v+4*v*v)/(9+2*v+19*v*v))
        for t,a in enumerate([rate,f]):out[f"{t},{n}"]=round(1e6*a)
    return out
