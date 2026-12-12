"""Verify an integer sum-of-squares bound on Renou et al. Eq. E3 for Eq. E1."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
from zipfile import ZipFile


GRAM_CSV_SHA256 = "a6fbbdd2de7818f5c6e5573e185c7b096307626472f97307194da51f76c399a9"
SCALE = 10**6
IDENTITY = ((), ())


def words(settings):
    """Enumerate the empty word, the singletons, and all ordered unequal pairs."""
    return [()] + [(s,) for s in settings] + [
        (s, t) for s in settings for t in settings if s != t
    ]


def cancel(sequence):
    stack = []
    for s in sequence:
        if stack and stack[-1] == s:
            stack.pop()
        else:
            stack.append(s)
    return tuple(stack)


def key(left, right):
    a, c = left
    b, d = right
    x = cancel(a[::-1] + b)
    z = cancel(c[::-1] + d)
    choices = [(x, z), (x[::-1], z[::-1])]
    odd = {s for s in range(3) if x.count(s) % 2}
    if odd in (set(), {0, 1, 2}):
        choices.extend([(x[::-1], z), (x, z[::-1])])
    return min(choices)


def check(archive):
    with ZipFile(archive) as payload:
        raw = payload.read("integer_gram_rows.csv")
    if sha256(raw).hexdigest() != GRAM_CSV_SHA256:
        raise ValueError("Unexpected Gram-factor CSV hash")
    rows = [list(map(int, line.split(b","))) for line in raw.splitlines()]
    # W is a fixed subset of the product words of degrees at most two.
    basis = [
        (a, c) for a, c in product(words(range(3)), words(range(6)))
        if len(a) + len(c) <= 3
        or {c[0] // 2, c[1] // 2} == set(a)
    ]
    if len(basis) != 238 or len(rows) != 88 or any(len(row) != len(basis) for row in rows):
        raise ValueError("Unexpected certificate dimensions")
    columns = list(zip(*rows))
    residual = Counter()
    for i, left in enumerate(basis):
        for j in range(i + 1):
            inner = sum(x * y for x, y in zip(columns[i], columns[j]))
            residual[key(left, basis[j])] += (1 if i == j else 2) * inner

    # Literal E3 scores after absorbing its Bob-dependent signs into Alice's words.
    coefficients = ((1,1,1,1,0,0), (1,-1,0,0,1,1), (0,0,1,-1,1,-1))
    for x in range(3):
        for z in range(6):
            residual[((x,), (z,))] += SCALE**2 * coefficients[x][z]
    constant = residual.pop(IDENTITY)
    remainder = sum(abs(value) for value in residual.values())
    upper = Fraction(constant + remainder, SCALE**2)
    expected = Fraction(7701636679345, 10**12)
    if upper != expected or upper >= 8:
        raise AssertionError(f"Bound failed: {upper}")
    print(f"Gram matrix from {len(rows)} integer rows on {len(basis)} words")
    print(f"Constant numerator {constant}; nonconstant absolute residual {remainder}")
    print(f"Upper bound {upper} = {(constant + remainder) // SCALE**2}.{(constant + remainder) % SCALE**2:012d}")
    return upper


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    check(parser.parse_args().archive)
