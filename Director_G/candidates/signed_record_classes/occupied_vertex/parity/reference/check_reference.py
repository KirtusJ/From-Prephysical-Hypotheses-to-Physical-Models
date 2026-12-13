"""Exact phase comparison, a reusable reference and limits of an ordinary Bell read."""
from itertools import product
import sympy as sp

I = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.diag(1, -1)
H = (X + Z) / sp.sqrt(2)
kron = sp.kronecker_product
zeta = (1 + sp.I) / sp.sqrt(2)
T = sp.diag(1, zeta)
D = (X + Y) / sp.sqrt(2)
CNOT = sp.eye(4)[:, [0, 1, 3, 2]]
phase = sp.diag(1, 1, -sp.I, 1)
sorter = kron(H, I) * phase * CNOT
zero, one = I[:, 0], I[:, 1]


def magic(sign):
    return sp.Matrix([1, sign * zeta]) / sp.sqrt(2)


def projector(state):
    return sp.simplify(state * state.H)


def same(actual, expected):
    assert sp.simplify(actual - expected) == sp.zeros(*actual.shape)


def run():
    same(sorter.H * sorter, sp.eye(4))
    same(phase, kron(sp.diag(1, -sp.I), I) * kron(T, T)
         * CNOT * kron(I, T.H) * CNOT)
    same(sorter.H * kron(Z, I) * sorter, kron(D, D))
    even = (sp.eye(4) + kron(Z, Z)) / 2
    odd = sp.eye(4) - even
    same(even * kron(X, Y) + odd * kron(X, X), kron(D, D))

    # A classical ZZ report dephases the eventual reference. All endpoints are kept.
    for s, t in product((1, -1), repeat=2):
        source = kron(magic(s), magic(t))
        relative = zero if s == t else one
        result = kron(relative, magic(t))
        same(sorter * source, result)
        same(sorter.H * result, source)
        # Only CNOT changes the reference coordinate on an allowed elementary edge.
        coordinate_flip = 0
        for a, b in product((0, 1), repeat=2):
            before = 2*a + b
            after = 2*a + (b ^ a)
            assert CNOT[after, before] == 1
            assert phase[after, after] != 0
            if b != (b ^ a):
                coordinate_flip += sp.simplify(source[before] * source[before].conjugate())
        assert coordinate_flip == sp.Rational(1, 2)
        state = projector(source)
        measured = sorter * (even * state * even + odd * state * odd) * sorter.H
        same(measured, kron(projector(relative), I / 2))

    # Partial real overlap of the two physical records, after their contents are traced out.
    overlap = sp.symbols('g', real=True)
    rhos = []
    for t in (1, -1):
        state = projector(kron(magic(1), magic(t)))
        recorded = even * state * even + odd * state * odd + overlap * (even * state * odd + odd * state * even)
        retained = (I + t * overlap * D) / 2
        same(sorter * recorded * sorter.H,
             kron(projector(zero if t == 1 else one), retained))
        rhos.append(retained)
    same(rhos[0] - rhos[1], overlap * D)

    # One reader use on an arbitrary incident wave, with a fixed unknown reference.
    alpha, beta = sp.symbols('a b')
    for t in (1, -1):
        incident = alpha*magic(t) + beta*magic(-t)
        same(sorter * kron(incident, magic(t)), kron(alpha*zero + beta*one, magic(t)))

    # Fixed Bell read. Its even-block blind component can take either extremal sign.
    basis = sp.eye(4)
    bell = sp.Matrix.hstack((basis[:, 0] + basis[:, 3])/sp.sqrt(2),
                            (basis[:, 0] - basis[:, 3])/sp.sqrt(2),
                            (basis[:, 1] + basis[:, 2])/sp.sqrt(2),
                            (basis[:, 1] - basis[:, 2])/sp.sqrt(2))
    bell_operator = sp.simplify(bell.H * kron(D, D) * bell)
    assert abs(bell_operator[0, 1]) == 1 and bell_operator[:2, :2].trace() == 0
    same(bell_operator[2:, 2:], Z)
    same(bell_operator[:2, 2:], sp.zeros(2))
    for s, t in product((1, -1), repeat=2):
        amplitudes = bell.H * kron(magic(s), magic(t))
        probs = [sp.simplify(z * sp.conjugate(z)) for z in amplitudes]
        assert probs == [sp.Rational(1, 4), sp.Rational(1, 4),
                         (1+s*t)*sp.Rational(1, 4), (1-s*t)*sp.Rational(1, 4)]

    # The same Bell histogram can accompany opposite comparison means.
    for sign in (1, -1):
        state = (basis[:, 0] + sign * sp.I * basis[:, 3]) / sp.sqrt(2)
        amplitudes = bell.H * state
        same(sp.diag(*[sp.simplify(z * sp.conjugate(z)) for z in amplitudes]),
             sp.diag(sp.Rational(1, 2), sp.Rational(1, 2), 0, 0))
        same(kron(D, D) * state, sign * state)
    print("Four source pairs verified. Coherent sorter returns the second reference exactly.")
    print("Reference coherence is multiplied by the record overlap. Bell-blind extremal pair verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    run()
