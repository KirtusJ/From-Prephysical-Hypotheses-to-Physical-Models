"""Optimal average occupancy of one port over a finite observation window."""
import numpy as np


def port_orbit(fraction, steps):
    # Each physical port state U^t h lies strictly inside the simulation box.
    size = 2 * steps + 3
    center = size // 2
    x = np.arange(size)[:, None] - center
    phi = 2 * np.pi * fraction
    phases = (1, np.exp(1j * phi * x), np.exp(-1j * phi * (x - 0.5)))
    state = np.zeros((size, size, 3), dtype=complex)
    state[center, center, 0] = 1
    moments, short = [], []
    for t in range(steps):
        moments.append(state[center, center, 0])
        if t < 8:
            short.append(state.flatten())
        scattered = (2 / 3) * state.sum(axis=2, keepdims=True) - state
        for j, move in enumerate(((1, 0), (0, 1), (-1, -1))):
            state[:, :, j] = np.roll(scattered[:, :, j] * phases[j], move, axis=(0, 1))
    assert abs(np.linalg.norm(state) - 1) < 1e-11
    return np.array(moments), np.array(short)


def gram(moments):
    delta = np.arange(len(moments))[None, :] - np.arange(len(moments))[:, None]
    values = moments[abs(delta)]
    return np.where(delta >= 0, values, values.conj())


if __name__ == "__main__":
    for fraction in (0, 0.5, (np.sqrt(5) - 1) / 2):
        moments, short = port_orbit(fraction, 48)
        np.testing.assert_allclose(gram(moments[:8]), short.conj() @ short.T, atol=1e-13)
        for n in (6, 12, 24, 48):
            optimal = np.linalg.eigvalsh(gram(moments[:n]))[-1] / n
            origin = np.mean(abs(moments[:n])**2)
            assert 0 < origin <= optimal + 1e-12 <= 1 + 1e-12
            print(f"{fraction:.9f} {n:2}  prepared={origin:.8f}  optimal={optimal:.8f}")
