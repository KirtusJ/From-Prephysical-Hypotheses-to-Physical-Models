"""Concentric honeycomb momentum shells; equal AA and AB tunneling, unrotated cones."""
from collections import deque
import numpy as np
from scipy.linalg import solve, eigh
from scipy.optimize import brentq

sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]])
steps=((0,2),(-1,-1),(1,-1))

def model(depth):
    sites=[(0,0,0)]
    seen={sites[0]:0}
    queue=deque([(sites[0],0)])
    while queue:
        (x,y,layer),d=queue.popleft()
        if d==depth: continue
        for dx,dy in steps:
            sign=1-2*layer
            node=(x+sign*dx,y+sign*dy,1-layer)
            if node not in seen:
                seen[node]=len(sites)
                sites.append(node)
                queue.append((node,d+1))
    blocks=2*len(sites)
    kinetic=np.zeros((blocks,blocks),complex)
    tunneling=np.zeros_like(kinetic)
    layers=[]
    for j,(x,y,layer) in enumerate(sites):
        row=slice(2*j,2*j+2)
        kinetic[row,row]=np.sqrt(3)*x/2*sx+y/2*sy
        layers.append(1-2*layer)
        if layer: continue
        for dx,dy in steps:
            k=seen.get((x+dx,y+dy,1))
            if k is None: continue
            col=slice(2*k,2*k+2)
            tunneling[row,col]=tunneling[col,row]=np.eye(2)+dy/2*sx-np.sqrt(3)*dx/2*sy
    return kinetic,tunneling,np.array(layers)

def slopes(model,alpha):
    kinetic,tunneling,layers=model
    h=kinetic+alpha*tunneling
    # Seed both zero modes by fixing their central spinors to the identity.
    basis=np.vstack((np.eye(2),solve(h[2:,2:],-h[2:,:2],assume_a="her")))
    assert np.linalg.norm(h@basis)<1e-10
    gram=basis.conj().T@basis
    assert np.allclose(gram,np.eye(2)*gram[0,0])
    basis/=np.sqrt(gram[0,0].real)
    slopes=[]
    for weights in (np.ones_like(layers),layers):
        current=basis.conj().T@np.kron(np.diag(weights),sx)@basis
        f=current[0,1].real
        assert np.max(abs(current-f*sx))<1e-11
        slopes.append(f)
    return slopes

if __name__=="__main__":
    for d in range(1,11):
        m=model(d)
        if d==2: continue  # No zero in this truncation; see exact two-shell calculation.
        az=brentq(lambda a:slopes(m,a)[0],.50,.70,xtol=1e-13)
        _,cf=slopes(m,az)
        print(d,len(m[2]),float(az),float(cf),flush=True)
        # Compare both projected currents to independent spectral splitting.
        h=m[0]+az*m[1]
        vals=eigh(h,eigvals_only=True)
        mid=len(vals)//2
        assert max(abs(vals[mid-1:mid+1]))<1e-11
        assert min(abs(vals[[mid-2,mid+1]]))>1e-3
        for weights,want in ((np.ones_like(m[2]),0.),(m[2],cf)):
            pert=eigh(h+1e-5*np.kron(np.diag(weights),sx),eigvals_only=True)
            slope=(pert[mid]-pert[mid-1])/2e-5
            assert abs(slope-abs(want))<2e-5
