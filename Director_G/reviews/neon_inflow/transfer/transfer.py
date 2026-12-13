"""Independent two-rail checks for Neon's mu12 wall; requires NumPy."""

from math import acos, asin, cos, log, pi, sin, sqrt, tan

import numpy as np


PHI = -pi / 3
THETA = pi / 6
T = tan(pi/4 + PHI/2)
KC = 2*acos(sqrt((17 - sqrt(129))/10))
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
J = np.diag([1, -1])


def rot(d):
    return np.array([[cos(d), -sin(d)], [sin(d), cos(d)]])


def brane(k):
    half = cos(k/2)*I + 1j*sin(k/2)*X
    return half @ rot(PHI) @ half @ rot(-PHI)


def scattering(k, phase, theta):
    return np.exp(-1j*phase)*rot(-PHI) @ brane(k) @ rot(theta)


def transfer(m):
    a, b = m[0]
    c, d = m[1]
    return np.array([[a*d-b*c, b], [-c, 1]]) / d


def state_step(states, k, walls):
    """states has a final batch axis, sites first, real y rails second."""
    def onsite(m, data):
        return np.einsum("ij,sjb->sib", m, data)
    st = onsite(rot(-PHI) @ brane(k), states)
    st[:, 0] = np.roll(st[:, 0], 1, axis=0)
    st = onsite(rot(PHI), st)
    st[:, 1] = np.roll(st[:, 1], -1, axis=0)
    return np.einsum("sij,sjb->sib", np.array([rot(d) for d in walls]), st)


def finite_phases(k, length):
    walls = [THETA]*(length//2) + [-THETA]*(length//2)
    basis = np.eye(2*length).reshape(length, 2, -1)
    matrix = state_step(basis, k, walls).reshape(2*length, -1)
    np.testing.assert_allclose(matrix.conj().T @ matrix, np.eye(2*length), atol=1e-13)
    return np.angle(np.linalg.eigvals(matrix))


def spectrum(k):
    x = cos(k/2)**2
    phase = asin(sqrt(3)*sin(k)/4)
    p = [-(1+x)/2, .5-x]
    return phase, [sqrt(max(0, (cos(phase)+d)/(cos(phase)-d)))/T for d in p]


def analytic_transfer_checks():
    for k in [.05, .3, .6, 1., 1.4, 1.5, 2., pi, -.6]:
        phase, slopes = spectrum(k)
        for sigma in [1, -1]:
            vec = np.array([1, sigma])
            for index, mass in enumerate([THETA, -THETA]):
                matrix = transfer(scattering(k, sigma*phase, mass)) @ transfer(rot(PHI))
                image = matrix @ vec
                np.testing.assert_allclose(image, image[0]*vec, atol=5e-13)
                np.testing.assert_allclose(matrix.conj().T @ J @ matrix, J, atol=5e-12)
                np.testing.assert_allclose(abs(image[0]), slopes[index]**sigma, rtol=3e-11)
        assert (slopes[0] < 1 < slopes[1]) == (abs(k) < KC)
    print("Critical |k|", KC)
    for k in [.05, .30, .60, 1., 1.4]:
        phase, (mr, ml) = spectrum(k)
        finite = finite_phases(k, 40)
        nearest = finite[np.argmin(abs(finite-phase))]
        print(f"k={k:.2f} arg lambda={phase:.12f} kappaR={-log(mr):.8f} "
              f"kappaL={log(ml):.8f} nearest_L40_error={abs(nearest-phase):.3g}")


def singular_check():
    r = 2*sqrt(3)-3
    sites = np.arange(-90, 90)
    for sigma in [1, -1]:
        right_positive = sigma == 1
        walls = np.where((sites >= 0) == right_positive, THETA, -THETA)
        x = np.zeros(len(sites))
        if right_positive:
            x[sites < 0] = r**(-sites[sites < 0]-1)
        else:
            x[sites >= -1] = r**(sites[sites >= -1]+1)
        frame = np.stack([T**(-sigma)*np.roll(x, 1), sigma*x], axis=1)
        psi = np.einsum("sij,sj->si", np.array([rot(d) for d in walls]), frame)
        psi /= np.linalg.norm(psi)
        residual = np.linalg.norm(state_step(psi[:, :, None], 0, walls)[:, :, 0] - psi)
        assert residual < 1e-14
        a, b = psi.T
        code_slope = -cos(PHI)*(cos(PHI)*np.sum(-2*a*b) + sin(PHI)*np.sum(a*a-b*b))
        np.testing.assert_allclose(code_slope, sigma*sqrt(3)/4, atol=2e-14)
        print(f"wall sigma={sigma:+d}: zero residual {residual:.3g}, arg-lambda speed {code_slope:+.10f}")
    for length in [12, 20, 40]:
        phases = finite_phases(0, length)
        print(f"L={length} finite origin gap {np.min(abs(phases)):.10g}")


if __name__ == "__main__":
    analytic_transfer_checks()
    singular_check()
