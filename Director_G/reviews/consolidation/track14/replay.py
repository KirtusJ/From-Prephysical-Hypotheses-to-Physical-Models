"""Host replay of Track 14. Run with NumPy and SciPy. No network or state mutation."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import expm, schur

E = np.array([[1., 0.], [-.5, np.sqrt(3)/2], [-.5, -np.sqrt(3)/2]])
P = np.ones((3, 3))/3
gamma = 2*np.pi/3
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])

def coin(g):
    return np.eye(3) + np.expm1(1j*g)*P

def cluster_slopes(delta, eta, twist):
    node = np.kron(expm(-1j*(delta*Z+eta*X)), coin(gamma))
    phases, vectors = schur(node, output="complex")
    vals = phases.diagonal()
    groups = []
    for phase in vals:
        if any(abs(phase-prior[0])<1e-8 for prior in groups):
            continue
        basis = vectors[:,abs(vals-phase)<1e-8]
        slopes = np.linalg.eigvalsh(basis.conj().T @ twist @ basis)
        groups.append((phase, slopes))
    return sorted([[round(float(np.angle(p)),8),np.round(s,8).tolist()] for p,s in groups])

def packet(sigma, gaussian_denominator, propagation_sign):
    # primitive Bloch phases k.e0, k.e1. FFT reciprocal cell centered on Gamma.
    n = 96
    p, q = np.meshgrid(2*np.pi*np.fft.fftfreq(n), 2*np.pi*np.fft.fftfreq(n), indexing="ij")
    kx, ky = p, (q+p/2)*2/np.sqrt(3)
    phase = np.stack([p,q,-p-q], axis=-1)
    w = np.exp(propagation_sign*1j*phase)[...,None]*coin(gamma)
    vals, vec = np.linalg.eig(w)
    # Select positive quasienergy for shift sign minus, positive eigenphase for plus.
    idx = np.argsort(np.angle(vals), axis=-1)[...,1 if propagation_sign==1 else 0]
    state = np.take_along_axis(vec,idx[...,None,None],axis=-1)[...,0]
    mu = np.take_along_axis(vals,idx[...,None],axis=-1)[...,0]
    # smooth gauge from fixed upper-cone anchor
    anchor = state[np.unravel_index(np.argmin((kx-.35)**2+ky**2), kx.shape)]
    overlap = np.einsum('...i,i->...',state.conj(),anchor)
    state *= (overlap/np.maximum(abs(overlap),1e-15))[...,None]
    # remove exact apex where arbitrary numerical eig basis is allowed; report that weight
    weight = np.exp(-((kx-.35)**2+ky**2)/(gaussian_denominator*sigma**2))
    apex = float(weight[0,0]/weight.sum())
    weight[0,0] = 0
    weight /= weight.sum()
    vg = ((abs(state)**2)@E *weight[...,None]).sum(axis=(0,1))
    packet0 = state*np.sqrt(weight)[...,None]
    # negative-exponent FFT gives positive group velocity for exp(+i k.e).
    s, t = np.meshgrid(np.arange(-n//2,n//2),np.arange(-n//2,n//2),indexing="ij")
    def center(kstate):
        transform = np.fft.fft2 if propagation_sign==1 else np.fft.ifft2
        real = np.fft.fftshift(transform(kstate,axes=(0,1),norm="ortho"),axes=(0,1))
        density = (abs(real)**2).sum(axis=-1)
        return np.array([np.sum((s-t/2)*density),np.sum(t*np.sqrt(3)/2*density)])
    drift = (center(packet0*mu[...,None]**15)-center(packet0))/15
    return dict(mean_bloch_velocity=vg.tolist(),measured_15_tick=drift.tolist(),removed_apex_probability=apex)

def slab_table():
    ref = Path(__file__).resolve().parents[2]/"neon_inflow"
    sys.path.insert(0,str(ref))
    from wall_twist import slab
    rows = []
    for n in (8,12,16,20,24,32,40):
        w,_ = slab(n)
        cosine = (w+w.conj().T)/2
        values, vec = np.linalg.eigh(cosine)
        sub = vec[:,values>7/8]
        proj = sub@sub.conj().T
        sites = np.arange(2*n)//2
        rho = proj/2
        deph = rho*(sites[:,None]==sites[None,:])
        near = np.isin(sites,[0,n-1,n//2,n//2-1])
        w4 = np.linalg.matrix_power(w,4)
        read = lambda h: float(np.diag(w4@h@w4.conj().T).real[near].sum())
        rows.append([n,sub.shape[1],float(values[-3]),float(np.trace(proj@deph).real),read(rho),read(deph)])
        assert sub.shape[1]==2 and abs(values[-3]-np.sqrt(3)/2)<1e-12
    return rows

def main():
    charge = np.kron(Z,np.diag(E[:,0]))
    valley = np.kron(np.eye(2),np.diag(E[:,0]))
    cases = [(0.2,0.3),(0,np.pi),(0,gamma/2),(0,0)]
    cone_basis = np.array([[2,-1,-1],[0,1,-1]],float).T / np.sqrt([6,2])
    err = 0
    for t in np.linspace(0,2*np.pi,31):
        q = np.array([np.cos(t),np.sin(t)])
        slopes = np.linalg.eigvalsh(cone_basis.T@np.diag(E@q)@cone_basis)
        err=max(err,float(np.max(abs(slopes-[-.5,.5]))))
    cycle = np.roll(np.eye(3),1,axis=0)
    cage_error = max(np.linalg.norm(np.linalg.matrix_power(np.diag(np.exp(1j*(E@k)))@cycle,3)-np.eye(3))
                     for k in ([.41,.17],[1.51,-.72],[-2,3]))
    assert err<1e-12 and cage_error<1e-12
    assert any(max(abs(np.array(s)))>.70 for _,s in cluster_slopes(0,gamma/2,charge))
    print(json.dumps(dict(projected_cone_error=err,cycle_identity_error=cage_error,
        charge_and_valley=[dict(delta=d,eta=h,charge=cluster_slopes(d,h,charge),valley=cluster_slopes(d,h,valley)) for d,h in cases],
        packet_conventions=[dict(sign=s,gaussian_denominator=d,**packet(.09,d,s)) for s in [-1,1] for d in [1,2]],slab_width_count_ceiling_weight_pair_deph=slab_table()),indent=2))

if __name__=="__main__":
    main()
