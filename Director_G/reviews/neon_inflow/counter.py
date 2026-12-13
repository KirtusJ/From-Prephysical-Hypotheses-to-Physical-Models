"""Finite counter information, detector echo and the leading two-body discriminator."""
import numpy as np
from pump.pump import Pump
from charge_reads import blocks


def run():
    model=Pump(12,20)
    wall=np.repeat(model.wall,2)
    probs=np.array([1.])
    pairs=[]
    for j,V in enumerate(model.start):
        v=V[wall]
        eig=np.linalg.eigvalsh(v.conj().T@v)
        assert eig.min()>-1e-12 and eig.max()<1+1e-12
        for x in np.clip(eig,0,1):
            probs=np.convolve(probs,[1-x,x])
        cross=(V@V.conj().T)[np.ix_(wall,~wall)]
        u,s,vh=np.linalg.svd(cross)
        pairs.extend((val,j,i) for i,val in enumerate(s))
        assert np.allclose(sorted(s*s),sorted(np.clip(eig*(1-eig),0,1)),atol=2e-14)
    assert abs(probs.sum()-1)<1e-12
    for m in (1,2,3,4,8,241):
        mod=np.bincount(np.arange(len(probs))%m,weights=probs,minlength=m)
        print("counter modulus, sea recovery",m,mod@mod)
    top=sorted(pairs,reverse=True)[:2]
    print("top cross singular modes",top,"correlated pair exchange",2*top[0][0]*top[1][0])
    # Independent elementary four-mode calculation in the Slater Schmidt pairs.
    # Each has exactly one particle, represented by a rail bit.
    nu=[(1+np.sqrt(max(0,1-4*p[0]**2)))/2 for p in top]
    psi=np.kron(*[np.sqrt([1-x,x]) for x in nu])
    Q=np.array([0,1,1,2])
    op=np.zeros((4,4))
    op[0,3]=op[3,0]=1
    for m in (2,3):
        post=np.outer(psi,psi)*((Q[:,None]-Q)%m==0)
        expected=2*top[0][0]*top[1][0] if m==2 else 0
        assert np.isclose(np.trace(op@post),expected)
    *_,post,coherent=blocks(model,120,1)
    print("one-body mean with either counter, undisturbed",post,coherent)


if __name__=='__main__':
    run()
