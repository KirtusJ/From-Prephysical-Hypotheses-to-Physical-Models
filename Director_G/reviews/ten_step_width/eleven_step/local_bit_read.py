"""Single-site Bell witness on the high record bit for the W5 eleven-tick walk."""
import numpy as np

from character_seed import histories


def amplitudes_from_paths():
    a = np.zeros((2, 256), dtype=np.int64)
    for rail in (-1, 1):
        for _, tag, sign in histories()[-7, rail]:
            a[(rail + 1) // 2, tag] += sign
    return a


def amplitudes_from_ticks():
    state = {(0, 1, 0): 1}
    for tick in range(1, 12):
        nxt = {}
        for (x, rail, tag), a in state.items():
            for out in (-1, 1):
                dest = x + out
                j = (dest + tick) // 2
                if tick == 3:
                    write = int(j in (1, 2))
                elif tick in (1, 2):
                    write = tick * (j % 2)
                elif tick <= 9:
                    write = (1 << (tick - 2)) * (j % 2)
                else:
                    write = 0
                key = dest, out, tag ^ write
                nxt[key] = nxt.get(key, 0) + (-a if rail == out == -1 else a)
        state = nxt
    return np.array([[state.get((-7, rail, r), 0) for r in range(256)] for rail in (-1, 1)])


def score(rho):
    xx = 2 * (rho[0, 3] + rho[1, 2])
    yy = 2 * (rho[1, 2] - rho[0, 3])
    zz = rho[0, 0] + rho[3, 3] - rho[1, 1] - rho[2, 2]
    return rho.trace(), xx, yy, zz, -xx + yy + zz - rho.trace()


if __name__ == "__main__":
    a = amplitudes_from_paths()
    assert np.array_equal(a, amplitudes_from_ticks())
    grouped = a.reshape(4, 128)
    rho = grouped @ grouped.T
    assert tuple(score(rho)) == (55, -16, 12, 35, 8)
    # Character-basis dephasing of the initial |0> is uniform over all input tags.
    # XOR translations commute with the run and each traced lower bit disappears.
    swap = [1, 0, 3, 2]
    classical_twice = rho + rho[np.ix_(swap, swap)]
    assert tuple(score(classical_twice)) == (110, -32, 0, 0, -78)
    assert rho[1, 1]*rho[2, 2] - rho[0, 3]**2 == -40
    print("Coherent and character-dephased score numerators at scale 2048: +8 and -39.")
    print(rho)
