"""Regular on-shell moving-contact limit and Gaussian packet checks (NumPy).

Conventions match ../check_packets.py: positive bands, the outgoing adjacent
contact, absolute probability per incident packet and fixed total momentum K.
All table entries describe computations. No experimental data are used.
"""
import numpy as np


def scattering(theta, total, relative, h):
    """Return P and Re F_odd on the open positive-pair branch, 0 < |q| < pi/2."""
    q = np.asarray(relative)
    if not (0 < theta < np.pi/2 and abs(total) < np.pi):
        raise ValueError("Use a nondegenerate coin and interior total momentum.")
    if np.any((abs(q) >= np.pi/2) | (q == 0)):
        raise ValueError("A unit-flux on-shell read requires an interior relative momentum.")
    k1, k2 = total/2 + q, total/2 - q
    c, s = np.cos(theta), np.sin(theta)
    sw1 = np.hypot(s, c*np.sin(k1))
    sw2 = np.hypot(s, c*np.sin(k2))
    energy = np.arctan2(sw1, c*np.cos(k1)) + np.arctan2(sw2, c*np.cos(k2))
    density = 2*c*np.cos(total/2)*abs(np.sin(q)) / (sw1+sw2)
    denominator = -2*np.sin((energy+total)/2)*np.sin((energy-total)/2)
    b = -np.tan(theta)**2 * np.sin(energy) / denominator
    gm1 = -2*np.tan(theta)**2 * np.sin(energy/2)**2 / denominator
    top = density**2 * (b-h*gm1)**2
    bottom = (density**2+h*h) * ((1+gm1)**2*density**2 + (h+b)**2)
    return top/bottom, density


def leading(total_ratio, relative_ratio, h):
    if relative_ratio == 0:
        raise ValueError("At zero relative momentum the antisymmetric incident mode vanishes.")
    e1 = np.hypot(1, total_ratio/2 + relative_ratio)
    e2 = np.hypot(1, total_ratio/2 - relative_ratio)
    energy = e1+e2
    invariant = energy**2 - total_ratio**2
    r0 = 2*abs(relative_ratio)/energy
    return (2*energy*r0/(invariant*(r0**2+h**2)))**2


def packet(theta):
    # In the incident FFT state the peaks at ±theta are 50 standard deviations
    # apart. The branch formula is even in q. Sampling the positive Gaussian is
    # sufficient to the printed precision; a 9-SD truncation has < 3e-19 tails.
    relative = theta + 0.04*theta*np.linspace(-9, 9, 20001)
    weights = np.exp(-0.5*((relative-theta)/(0.04*theta))**2)
    values, _ = scattering(theta, theta, relative, 1)
    return np.dot(weights, values)/weights.sum()


def check():
    submitted_central = [0.001567133, 0.002040601, 0.000852118, 0.000266045]
    packet_replay = [0.001567562, 0.002038716, 0.000851385, 0.000265830]
    for theta, central, measured in zip((0.4, 0.2, 0.1, 0.05), submitted_central, packet_replay):
        point, _ = scattering(theta, theta, theta, 1)
        averaged = packet(theta)
        print(f"theta={theta:.2f} central={point:.12g} packet={averaged:.12g}"
              f" central/theta^2={point/theta**2:.9g}")
        assert abs(point-central) < 5.1e-10
        assert abs(averaged-measured) < 1e-9

    # Detect a missing flux Jacobian or a spurious momentum-independent constant.
    for beta, kappa, h in ((0, 1, 1), (1, 1, 1), (-2, -0.3, 0.5), (3, 2, 0)):
        theta = 1e-6
        p, _ = scattering(theta, beta*theta, kappa*theta, h)
        predicted = leading(beta, kappa, h)
        assert abs((p/theta**2)/predicted-1) < 2e-5
        print(f"beta={beta:g} kappa={kappa:g} h={h:g}, limiting P/theta^2={predicted:.12g}")

    # Fixed lattice K,q can approach another part of the massless dispersion.
    theta = 1e-4
    point, _ = scattering(theta, 2*np.pi/3, np.pi/6, 1)
    r, b, g = 1/3, 2/np.sqrt(3), 3
    unscaled = r*r*(b-(g-1))**2/((r*r+1)*(g*g*r*r+(1+b)**2))
    assert abs(point-unscaled) < 2e-8
    print(f"fixed K=2pi/3,q=pi/6,h=1: P tends to {unscaled:.12g}")

    # At K=pi/2, q=theta and h=-1, the even phase is resonant: b=1+O(theta^2).
    resonant, _ = scattering(theta, np.pi/2, theta, -1)
    assert abs(resonant-1) < 5e-8
    print("fixed K=pi/2,q=theta,h=-1: P tends to 1")

    # χ=π, K=theta, q=theta² is not uniform as q/theta tends to zero.
    p, _ = scattering(theta, theta, theta**2, 0)
    assert abs(p-25/41) < 3e-8
    print(f"threshold approach K=theta,q=theta^2,h=0: P tends to {25/41:.12g}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check()
