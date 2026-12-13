"""Independent triangular magnetic Bloch replay. Requires NumPy."""
import numpy as np
import json
from pathlib import Path

tau=2*np.pi
dirs=((1,0),(0,1),(-1,-1))
F=np.exp(1j*tau*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
def fiber(alpha,flux,q,k1,k2):
    coin=(F*np.exp(1j*tau*np.array([0,1+alpha,1])/3))@F.conj().T
    shift=np.zeros((3*q,3*q),complex)
    for x in range(q):
        for j,(dx,dy) in enumerate(dirs):
            turn,y=divmod(x+dx,q)
            phase=(0,flux*x,-flux*(x-.5))[j]
            shift[3*y+j,3*x+j]=np.exp(1j*(phase-turn*k1-dy*k2))
    return shift@np.kron(np.eye(q),coin)
def mesh(alpha,flux,q,n):
    ks=np.arange(n)*tau/n
    U=np.array([[fiber(alpha,flux,q,k,l) for l in ks] for k in ks])
    e,v=np.linalg.eig(U)
    angles=np.angle(e)%tau
    allangles=np.sort(angles.ravel())
    widths=np.diff(np.r_[allangles,allangles[0]+tau])
    # Among symmetry-equivalent gaps choose the one closest to zero from above.
    gap_centres=(allangles+widths/2)%tau
    cut=min(gap_centres[widths>widths.max()-1e-8])
    phase=(angles-cut)%tau
    ids=np.argsort(phase,axis=-1)
    v=np.take_along_axis(v,ids[:,:,None,:],axis=-1)
    phase=np.sort(phase,axis=-1)
    gaps=np.roll(phase.min(axis=(0,1)),-1)-phase.max(axis=(0,1))
    gaps[-1]+=tau
    def overlaps(axis):
        z=(v.conj()*np.roll(v,-1,axis=axis)).sum(axis=-2)
        return z/abs(z)
    x,y=overlaps(0),overlaps(1)
    phase_flux=np.angle(x*np.roll(y,-1,axis=0)/np.roll(x,-1,axis=1)/y)
    result=dict(alpha=alpha,flux_over_pi=flux/np.pi,q=q,mesh=n,cut=float(cut),
                gap_min=float(gaps.min()),gap_max=float(gaps.max()),
                cherns=np.rint(phase_flux.sum(axis=(0,1))/tau).astype(int).tolist(),
                max_abs_cell_flux=float(abs(phase_flux).max()))
    if q==3:
        cluster_chern=[]
        for lo,hi in ((0,2),(2,3),(3,5),(5,6),(6,8),(8,9)):
            b=np.linalg.qr(v[:,:,:,lo:hi])[0]
            def link(axis):
                z=np.linalg.det(b.conj().swapaxes(-1,-2)@np.roll(b,-1,axis=axis))
                return z/abs(z)
            u,t=link(0),link(1)
            cluster_chern.append(round(float(np.angle(u*np.roll(t,-1,axis=0)/np.roll(u,-1,axis=1)/t).sum()/tau)))
        result['q3_cluster_chern']=cluster_chern
    return result
rows=[mesh(a,0,1,36) for a in [.25,.85,1]]
rows += [mesh(0,tau/q,q,n) for q in [2,3,4] for n in [24,36,60]]
print(json.dumps(rows,indent=1))
