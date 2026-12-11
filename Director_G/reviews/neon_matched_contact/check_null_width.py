"""Check finite-width transfer at the K=0 matched-contact cancellation.

Set chi=pi/2 and theta=q*=acos(2**(-1/4)). For a plane wave with momentum
q, put A=cot(delta_even), B=cot(delta_odd), c=cos(theta), s=sin(theta)
and cos(omega)=c cos(q). The matched transfer is
(A-B)^2/[(1+A^2)(1+B^2)] and A-B=s^2(cos(omega)-sin(omega))/(c sin(q)).
Hold theta FIXED when expanding in q across the packet. At q*, omega=pi/4,
(A-B)'=-2s^2 and B^2=1+sqrt(2). Thus the coefficient of (q-q*)^2 is
[(2-sqrt(2))/(2+sqrt(2))]^2 = 17-12sqrt(2). For a centered Gaussian with
momentum-probability standard deviation sigma, the odd Taylor terms average
to zero. Its outgoing transfer is (17-12sqrt(2))*sigma^2 + O(sigma^4).

The two calculations below use the parity-phase law and, independently, the
coin, stream and occupation phases on the full 4096-site relative-coordinate
ring. The second calculation measures the outgoing momentum probabilities.
The reported packet widths are 0.04, 0.02, 0.01 in lattice momentum units.
Run with Python 3 and NumPy, with assertions enabled.
"""
import numpy as np


THETA = np.arccos(2**(-0.25))


def scattering_average(momentum, widthsquared):
    c, s = np.cos(THETA), np.sin(THETA)
    sin_q = np.sin(momentum)
    cos_q = np.cos(momentum)
    sin_w = np.sqrt(1 - (c*cos_q)**2)
    # Multiply both cotangents by sin(q) to handle threshold bins.
    even = c*sin_w + s*s*cos_q
    odd = sin_w/c
    probability = (sin_q*(even-odd))**2 / (
        (sin_q**2 + even**2)*(sin_q**2 + odd**2))
    gaussian = np.exp(-0.5*(momentum-THETA)**2 / widthsquared)
    return (gaussian @ probability) / gaussian.sum()


def propagate(sigma, length=4096):
    q = 2*np.pi*np.fft.fftfreq(length)
    c, s = np.cos(THETA), np.sin(THETA)
    coin = np.array([[c, -1j*s], [-1j*s, c]])
    w = np.arccos(c*np.cos(q))

    def positive_spin(momentum, seed):
        # Each free momentum fiber U has eigenvalues exp(±i omega).
        # Apply U-exp(-i omega) I to a fixed rail, preserving a smooth gauge.
        stream = np.column_stack((np.exp(-1j*momentum), np.exp(1j*momentum)))
        spin = stream*coin[:, seed]
        spin[:, seed] -= np.exp(-1j*w)
        return spin / np.linalg.norm(spin, axis=1)[:, None]

    distance = round(5/sigma)
    velocity = 2*c*np.sin(THETA) / np.sin(np.arccos(c*np.cos(THETA)))
    ticks = round(2*distance/velocity)
    envelope = np.exp(-0.25*((q-THETA)/sigma)**2 - 1j*distance*q)
    seed = (envelope[:, None, None]*positive_spin(q, 1)[:, :, None]
            * positive_spin(-q, 0)[:, None, :])
    negative_bin = -np.arange(length) % length
    wave_k = (seed - seed[negative_bin].transpose(0, 2, 1)).reshape(length, 4)
    wave_k /= np.linalg.norm(wave_k)
    doubled = np.abs(q) > np.pi/2
    assert np.sum(np.abs(wave_k[doubled])**2) < 1e-18
    wave = np.fft.ifft(wave_k, axis=0, norm="ortho")

    two_coin = np.kron(coin, coin)
    boundary = slice(length//2-2, length//2+3)
    seam_max = 0.
    for _ in range(ticks):
        wave = np.einsum("ij,rj->ri", two_coin, wave)
        wave[:, 1] = np.roll(wave[:, 1], 2)  # r=x1-x2, rails RL
        wave[:, 2] = np.roll(wave[:, 2], -2)  # rails LR
        wave[0, 1:3] *= 1j
        wave[1, 1] *= 1j
        wave[-1, 2] *= 1j
        seam_max = max(seam_max, np.sum(abs(wave[boundary])**2))
    assert seam_max < 1e-18
    final = np.fft.fft(wave, axis=0, norm="ortho")
    assert abs(np.linalg.norm(final)-1) < 1e-11
    return scattering_average(q, sigma**2), np.sum(abs(final[doubled])**2), ticks, seam_max


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    limit = 17 - 12*np.sqrt(2)
    print(f"theta=q*={THETA:.12f}, limiting P/sigma^2={limit:.12f}")
    print("  sigma  ticks   phase average      full evolution     P/sigma^2      max seam mass")
    previous_error = None
    for width in (0.04, 0.02, 0.01):
        theory, observed, ticks, seam = propagate(width)
        ratio = observed/width**2
        assert abs(theory-observed) < 1e-12
        err = abs(ratio-limit)
        if previous_error is not None:
            assert 3.8 < previous_error/err < 4.2
        previous_error = err
        print(f"{width:7.3f} {ticks:5d}   {theory:.10e}   {observed:.10e}   {ratio:.9f}   {seam:.2e}")
    assert previous_error < 3e-5
