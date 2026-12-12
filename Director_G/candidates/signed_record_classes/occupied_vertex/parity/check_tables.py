"""Exact adverse controls for the two-bit occupied-coordinate review."""
from fractions import Fraction as F
from itertools import combinations


def quartic(p):
    return p**2 / (p**2 + (1 - p)**2)


def bounds(a, b):
    return max(0, a + b - 1), a * b, min(a, b)


def quartic_table(table):
    """Map the allowed joint interval linearly on each side of independence."""
    _, p01, p10, p11 = table
    a, b = p10 + p11, p01 + p11
    aa, bb = quartic(a), quartic(b)
    lo, mid, hi = bounds(a, b)
    new_lo, new_mid, new_hi = bounds(aa, bb)
    if p11 == mid:
        joint = new_mid
    elif p11 < mid:
        joint = new_lo + (p11 - lo) * (new_mid - new_lo) / (mid - lo)
    else:
        joint = new_mid + (p11 - mid) * (new_hi - new_mid) / (hi - mid)
    return 1 - aa - bb + joint, bb - joint, aa - joint, joint


def correlation_rival(table):
    p00, p01, p10, p11 = table
    det = p00 * p11 - p01 * p10
    offset = min(table) * ((det > 0) - (det < 0)) / 2
    return p00 + offset, p01 - offset, p10 - offset, p11 + offset


def marginal(t):
    return t[2] + t[3], t[1] + t[3]


def test_tables():
    row_flip = (2, 3, 0, 1)
    col_flip = (1, 0, 3, 2)
    cnot = (0, 1, 3, 2)
    reverse_cnot = (0, 3, 2, 1)

    def permute(table, gate):
        return tuple(table[k] for k in gate)

    group = {(0, 1, 2, 3)}
    while True:
        extended = group | {permute(p, g) for p in group
                            for g in (row_flip, col_flip, cnot, reverse_cnot)}
        if extended == group:
            break
        group = extended
    assert len(group) == 24
    assert len({tuple(sorted(p[:2])) for p in group}) == 6

    checked = 0
    for n in range(1, 15):
        for i, j, k in combinations(range(n + 3), 3):
            t = tuple(F(v, n) for v in (i, j-i-1, k-j-1, n+2-k))
            for rule in (quartic_table, correlation_rival):
                w = rule(t)
                assert min(w) >= 0 and sum(w) == 1
                assert all((v == 0) == (u == 0) for v, u in zip(t, w))
                assert all(permute(w, g) == rule(permute(t, g)) for g in (row_flip, col_flip))
                expected = tuple(quartic(a) for a in marginal(t)) if rule is quartic_table else marginal(t)
                assert marginal(w) == expected
                if t[0] * t[3] == t[1] * t[2]:
                    assert w[0] * w[3] == w[1] * w[2]
            checked += 1

    sparse = F(1, 2), F(1, 4), F(1, 4), F(0)
    moved = permute(quartic_table(sparse), cnot)
    assigned = quartic_table(permute(sparse, cnot))
    assert marginal(moved)[1] == F(1, 5) and marginal(assigned)[1] == F(1, 2)
    product = F(3, 8), F(1, 8), F(3, 8), F(1, 8)
    moved = permute(correlation_rival(product), cnot)
    assigned = correlation_rival(permute(product, cnot))
    assert moved[0] + moved[3] == F(3, 4) and assigned[0] + assigned[3] == F(7, 8)
    print(f"{checked} rational tables, 24 physical permutations, six pair events.")
    print("Quartic rival: parity 1/5 versus 1/2. Correlation rival: equality 3/4 versus 7/8.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test_tables()
