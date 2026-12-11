"""Exact finite-pulse difference and reference-free onsite read at k_x=0."""
import numpy as np
from scipy.linalg import block_diag, schur
from wall_twist import slab, brane, rot, PHI, X, I

for length in (8,12,20,32,40):
    w,f=slab(length)
    t,V=schur(w,output="complex")
    V=V[:,np.argsort(abs(np.angle(t.diagonal())))[:2]]
    G=(X+rot(PHI)@X@rot(-PHI))/2
    # Outcome rails of X after rotating by minus the half coin.
    aligned=rot(PHI/2)@X@rot(-PHI/2)
    assert np.allclose(G,np.cos(PHI)*aligned)
    for profile in (np.ones(length),f):
        target=np.kron(np.diag(profile),G)
        slope=np.trace(V.conj().T@target@V).real/2
        counts=np.zeros(2)
        for state in V.T:
            rails=state.reshape(length,2)@rot(-PHI/2).T
            for sign in (-1,1):
                amplitudes=(rails[:,0]+sign*rails[:,1])/np.sqrt(2)
                for outcome in (-1,1):
                    counts[(outcome+1)//2]+=sum(abs(amplitudes[profile*sign==outcome])**2)/2
        assert abs(counts.sum()-1)<1e-12 and abs(counts[1]-.5-slope)<1e-12
        for angle in (np.pi/6,np.pi/2,2*np.pi/3):
            def relative(delta):
                kicked=w@block_diag(*[brane(weight*delta) for weight in profile])
                return w.conj().T@kicked
            extracted=(relative(angle)-relative(-angle))/(2j*np.sin(angle))
            assert np.max(abs(extracted-target))<2e-12
        print(length,"uniform" if np.all(profile==1) else "opposite",counts[1],slope)
    # Inputs localized away from either interface can spoof both aggregate counts.
    fake=np.zeros_like(w)
    for site in (length//8,3*length//8):
        block=slice(2*site,2*site+2)
        fake[block,block]=(I+2*slope*f[site]*aligned)/4
    assert np.linalg.eigvalsh(fake).min()>-1e-13 and np.isclose(fake.trace(),1)
    for profile,want in ((np.ones(length),0),(f,slope)):
        assert abs(np.trace(fake@np.kron(np.diag(profile),G))-want)<1e-12
