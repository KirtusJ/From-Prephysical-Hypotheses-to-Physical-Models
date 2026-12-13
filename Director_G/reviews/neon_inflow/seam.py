"""Compare flux insertion protocols at fixed zero scalar potential in real space."""
import numpy as np
import argparse
from scipy.linalg import schur

def run(T=120,L=20,N=12):
    eye=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    def coin(t):
        return np.diag(np.exp(1j*np.array([-t,t])))
    R=coin(-np.pi/3)
    D=np.array([coin(np.pi/6 if j<L//2 else -np.pi/6) for j in range(L)])
    def axis(v,p,axis,z):
        # z belongs to outgoing forward link, indexed by its start
        f=p@(R.conj().T@v)
        b=(eye-p)@(R.conj().T@v)
        w=R@(np.roll(z*f,1,axis=axis)+b)
        return p@w+z.conjugate()*np.roll((eye-p)@w,-1,axis=axis)
    def step(v,z):
        return D@axis(axis(v,(eye+X)/2,0,z),(eye+Y)/2,1,1.)
    # Construct the free occupied projector from the N Fourier blocks.
    blocks=[]
    for j in range(N):
        k=2*np.pi*j/N
        u=step(np.eye(2*L).reshape(1,L,2,2*L),np.exp(-1j*k))
        t,v=schur(u.reshape(2*L,2*L),output='complex')
        oc=np.angle(np.diag(t))<0
        assert oc.sum()==L
        blocks.append(np.exp(1j*k*np.arange(N))[:,None,None,None]*v[:,oc].reshape(1,L,2,L)/np.sqrt(N))
    initial=np.concatenate(blocks,axis=-1)
    mask=(np.arange(L)<L//4)|(np.arange(L)>=L-L//4)
    def charge(v):
        return np.sum(abs(v[:,mask])**2)
    for mode in ('uniform','smooth seam','twelfth-root seam'):
        v=initial.copy()
        for i in range(T):
            phase=2*np.pi*(i+.5)/T
            if mode=='uniform':
                z=np.exp(-1j*phase/N)
            else:
                z=np.ones((N,1,1,1),complex)
                if mode=='twelfth-root seam':
                    phase=(2*np.pi/12)*int(np.floor(12*(i+.5)/T+.5))
                z[-1]=np.exp(-1j*phase)
            v=step(v,z)
        dq=charge(v)-charge(initial)
        assert abs(np.sum(abs(v)**2)-N*L)<1e-8
        if mode=='uniform' and (T,L,N)==(120,20,12):
            assert abs(dq-1.00079533)<1e-7
        print(T,mode,dq,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--ticks',type=int,nargs='+',default=[120])
    for ticks in parser.parse_args().ticks:
        run(ticks)
