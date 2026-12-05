"""Exact check of Draft 3 B11 with the flagship infinite-line step (SymPy)."""
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exact_field import ZERO, advance


def return_blocks():
    one = (1, 0, 0, 0)
    columns = [{0: (one, ZERO)}, {0: (ZERO, one)}]
    blocks = {0: sp.eye(2)}
    for tick in range(1, 17):
        columns = [advance(state) for state in columns]
        if tick % 4:
            continue
        block = sp.zeros(2)
        for j, state in enumerate(columns):
            for i, (a, b, c, d) in enumerate(state[0]):
                # At these return times the odd powers of exp(i*pi/4) vanish.
                if b or d:
                    raise ValueError("unexpected odd phase coefficient")
                block[i, j] = (a + sp.I*c) / sp.Integer(2)**(tick//2)
        blocks[tick] = block
    return blocks


def main():
    blocks = return_blocks()
    returns = {4: (3, 8), 8: (113, 128), 12: (147, 512), 16: (19433, 32768)}
    for tick, fraction in returns.items():
        if (blocks[tick].H * blocks[tick]).applyfunc(sp.expand) != sp.eye(2) * sp.Rational(*fraction):
            raise ArithmeticError(f"return Gram discrepancy at {tick}")

    # V concatenates W**(-t) applied to the two origin rails at each time.
    # The nonzero eigenvalues of V D V* equal those of D (V* V).
    times = (0, 4, 12, 16)
    gram = sp.BlockMatrix([
        [blocks[t-s] if t >= s else blocks[s-t].H for s in times]
        for t in times
    ]).as_explicit()
    weights = sp.diag(3, 3, 2, 2, -2, -2, -2, -2)
    poly = (weights * gram).charpoly().as_poly().set_domain(sp.QQ)
    print("Characteristic polynomial:", sp.factor(poly.as_expr()))
    # Sturm counts use rational arithmetic. The infinite-dimensional kernel
    # contributes zero, which lies below either endpoint.
    lower, upper = sp.Rational(24658, 10000), sp.Rational(24659, 10000)
    if poly.eval(lower) == 0 or poly.eval(upper) == 0:
        raise ArithmeticError("bracket endpoint is a root")
    roots = poly.sqf_part()
    if roots.count_roots(lower, upper) != 1 or roots.count_roots(upper, sp.oo):
        raise ArithmeticError("top eigenvalue outside the claimed bracket")
    print("Largest eigenvalue strictly between", lower, "and", upper)
    print("All four return Grams match; B11 bound 247/100 holds.")


if __name__ == "__main__":
    main()
