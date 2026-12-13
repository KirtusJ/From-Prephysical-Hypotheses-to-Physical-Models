"""K=0 exact ring quantization test using explicit antisymmetric walk matrices.

Run with Python 3 and NumPy. Each of L cells is n=r/2. For an odd physical
ring, 2n modulo L visits every signed relative residue. On an infinite line
this is just the even, contact-active separation sector.
"""
import numpy as np


def ring_spectrum(L, theta, chi):
    assert L % 2 == 1
    coin = np.array([[np.cos(theta), -1j*np.sin(theta)],
                     [-1j*np.sin(theta), np.cos(theta)]])
    two_coin = np.kron(coin, coin)
    spin_swap = (0, 2, 1, 3)
    contact = np.array([0,1,-1,0]) / np.sqrt(2)
    embed = np.zeros((L,4,2*L-1), dtype=complex)
    embed[0,:,0] = contact
    for j in range(1,(L+1)//2):
        for spin in range(4):
            col = 1 + (j-1)*4 + spin
            embed[j,spin,col] = 1/np.sqrt(2)
            embed[-j,spin_swap[spin],col] = -1/np.sqrt(2)
    applied = np.einsum('ij,njk->nik', two_coin, embed)
    applied[:,1] = np.roll(applied[:,1], 1, axis=0)
    applied[:,2] = np.roll(applied[:,2], -1, axis=0)
    applied[0] += (np.exp(1j*chi)-1)*np.outer(contact, contact @ applied[0])
    matrix = embed.reshape(4*L,-1).conj().T @ applied.reshape(4*L,-1)
    assert np.max(abs(matrix.conj().T @ matrix - np.eye(len(matrix)))) < 5e-14
    eigenvalues, eigenvectors = np.linalg.eig(matrix)
    flat = abs(eigenvalues-1) < 1e-8
    assert flat.sum() == L-1
    assert np.max(abs(eigenvectors[0,flat])) < 1e-8
    return eigenvalues[~flat]


def audit(L, theta, chi):
    active = ring_spectrum(L, theta, chi)
    energies = np.mod(np.angle(active), 2*np.pi)
    cosine = np.cos(energies/2) / np.cos(theta)
    on_band = abs(cosine) < 1
    q = np.arccos(cosine[on_band])
    omega = energies[on_band]/2
    den = (np.cos(theta)*np.sin(omega)/np.tan(chi/2)
           + np.sin(theta)**2*np.cos(q))
    s_ring = (den+1j*np.sin(q))/(den-1j*np.sin(q))
    residual = np.max(abs(np.angle(np.exp(2j*L*q)/s_ring)))/2
    inverse = np.max(abs(np.angle(np.exp(2j*L*q)*s_ring)))/2
    bound = np.sort(np.angle(active[~on_band]))
    print(f"L={L} theta={theta:.9f} chi={chi:.9f}: flat={L-1} "
          f"band={len(q)} gap={bound.tolist()} residual={residual:.3g} "
          f"inverse-convention mismatch={inverse:.3g}")
    assert residual < 2e-10 and inverse > 0.02


if __name__ == '__main__':
    for theta, chi in [(np.pi/4,np.pi/2), (np.pi/4,np.pi),
                        (np.pi/4,2*np.pi/3), (0.15,np.pi/2)]:
        audit(61, theta, chi)
    # Positive imaginary p in the stipulated positive-E continuum sheet.
    m, chi = 1.0, np.pi/2
    kappa = m*np.cos(chi/2)
    p = 1j*kappa
    E = np.sqrt(p*p+m*m)
    u = 1/np.tan(chi/2)
    assert abs(E*u+1j*p) < 1e-14 and abs(E*u-1j*p) > 1
    print("PASS: the quoted S has a zero at +i*kappa, a pole at -i*kappa")
