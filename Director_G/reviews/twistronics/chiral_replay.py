"""Test the chiral extension of the supplied note in the unrotated-cone model."""
import numpy as np
from scipy.linalg import solve,eigh
from scipy.optimize import brentq
from shells import model,slopes,sx
def replay(depth,kappa):
    kinetic,original,layers=model(depth)
    tunneling=original.copy()
    tunneling[::2,::2]*=kappa
    tunneling[1::2,1::2]*=kappa
    m=kinetic,tunneling,layers
    root=brentq(lambda a: slopes(m,a)[0],.54,.64,xtol=1e-13)
    h=kinetic+root*tunneling
    basis=np.vstack((np.eye(2),solve(h[2:,2:],-h[2:,:2],assume_a="her")))
    basis/=np.linalg.norm(basis[:,0])
    layer=basis[np.repeat(layers==1,2)]
    weights=np.linalg.eigvalsh(layer.conj().T@layer)
    counter=slopes(m,root)[1]
    op=np.kron(np.diag(layers),sx)
    E=eigh(h+1e-5*op,eigvals_only=True)
    j=len(E)//2
    assert abs((E[j]-E[j-1])/2e-5-counter)<1e-6
    print(depth,kappa,round(root,9),round(counter,9),weights)
    return root,counter,weights
if __name__=='__main__':
    for kappa in (1,.8,.7,.5,.25,0):
        replay(10,kappa)
    replay(8,0)
