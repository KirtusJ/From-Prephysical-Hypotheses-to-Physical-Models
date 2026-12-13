"""Propagate an antisymmetric two-fermion packet and measure transfer to q+pi."""
import numpy as np


def positive_modes(k, theta):
    c, s = np.cos(theta), np.sin(theta)
    omega = np.arccos(c*np.cos(k))
    # Project the R basis state onto the e^(+i omega) band of S(k) C.
    vectors = np.column_stack((np.exp(1j*k)*c - np.exp(-1j*omega),
                               -1j*s*np.exp(-1j*k)))
    return vectors / np.linalg.norm(vectors, axis=1)[:, None]


def packet_check(theta, momentum, chi, width, center, steps, length):
    q = 2*np.pi*np.fft.fftfreq(length)
    opposite = (-np.arange(length)) % length
    stack = np.einsum('ni,nj->nij', positive_modes(q, theta),
                      positive_modes(-q, theta))
    seed = (np.exp(-((q-momentum)/width)**2/4-1j*q*center)[:, None, None]*stack)
    wave_k = (seed-seed[opposite].transpose(0, 2, 1)).reshape(length, 4)
    wave_k /= np.linalg.norm(wave_k)
    wave = np.fft.ifft(wave_k, axis=0, norm='ortho')
    weight = np.sum(abs(wave_k)**2, axis=1)
    far_valley = abs(q) > np.pi/2
    assert weight[far_valley].sum() < 1e-12

    c, s = np.cos(theta), np.sin(theta)
    omega = np.arccos(c*np.cos(q))
    denominator = c*np.sin(omega)/np.tan(chi/2) + s*s*np.cos(q)
    prediction = np.sum(weight*np.sin(q)**2/(denominator**2+np.sin(q)**2))
    coin = np.array([[c, -1j*s], [-1j*s, c]])
    two_coin = np.kron(coin, coin)
    singlet = np.array([0, 1, -1, 0])/np.sqrt(2)
    for _ in range(steps):
        wave = wave @ two_coin.T
        wave[:, 1] = np.roll(wave[:, 1], -2)
        wave[:, 2] = np.roll(wave[:, 2], 2)
        wave[0] += np.expm1(1j*chi)*singlet*(singlet @ wave[0])
    assert abs(np.linalg.norm(wave) - 1) < 1e-11
    outside = np.sum(abs(np.fft.fft(wave, axis=0, norm='ortho')[far_valley])**2)
    print(f'theta={theta:g}, q={momentum:g}, chi={chi:g}: analytic packet transfer '
          f'{prediction:.9f}, direct final weight {outside:.9f}')
    assert abs(outside-prediction) < 1e-5


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    packet_check(np.pi/4, 0.8, np.pi/2, 0.03, 170, 300, 2048)
    packet_check(0.1, 0.1, np.pi/2, 0.004, 1100, 1700, 8192)
