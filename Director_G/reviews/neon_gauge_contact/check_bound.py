"""Check the literal S*C two-fermion contact walk, using finite Fourier fibers.

Run Python with NumPy.  k conjugates to r=x1-x2; even r=2n forms the
contact-active sector.  The N-cell periodic fiber is summed directly.
"""
import numpy as np


SINGLET = np.array([0, 1, -1, 0], complex) / np.sqrt(2)
EYE = np.eye(4)


def free_fiber(theta, total_k, n):
    coin = np.array([[np.cos(theta), -1j*np.sin(theta)],
                     [-1j*np.sin(theta), np.cos(theta)]])
    q = 2*np.pi*np.arange(n)/n
    shifts = np.array([np.full(n, np.exp(1j*total_k)), np.exp(1j*q),
                       np.exp(-1j*q), np.full(n, np.exp(-1j*total_k))]).T
    return shifts[:, :, None] * np.kron(coin, coin)


def cayley_exact(theta, total_k, energy):
    s, c = np.sin(theta), np.cos(theta)
    w, d = np.cos(energy), np.cos(total_k)
    radicand = s**4 - (w - c*c*d)**2
    assert radicand > 0 and abs(w-d) > 1e-9
    return 1j * (np.sign(np.sin(energy))*np.sqrt(radicand)
                 - s*s*np.sin(energy)) / (c*c*(w-d))


def direct(free, energy):
    z = np.exp(1j*energy)
    states = np.linalg.solve(z*EYE-free, np.tile(SINGLET, (len(free),1))[...,None])[...,0]
    cayley = 2*z*np.mean(states @ SINGLET.conj())-1
    relative_wave = np.fft.ifft(states, axis=0)
    relative_wave /= np.linalg.norm(relative_wave)
    return cayley, relative_wave


def candidates(theta, chi, total_k):
    s, c = np.sin(theta), np.cos(theta)
    coeff = 1 - s*s*np.exp(1j*chi)
    angle = np.arccos(c*c*np.cos(total_k)/abs(coeff))
    return np.angle(coeff) + np.array([angle, -angle])


def check(theta, chi, total_k, expected_signs, n=512):
    free = free_fiber(theta, total_k, n)
    target = -1j/np.tan(chi/2)
    observed = []
    for sign, energy in zip([1, -1], candidates(theta, chi, total_k)):
        s, c = np.sin(theta), np.cos(theta)
        assert abs(np.cos(energy) - s*s*np.cos(energy-chi) - c*c*np.cos(total_k)) < 2e-14
        if s**4 - (np.cos(energy)-c*c*np.cos(total_k))**2 < 1e-12:
            print(f"K={total_k:.3f}, chi={chi:.6f}: threshold candidate {energy:.12f}")
            continue
        g, wave = direct(free, energy)
        assert abs(g - cayley_exact(theta, total_k, energy)) < 1e-10
        if abs(g-target) > 1e-9:
            print(f"K={total_k:.3f}, chi={chi:.6f}: wrong sheet {energy:.12f}")
            continue
        p = np.sum(abs(wave)**2, axis=1)
        # Check the literal physical step V_chi U0 on the full signed-position vector.
        evolved = np.fft.ifft(np.einsum("nij,nj->ni", free, np.fft.fft(wave, axis=0)), axis=0)
        evolved[0] += (np.exp(1j*chi)-1) * SINGLET * np.vdot(SINGLET, evolved[0])
        assert np.linalg.norm(evolved - np.exp(1j*energy)*wave) < 1e-10
        assert np.max(abs(p[1:]-p[:0:-1])) < 1e-13
        print(f"K={total_k:.3f}, chi={chi:.6f}: pole {energy:+.12f}, "
              f"P(0)={p[0]:.12f}, P(+2)={p[1]:.12f}, P(-2)={p[-1]:.12f}")
        if total_k == 0:
            root = 2*np.angle(1 + sign*s*np.exp(1j*chi/2))
            assert abs(energy - root) < 1e-12
            hf = (s*s + sign*s*np.cos(chi/2)) / (1+s*s+2*sign*s*np.cos(chi/2))
            assert abs(p[0]-hf) < 1e-12
            AoverB = (np.cos(energy) + s*s) / (c*c)
            decay = 1 / (AoverB + np.sqrt(AoverB*AoverB-1))
            assert abs(p[2]/p[1] - decay**2) < 1e-12
            if abs(chi-np.pi/2) < 1e-12 and abs(theta-np.pi/4) < 1e-12:
                assert abs(decay-1/5) < 1e-12
                assert abs(p[0]-2/5) < 1e-12
                assert abs(p[1]-36/125) < 1e-12
                print("amplitude and probability lengths:", 2/np.log(5), 1/np.log(5))
        observed.append(sign)
    assert observed == expected_signs


if __name__ == "__main__":
    for chi, signs in [(0.8,[1]), (np.pi/2,[1]), (2*np.pi/3,[1,-1]), (np.pi,[1,-1])]:
        check(np.pi/4, chi, 0, signs)
    check(np.pi/4, 2*np.pi/3, 0.39, [1,-1])
    check(0.4, 1.3, 0.23, [1])
    print("PASS")
