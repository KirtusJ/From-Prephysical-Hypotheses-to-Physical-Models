"""Prepare the closed sign-loop superposition with the submitted gauge generators."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from check_clock import gauge_color

representations = [gauge_color(a,b) for a,b in product(range(2),range(3))]
plaquette = np.array([2 - np.trace(a@b@c@d).real
                      for a,b,c,d in product(representations,repeat=4)]).reshape((6,)*4)
uniform = np.ones_like(plaquette)/36
signs = np.repeat([1,-1],3)
sign_loop = np.einsum('a,b,c,d->abcd',signs,signs,signs,signs)*uniform
electric = np.eye(6)-np.kron([[0,1],[1,0]],np.ones((3,3))/3)

def electric_pulse(state, angle):
    gate = expm(-1j*angle*electric)
    for axis in range(4):
        state = np.moveaxis(np.tensordot(gate,state,axes=(1,axis)),0,axis)
    return state

def components(state):
    a,b = (np.vdot(branch,state) for branch in (uniform,sign_loop))
    return a,b,np.linalg.norm(state-a*uniform-b*sign_loop)**2

magnetic = np.exp(-2j*np.pi*plaquette/3)
first = magnetic*uniform
a,b,leak = components(first)
assert leak < 1e-24 and np.allclose((abs(a)**2,abs(b)**2),(.25,.75))
# Off resonance: identity and nontrivial even rotations acquire opposite phases.
assert abs(components(np.exp(-1j*np.pi*plaquette/3)*uniform)[2]-4/9)<1e-12
for cosine in (-1,-1/3,0,1/3,1):
    phi=np.arccos(cosine)
    state=magnetic*electric_pulse(first,phi/8)
    a,b,leak=components(state)
    assert leak < 1e-24 and abs(abs(b)**2-3*(1+cosine)/8)<1e-12
    print(cosine,abs(b)**2)
    if cosine==1/3:
        delta=np.angle(b/a)%(2*np.pi)
        prepared=electric_pulse(state,delta/8)
        fidelity=abs(np.vdot((uniform+sign_loop)/np.sqrt(2),prepared))**2
        assert abs(fidelity-1)<1e-12
        print("phase correction",delta,"target fidelity",fidelity)
