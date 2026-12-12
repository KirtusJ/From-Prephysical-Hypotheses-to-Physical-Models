"""Three-site carrier with an interaction only in the doubly occupied space."""
import numpy as np
from scipy.linalg import eigh, expm

N=3
I=np.eye(2)
number=np.diag([0.,1.])
up=np.array([[0.,0.],[1.,0.]])
A=np.kron(np.kron(up,I),I)
B=np.kron(np.kron(I,up),I)
single=np.eye(8)[:,4]
pair12=np.eye(8)[:,6]
pair13=np.eye(8)[:,5]
mix=np.stack([pair12+pair13,pair12-pair13],axis=1)/np.sqrt(2)
base=np.diag([int(i).bit_count() for i in range(8)]).astype(float)
split=base+mix@np.diag([-.5,1.])@mix.T
test_time=4*np.pi

def susceptibility(H, field, phase):
    eps,vec=eigh(H-field*(A+A.T))
    quad=phase*B+np.conj(phase)*B.T
    amplitude=vec[:,1:].T@quad@vec[:,0]
    return 2*np.sum(abs(amplitude)**2/(eps[1:]-eps[0]))

def pulse(H,k):
    coupling=np.kron(up.T,B)+np.kron(up,B.T)
    total=np.kron(number,np.eye(8))+np.kron(I,H)+k*coupling
    initial=np.kron([0,1],single)
    evolved=expm(-1j*test_time*total)@initial
    return np.linalg.norm(evolved[:8])**2

for H, target in ((base,test_time**2),(split,0)):
    eigen,ket=eigh(H)
    strength=np.abs(ket.T@B@single)**2
    use=strength>1e-12
    assert np.isclose(sum(strength),1)
    moment=sum(strength[use]/eigen[use])
    assert np.isclose(moment,.5)
    # Symmetric finite differences at two independent field quadratures.
    h=.001
    second=np.mean([(susceptibility(H,h,s)+susceptibility(H,-h,s)
                     -2*susceptibility(H,0,s))/h**2 for s in (1,1j)])
    assert abs(second-(-8+16*moment))<2e-5
    print("energies",eigen[use],"weights",strength[use],"moment",moment,
          "phase-cycled derivative",second)
    first_order=test_time**2*sum(strength*np.sinc((eigen-2)*test_time/(2*np.pi))**2)
    assert np.isclose(first_order,target)
    for k in (.01,.001):
        P=pulse(H,k)
        print("coupling",k,"ground-probe probability",P)
        if k==.001:
            assert abs(P/k**2-target)<.01
