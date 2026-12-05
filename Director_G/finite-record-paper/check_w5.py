"""Exact signed path enumeration and an independent joint-state recurrence."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction
from math import cos, pi, sqrt
from cmath import exp


def transition(x, old, tag, rail, step):
    destination = x + rail
    write = rail == -1 and (step in (1, 2) or (step == 3 and destination != -1))
    return destination, rail, tag ^ ((1 << (step - 1)) if write else 0)


def check(right, left):
    # The first split has amplitudes right,left divided by their Euclidean norm.
    # The remaining four balanced steps supply amplitude denominator 4.
    paths = defaultdict(list)
    for word in product((1, -1), repeat=5):
        state = (0, 1, 0)
        weight = right if word[0] == 1 else left
        for step, rail in enumerate(word, 1):
            if state[1] == rail == -1:
                weight = -weight
            state = transition(*state, rail, step)
        paths[state].append(weight)

    amplitudes = {(1, 1, 0): right, (-1, -1, 1): left}
    for step in range(2, 6):
        updated = Counter()
        for (x, old, tag), value in amplitudes.items():
            for rail in (1, -1):
                updated[transition(x, old, tag, rail, step)] += -value if old == rail == -1 else value
        amplitudes = updated
    assert dict(amplitudes) == {state: sum(values) for state, values in paths.items()}
    norm = 16 * (right**2 + left**2)
    assert sum(v*v for v in amplitudes.values()) == norm
    delta = Counter()
    assert len(paths) == 28
    for state, values in sorted(paths.items()):
        diff = Fraction(sum(values)**2 - sum(v*v for v in values), norm)
        delta[state[:2]] += diff
        if diff:
            print("joint", state, str(diff))
    print("vertex", {k:str(v) for k,v in delta.items() if v})
    shift = Fraction(2 * (left**2 - right**2), norm)
    expected = {(1, 1): shift, (-1, -1): -shift}
    assert all(value == expected.get(vertex, 0) for vertex, value in delta.items())


def phase_control(p, angle):
    # Propagate joint amplitudes and stochastic weights separately. V(+1)=angle.
    start = {(1, 1, 0): (sqrt(p), p), (-1, -1, 1): (sqrt(1-p), 1-p)}
    for step in range(2, 6):
        following = {}
        for (x, previous, mask), (amp, weight) in start.items():
            phase = exp(-1j * angle) if x == 1 else 1
            for direction in (-1, 1):
                y = x + direction
                bit = 2 if step == 2 else 4 if step == 3 and y != -1 else 0
                key = y, direction, mask ^ (bit if direction < 0 else 0)
                a, w = following.get(key, (0j, 0))
                sign = -1 if direction == previous == -1 else 1
                following[key] = a + amp * phase * sign / sqrt(2), w + weight / 2
        start = following
    scale = cos(angle) / 8
    expected = {(1, 1, 1): (1-p)*scale, (1, 1, 2): -p*scale,
                (-1, -1, 1): -(1-p)*scale, (-1, -1, 2): p*scale}
    for key, (amp, weight) in start.items():
        assert abs(abs(amp)**2 - weight - expected.get(key, 0)) < 1e-13


if __name__ == "__main__":
    for split in [(1, 1), (3, 4), (4, 3)]:
        print("split", split)
        check(*split)
    for p in (0, 0.19, 0.36, 0.5, 0.64, 1):
        for angle in (0, pi/7, pi/2, pi, -2.1):
            phase_control(p, angle)
    print("30 phase/preparation controls passed")
