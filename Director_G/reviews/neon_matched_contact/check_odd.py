"""Independent K=0 outgoing odd-chiral contact audit. Requires NumPy and SymPy."""

import numpy as np
import sympy as sp


def symbolic_resolvent():
    b,t,z=sp.symbols("b t z",nonzero=True)  # phases exp(i theta), exp(i k), exp(i Omega)
    coin=sp.Matrix([[b+1/b,1/b-b],[1/b-b,b+1/b]])/2
    free=sp.diag(1,t,1/t,1)*sp.kronecker_product(coin,coin)
    v=sp.Matrix([0,1,-1/t,0])
    vh=sp.Matrix([[0,1,-t,0]])
    actual=(z*vh*(z*sp.eye(4)-free).inv()*v)[0]-1
    co=(z+1/z)/2
    c=(b+1/b)/2
    expected=(z+1)/(z-1)*(co-(2*c*c-1))/(co+1-c*c-c*c*(t+1/t)/2)
    assert sp.factor(actual-expected)==0


def spectrum(n,theta,chi,parity,reverse_bond=False,total_momentum=0.0):
    # Cell j is signed relative coordinate r=x1-x2=2j+parity on a 2n-site ring.
    c,s=np.cos(theta),np.sin(theta)
    C=np.array([[c,-1j*s],[-1j*s,c]])
    def exchange(i):
        j,spin=divmod(i,4)
        return ((-j-parity)%n)*4+(0,2,1,3)[spin]
    embedding=[]
    for i in range(4*n):
        j=exchange(i)
        if i<j:
            v=np.zeros(4*n)
            v[i],v[j]=1/np.sqrt(2),-1/np.sqrt(2)
            embedding.append(v)
    basis=np.array(embedding).T
    columns=basis.reshape(n,4,-1)
    step=np.einsum("ij,njk->nik",np.kron(C,C),columns)
    step[:,0] *= np.exp(1j*total_momentum)
    step[:,3] *= np.exp(-1j*total_momentum)
    step[:,1]=np.roll(step[:,1],1,axis=0)
    step[:,2]=np.roll(step[:,2],-1,axis=0)
    seed=2 if reverse_bond else 1
    contact=np.zeros(4*n)
    contact[seed],contact[exchange(seed)]=1/np.sqrt(2),-1/np.sqrt(2)
    step=step.reshape(4*n,-1)
    step=step+(np.exp(1j*chi)-1)*np.outer(contact,contact@step)
    matrix=basis.T@step
    assert np.linalg.norm(matrix.conj().T@matrix-np.eye(len(matrix)))<1e-11
    energies=np.angle(np.linalg.eigvals(matrix))
    return energies[abs(energies)>1e-7]  # separate unshifted flat band


def check_ring(n,t,chi,parity,reverse_bond=False):
    energies=spectrum(n,t,chi,parity,reverse_bond)
    bound=np.sort(energies[np.abs(energies)<2*t-1e-8])
    continuum=energies[np.abs(energies)>2*t+1e-8]
    omega=(continuum%(2*np.pi))/2
    q=np.arccos(np.cos(omega)/np.cos(t))
    u=np.cos(chi/2)/np.sin(chi/2)
    den=np.sin(omega)*u/np.cos(t) if parity else (
        np.cos(t)*np.sin(omega)*u+np.sin(t)**2*np.cos(q))
    S=(den+1j*np.sin(q))/(den-1j*np.sin(q))
    err=np.max(abs(np.angle(np.exp(2j*n*q)/S)))/2
    print("odd" if parity else "even", "reversed" if reverse_bond else "outgoing",
          f"theta={t:.6f}, chi={chi:.6f}, #band={len(q)}, gap={bound}, residual={err:.2g}")
    if not reverse_bond:
        assert err<2e-9
    return bound,err


def valley(theta,q):
    c,s=np.cos(theta),np.sin(theta)
    w=np.arccos(c*np.cos(q))
    A=(c*np.sin(w)+s*s*np.cos(q))/np.sin(q)  # chi=pi/2
    B=np.sin(w)/(c*np.sin(q))
    return 1/(1+A*A),(A-B)**2/((1+A*A)*(1+B*B))


def propagate_packet(theta,q,sigma,matched,size=8192):
    """Literal antisymmetric full-ring propagation, then a zone-edge momentum read."""
    k=2*np.pi*np.fft.fftfreq(size)
    c,s=np.cos(theta),np.sin(theta)
    omega=np.arccos(c*np.cos(k))
    def spin_band(k,seed):
        # (U(k)-e^{-i omega} I)|seed>, normalized in each momentum bin.
        spin=np.empty((size,2),complex)
        spin[:,0]=np.exp(-1j*k)*(c if seed==0 else -1j*s)
        spin[:,1]=np.exp(1j*k)*(c if seed==1 else -1j*s)
        spin[:,seed]-=np.exp(-1j*omega)
        return spin/np.linalg.norm(spin,axis=1)[:,None]
    left,right=spin_band(k,1),spin_band(-k,0)
    spin=(left[:,:,None]*right[:,None,:]).reshape(size,4)
    distance=round(5/sigma)  # ten initial position standard deviations
    speed=2*c*np.sin(q)/np.sin(np.arccos(c*np.cos(q)))
    steps=round(2*distance/speed)
    spin*=(np.exp(-((k-q)/sigma)**2/4)*np.exp(-1j*k*distance))[:,None]
    spin-=spin[(-np.arange(size))%size][:,[0,2,1,3]]
    spin/=np.linalg.norm(spin)
    state=np.fft.ifft(spin,axis=0,norm="ortho")
    coin=np.array([[c,-1j*s],[-1j*s,c]])
    two_coin=np.kron(coin,coin)
    for _ in range(steps):
        state=np.einsum("ni,ji->nj",state,two_coin)
        state[:,1]=np.roll(state[:,1],2)
        state[:,2]=np.roll(state[:,2],-2)
        state[0,1:3]*=1j
        if matched:
            state[1,1]*=1j
            state[-1,2]*=1j
    momentum=np.fft.fft(state,axis=0,norm="ortho")
    assert abs(np.linalg.norm(momentum)-1)<1e-10
    return np.sum(abs(momentum[abs(k)>np.pi/2])**2)


if __name__=="__main__":
    symbolic_resolvent()
    for chi in (np.pi/2,-np.pi/2,2*np.pi/3,4*np.pi/3,np.pi):
        t=np.pi/4
        for parity in (0,1):
            b,_=check_ring(61,t,chi,parity)
            if parity and chi!=np.pi:
                principal=np.angle(np.exp(1j*chi))
                pred=2*np.arcsin(np.sin(t)*np.sin(principal/2))
                assert len(b)==1 and abs(b[0]-pred)<1e-11
            if parity and chi==np.pi:
                assert not len(b)
    wrong,err=check_ring(61,np.pi/4,np.pi/2,1,True)
    assert len(wrong)==2 and err>0.4
    reports=((np.pi/4,.8,.030,.356388,.01259844),(.4,.4,.015,.277974,.00159244),
             (.2,.2,.008,.289149,.00181965),(.1,.1,.004,.306579,.00073963))
    for t,k,sig,baseline,matched in reports:
        ks=np.linspace(k-9*sig,k+9*sig,20001)
        weights=np.exp(-.5*((ks-k)/sig)**2)
        weights/=sum(weights)
        point=valley(t,k)
        packet=tuple(float(weights@v) for v in valley(t,ks))
        assert abs(packet[0]-baseline)<5.1e-7 and abs(packet[1]-matched)<5.1e-9
        evolved=tuple(float(propagate_packet(t,k,sig,use_bond)) for use_bond in (False,True))
        assert max(abs(np.subtract(packet,evolved)))<1e-11
        print(f"theta={t:.6f}, central={point}, Gaussian SD={sig}, packet={packet}, evolved={evolved}")
    print("Exact cancellation on q=theta, chi=pi/2:",np.arccos(2**(-.25)))
