"""Direct dressed-bond echo on the 16 matter states and six active-link states."""
from itertools import product
import numpy as np
from scipy.linalg import block_diag, expm
from check_clock import gauge_color, fermion_hop


def test():
    groups=list(product(range(2),range(3)))
    sign=np.repeat([1.,-1.],3)
    u=np.ones(6)/np.sqrt(6)
    v=sign*u
    # Each transposition connects opposite parities once. Central average = X tensor J/3.
    E=np.eye(6)-np.kron([[0,1],[1,0]],np.ones((3,3))/3)
    P=[np.outer(u,u),np.eye(6)-np.outer(u,u)-np.outer(v,v),np.outer(v,v)]
    assert np.allclose(E,P[1]+2*P[2])
    count=np.array([(n&3).bit_count() for n in range(16)])
    start=np.eye(16)[:,12]
    kernels=[]
    for a,b in groups:
        D=gauge_color(a,b)
        H=sum(fermion_hop(l,2+r,D[l,r]) for l,r in product(range(2),repeat=2))
        kernels.append(H)
    hop=block_diag(*kernels)
    for angle in (.23,np.pi/4):
        pulse=expm(-1j*angle*hop)
        for winding,link in enumerate((u,v)):
            initial=np.kron(link,start)
            state=(pulse@initial).reshape(6,16)
            p=np.sin(angle)**2
            for n,prob in enumerate(((1-p)**2,2*p*(1-p),p*p)):
                part=state[:,count==n]
                e=n if winding==0 else 2-n
                assert np.linalg.norm(P[e]@part-part)<1e-12
                assert abs(np.linalg.norm(part)**2-prob)<1e-12
            for tau,beta in [(.34,-.51), *((t*np.pi/2,b) for t in range(4) for b in (0,np.pi/2))]:
                phase=np.kron(expm(-1j*tau*E),np.diag(np.exp(-1j*beta*count)))
                final=pulse.conj().T@phase@pulse@initial
                ret=np.sum(abs(final.reshape(6,16)[:,count==0])**2)
                expected=(1-4*p*(1-p)*np.sin((beta+(-1)**winding*tau)/2)**2)**2
                assert abs(ret-expected)<1e-12
                if angle==np.pi/4 and tau==beta==np.pi/2:
                    populations=[np.linalg.norm(final.reshape(6,16)[:,count==j])**2 for j in range(3)]
                    print("loop",winding,"left occupancies 0,1,2:",populations)
                    assert np.allclose(populations,[0,0,1] if winding==0 else [1,0,0])
                    assert np.linalg.norm(pulse.conj().T@phase.conj().T@pulse@final-initial)<1e-12


if __name__=='__main__':
    test()
