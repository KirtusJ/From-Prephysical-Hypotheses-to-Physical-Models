"""Exact 17-field seed tomography for the published eleven-tick W5 register."""
from hashlib import sha256
from itertools import combinations

import numpy as np
from flint import nmod_mat

from character_seed import histories
from check_parity import flux


def weights(index):
    return np.array(list(sha256(f"B5 panel {index}".encode("ascii")).digest()[:21])) % 2


def walsh(values):
    values = values.copy()
    for k in range(8):
        half = 1 << k
        pairs = values.reshape(-1, half * 2)
        a, b = pairs[:, :half].copy(), pairs[:, half:].copy()
        pairs[:, :half], pairs[:, half:] = a + b, a - b
    return values


def path_rows(ends, sites):
    rows = []
    for endpoint in sorted(ends):
        amplitudes = np.zeros(256, dtype=np.int64)
        for visits, tag, sign in ends[endpoint]:
            exponent = sum((visits // 23 ** j % 23) * int(w) for j, w in enumerate(sites))
            amplitudes[tag] += sign if exponent % 2 == 0 else -sign
        rows.append(walsh(amplitudes) ** 2)
    return np.array(rows)


def propagated_rows(ends, sites):
    """Unnormalized real amplitudes, with each seed propagated in its own column."""
    layers = flux(11, [[1], [2, 2], [1, 0, 1]])
    phases = np.array([[(-1) ** ((r & k).bit_count() % 2) for k in range(256)]
                       for r in range(256)])
    state = {(0, 1): np.ones(256, dtype=np.int64)}
    for tick in range(1, 12):
        nxt = {}
        for (site, rail), amplitudes in state.items():
            incoming = amplitudes * (1 - 2 * sites[site + 10])
            for out in (-1, 1):
                key = site + out, out
                nxt[key] = nxt.get(key, 0) + (-incoming if rail == out == -1 else incoming)
        if tick <= len(layers):
            tags = np.bitwise_xor.accumulate([0, *layers[tick - 1]])
            for (site, rail), amplitudes in nxt.items():
                amplitudes *= phases[tags[(site + tick) // 2]]
        state = nxt
    return np.array([state[key] ** 2 for key in sorted(ends)])


def main():
    ends = histories()
    near = [ps for (x, a), ps in ends.items() if abs(x - a) == 8]
    diffs = {r ^ u for paths in near for (_, r, _), (_, u, _) in combinations(paths, 2)}
    assert len(near) == 4 and len(diffs - {0}) == 42
    blocks = []
    for i in range(17):
        sites = weights(i)
        block = path_rows(ends, sites)
        assert np.array_equal(block, propagated_rows(ends, sites))
        assert np.all(block.sum(axis=0) == 2048)
        assert np.array_equal(block.sum(axis=1), [256 * len(ends[k]) for k in sorted(ends)])
        blocks.append(block)
    matrix = np.vstack(blocks)
    for prime in (13, 101):
        rank = nmod_mat(matrix.tolist(), prime).rank()
        assert rank == 256
        print(f"374 by 256 scaled endpoint matrix, rank {rank} modulo {prime}.")
    # Floating point proposes a left inverse. Integer inequalities certify it.
    scale = 2**28
    left = np.rint(scale * np.linalg.pinv(matrix)).astype(np.int64)
    assert int(np.abs(left).max()) < 2**28 and int(matrix.max()) <= 2048
    # Thus every accumulated product fits signed int64, as do row sums below.
    error = scale * np.eye(256, dtype=np.int64) - left @ matrix
    residual = int(np.abs(error).sum(axis=1).max())
    gain = int(np.abs(left).sum(axis=1).max())
    assert (scale - residual) * 12_500_000 >= 2048 * gain * 256
    print("Missing-seed endpoint gap at least 1/12,500,000.")
    print("Four near-edge rows use 42 nonconstant characters. 16-field dimension bound:", 42 + 13*16)


if __name__ == "__main__":
    main()
