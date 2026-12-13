"""Independent Bloch quadrature in the original, unprimed single-port basis."""
import numpy as np
F=range(25)
def series(j):
    phase=np.pi*j/48
    plus=np.roll(np.eye(3),1,axis=0)
    sym=plus+plus.T
    anti=plus.T-plus
    S=np.block([[np.exp(1j*phase)*sym,anti],[anti.T,-np.exp(-1j*phase)*sym]])/2
    assert np.allclose(S.conj().T@S,np.eye(6))
    k,l=np.meshgrid(2*np.pi*np.arange(13)/13,2*np.pi*np.arange(13)/13)
    link=np.exp(1j*np.stack([k,l,-k-l]*2,axis=-1)).reshape(-1,6)
    M=link[:,:,None]*S
    a=np.zeros_like(link); a[:,0]=1
    ret=[]
    for t in range(1,7):
        a=np.einsum("kij,kj->ki",M,a)
        if t%3==0: ret.append(np.sum(abs(a.mean(axis=0))**2))
    return ret
if __name__=="__main__":
    for j in F: print(j,*series(j))
