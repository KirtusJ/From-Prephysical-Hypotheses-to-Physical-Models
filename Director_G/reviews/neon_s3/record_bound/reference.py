"""Matching primal and dual quantum discrimination values for actual tags."""
import numpy as np
from itertools import permutations
def replay():
    out={}
    for j,n in enumerate([2,3,6]):
        P=np.ones((n,n))/n
        Q=np.eye(n)-P
        for k in range(121):
            f=k/120
            T=np.sqrt(n*f)*P+np.sqrt(n*(1-f)/(n-1))*Q
            assert np.allclose((T@T).diagonal(),1)
            assert abs(np.linalg.norm(T.mean(axis=1))**2-f)<1e-12
            # Projective measurement in the coordinate basis, plus feasible dual Y.
            G=sum(T[i,i]**2/n for i in range(n))
            Y=T*T[0,0]/n
            for v in T.T:
                assert np.linalg.eigvalsh(Y-np.outer(v,v)/n).min()>-1e-12
            assert abs(np.trace(Y)-G)<1e-12
            out[f"{j},{k}"]=round(1e6*G)
    # On the regular orbit (r,s), h = k.(r,s) has a unique k.
    G=list(permutations(range(3)))
    def sign(g):return (-1)**sum(g[i]>g[j] for i in range(3) for j in range(i+1,3))
    def mul(a,b):return tuple(a[i] for i in b)
    def conj(k,h):return mul(mul(k,h),tuple(k.index(i) for i in range(3)))
    base=((1,2,0),(0,2,1))
    orbit={tuple(conj(k,h) for h in base):sign(k) for k in G}
    assert len(orbit)==6 and sum(orbit.values())==0
    for z,a in orbit.items():
        for k in G:
            assert orbit[tuple(conj(k,h) for h in z)]==a*sign(k)
    assert len({v*v for v in orbit.values()})==1
    return out
