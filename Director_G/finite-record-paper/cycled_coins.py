"""Exact finite-time source check for the Hadamard multicoin walk, Eq. III.2."""
from collections import Counter
from math import comb


def check(m):
    # 0 = R, 1 = L in each coin. Amplitudes carry a common factor 2^(-t/2).
    state = {(0, 0): 1}
    for t in range(1, m+3):
        bit = 1 << ((t-1) % m)
        updated = Counter()
        for (x, coins), amp in state.items():
            updated[x+1, coins & ~bit] += amp
            updated[x-1, coins | bit] += -amp if coins & bit else amp
        state = updated
        position = Counter()
        for (x, _), amp in state.items():
            position[x] += amp*amp
        expected = {2*k-t: comb(t,k) for k in range(t+1)}
        assert sum(position.values()) == 1 << t
        if t <= m+1:
            assert dict(position) == expected
        else:
            assert position[t-2]-expected[t-2] == 2
    return m, t, t-2, position[t-2], expected[t-2], 1<<t


if __name__ == "__main__":
    print("coins first_deviation site quantum_numerator classical_numerator denominator")
    for count in range(1,13):
        print(*check(count))

def quarter_turn_control(m):
    """A single phase on departures from +1, at the first recycled collision."""
    state = {(0, 0): (1, 0)}
    for tick in range(m+2):
        bit = 1 << (tick % m)
        updated = {}
        for (x, coins), (real, imag) in state.items():
            if x == 1:
                real, imag = imag, -real
            for direction in (1, -1):
                key = (x+direction, coins & ~bit if direction == 1 else coins | bit)
                sign = -1 if direction == -1 and coins & bit else 1
                a, b = updated.get(key, (0, 0))
                updated[key] = a + sign*real, b + sign*imag
        state = updated
    position = Counter()
    for (x, _), (real, imag) in state.items():
        position[x] += real*real + imag*imag
    t = m+2
    assert position == {2*k-t: comb(t,k) for k in range(t+1)}


if __name__ == "__main__":
    for count in range(1,13):
        quarter_turn_control(count)
    print("Single-site quarter-turn restores the binomial law at M+2 for M=1..12.")
