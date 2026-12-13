"""Transverse TRIM tests from the two-rail scatterers. Run with Python and NumPy."""

from math import cos, log, pi, sin, sqrt, tan

import numpy as np


def t(angle):
    return tan(pi / 4 + angle / 2)


def angles(phi_b, phi, theta, n):
    offset = n * (pi + 2 * phi_b) + phi
    return theta - offset, -theta - offset


def rotate(first, second, angle):
    return np.cos(angle) * first - np.sin(angle) * second, np.sin(angle) * first + np.cos(angle) * second


def apply(state, alpha, phi):
    # State shape (s, rail, batch). The two spectator spin values have identical walks.
    first, second = rotate(state[:, 0], state[:, 1], alpha[:, None])
    first, second = rotate(np.roll(first, 1, axis=0), second, phi)
    return np.stack([first, np.roll(second, -1, axis=0)], axis=1)


def gaps(length, phi_b, phi, theta, n, uniform=False):
    alpha_plus, alpha_minus = angles(phi_b, phi, theta, n)
    alpha = np.full(length, alpha_plus)
    if not uniform:
        alpha[length // 2:] = alpha_minus
    basis = np.eye(2 * length).reshape(length, 2, 2 * length)
    matrix = apply(basis, alpha, phi).reshape(2 * length, 2 * length)
    np.testing.assert_allclose(matrix.T @ matrix, np.eye(2 * length), atol=3e-15)
    energies = abs(np.angle(np.linalg.eigvals(matrix)))
    return np.min(energies), pi - np.max(energies)


def interface_profile(phi_b, phi, theta, n, eta, sigma, right_positive):
    # Place the interface between -1 and 0. Join far ends only to evaluate a residual.
    sites = np.arange(-100, 100)
    alpha_plus, alpha_minus = angles(phi_b, phi, theta, n)
    left, right = (alpha_minus, alpha_plus) if right_positive else (alpha_plus, alpha_minus)
    alpha = np.where(sites < 0, left, right)
    def multiplier(angle):
        if eta == 1:
            return (t(angle) * t(phi)) ** (-sigma)
        return -(t(angle) / t(phi)) ** sigma
    bond = np.zeros(len(sites))
    if abs(cos(right)) < 1e-12:
        assert eta * sigma * sin(right) > .9999 and abs(multiplier(left)) > 1
        bond[sites < 0] = multiplier(left) ** (sites[sites < 0] + 1)
    else:
        assert abs(cos(left)) < 1e-12 and eta * sigma * sin(left) < -.9999
        assert abs(multiplier(right)) < 1
        bond[sites >= -1] = multiplier(right) ** (sites[sites >= -1] + 1)
    state = np.stack([t(phi) ** (-sigma) * np.roll(bond, 1), sigma * bond], axis=1) / eta
    state /= np.linalg.norm(state)
    residual = np.linalg.norm(apply(state[:, :, None], alpha, phi)[:, :, 0] - eta * state)
    assert residual < 1e-13
    return sites, state


def near_zero_residual(energy, m, phi, alpha):
    # Divide the hard-wall secular equation by its growing exponential.
    u, a, f = cos(energy), sin(alpha), sin(phi)
    c, ca = cos(phi), cos(alpha)
    d = (u + a * f) / (c * ca)
    big = d + sqrt(d * d - 1)
    small = 1 / big
    g0 = 2 * (u + f) / c
    g1 = 2 * (2 * u*u - 1 + 2 * f*u + f*f + a * (1 + f*f + 2 * f*u)) / (ca * c*c)
    growing = (g1 - small * g0) / (big - small)
    return growing + (g0 - growing) * small ** (2*m)


def asymptotic(phi, theta):
    alpha = -theta - phi
    a, f, c, ca = sin(alpha), sin(phi), cos(phi), cos(alpha)
    r = t(phi) * t(alpha)
    big = 1 / r
    mu_prime = -2 * r / (ca * c * (big - r))
    g0 = 2 * (1 + f) / c
    g1_prime = 2 * (4 + 2*f + 2*a*f) / (ca * c*c)
    growing_prime = (g1_prime - mu_prime * g0 - r * 2 / c) / (big - r)
    return r, sqrt(2 * g0 / growing_prime)


def main():
    phi, theta = -5*pi/12, pi/12
    for n in range(4):
        zero, edge = gaps(24, phi, phi, theta, n)
        print(f"mu24 n={n} L=24 min0={zero:.10f} minPi={edge:.10f}")
    r, prefactor = asymptotic(phi, theta)
    print(f"mu24 r={r:.12f} xi_amplitude={-1/log(r):.10f} ratio_Lplus4={r**-2:.10f} prefactor={prefactor:.10f}")
    for length in [8, 12, 16, 20, 24, 32]:
        zero = gaps(length, phi, phi, theta, 0)[0]
        assert abs(near_zero_residual(zero, length // 2, phi, -theta-phi)) < 1e-12
        print(f"L={length} min0={zero:.12g} min0/r^(L/2)={zero/r**(length//2):.10f}")
    for right_positive, sigma in [(True, 1), (False, -1)]:
        sites, state = interface_profile(phi, phi, theta, 0, 1, sigma, right_positive)
        if right_positive:
            for low, high in [(-2, 1), (-4, 4)]:
                weight = np.sum(state[(sites >= low) & (sites <= high)] ** 2)
                print(f"isolated wall weight [{low},{high}]={weight:.12f}")
        # Convert the post-frame state to original coordinates and compare chirality.
        # In this rail basis physical tau_x=-X and tau_y=Z.
        mass = np.where((sites >= 0) == right_positive, theta, -theta)
        a, b = rotate(state[:, 0], state[:, 1], mass)
        vx = cos(phi) * (cos(phi) * np.sum(-2*a*b) + sin(phi) * np.sum(a*a-b*b))
        np.testing.assert_allclose(vx, -sigma/4, atol=1e-13)
        print(f"right_positive={right_positive} projected signed Weyl speed={vx:.12f}")
    uniform = [gaps(24, phi, phi, theta, n, uniform=True) for n in range(4)]
    np.testing.assert_allclose(np.min(uniform), pi/12, atol=1e-13)
    print(f"uniform mass minimum among TRIMs={np.min(uniform):.10f}")
    no_wilson = [gaps(16, 0, phi, theta, n) for n in range(4)]
    for n, gap in enumerate(no_wilson):
        assert gap[n % 2] < 1e-3 and gap[n % 2] > 1e-4
        np.testing.assert_allclose(gap[n % 2], no_wilson[0][0], atol=1e-13)
    print("brane phi_b=0: zero for n even, pi for n odd, each finite min=", no_wilson[0][0])
    phi16, theta16 = -3*pi/8, pi/8
    for n in range(4):
        print("mu16 n=", n, "L=24", gaps(24, phi16, phi16, theta16, n))
    for right_positive, sigma in [(True, 1), (False, -1)]:
        interface_profile(phi16, phi16, theta16, 0, 1, sigma, right_positive)
        interface_profile(phi16, phi16, theta16, 3, -1, -sigma, right_positive)
    for length in [8, 12, 16, 20, 24]:
        zero = gaps(length, phi16, phi16, theta16, 0)[0]
        edge = gaps(length, phi16, phi16, theta16, 3)[1]
        np.testing.assert_allclose(zero, edge, atol=1e-13)
    print("PASS: both walls and both controls, literal rail gap, singular wall and secular checks")


if __name__ == "__main__":
    main()
