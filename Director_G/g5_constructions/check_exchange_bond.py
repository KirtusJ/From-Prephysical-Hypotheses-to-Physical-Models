"""Exact signed paths on two address bits and one eight-point gain sheet."""

from collections import defaultdict
from fractions import Fraction


def matching(paths, bit):
    # H diag(1,T^-1) H. The two Hadamard denominators give 2.
    advanced = defaultdict(int)
    for (address, sheet), weight in paths.items():
        for difference in (0, 1):
            for flip in (0, 1):
                sign = -1 if difference and flip else 1
                key = address ^ (flip << bit), (sheet - difference) % 8
                advanced[key] += sign * weight
    return advanced


def occupation(paths, pulses, input_norm_squared):
    # Evaluate |sum_s w_s z^s|^2 at primitive z^8=1 using z^4=-1.
    cells = [[0] * 4 for _ in range(3)]
    for address in range(4):
        cell = cells[address.bit_count()]
        for s in range(8):
            for t in range(8):
                degree = (s - t) % 8
                sign = 1 if degree < 4 else -1
                cell[degree % 4] += sign * paths[address, s] * paths[address, t]
    denominator = input_norm_squared * 16**pulses
    if any(any(cell[1:]) for cell in cells):
        raise ValueError("Expected rational occupation probabilities")
    result = tuple(Fraction(cell[0], denominator) for cell in cells)
    if sum(result) != 1:
        raise ValueError("Lost probability")
    return result


def verify():
    # Compare both local increments to the common increment on every W basis
    # vector, dropping the common 1/sqrt(8) normalization.
    for total in range(8):
        orbit = {(r, (total - r) % 8) for r in range(8)}
        target = {(r, (total + 1 - r) % 8) for r in range(8)}
        if ({((r + 1) % 8, s) for r, s in orbit} != target
                or {(r, (s + 1) % 8) for r, s in orbit} != target):
            raise ValueError("Local increment left the encoded sheet")
    for label, partner, expected in (
        ("symmetric", 1, [(2, 4, 2), (4, 0, 4)]),
        ("ordered", 0, [(1, 6, 1), (2, 4, 2)]),
        ("antisymmetric", -1, [(0, 8, 0), (0, 8, 0)]),
    ):
        paths = {(1, 0): 1, (2, 0): partner}
        for pulses, eighths in enumerate(expected, 1):
            paths = matching(matching(paths, 0), 1)
            cells = occupation(paths, pulses, 1 + partner**2)
            if cells != tuple(Fraction(k, 8) for k in eighths):
                raise ValueError((label, pulses, cells))
            witness = cells[1] - Fraction(2, 3) * cells[0]
            print(label, pulses, *(str(p) for p in cells), "V", witness)

    # Source H, controlled T^4, H. Measure the flag after two flight pulses.
    # The joint norm denominator includes source success and failure.
    for flag, relative_sign, expected in (
        ("odd", -1, (1, 0, 1)), ("even", 1, (0, 2, 0))
    ):
        paths = {(a, s): w for a in (1, 2)
                 for s, w in ((0, 1), (4, relative_sign))}
        for _ in range(2):
            paths = matching(matching(paths, 0), 1)
        counts = [0, 0, 0]
        for (a, _), weight in paths.items():
            counts[a.bit_count()] += weight**2
        joint = tuple(Fraction(c, 2 * 4 * 16**2) for c in counts)
        if joint != tuple(Fraction(k, 4) for k in expected):
            raise ValueError((flag, joint))
        print(flag, "all launches", *(str(p) for p in joint))


if __name__ == "__main__":
    verify()
