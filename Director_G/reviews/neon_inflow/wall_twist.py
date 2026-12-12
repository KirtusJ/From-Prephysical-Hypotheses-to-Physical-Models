"""Wall-selective longitudinal twist of Neon's finite periodic slab."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import schur
sys.path.insert(0,str(Path(__file__).resolve().parent/'transfer'))
from transfer import brane, rot, PHI, THETA, X, I

def slab(length):
    sites=np.arange(length)
    walls=np.where(sites<length//2,THETA,-THETA)
    f=np.where((sites<length//4)|(sites>=length-length//4),1,-1)
    transverse=np.eye(2*length,dtype=complex).reshape(length,2,-1)
    transverse=np.einsum('ij,sja->sia',rot(-PHI),transverse)
    transverse[:,0]=np.roll(transverse[:,0],1,axis=0)
    transverse=np.einsum('ij,sja->sia',rot(PHI),transverse)
    transverse[:,1]=np.roll(transverse[:,1],-1,axis=0)
    transverse=np.einsum('sij,sja->sia',np.array([rot(t) for t in walls]),transverse).reshape(2*length,-1)
    return transverse,f

def measure(length):
    u,f=slab(length)
    t,V=schur(u,output='complex')
    phase=np.angle(t.diagonal())
    idx=np.sort(np.argsort(abs(phase))[:2])
    idx=idx[np.argsort(phase[idx])]
    sub=V[:,idx]
    derivative=(X+rot(PHI)@X@rot(-PHI))/2
    print(length, 'phases',phase[idx])
    for profile in (np.ones(length),f):
        gen=sub.conj().T@np.kron(np.diag(profile),derivative)@sub
        step=min(1e-5,abs(phase[idx[0]])/20)
        def read(delta):
            B=np.zeros_like(u)
            for j,sgn in enumerate(profile):
                B[2*j:2*j+2,2*j:2*j+2]=brane(sgn*delta)
            eig=np.angle(np.linalg.eigvals(u@B))
            return np.sort(eig[np.argsort(abs(eig))[:2]])
        diff=(read(step)-read(-step))/(2*step)
        print('slopes',gen.diagonal().real,'eigenvalues',np.linalg.eigvalsh(gen),'FD',diff)
        assert np.max(abs(diff-gen.diagonal().real))<1e-6
if __name__=='__main__':
    for n in (8,12,16,20,24,32,40): measure(n)
