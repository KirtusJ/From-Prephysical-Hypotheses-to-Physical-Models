"""Exact plateau powers and time-integrated rail currents on Neon's finite torus."""
import numpy as np
from scipy.linalg import schur

def scan(L, ms, N=12):
    dim=2*L
    grid=np.arange(N)
    eye=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    p=(eye+Y)/2
    q=eye-p
    def coin(a):
        return np.diag(np.exp(1j*np.array([-a,a])))
    R=coin(-np.pi/3)
    D=np.array([coin(np.pi/6 if j<L//2 else -np.pi/6) for j in range(L)])
    cuts=[L-L//4-1,L//4-1]
    mask=(np.arange(L)>=L-L//4)|(np.arange(L)<L//4)
    def blocks(k):
        px=(eye+X)/2
        z=np.exp(-1j*k)
        u=(px+z.conjugate()*(eye-px))@R@(z*px+eye-px)@R.conj().T
        b=R.conj().T@u@np.eye(dim).reshape(L,2,dim)
        right=p@b
        w=R@(np.roll(right,1,axis=0)+q@b)
        left=q@w
        U=(D@(p@w+np.roll(left,-1,axis=0))).reshape(dim,dim)
        tr,V=schur(U,output="complex")
        assert np.max(abs(tr-np.diag(np.diag(tr))))<1e-10
        currents=[]
        for s in cuts:
            a=right[s]@V
            b=left[(s+1)%L]@V
            currents.append(a.conj().T@a-b.conj().T@b)
        return V,np.angle(np.diag(tr)),currents
    states={}
    flux={}
    for h in range(13):
        k=(2*np.pi/N)*(grid+h/12)
        F=np.exp(1j*np.outer(grid,k))/np.sqrt(N)
        basis,phases,curr=zip(*(blocks(ki) for ki in k))
        V=np.array(basis)
        theta=np.array(phases)
        if h==0:
            init=np.zeros((N,dim,N,L),complex)
            for j in grid:
                init[j,:,j,:]=V[j][:,theta[j]<0]
            init=init.reshape(N,dim,N*L)
            for m in ms:
                states[m]=init.copy()
                flux[m]=np.zeros(2)
            initial=np.sum(abs(init.reshape(N,L,2,N*L)[:,mask])**2)
        else:
            switch=F.conj().T@previous
        previous=F
        for m in ms:
            duration=m if h in (0,12) else 2*m
            S=states[m]
            if h:
                S=(switch@S.reshape(N,-1)).reshape(S.shape)
            coeff=V.conj().transpose(0,2,1)@S
            rho=coeff@coeff.conj().transpose(0,2,1)
            delta=theta[:,None,:]-theta[:,:,None]
            # Principal phase differences avoid 0/0 near +/-2pi.
            x=np.angle(np.exp(1j*delta))/(2*np.pi)
            geom=duration*np.exp(1j*np.pi*(duration-1)*x)*np.sinc(duration*x)/np.sinc(x)
            for c in range(2):
                op=np.array([pair[c] for pair in curr])*geom
                flux[m][c]+=np.einsum('jab,jba->',op,rho).real
            states[m]=V@(np.exp(1j*duration*theta)[:,:,None]*coeff)
    for m in ms:
        dq=np.sum(abs(states[m].reshape(N,L,2,N*L)[:,mask])**2)-initial
        assert abs(dq-(flux[m][0]-flux[m][1]))<1e-7
        if L==20 and m in (5,10):
            assert abs(dq-{5:.8414552643,10:1.0285965861}[m])<1e-8
        print(L,24*m,*flux[m],dq)

if __name__=='__main__':
    for width in (8,12,20,32):
        scan(width,[1,5,10,50,250])
