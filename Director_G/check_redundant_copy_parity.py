"""Independent integer gate propagation for Z6-05 at Git 27ea64b3.

Bit 0 is S, bits 1..k are the copies, and the top bit is the auxiliary.
Compare the signed and counting numerators for every possible terminal vertex.
"""
from collections import defaultdict
from itertools import combinations, product
from random import Random


def gate(state, bit, convention, *, count):
    out = defaultdict(int)
    for x, weight in state.items():
        low = x & ~bit
        old = int(bool(x & bit))
        for new in (0, 1):
            sign = -1 if not count and (old, new) == convention else 1
            out[low | (bit * new)] += sign * weight
    return out


def propagate(k, acted, start, signs, *, count):
    phases = iter(signs)
    copies = (2**k - 1) << 1
    state = gate({start: 1}, 1, next(phases), count=count)
    state = gate(state, 1 << (k + 1), next(phases), count=count)
    state = {x ^ (copies if x & 1 else 0): v for x, v in state.items()}
    for i in range(k):
        if acted & (1 << i):
            state = gate(state, 1 << (i + 1), next(phases), count=count)
    return gate(state, 1, next(phases), count=count)


def check(k, acted, start, signs):
    signed = propagate(k, acted, start, signs, count=False)
    counts = propagate(k, acted, start, signs, count=True)
    parity_shift = (1 - signs[0][0]) ^ (1 - signs[-1][1])
    for _, new in signs[2:-1]:
        parity_shift ^= 1 - new
    full = (1 << k) - 1
    untouched = full ^ acted
    for y in range(1 << (k + 2)):
        changed = ((y ^ start) >> 1) & untouched
        admissible = changed in (0, untouched)
        parity_matches = (((y ^ start) & 1) ^ parity_shift) == (((y >> 1) & full).bit_count() % 2)
        if untouched:
            expected_count = expected_square = int(admissible)
        else:
            expected_count = 2
            expected_square = 4 * int(parity_matches)
        assert counts.get(y, 0) == expected_count, (k, acted, start, y)
        assert signed.get(y, 0) ** 2 == expected_square, (k, acted, start, y)

    return parity_shift


if __name__ == "__main__":
    tests = 0
    for k in range(1, 8):
        states = 1 << (k + 2)
        starts = range(states) if k <= 4 else [0, 1, states // 3, states - 1]
        for acted, start in product(range(1 << k), starts):
            check(k, acted, start, [(1, 1)] * (3 + acted.bit_count()))
            tests += 1
    print(f"{tests} complete end laws checked, both count and square, k=1..7")

    # Preserve the challenger's traversal and draw order for the original P9 tally.
    conventions = [(1, 1), (0, 1), (1, 0), (0, 0)]
    rng = Random(20261211)
    tally = defaultdict(lambda: [0, 0])
    for k in range(1, 5):
        for size in range(k + 1):
            for erased in combinations(range(k), size):
                acted = sum(1 << i for i in erased)
                for start in range(1 << (k + 2)):
                    length = 3 + size
                    uniform = [[c] * length for c in conventions]
                    mixes = [[rng.choice(conventions) for _ in range(length)] for _ in range(3)]
                    for j, signs in enumerate(uniform + mixes):
                        shift = check(k, acted, start, signs)
                        if size == k:
                            group = "text" if j == 0 else ("other uniform" if j < 4 else "per-phase draws")
                            tally[group][shift] += 1
    assert dict(tally) == {"text": [120, 0], "other uniform": [120, 240],
                           "per-phase draws": [171, 189]}
    print("Parity unchanged / flipped:", dict(tally))
