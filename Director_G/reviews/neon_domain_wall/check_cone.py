"""Orbital-frame reconstruction of the two-wall walk; NumPy/SciPy only."""
import json

import numpy as np
from scipy.linalg import block_diag, schur

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.])
PHI = -5 * np.pi / 12
THETA = np.pi / 12


def coin(angle):
    return np.diag(np.exp(-1j * angle * np.array([1, -1])))


def chiral_vector(eta):
    return np.array([1, eta]) / np.sqrt(2)


def halfspace_modes():
    """Use one half of the symmetric step, obtaining a scalar interface recurrence."""
    plus, minus = (I+Y)/2, (I-Y)/2
    result = {}
    for eta in [-1, 1]:
        bra = chiral_vector(-eta).conj() @ coin(PHI/2)
        ket = chiral_vector(eta)

        def ratio(theta_before, theta_after):
            before = coin((theta_before-PHI)/2) @ ket
            after = coin((theta_after-PHI)/2) @ ket
            numerator = bra @ plus @ before
            denominator = bra @ minus @ after
            if abs(denominator) < 1e-14:
                assert abs(numerator) > 1e-4
                return None
            return float(abs(numerator / denominator))

        left = ratio(-THETA, -THETA)
        right = ratio(THETA, THETA)
        jump = ratio(-THETA, THETA)
        survives = left is not None and right is not None and left > 1 > right
        result[str(eta)] = dict(left_ratio=left, right_ratio=right,
                                interface_ratio=jump, normalizable=survives)
        if survives:
            assert right < 1e-14 and jump is not None
            site_zero = 1 / (1 + 1 / (jump**2 * (1 - left**-2)))
            site_minus_one = site_zero / jump**2
            result[str(eta)].update(site_zero=site_zero, site_minus_one=site_minus_one,
                                    four_layer_probability=site_zero+site_minus_one*(1+left**-2))
    assert result["-1"]["normalizable"] and not result["1"]["normalizable"]
    return result


def ring(length):
    """Periodic orbital propagator at brane k=0, with physical spin factored out."""
    theta = np.where(np.arange(length) < length//2, THETA, -THETA)
    diagonal = lambda angles: block_diag(*(coin(a) for a in angles))
    gamma = np.kron(np.eye(length), X)
    translate = np.roll(np.eye(length), 1, axis=0)
    shift_plus = np.kron(translate, (I+Y)/2) + np.kron(np.eye(length), (I-Y)/2)
    beta = diagonal((theta-PHI)/2)
    midpoint = np.kron(np.eye(length), coin(PHI/2)) @ shift_plus @ beta
    symmetric = gamma @ midpoint.conj().T @ gamma @ midpoint
    frame = diagonal((theta+PHI)/2)
    physical = frame @ symmetric @ frame.conj().T
    assert np.linalg.norm(gamma @ symmetric @ gamma-symmetric.conj().T) < 1e-12
    assert np.linalg.norm(symmetric-symmetric.T) < 1e-12
    return gamma, frame, symmetric, physical


def branch(physical, k):
    """One positive physical spin-z sector along k_z; switches spin for the other."""
    unit = (I+X)/2
    sp = I + np.expm1(-1j*k)*unit
    sm = I + np.expm1(1j*k)*(I-unit)
    brane = sm @ coin(PHI) @ sp @ coin(-PHI)
    energies = -np.angle(np.linalg.eigvals(physical @ np.kron(np.eye(len(physical)//2), brane)))
    return sorted(energies, key=abs)[:2]


def ring_observables(length):
    gamma, frame, u, physical = ring(length)
    spectrum, modes = schur(u, output="complex")
    ii = np.argsort(abs(np.angle(np.diag(spectrum))))[:2]
    phases = np.sort(np.angle(np.diag(spectrum)[ii]))
    assert max(abs(phases + phases[::-1])) < 1e-13
    delta = phases[1]
    space = modes[:, ii]
    signs, vectors = np.linalg.eigh(space.conj().T @ gamma @ space)
    assert max(abs(signs - [-1, 1])) < 1e-12
    localized = space @ vectors
    j = np.cos(PHI) * (np.cos(PHI)*X+np.sin(PHI)*Y)
    current = np.kron(np.eye(length), j)
    velocities = np.diag(localized.conj().T @ frame.conj().T @ current @ frame @ localized).real
    assert np.max(abs(velocities - np.array([-.25, .25]))) < 1e-12
    physical_modes = frame @ space
    band_currents = np.diag(physical_modes.conj().T @ current @ physical_modes).real
    assert np.max(abs(band_currents)) < 1e-9
    ticks = int(np.rint(np.pi / (2*delta)))
    energy_phases = np.angle(np.diag(spectrum)[ii])
    evolved = space @ (np.exp(1j*ticks*energy_phases) * (space.conj().T @ localized[:, 0]))
    wall_sites = np.concatenate([np.arange(length-2, length), np.arange(2)])
    window = lambda vec: np.sum(abs(vec.reshape(length, 2)[wall_sites])**2)
    swap = float(abs(np.vdot(localized[:, 1], evolved))**2)
    assert abs(swap-np.sin(ticks*delta)**2) < 3e-8
    chosen_k = [0, delta/25, 4*delta, 40*delta]
    return dict(L=length, eigenphase_half_gap=delta, cartesian_current=velocities.tolist(),
                band_eigenstate_current=band_currents.tolist(),
                first_swap_tick=ticks, opposing_chirality_probability=swap,
                four_layer_initial_weight=float(window(localized[:, 0])),
                four_layer_final_weight=float(window(evolved)),
                physical_spin_z_up_bands=[dict(k=k, eigenphases=branch(physical,k)) for k in chosen_k])


if __name__ == "__main__":
    result = dict(halfspace=halfspace_modes(), ring=[ring_observables(n) for n in (12, 24, 32)])
    print(json.dumps(result, indent=2))
