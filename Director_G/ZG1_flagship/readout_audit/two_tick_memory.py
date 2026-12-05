"""Check the U04 two-tick T4 counterexample at the film field, theta = pi/4."""
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exact_field import ZERO, advance, norm_squared


def first_tick():
    # The mixture prepares H|+> at -1 or H|-> at +1 with equal weights.
    # States below omit the initial 1/sqrt(2); advance omits another.
    one = (1, 0, 0, 0)
    minus_one = (-1, 0, 0, 0)
    for rail, source in enumerate(({-1: (one, one)}, {1: (one, minus_one)})):
        state = advance(source)
        target = state[0][rail]
        if norm_squared(target) != (4, 0):
            raise ArithmeticError("branch failed to arrive at the origin with unit probability")
        if any(a != ZERO for x, pair in state.items() for r, a in enumerate(pair) if (x, r) != (0, rail)):
            raise ArithmeticError("unexpected first-tick amplitude")
    return sp.eye(2) / 2


def marginal(joint):
    # Basis (rail, memory); trace out memory before the shift.
    return sp.Matrix(2, 2, lambda r, s: sum(joint[2*r+h, 2*s+h] for h in range(2)))


def main():
    rail = first_tick()
    h0 = sp.diag(1, 0)
    copy = sp.eye(4)[:, [0, 1, 3, 2]]
    flip = sp.eye(4)[:, [0, 3, 2, 1]]
    start = sp.kronecker_product(rail, h0)
    joint = copy * start * copy.H
    coin = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
    ideal = coin * rail * coin.H
    assert marginal(joint) == rail
    for pure_bit in (h0, sp.eye(2)-h0):
        isolated = sp.kronecker_product(rail, pure_bit)
        assert marginal(flip * isolated * flip.H) == ideal

    # Flip the stored bit with independent probability q before the second
    # operation. q=0 keeps the copy, q=1/2 erases its correlation.
    q = sp.symbols("q", real=True, nonnegative=True)
    bit_flip = sp.kronecker_product(sp.eye(2), sp.Matrix([[0, 1], [1, 0]]))
    memory = (1-q)*joint + q*bit_flip*joint*bit_flip.H
    actual = marginal(flip * memory * flip.H)
    assert actual == sp.diag(1-q, q)
    # At the origin the field is unity; S sends rail 0 to +1 and rail 1 to -1.
    print("Ideal probabilities (+1,-1):", tuple(ideal.diagonal()))
    print("Actual probabilities (+1,-1):", tuple(actual.diagonal()))
    print("Final position TV:", sp.simplify(abs(actual[0, 0]-ideal[0, 0])))
    print("Reduced calibration errors vanish, including both fixed-bit controls.")


if __name__ == "__main__":
    main()
