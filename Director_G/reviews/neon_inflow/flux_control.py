"""Conditional Slater overlaps for a control qubit selecting the two flux directions."""
import numpy as np
from itertools import combinations
from pump.pump import Pump


def evolve(model,T,direction):
    v=model.start.copy()
    for t in range(T):
        k=model.momenta+direction*2*np.pi*(t+.5)/(T*model.lx)
        v=model.at(k)[:,:2*model.ls]@v
    # Normalize each Slater frame after the long product. This changes only an
    # overall phase in a normalized branch, irrelevant to both visibilities.
    assert np.max(abs(v.conj().transpose(0,2,1)@v-np.eye(model.ls)))<1e-11
    return np.linalg.qr(v)[0]


def counting_amplitudes(a,b,inside):
    """Fourier coefficients of <a|exp(i lambda Q)|b>."""
    left=a.conj().transpose(0,2,1)
    base=left@b
    counted=left[:,:,inside]@b[:,inside,:]
    rank=a.shape[0]*a.shape[2]
    z=np.exp(2j*np.pi*np.arange(rank+1)/(rank+1))
    f=np.ones_like(z)
    for block,part in zip(base,counted):
        f*=np.linalg.det(block+(z-1)[:,None,None]*part)
    return np.fft.fft(f)/(rank+1)


def count_law(v,inside):
    law=np.array([1.])
    for sector in v[:,inside,:]:
        for x in np.linalg.eigvalsh(sector.conj().T@sector):
            assert -1e-11<x<1+1e-11
            p=np.clip(x,0,1)
            law=np.convolve(law,[1-p,p])
    return law


def examine(label,model,T):
    inside=np.repeat(model.wall,2)
    up=evolve(model,T,1)
    down=evolve(model,T,-1)
    p=count_law(up,inside)
    q=count_law(down,inside)
    assert max(abs(counting_amplitudes(up,up,inside)-p))<1e-12
    diff=np.arange(len(p))@(p-q)
    success=.5+.25*sum(abs(p-q))
    classical=np.sum(np.sqrt(p*q))
    for align in (False,True):
        a=np.roll(down,-1,axis=0) if align else down
        b=np.roll(up,1,axis=0) if align else up
        coeff=counting_amplitudes(a,b,inside)
        visibility=abs(sum(coeff))
        restored=sum(abs(coeff))
        direct=np.prod(abs(np.linalg.det(a.conj().transpose(0,2,1)@b)))
        pa=a@a.conj().transpose(0,2,1)
        pb=b@b.conj().transpose(0,2,1)
        orbital_success=(1+np.max(abs(np.linalg.eigvalsh(pb-pa))))/2
        assert abs(visibility-direct)<1e-12
        assert np.all(abs(coeff)<=np.sqrt(p*q)+1e-12)
        print(label,T,align,*[round(x,9) for x in
              (diff,success,visibility,restored,classical,orbital_success)])
    return success


def explicit_check():
    model=Pump(2,4)
    occupations=np.array(list(combinations(range(8),4)))
    inside=np.repeat(model.wall,2)
    q=inside[occupations].sum(axis=1)
    total=q[:,None]+q[None,:]
    a=evolve(model,7,-1)
    b=evolve(model,7,1)
    def state(v):
        wedge=np.linalg.det(v[:,occupations,:])
        return wedge[0,:,None]*wedge[1,None,:]
    products=state(a).conj()*state(b)
    oracle=np.array([products[total==n].sum() for n in range(9)])
    assert np.max(abs(oracle-counting_amplitudes(a,b,inside)))<1e-12


if __name__=='__main__':
    explicit_check()
    for T in (60,120,240):
        examine("wall",Pump(12,20),T)
    for label,model in (("uniform",Pump(12,20,uniform=True)),
                        ("paired",Pump(12,20,phi_x=0))):
        examine(label,model,120)
