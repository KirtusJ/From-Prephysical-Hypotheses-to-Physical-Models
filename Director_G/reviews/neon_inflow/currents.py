"""Count crossings of each transverse cut in the substeps of the driven walk."""
import numpy as np
from scipy.linalg import schur

def calculate(T=120, drive=1, L=20, Nx=12, wilson=True):
    eye=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    p=(eye+Y)/2
    q=eye-p
    def coin(a):
        return np.diag(np.exp(1j*np.array([-a,a])))
    phi=-np.pi/3
    R=coin(phi)
    Rx=coin(phi if wilson else 0)
    D=np.array([coin(np.pi/6 if j<L//2 else -np.pi/6) for j in range(L)])
    keep=(np.arange(L)<L//4)|(np.arange(L)>=L-L//4)
    def step(v,k):
        z=np.exp(-1j*k)
        b=(eye+X)/2
        u=(b+z.conjugate()*(eye-b))@Rx@(z*b+eye-b)@Rx.conj().T
        v=R.conj().T@u@v
        right=p@v
        w=R@(np.roll(right,1,axis=0)+q@v)
        left=q@w
        current=np.sum(abs(right)**2,axis=(1,2))-np.roll(np.sum(abs(left)**2,axis=(1,2)),-1)
        return D@(p@w+np.roll(left,-1,axis=0)),current
    J=np.zeros(L)
    dq=0.
    var=np.zeros(2)
    current_variance=0.
    for j in range(Nx):
        k=2*np.pi*j/Nx
        w,_=step(np.eye(2*L).reshape(L,2,2*L),k)
        tri,vec=schur(w.reshape(2*L,2*L),output='complex')
        neg=np.angle(np.diag(tri))<0
        assert neg.sum()==L
        basis=vec[:,np.r_[np.where(neg)[0],np.where(~neg)[0]]].reshape(L,2,2*L)
        initial=basis[keep].reshape(-1,2*L)
        overlap0=initial[:,L:].conj().T@initial[:,:L]
        for stage in range(2):
            if stage:
                for i in range(T):
                    angle=k+drive*2*np.pi*(i+.5)/(Nx*T)
                    _,c=step(basis[:,:,:L],angle)
                    basis,_=step(basis,angle)
                    J+=c
            local=basis[:,:,:L][keep].reshape(-1,L)
            M=local.conj().T@local
            dq+=(2*stage-1)*np.trace(M).real
            var[stage]+=np.trace(M-M@M).real
        final=basis[keep].reshape(-1,2*L)
        current_variance+=np.sum(abs(final[:,L:].conj().T@final[:,:L]-overlap0)**2)
    incoming=J[L-L//4-1]
    outgoing=J[L//4-1]
    assert abs(dq-incoming+outgoing)<2e-9
    return np.array([dq,incoming,outgoing,*var,current_variance])

if __name__=='__main__':
    for drive in (1,0,-1):
        row=calculate(drive=drive)
        print(drive,row)
        if drive==1:
            assert abs(row[0]-1.000795)<1e-6
