"""Finite memory and dependence costs for classical sign-parity and coordinate reads."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, isclose

signs = (1, -1)


def entropy(p):
    return -sum(float(w)*log2(float(w)) for w in p if w)


def masked_pair(s, t, error):
    """One A bit and two B bits. Only zA and zB are visible to a coordinate read."""
    table = Counter()
    for mask, z_b in product(signs, repeat=2):
        for flip, probability in ((1, 1-error), (-1, error)):
            table[(s*mask, (z_b, t*mask*flip))] += probability / 4
    return table


def marginals(table):
    left, right = Counter(), Counter()
    for (a, b), w in table.items():
        left[a] += w
        right[b] += w
    return left, right


def check_dependence(error):
    unconditional = Counter()
    for s, t in product(signs, repeat=2):
        table = masked_pair(s, t, error)
        left, right = marginals(table)
        assert set(left.values()) == {F(1, 2)} and set(right.values()) == {F(1, 4)}
        recovery = sum(w for (a, (_, tag)), w in table.items() if a*tag == s*t)
        assert recovery == 1-error
        gap = sum(abs(w - left[a]*right[b]) for (a, b), w in table.items()) / 2
        assert gap == F(1, 2)-error
        info = entropy(left.values()) + entropy(right.values()) - entropy(table.values())
        assert isclose(info, 1-entropy([error, 1-error]), abs_tol=1e-14)
        observed = Counter()
        for (z_a, (z_b, tag)), w in table.items():
            observed[z_a, z_b] += w
            unconditional[z_a, (z_b, tag)] += w/4
        assert set(observed.values()) == {F(1, 4)}
    assert set(unconditional.values()) == {F(1, 8)}


def product_source(s, size):
    # A size-three carrier stores the label only in the first visible coordinate cell.
    return {(z, s if j < size-2 else 0): F(1, 2) for j, z in enumerate(signs)}


def check_product_sources():
    for ka, kb in product((2, 3, 4), repeat=2):
        parity = {1: Counter(), -1: Counter()}
        for s, t in product(signs, repeat=2):
            for a, p in product_source(s, ka).items():
                for b, q in product_source(t, kb).items():
                    parity[s*t][a, b] += p*q/2
        states = parity[1].keys() | parity[-1].keys()
        tv = sum(abs(parity[1][l]-parity[-1][l]) for l in states) / 2
        assert tv == F(ka-2, 2)*F(kb-2, 2)
        assert len(states) == ka*kb


def check_joint_memory():
    # Split selected visible cells by the relative bit. Others have a single latent state.
    for extras in range(5):
        mass = defaultdict(Counter)
        for relative in signs:
            for j in range(4):
                mass[(j, relative if j < extras else 0)][relative] += F(1, 8)
        assert len(mass) == 4+extras
        optimal_success = sum(max(p.values()) for p in mass.values())
        assert optimal_success == F(4+extras, 8)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for numerator in range(9):
        check_dependence(F(numerator, 16))
    check_product_sources()
    check_joint_memory()
    print("Classical exact-read minima: eight joint states, or four states in each independent wing.")
    print("Masked source saturates TV and information bounds at nine error levels.")
