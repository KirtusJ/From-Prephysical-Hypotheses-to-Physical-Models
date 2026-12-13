"""BM first momentum shell, in a common sublattice gauge with hbar*v*k_theta=1."""
import numpy as np
sx=np.array([[0,1],[1,0]],complex)
sy=np.array([[0,-1j],[1j,0]])
for s in (0,.25,.5,1,1.5):
    alpha=np.sqrt(s/3)
    h=np.zeros((8,8),complex)
    for j in range(3):
        angle=2*np.pi*j/3
        delta=np.cos(angle)*sx+np.sin(angle)*sy
        shifted=-np.sin(angle)*sx+np.cos(angle)*sy
        pair=slice(2*j+2,2*j+4)
        h[pair,pair]=shifted
        h[:2,pair]=h[pair,:2]=alpha*(np.eye(2)+delta)
    eig,V=np.linalg.eigh(h)
    Z=V[:,abs(eig)<1e-10]
    assert Z.shape==(8,2)
    # Use one common gauge in both projections; the central block fixes its sign.
    basis=Z@np.linalg.inv(Z[:2,:])
    basis/=np.sqrt(1+2*s)
    assert np.allclose(basis.conj().T@basis,np.eye(2))
    for layers,ratio in [([1,1,1,1],(1-s)/(1+2*s)),([1,-1,-1,-1],(1+s)/(1+2*s))]:
        J=np.kron(np.diag(layers),sx)
        actual=basis.conj().T@J@basis
        assert np.max(abs(actual-ratio*sx))<1e-12
        print(s,layers[1],round(actual[0,1].real,8))
