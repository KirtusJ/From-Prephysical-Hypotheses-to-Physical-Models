"""Optimal discrimination on a pair of spinful sites after either unread counter."""
from itertools import combinations
import numpy as np
from pump.pump import Pump


def matrix(model,sites):
    rows=[]
    for k,v in zip(model.momenta,model.start):
        rows.append(np.vstack([np.exp(1j*k*x)*v[2*s:2*s+2] for x,s in sites]))
    orbitals=np.hstack(rows)/np.sqrt(model.lx)
    return orbitals@orbitals.conj().T


def gaussian_density(P):
    # Rotate independently occupied natural orbitals into the physical coordinates.
    nu,u=np.linalg.eigh(P)
    n=len(nu)
    groups=[[b for b in range(1<<n) if b.bit_count()==t] for t in range(n+1)]
    idx=lambda b:[j for j in range(n) if (b>>j)&1]
    out=np.zeros((1<<n,1<<n),complex)
    for group in groups:
        vec=np.array([[np.linalg.det(u[np.ix_(idx(i),idx(j))]) for j in group] for i in group])
        weights=[np.prod([x if (b>>j)&1 else 1-x for j,x in enumerate(nu)]) for b in group]
        out[np.ix_(group,group)]=(vec*weights)@vec.conj().T
    return out


def check(model,sites):
    P=matrix(model,sites)
    V=P[:2,2:]
    predicted=2*abs(np.linalg.det(V))
    rho=gaussian_density(P)
    q=np.array([(b&3).bit_count() for b in range(16)])
    delta=rho*((q[:,None]-q)%2==0)-rho*(q[:,None]==q)
    eig=np.linalg.eigvalsh(delta)
    assert np.allclose(eig[1:-1],0) and abs(np.sum(abs(eig))-predicted)<1e-12
    print(sites,"optimal contrast",predicted,"det phase",np.angle(np.linalg.det(V)))
    return predicted


if __name__=='__main__':
    m=Pump(12,20)
    for s,t in ((4,5),(15,14)):
        check(m,[(0,s),(0,t)])
    # Two neighboring longitudinal sites on each side of the same cut.
    for s,t in ((4,5),(15,14)):
        P=matrix(m,[(0,s),(1,s),(0,t),(1,t)])
        v=P[:4,4:]
        vals=np.linalg.svd(v,compute_uv=False)
        best=max((2*abs(np.linalg.det(v[np.ix_(a,b)])),a,b)
                 for a in combinations(range(4),2) for b in combinations(range(4),2))
        print(s,t,"best coordinate pairs",best,"optimal two-pair exchange",2*vals[0]*vals[1])
        rho=gaussian_density(P)
        assert abs(rho.trace()-1)<1e-12 and np.linalg.eigvalsh(rho).min()>-1e-12
        qs=np.array([(b&15).bit_count() for b in range(256)])
        dist=qs[:,None]-qs
        diff=rho*((dist%2==0)&(dist!=0))
        norm=np.sum(abs(np.linalg.eigvalsh(diff)))
        assert norm+1e-12>=2*vals[0]*vals[1]
        print("unrestricted four-site contrast",norm,"equal-prior success",.5+norm/4)
