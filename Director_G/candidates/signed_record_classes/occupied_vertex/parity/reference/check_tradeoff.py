"""Exact stabilizer certificate for reading two independent, uniform magic signs.

Use Python with SymPy. The first bias v concerns the reported product st.
The second bias u concerns the first input sign s, using the transcript and
any subsequent quantum read. A bias b means success probability (1+b)/2.
The perfect read is the adaptive parity protocol of Ipek, arXiv:2611.21123,
Section 6.1. The enumeration tests all two-qubit stabilizer code projectors.
"""
from collections import Counter
from itertools import combinations, product

import sympy as sp


I = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.diag(1, -1)
ID = sp.eye(4)
D = (X + Y) / sp.sqrt(2)
SIGNS = (1, -1)
HALF = sp.Rational(1, 2)
kron = sp.kronecker_product


def outcome(observable, sign):
    """Projector for a signed outcome of a Hermitian involution."""
    return (sp.eye(observable.rows) + sign * observable) / 2


def stabilizer_projectors():
    """Generate the common eigenspaces of zero, one, or two Pauli generators."""
    single = (I, X, Y, Z)
    paulis = [kron(a, b) for a, b in product(single, repeat=2) if a != I or b != I]
    codes = {sp.ImmutableMatrix(ID)}
    for p in paulis:
        for sign in SIGNS:
            codes.add(sp.ImmutableMatrix(outcome(p, sign)))
    for p, q in combinations(paulis, 2):
        if p * q == q * p:
            for a, b in product(SIGNS, repeat=2):
                codes.add(sp.ImmutableMatrix(outcome(p, a) * outcome(q, b)))
    return codes


def check_bound():
    rank_counts = Counter()
    pairs = Counter()
    parity = kron(X + Y, X + Y) / 2
    # Scale out sqrt(2) from D on the first qubit.
    first = kron(X + Y, I)
    for projector in stabilizer_projectors():
        rank = sp.trace(projector)
        assert projector.H == projector and projector**2 == projector
        v = abs(sp.expand(sp.trace(projector * parity))) / rank
        compressed = (projector * first * projector).applyfunc(sp.expand)
        squared = (compressed**2).applyfunc(sp.expand)
        factor = sp.trace(squared) / rank
        # This identity makes the absolute spectrum constant on the code.
        assert squared == factor * projector
        u2 = factor / 2
        rank_counts[int(rank)] += 1
        pairs[(v, u2)] += 1
    assert rank_counts == {1: 60, 2: 30, 4: 1}
    assert pairs == {
        (0, 0): 24, (0, HALF): 16, (0, 1): 7,
        (HALF, 0): 16, (HALF, HALF): 24, (1, 0): 4,
    }
    for (v, u2), count in sorted(pairs.items()):
        print(f"v={v}, u^2={u2}: {count} projectors")
    print(f"rank counts: {dict(sorted(rank_counts.items()))}")


def check_strategy(name, outputs, v, u):
    """Check normalized probabilities and both margins on every input."""
    assert sum((effect for _, _, effect in outputs), sp.zeros(4)).applyfunc(sp.expand) == ID
    for s, t in product(SIGNS, repeat=2):
        state = kron(outcome(D, s), outcome(D, t))
        parity_success = 0
        first_success = 0
        for reported_parity, first_guess, effect in outputs:
            probability = sp.expand(sp.trace(effect * state))
            assert probability.is_nonnegative
            if reported_parity == s * t:
                parity_success += probability
            if first_guess == s:
                first_success += probability
        assert sp.expand(2 * parity_success - 1 - v) == 0
        assert sp.expand(2 * first_success - 1 - u) == 0
    print(f"{name}: (v,u)=({v},{u}) on all four inputs")


def check_strategies():
    xx, xy, zz = kron(X, X), kron(X, Y), kron(Z, Z)
    first_x, first_d = kron(X, I), kron(D, I)

    # Random parity report, followed by a measurement of D on the first copy.
    untouched = [(r, a, outcome(first_d, a)/2) for r, a in product(SIGNS, repeat=2)]
    check_strategy("unrestricted delayed read", untouched, 0, 1)

    # If the delayed read is restricted to stabilizer operations, X replaces D.
    pauli_only = [(r, a, outcome(first_x, a)/2) for r, a in product(SIGNS, repeat=2)]
    check_strategy("restricted delayed read", pauli_only, 0, 1/sp.sqrt(2))

    # The measurement of XX commutes with measuring X on the first copy.
    joint = [(r, a, outcome(xx, r) * outcome(first_x, a)) for r, a in product(SIGNS, repeat=2)]
    check_strategy("XX and first X", joint, HALF, 1/sp.sqrt(2))

    # ZZ comes first. Within each syndrome the selected second Pauli commutes
    # with ZZ. Append an independent random guess for the first input sign.
    adaptive = []
    for syndrome, second in ((1, xy), (-1, xx)):
        p = outcome(zz, syndrome)
        for r, a in product(SIGNS, repeat=2):
            adaptive.append((r, a, p * outcome(second, r) / 2))
        for s, t in product(SIGNS, repeat=2):
            positive = kron(outcome(D, s), outcome(D, t))
            flipped = kron(outcome(D, -s), outcome(D, -t))
            assert (p * (positive - flipped) * p).applyfunc(sp.expand) == sp.zeros(4)
    check_strategy("adaptive parity read", adaptive, 1, 0)


if __name__ == "__main__":
    check_bound()
    check_strategies()
