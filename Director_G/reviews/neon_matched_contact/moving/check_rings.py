"""Test moving phase shifts against finite antisymmetric rings and two singular limits."""
from pathlib import Path
import runpy

import mpmath as mp
import numpy as np
from scipy.optimize import brentq

spectrum = runpy.run_path(str(Path(__file__).resolve().parents[1]/"check_odd.py"))["spectrum"]


def phase_data(theta, K, q):
    k1, k2 = K/2+q, K/2-q
    c = np.cos(theta)
    w1, w2 = np.arccos(c*np.cos([k1, k2]))
    E = w1+w2
    r = c*abs(np.sin(k1)-np.sin(k2))/(np.sin(w1)+np.sin(w2))
    den = np.cos(E)-np.cos(K)
    g = 1 + np.tan(theta)**2*(np.cos(E)-1)/den
    b = -np.tan(theta)**2*np.sin(E)/den
    return E, r, g, b


def ring_test():
    cells = 61
    examples = [(np.pi/4, 0, np.pi/2), (np.pi/4, 0, 2*np.pi/3),
                (.3, 0, np.pi/2), (.3, 0, np.pi/3),
                (.37, .29, .83), (.6, -1.1, -1.4), (.18, 1.4, 2.6),
                (.27, -1.8, -np.pi/2)]
    for theta, K, chi in examples:
        h = 1/np.tan(chi/2)
        threshold = 2*np.arccos(np.cos(theta)*np.cos(K/2))
        counts, errors = [], []
        for parity in (0, 1):
            levels = spectrum(cells, theta, chi, parity, total_momentum=K)
            levels = levels[(levels > threshold+1e-5) & (levels < np.pi-1e-5)]
            residuals = []
            for energy in levels:
                q = brentq(lambda q: phase_data(theta, K, q)[0]-energy,
                           0, np.pi/2, xtol=1e-15)
                _, r, g, b = phase_data(theta, K, q)
                delta = np.arctan2(r, h) if parity else np.arctan2(g*r, h+b)
                residuals.append(abs(np.sin(cells*q-delta)))
            assert len(levels) >= 29 and max(residuals) < 5e-10
            if K == 0:
                assert len(levels) == 30
            counts.append(len(levels))
            errors.append(max(residuals))
        print(f"theta={theta:.5f} K={K:.3f} chi={chi:.5f} "
              f"levels={counts} max even/odd residuals={errors[0]:.2g}/{errors[1]:.2g}")


def continuum_control(t, K, q, h):
    w1, w2 = (mp.acos(mp.cos(t)*mp.cos(K/2+k)) for k in (q, -q))
    E = w1+w2
    den = mp.cos(E)-mp.cos(K)
    r = 2*mp.cos(t)*abs(mp.cos(K/2)*mp.sin(q))/(mp.sin(w1)+mp.sin(w2))
    g = 1+mp.tan(t)**2*(mp.cos(E)-1)/den
    b = -mp.tan(t)**2*mp.sin(E)/den
    return r*r*(b-h*(g-1))**2/((r*r+h*h)*((g*r)**2+(h+b)**2))


def nonuniform_limits():
    with mp.workdps(70):
        for exponent in (2, 4, 6, 8):
            t = mp.mpf(10)**(-exponent)
            threshold = continuum_control(t, t, t*t, 0)
            fixed_K = continuum_control(t, mp.pi/2, t, -1)
            print(f"theta=1e-{exponent}, shrinking relative momentum at chi=pi: "
                  f"{float(threshold):.12f}, fixed lattice K at chi=-pi/2: {float(fixed_K):.12f}")
        assert abs(threshold-mp.mpf(25)/41) < mp.mpf("1e-14")
        assert abs(fixed_K-1) < mp.mpf("1e-14")


def boundary_packets():
    # Select an incoming packet several position widths from the contact.
    # Propagate all relative-coordinate amplitudes before binning the far valley.
    directory = Path(__file__).resolve().parent
    evolve = runpy.run_path(str(directory.parent/"check_packets.py"))["run"]
    predict = runpy.run_path(str(directory/"limits.py"))["scattering"]
    for theta, K, q0, chi, length in ((.26, .26, .26**2, np.pi, 8192),
                                       (.32, np.pi/2, .32, -np.pi/2, 4096)):
        width = .09*q0
        center = round(4.5/width)
        c = np.cos(theta)
        def velocity(k):
            return c*np.sin(k)/np.sqrt(1-(c*np.cos(k))**2)
        speed = velocity(K/2+q0)-velocity(K/2-q0)
        ticks = round(10/(width*speed))
        measured = evolve(theta, q0, width, center, ticks, length, K=K, chi=chi)
        offsets = np.linspace(-8, 8, 4097)
        weight = np.exp(-offsets**2/2)
        h = 0 if chi == np.pi else 1/np.tan(chi/2)
        law, _ = predict(theta, K, q0+width*offsets, h)
        expected = np.average(law, weights=weight)
        print(f"Boundary packet, center={center}, ticks={ticks}, N={length}, "
              f"predicted={expected:.9f}, propagated={measured:.9f}")
        assert abs(measured-expected) < 5e-5


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    ring_test()
    nonuniform_limits()
    boundary_packets()
