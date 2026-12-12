"""Original-state entanglement witness using only permutation moments of copies."""
from itertools import combinations
import numpy as np


def state(v, white=0.):
    cat = np.zeros(81)
    cat[[0,40,80]] = 1/np.sqrt(3)
    correlated = v*np.outer(cat,cat)+(1-v)*np.diag(cat**2)
    return (1-white)*correlated+white*np.eye(81)/81


def marginal(rho, keep):
    rest = [i for i in range(4) if i not in keep]
    axes = list(keep)+rest
    t = rho.reshape((3,)*8).transpose(axes+[i+4 for i in axes])
    t = t.reshape(3**len(keep),3**len(rest),3**len(keep),3**len(rest))
    return np.trace(t,axis1=1,axis2=3)


def cap(eigenvalues):
    p = sum(eigenvalues**2)
    t = sum(eigenvalues**3)
    # Stable evaluation of t-p² for floating-point tests near exact equality.
    variance = sum(eigenvalues*(eigenvalues-p)**2)
    assert abs(variance-(t-p*p))<1e-12
    return p+np.sqrt(max(0.,variance)/p)


def check(rho):
    bounds = []
    for size in (1,2):
        for a in combinations(range(4),size):
            b = tuple(i for i in range(4) if i not in a)
            evs = [np.linalg.eigvalsh(marginal(rho,side)) for side in (a,b)]
            for ev in evs:
                assert max(ev)<=cap(ev)+1e-10
            bounds.append(min(cap(ev) for ev in evs))
    return np.vdot(rho,rho).real,max(bounds)


if __name__=="__main__":
    for v in (0,.05,.5,1):
        purity,bound = check(state(v))
        np.testing.assert_allclose((purity,bound),((1+2*v*v)/3,1/3))
        print("v",v,"purity",round(purity,7),"biseparable ceiling",round(bound,7))
    # Control: mixture of pure states product across different bipartitions.
    rng = np.random.default_rng(321)
    control = np.zeros((81,81))
    for i in range(4):
        one,three = rng.normal(size=3),rng.normal(size=27)
        t = np.multiply.outer(one,three).reshape((3,)*4)
        ket = np.moveaxis(t,0,i).reshape(-1)
        ket /= np.linalg.norm(ket)
        control += np.outer(ket,ket)/4
    p,b = check(control)
    assert p<=b+1e-12
    print("Biseparable mixture control:",round(p,7),"<=",round(b,7))
