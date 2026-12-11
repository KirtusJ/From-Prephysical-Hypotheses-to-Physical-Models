"""Operational transport control in the real, rephased wall-walk convention."""
import numpy as np
from scipy.linalg import schur
L, N = 20, 512
phi = -np.pi/3
sites=np.arange(L)
angles=np.where(sites<L//2,np.pi/6,-np.pi/6)
weight=np.where((sites<L//4)|(sites>=L-L//4),1,-1)
X=np.array([[0,1],[1,0]])
def rotation(a):
    return np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
def coin(m,v):
    return np.einsum("ij,xsjr->xsir",m,v)
def transverse(v):
    p=coin(rotation(-phi),v)
    p[:,:,0]=np.roll(p[:,:,0],1,axis=1)
    p=coin(rotation(phi),p)
    p[:,:,1]=np.roll(p[:,:,1],-1,axis=1)
    return np.einsum("sij,xsjr->xsir",np.array([rotation(a) for a in angles]),p)
def tick(v):
    pp=(np.eye(2)+X)/2
    pm=(np.eye(2)-X)/2
    p=coin(rotation(-phi),v)
    p=coin(pp,p)+np.roll(coin(pm,p),1,axis=0)
    p=coin(rotation(phi),p)
    p=coin(pm,p)+np.roll(coin(pp,p),-1,axis=0)
    return transverse(p)

def modes():
    w0=transverse(np.eye(2*L).reshape(1,L,2,2*L)).reshape(2*L,2*L)
    T,V=schur(w0,output="complex")
    ang=np.angle(T.diagonal())
    p=np.argsort(abs(ang))[:2]
    z=V[:,p[np.argmax(ang[p])]]
    A=np.c_[z.real,z.imag]
    A=np.linalg.qr(A)[0]
    G=(X+rotation(phi)@X@rotation(-phi))/2
    uniform=np.kron(np.eye(L),G)
    weighted=np.kron(np.diag(weight),G)
    group,vec=np.linalg.eigh(A.T@uniform@A)
    basis=np.column_stack((z,z.conj(),A@vec))
    return basis,weighted

def run():
    basis,weighted=modes()
    label=['+phase','-phase','positive x drift','negative x drift']
    x=np.arange(N)-N//2
    sigma=12.
    env=np.exp(-x*x/(4*sigma**2))
    env/=np.linalg.norm(env)
    state=np.einsum('x,sir->xsir',env,basis.reshape(L,2,-1))
    routed=abs(basis[0,:]+1j*basis[2*(L//2-1)+1,:])**2/2
    signed=(basis.conj().T@weighted@basis).diagonal().real
    print('states',label,'\nsigned twist',signed,'\nrouted + port',routed)
    assert abs(routed[0]-routed[1])>.54
    assert np.ptp(signed)<1e-9
    for n in range(33):
        p=abs(state)**2
        assert np.max(abs(p[...,0]-p[...,1]))<3e-14
        assert np.max(abs(p.sum(axis=(0,1,2))-1))<1e-11
        assert np.max(p[[0,-1]])<1e-24
        if n in (0,4,8,16,32):
            mx=np.einsum('x,xsir->r',x,p)
            cx=np.einsum('x,s,xsir->r',x,weight,p)
            print('t',n,'mean x',np.round(mx,8),'wall-signed x',np.round(cx,8))
        if n<32: state=tick(state)
    assert abs(mx[0])<1e-8 and abs(mx[1])<1e-8
    assert mx[2]>13 and mx[3]<-13
    return mx,cx,routed,signed
def staggered_control():
    # Both packets have identical transverse reductions even at each x.
    basis,_=modes()
    transverse=basis[:,2].reshape(L,2)
    x=np.arange(N)-N//2
    env=np.exp(-x*x/(4*12**2))
    env/=np.linalg.norm(env)
    state=np.einsum('x,si,xr->xsir',env,transverse,np.c_[np.ones(N),(-1.)**x])
    assert np.array_equal(state[...,1],state[...,0]*((-1.)**x)[:,None,None])
    for _ in range(32):
        state=tick(state)
    mx=np.einsum('x,xsir->r',x,abs(state)**2)
    print('same transverse state, carriers 0 and pi; mean x',mx)
    assert mx[0]>13 and mx[1]<-1
if __name__=='__main__':
    run()
    staggered_control()
