"""Certify a common phase panel for the eleven-tick balanced walk."""
from collections import defaultdict
from hashlib import sha256
from itertools import accumulate, product

import numpy as np

ORDER = 11
DIRECTIONS = 325


def frequencies():
    occupations = defaultdict(set)
    for rails in product((-1, 1), repeat=11):
        sites = (0, *accumulate(rails))
        occupations[sites[-1], rails[-1]].add(sum(11 ** (x + 10) for x in sites[:-1]))
    for endpoint, values in sorted(occupations.items()):
        keys = sorted({abs(a - b) for a in values for b in values})
        digits = []
        for key in keys:
            row = []
            for _ in range(21):
                digit = (key + 5) % 11 - 5
                row.append(digit)
                key = (key - digit) // 11
            if key:
                raise ArithmeticError("Frequency outside site range")
            digits.append(row)
        yield endpoint, np.array(digits, dtype=np.int64)


def direction(index):
    digest = sha256(f"B5 panel {index}".encode("ascii")).digest()
    return np.array([x % ORDER for x in digest[:21]], dtype=np.int64)


def rank_check(vectors):
    basis = {}
    for i in range(DIRECTIONS):
        raw = (vectors @ direction(i)) % ORDER
        folded = np.minimum(raw, ORDER - raw)
        for residue in range(ORDER // 2 + 1):
            packed = np.packbits(folded == residue, bitorder="little")
            row = int.from_bytes(packed.tobytes(), "little")
            while row:
                pivot = row.bit_length() - 1
                if pivot not in basis:
                    basis[pivot] = row
                    break
                row ^= basis[pivot]
        if len(basis) == len(vectors):
            return i + 1
    raise ArithmeticError(f"Rank {len(basis)} of {len(vectors)}")


if __name__ == "__main__":
    used = []
    for endpoint, vectors in frequencies():
        count = rank_check(vectors)
        used.append(count)
        print(endpoint, len(vectors), count)
    print("Common directions required:", max(used))
