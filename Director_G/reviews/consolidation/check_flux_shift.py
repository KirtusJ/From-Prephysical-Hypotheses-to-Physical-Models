"""Check a localized triangular walk at two fluxes separated by 2*pi."""
import numpy as np

STEPS = ((1, 0), (0, 1), (-1, -1))
rng = np.random.default_rng(321)
coin, _ = np.linalg.qr(rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)))
initial = {(0, 0): np.eye(6, dtype=complex)[0], (1, 0): np.eye(6, dtype=complex)[4]}
initial = {pos: amp / np.sqrt(2) for pos, amp in initial.items()}


def gauge(state):
    return {pos: (-1) ** sum(pos) * amp for pos, amp in state.items()}


def tick(state, flux):
    result = {}
    for (x, y), amp in state.items():
        outgoing = (coin @ amp).reshape(3, 2)
        for rail, (h, k) in enumerate(STEPS):
            dest = (x + h, y + k)
            dest_amp = result.setdefault(dest, np.zeros(6, dtype=complex))
            phase = np.exp(1j * flux * (x + h / 2) * k)
            dest_amp[2*rail:2*rail+2] += phase * outgoing[rail]
    return result


first, shifted, wrong = initial, gauge(initial), initial
for t in range(1, 10):
    first = tick(first, 0.713)
    shifted = tick(shifted, 0.713 + 2*np.pi)
    wrong = tick(wrong, 0.713 + 2*np.pi)
    target = gauge(first)
    error = np.sqrt(sum(np.linalg.norm(shifted[p] - (-1)**t * target[p])**2 for p in target))
    assert error < 1e-12
bad = np.sqrt(sum(np.linalg.norm(wrong[p] - (-1)**t * target[p])**2 for p in target))
assert bad > 1
print(f"Tick {t}: transformed-state residual {error:.3g}, omitted input gauge {bad:.6g}")
