"""Full small-graph state-vector check of surviving-fragment recovery on a reference."""
from itertools import permutations, product

import numpy as np


def fidelity(reference_state, qutrit_dim):
    amplitudes = reference_state.reshape(qutrit_dim,qutrit_dim,-1)
    recovered = sum(amplitudes[j,j] for j in range(qutrit_dim))
    return np.vdot(recovered,recovered).real / qutrit_dim


def audit(tag, fragments):
    n = len(tag)
    np.testing.assert_allclose(tag.conj().T @ tag,np.eye(n),atol=1e-13)
    state = np.zeros((n,)*(2+fragments), complex)
    for j,k in product(range(n),repeat=2):
        state[(j,j)+(k,)*fragments] = tag[k,j]/np.sqrt(n)
    # Trace every fragment and compare the reference-loop channel state.
    reduced = state.reshape(n*n,-1) @ state.reshape(n*n,-1).conj().T
    np.testing.assert_allclose(reduced,np.diag(np.eye(n).flatten())/n,atol=1e-13)
    # On every accessible label k, correct only the phase on the loop j.
    corrected = state.copy()
    for j,k in product(range(n),repeat=2):
        if abs(tag[k,j])>1e-14:
            corrected[(slice(None),j,k)+(slice(None),)*(fragments-1)] *= (
                tag[k,j].conjugate()/abs(tag[k,j]))
    actual = fidelity(corrected,n)
    optimum = np.sum(np.sum(abs(tag), axis=1)**2)/n**2
    np.testing.assert_allclose(actual,optimum,atol=1e-13)
    guess = (abs(tag)**2).max(axis=1).sum()/n
    return actual,guess


if __name__ == "__main__":
    uniform = np.ones((3,3))/3
    I = np.eye(3)
    for phi in (0,.71,2*np.pi/3,np.pi):
        tag = uniform+np.exp(1j*phi)*(I-uniform)
        for p in permutations(range(3)):
            np.testing.assert_allclose(tag[np.ix_(p,p)],tag)
        print(f"angle={phi:.8f}, one-fragment (entanglement fidelity, guessing) =",audit(tag,4))
    # The cube-root equality phase is a different Hadamard with the same moduli.
    omega = np.exp(2j*np.pi/3)
    eq_phase = (np.ones((3,3))+(omega-1)*I)/np.sqrt(3)
    np.testing.assert_allclose(audit(eq_phase,3),(1,1/3),atol=1e-13)
