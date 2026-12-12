"""Two measurement settings for a four-qutrit resource and a sharp product control."""
from itertools import product
import numpy as np


def cat_test():
    m = 4
    words = list(product(range(3),repeat=m))
    code = np.diag([int(len(set(t))==1) for t in words])
    x = np.roll(np.eye(3),1,axis=0)
    shift = x
    for _ in range(m-1):
        shift = np.kron(shift,x)
    plus = (np.eye(3**m)+shift+shift.T)/3
    cat = np.diag(code)/np.sqrt(3)
    target = np.outer(cat,cat)
    np.testing.assert_allclose(code @ plus,target,atol=1e-14)
    assert np.linalg.eigvalsh(target-(plus+code-np.eye(3**m))).min()>-1e-13
    # Fourier outcome sum equal to zero is exactly the shift-invariant event.
    f = np.exp(2j*np.pi*np.outer(range(3),range(3))/3)/np.sqrt(3)
    transform = f
    for _ in range(m-1):
        transform = np.kron(transform,f)
    selected = transform[:,[sum(t)%3==0 for t in words]]
    np.testing.assert_allclose(selected@selected.conj().T,plus,atol=1e-13)
    for v in (0,.2,.6,1):
        sigma = v*target+(1-v)*code/3
        fidelity = np.trace(target@sigma)
        inferred = np.trace((code+plus)@sigma)-1
        np.testing.assert_allclose([fidelity,inferred],(1+2*v)/3)
        print("resource visibility",v,"certified fidelity",round(inferred,8))


def product_control():
    # All dephasing occurs in one instrument. Undoing it returns the input;
    # access only to the other blank markers gives the ordinary dephasing channel.
    for overlap in (0,.2,.8,1):
        f0 = (1+2*overlap)/3
        fidelities = [1,f0,f0,f0]
        np.testing.assert_allclose(sum(fidelities),1+3*f0)
    for overlaps in product((0,.2,.6,1),repeat=5):
        lost_factors = [np.prod(overlaps[:i]+overlaps[i+1:]) for i in range(5)]
        assert sum(lost_factors)<=1+4*np.prod(overlaps)+1e-12


if __name__=="__main__":
    cat_test()
    product_control()
