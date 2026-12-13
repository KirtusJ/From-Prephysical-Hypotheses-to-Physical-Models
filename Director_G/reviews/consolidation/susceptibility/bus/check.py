"""Exchange unitaries, local number-preserving detectors, and a fixed trial design."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom

I = np.eye(2)
lower = np.array([[0, 1], [0, 0]])
exchange = np.kron(lower.T, lower) + np.kron(lower, lower.T)
# Basis order A, cavity, B. At most one excitation exists in this launch.
start = np.eye(8)[:, 4]
state = np.kron(I, expm(-.5j*np.pi*exchange)) @ (
    np.kron(expm(-.25j*np.pi*exchange), I) @ start)
assert np.allclose(state, (np.eye(8)[:,4] - np.eye(8)[:,1])/np.sqrt(2))
psi = state.reshape(2,2,2)[:,0,:].reshape(4)
vac = np.eye(4)[:,0]
def source(phi, eta):
    phased = psi*np.array([1, np.exp(1j*phi), 1, 1])
    return eta*np.outer(phased, phased.conj())+(1-eta)*np.outer(vac,vac)

def local(x,z):
    observable = np.eye(4)
    observable[1:3,1:3] = [[z,x],[x,-z]]
    assert np.allclose(observable @ observable, np.eye(4))
    return observable

def score(d, eta, angle):
    # Phase on copy one uniform; copy two relative phase is zero or pi.
    joint = np.zeros((16,16),complex)
    for phase in np.arange(4)*np.pi/2:
        for offset, weight in ((0,(1+d)/2),(np.pi,(1-d)/2)):
            pair=np.kron(source(phase,eta),source(phase+offset,eta))
            axes=(0,2,1,3,4,6,5,7)
            joint+=weight*pair.reshape((2,)*8).transpose(axes).reshape(16,16)/4
    A0,A1=local(0,1),local(1,0)
    B0,B1=local(np.sin(angle),-np.cos(angle)),local(-np.sin(angle),-np.cos(angle))
    terms = [np.trace(joint @ np.kron(a,b)).real for a in (A0,A1) for b in (B0,B1)]
    return terms[0]+terms[1]+terms[2]-terms[3]

for d in (0,.25,.5,.75,1):
    for eta in (0,.5,.9,.95,1):
        for angle in (np.pi/4,np.arctan(d)):
            expected = eta**2*(1+np.cos(angle)+d*np.sin(angle))+2*(1-eta)**2
            assert abs(score(d,eta,angle)-expected)<1e-13
print("ideal full block", score(1,1,np.pi/4))
print("phase drift control", score(0,1,np.pi/4))
# Fixed horizon, independent uniform binary settings, every pair of launches scored.
N, alpha = 2048, .001
cut = int(binom.isf(alpha,N,.75))+1
assert binom.sf(cut-1,N,.75)<=alpha<binom.sf(cut-2,N,.75)
p = .5+score(1,1,np.pi/4)/8
print("blocks",N,"minimum wins",cut,"local tail",binom.sf(cut-1,N,.75),
      "iid ideal power",binom.sf(cut-1,N,p))
