"""Exact site/fragment PPT tests and the two-bit Pauli decoder."""
from itertools import combinations

import numpy as np
from sympy import Matrix

from character_seed import histories
from seed_panel import weights


def state(encoded, setting=None):
    blocks = np.zeros((12, 2, 256), dtype=np.int64)
    for (x, rail), paths in histories().items():
        for visits, r, sign in paths:
            if setting is not None:
                exponent = sum(int(w)*(visits//23**j % 23) for j, w in enumerate(weights(setting)))
                sign *= (-1)**(exponent % 2)
            if encoded:
                r ^= ((r >> 7) & 1) << 2
            blocks[(x + 11)//2, (rail + 1)//2, r] += sign
    return blocks


def partial_transpose(site, b):
    low = [r for r in range(256) if not r & (1 << b)]
    tags = np.stack([low, np.array(low) ^ (1 << b)])
    a = site[:, tags].reshape(4, 128)
    gram = a @ a.T
    return Matrix(gram.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4).tolist())


def minors(pt):
    for size in range(1, 5):
        for ix in combinations(range(4), size):
            yield pt.extract(ix, ix).det()


def run():
    for encoded in (False, True):
        blocks = state(encoded)
        negative = {(2*i-11, b) for i, site in enumerate(blocks) for b in range(8)
                    if min(minors(partial_transpose(site, b))) < 0}
        expected = set() if encoded else {(x, 7) for x in (-9, -7, -5, 5, 7, 9)}
        assert negative == expected
    # Evaluate the conjugated Pauli products directly in the encoded basis.
    site = blocks[2]  # x = -7
    xx = yy = zz = 0
    for rail in range(2):
        for r in range(256):
            sign = (-1)**(rail + (r >> 7))
            cross = site[rail, r] * site[1-rail, r ^ 132]
            xx += cross
            yy -= sign * cross
            zz += sign * site[rail, r]**2
    assert (xx, yy, zz, np.sum(site**2)) == (-16, 12, 35, 55)
    pt = partial_transpose(state(True, 0)[9], 7)  # x = +7
    assert pt[:3, :3].det() == -49
    print("Zero field, 96 local cuts: six entangled before CNOT, zero after.")
    print("Encoded two-bit score +8/2048. First binary field, single-bit minor -49/2048^3.")


if __name__ == "__main__":
    run()
