"""Verify exact quarter-root resource protocols for the three-plane network score.

Run with Python 3.10+ and SymPy. The Fourier/Walsh bank and phase-amplification
calculations retain all flag outcomes. The injection is verified as a
Heisenberg operator identity on an arbitrary input/resource state.
"""
from math import isqrt

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, symbols


X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = diag(1, -1)
PLUS = (eye(2) + X) / 2


def same(left, right):
    return (left - right).applyfunc(lambda a: a.expand().simplify()).is_zero_matrix


def nearest_even(length):
    """Nearest even integer to length/sqrt(2), with no floating arithmetic."""
    lower = isqrt(length * length // 2)
    lower -= lower % 2
    return lower if 2 * (lower + 1) ** 2 > length ** 2 else lower + 2


def walsh_bank(length):
    """Joint amplitudes in data-major order, divided by an implicit length*sqrt(2)."""
    assert length >= 2 and length & (length - 1) == 0
    a = nearest_even(length)
    n_plus = (length + a) // 2
    phases = [[1] * n_plus + [-1] * (length - n_plus),
              [1] * (length // 2) + [I] * (length // 2)]
    return Matrix([sum(((-1) ** ((k & z).bit_count())) * phase
                       for k, phase in enumerate(table))
                   for table in phases for z in range(length)])


def bank_data(length, boost):
    raw = walsh_bank(length)
    square_denominator = 2 * length ** 2
    assert (raw.H * raw)[0].expand() == square_denominator
    success = [0, length]
    selected = raw.extract(success, [0])
    probability = ((selected.H * selected)[0] / square_denominator).expand()
    success_density = (selected * selected.H / (square_denominator * probability)).applyfunc(
        lambda a: a.expand())
    if boost:
        # S_P followed by U S_|0> U^dagger, implemented by two scalar phase gates.
        # The implicit denominator stays unchanged in this matrix-vector evaluation.
        oracle = raw.copy()
        for index in success:
            oracle[index] *= I
        boosted = (oracle + (I - 1) * raw * (raw.H * oracle)[0] / square_denominator
                   ).applyfunc(lambda a: a.expand())
        assert (boosted.H * boosted)[0].expand() == square_denominator
        for index in range(len(raw)):
            if index not in success:
                assert (boosted[index] - I * (1 - 2 * probability) * raw[index]).expand() == 0
        selected = boosted.extract(success, [0])
        success_weight = ((selected.H * selected)[0] / square_denominator).expand()
        assert success_weight == 1 - (1 - probability) * (1 - 2 * probability) ** 2
        assert same(selected * selected.H / square_denominator, success_weight * success_density)
        probability = success_weight
    return probability, success_density


def injection(density):
    """Read the data X after CNOT(data -> resource), then controlled-S."""
    cnot = diag(eye(2), X)
    controlled_s = diag(1, 1, 1, I)
    unitary = controlled_s * cnot
    joint_effect = unitary.H * kronecker_product(X, eye(2)) * unitary
    return Matrix(2, 2, lambda row, col: (
        density * joint_effect[2*row:2*row+2, 2*col:2*col+2]).trace().expand())


def plane_score(effect):
    """Independent two-Bell-pair sign corrections give the standard three equal CHSH blocks."""
    c = (X * effect).trace() / 2
    assert same(effect, c * (X - Y))
    plane_operators = ((X, Y), (X, Z), (Y, Z))
    score = 0
    for first, second in plane_operators:
        pos = c * (first + second)
        neg = c * (first - second)
        # For |Phi+>, applying the transpose to Alice's signed Pauli removes its
        # Bell-state transpose sign. Each Bell outcome's Pauli correction acts likewise.
        score += ((first * (pos + neg) + second * (pos - neg)).trace() / 2).expand()
    return score


def evaluate(length, attempts, boost):
    success, resource = bank_data(length, boost)
    all_failed = (1 - success) ** attempts
    # A classical reversible circuit selects the first success (or PLUS).  Its
    # retained orthogonal flags allow this exact partial trace for every attempt.
    density = (1 - all_failed) * resource + all_failed * PLUS
    assert density.trace() == 1
    return success, resource, plane_score(injection(density))


def main():
    x, y, z = symbols('x y z', real=True)
    rho = (eye(2) + x * X + y * Y + z * Z) / 2
    assert same(injection(rho), (x + y) * (X - Y) / 2)
    p, resource = bank_data(8, False)
    assert p == Rational(17, 32)
    assert same(resource, (eye(2) + Rational(12, 17) * (X + Y) + Z / 17) / 2)
    for attempts in (1, 2, 3):
        _, _, score = evaluate(8, attempts, False)
        assert score == 6 * (1 + Rational(7, 17) * (1 - Rational(15, 32) ** attempts))
        print(f"L=8 ordinary banks={attempts} T={score} ~ {float(score):.9f}")
    pboost, _, score = evaluate(8, 1, True)
    assert pboost == Rational(8177, 8192)
    print(f"L=8 one amplified bank p={pboost} T={score} ~ {float(score):.9f}")
    # Exact single-amplification family.  A/L tends to 1/sqrt(2), B/L=(1+i)/2,
    # so raw p tends to 1/2 and (x+y)_success tends to sqrt(2).
    for length in (4, 16, 32, 64):
        pboost, _, score = evaluate(length, 1, True)
        print(f"L={length} A={nearest_even(length)} p={pboost} T={score} ~ {float(score):.9f}")
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                assert I ** (a*b + a*c - a*(b ^ c)) == (-1) ** (a*b*c)
    print("PASS: all flag mass, normalized injection, CCZ identity and exact scores")


if __name__ == '__main__':
    main()
