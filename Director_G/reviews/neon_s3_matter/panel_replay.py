"""Independent observables from four-link gates; invert one held-out mixed state."""
from itertools import product
import numpy as np
from loop_preparation import uniform, sign_loop, plaquette, electric_pulse
basis=np.array([uniform,sign_loop,(2-plaquette)*uniform])
parity=sign_loop/uniform
def measure(word):
    states=basis.copy()
    for gate,k in word:
        if gate=='B':
            states=states*np.exp(-1j*k*np.pi/3*plaquette)
        else:
            states=np.array([electric_pulse(s,k*np.pi/3) for s in states])
    states=states.reshape(3,-1)
    return (states.conj()*parity.ravel())@states.T
E1=('E',1); E2=('E',2); B1=('B',1)
panel=[(),(E1,),(E2,),(B1,E1),(B1,E2),(('B',2),E1),(('B',3),E1),(E1,B1,E1)]
ops=np.array([np.eye(3),*[measure(w) for w in panel]])
matrix=ops.reshape(9,9)
sing=np.linalg.svd(matrix,compute_uv=False)
print("singular values",sing,"condition",sing[0]/sing[-1])
assert sing[-1]>0.1
v=np.array([[2,1j,-1],[1-1j,3,1j],[0,2j,1]])
rho=v@v.conj().T
rho=rho/rho.trace()
# Simulate an ensemble of its eigenvectors before individual Wilson reads.
weights,vectors=np.linalg.eigh(rho)
signals=[1.]
for word in panel:
    signal=0.
    for weight,coeff in zip(weights,vectors.T):
        state=np.einsum('i,iabcd->abcd',coeff,basis)
        for gate,k in word:
            state=(state*np.exp(-1j*k*np.pi/3*plaquette) if gate=='B'
                   else electric_pulse(state,k*np.pi/3))
        signal+=weight*np.sum(abs(state)**2*parity)
    signals.append(signal)
error=np.max(abs(np.linalg.solve(matrix,signals).reshape(3,3).T-rho))
print("reconstruction max error",error)
assert error<1e-12
# A pair of mixed states checks the claimed minimum pulse depth.
blind=1j*np.array([[0,0,1],[0,0,1],[-1,-1,0]])
pair=[np.eye(3)/3+sgn*blind/6 for sgn in (1,-1)]
assert min(np.linalg.eigvalsh(pair[0]))>0 and min(np.linalg.eigvalsh(pair[1]))>0
for j,k in product(range(6),range(3)):
    assert abs(np.trace(measure((('B',j),('E',k)))@blind))<1e-12
split=np.trace(ops[-1]@(pair[0]-pair[1])).real/2
print("three-pulse positive-sign probability difference",split)
assert abs(split)>0.1
