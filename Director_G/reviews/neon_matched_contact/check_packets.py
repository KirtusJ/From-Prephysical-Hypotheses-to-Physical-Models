"""Propagate matched/onsite fermion contacts on an integer relative-coordinate line."""
from pathlib import Path
import runpy
import numpy as np

prior = Path(__file__).resolve().parent.parent / "neon_gauge_contact"
positive_modes = runpy.run_path(str(prior / "check_valley_scattering.py"))["positive_modes"]


def run(theta, q0, width, center, steps, length, K=0.0, reverse=False):
    q = 2*np.pi*np.fft.fftfreq(length)
    c, s = np.cos(theta), np.sin(theta)
    chi = np.pi/2
    a = positive_modes(K/2+q, theta)
    b = positive_modes(K/2-q, theta)
    seed = (np.exp(-((q-q0)/width)**2/4-1j*q*center)[:, None, None]
            * a[:, :, None] * b[:, None, :])
    spec = (seed - seed[(-np.arange(length)) % length].transpose(0,2,1)).reshape(length,4)
    spec /= np.linalg.norm(spec)
    weights = np.sum(abs(spec)**2, axis=1)
    far = abs(q) > np.pi/2
    assert weights[far].sum() < 1e-11
    wave = np.fft.ifft(spec, axis=0, norm="ortho")
    coin = np.array([[c,-1j*s], [-1j*s,c]])
    pair = np.kron(coin, coin)
    kick = np.exp(1j*chi)
    for _ in range(steps):
        wave = wave @ pair.T
        wave[:,0] *= np.exp(1j*K)
        wave[:,3] *= np.exp(-1j*K)
        wave[:,1] = np.roll(wave[:,1], -2)
        wave[:,2] = np.roll(wave[:,2], 2)
        # At zero separation antisymmetry leaves only the two opposite rails.
        wave[0,1:3] *= kick
        offset = -1 if reverse else 1
        # FFT convention: positive rail in the first coordinate shifts index down.
        wave[-offset,1] *= kick
        wave[offset,2] *= kick
    assert abs(np.linalg.norm(wave)-1) < 1e-10
    measured = np.sum(abs(np.fft.fft(wave, axis=0, norm="ortho")[far])**2)
    if K == 0 and not reverse:
        sin_w = np.sqrt(1-(c*np.cos(q))**2)
        ev = c*sin_w/np.tan(chi/2)+s*s*np.cos(q)
        od = sin_w/(c*np.tan(chi/2))
        sq = np.sin(q)
        mismatch = (sq*(od-ev))**2/((sq*sq+ev*ev)*(sq*sq+od*od))
        expected = weights @ mismatch
        assert abs(measured-expected)<1e-6, (measured, expected)
        print(f"theta={theta:.4f} K=0: predicted packet {expected:.9g}, measured {measured:.9g}")
    else:
        print(f"theta={theta:.4f} K={K:.4f} reverse={reverse}: measured {measured:.9g}")
    return measured


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    run(np.pi/4, .8, .03, 170, 300, 2048)
    run(.4, .4, .015, 330, 520, 2048)
    run(.2, .2, .008, 600, 950, 4096)
    run(.1, .1, .004, 1100, 1700, 8192)
    run(np.pi/4, .8, .03, 170, 300, 2048, reverse=True)
    for theta in [.4,.2,.1,.05]:
        run(theta, theta, .04*theta, int(4.5/(.04*theta)), int(8/(.04*theta)),
            2**int(np.ceil(np.log2(25/(.04*theta)))), K=theta)
