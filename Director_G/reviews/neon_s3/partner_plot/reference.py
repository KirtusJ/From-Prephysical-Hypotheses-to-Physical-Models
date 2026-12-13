import numpy as np
from itertools import product
def replay():
    I=np.eye(2);J=np.array([[0,-1],[1,0]])
    bell=I.ravel()/np.sqrt(2);anti=J.ravel()/np.sqrt(2)
    P=np.outer(bell,bell);Q=np.outer(anti,anti)
    projections=[P,Q,np.eye(4)-P-Q]
    r=-I/2+np.sqrt(3)*J/2;s=np.diag([1.,-1])
    gs=[I,r,r.T,s,r@s,r.T@s]; out={}
    ensembles=[[],[]]; six=[[],[]]
    for i,j,k in product(range(6), repeat=3):
        key=sum(x>=3 for x in [i,j,k])%2
        a,b,c=[gs[x] for x in [i,j,k]]
        U=np.kron(a@b@c,I)
        ensembles[key].append(U@P@U.T)
        bright=(I+a@a@b@b@c@c)/2
        six[key].append(np.trace(bright@bright.T)/2)
    avg=[np.mean(d,axis=0) for d in ensembles]
    vals=[np.mean(d) for d in six]
    for n in range(17):
        v=n/16
        densities=[v*rho+(1-v)*np.eye(4)/4 for rho in avg]
        probs=[np.trace(proj@rho) for rho in densities for proj in projections]
        success=(1+np.linalg.norm(densities[0]-densities[1],ord='nuc')/2)/2
        outputs=probs+[success,(1+abs(vals[0]-vals[1]))/2]
        for k,x in enumerate(outputs):out[f"{k},{n}"]=round(x*1e6)
    return out
