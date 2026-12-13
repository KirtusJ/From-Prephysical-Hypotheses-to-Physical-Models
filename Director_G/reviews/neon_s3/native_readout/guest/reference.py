"""Full tuple Hilbert space, group averaging, and explicit partial trace."""
from itertools import product
import numpy as np
def replay():
    # Normal form r^i s^j as an exact alternative to permutations.
    G=list(product(range(3),range(2)))
    def mul(g,h):return ((g[0]+(-1)**g[1]*h[0])%3,(g[1]+h[1])%2)
    e,r,s=(0,0),(1,0),(0,1)
    def conj(k,h):return mul(mul(k,h),next(u for u in G if mul(k,u)==e))
    H=list(product(G,repeat=2))
    idx={h:i for i,h in enumerate(H)}
    perms=[[idx[tuple(conj(k,h) for h in word)] for word in H] for k in G]
    P=np.mean([np.eye(36)[:,perm] for perm in perms],axis=0)
    assert np.allclose(P@P,P)
    results={}
    for i,start in enumerate([(r,e),(s,s),(r,s)]):
        orbit=sorted(set(perm[idx[start]] for perm in perms))
        n=len(orbit); psi=np.zeros(36); psi[orbit]=1/np.sqrt(n)
        for v in range(21):
            eta=v/20
            # Column 0 is the blank raw tag, remaining columns are distinct labels.
            amplitude=np.column_stack([np.sqrt(1-eta)*psi,np.sqrt(eta)*np.diag(psi)])
            rho=amplitude@amplitude.T
            ret=np.trace(P@rho); assert np.isclose(ret,psi@rho@psi)
            orbit_only=psi[:,None]@psi[None,:]
            results[f"0,{v}"]=round(np.trace(P@orbit_only)*1e6)
            results[f"{i+1},{v}"]=round(ret*1e6)
    return results
