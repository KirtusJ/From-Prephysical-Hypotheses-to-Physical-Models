"""Exact finite third-root network, sharp binary data and sharp ternary flags.

Run with Python 3.10+, SymPy and NumPy. Arithmetic used for the circuit and
score is the exact number field Q(sqrt(-3)). No branch is discarded.
"""
import numpy as np
from sympy import QQ, Rational, sqrt


FIELD = QQ.algebraic_field(sqrt(-3))
W = FIELD.from_sympy((-1 + sqrt(-3)) / 2)
WBAR = W ** 2


def mat(entries):
    return np.array([[FIELD.convert(value) for value in row] for row in entries], dtype=object)


I = mat([[1, 0], [0, 1]])
X = mat([[0, 1], [1, 0]])
Z = mat([[1, 0], [0, -1]])
CNOT = mat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
GROUND = mat([[1, 0], [0, 0]])


def times(matrix, scalar):
    return matrix * scalar


def amplified(paths):
    """K is the success block of inverse Fourier * select * Fourier.

    Each term is (integer multiplicity, M, M^dagger).  D, the reduced raw
    channel, is their uniform mixture. Two equal-phase amplification rounds
    preserve the successful polar unitary and change the probability of
    failure to q. The discarded *flag register* includes both flag values,
    hence the final channel contains D as well as the amplified K branch.
    """
    length = sum(count for count, _, _ in paths)
    scale = QQ(1, length)
    k = times(sum((times(u, count) for count, u, _ in paths)), scale)
    kd = times(sum((times(ud, count) for count, _, ud in paths)), scale)
    product = kd @ k
    p = FIELD.to_sympy(FIELD.convert(product[0, 0]))
    assert np.array_equal(product, times(I, FIELD.from_sympy(p)))
    q = (1 - p) * (1 - 9*p + 9*p**2)**2
    direct = FIELD.from_sympy((1-q)/p - q/(1-p))
    raw = FIELD.from_sympy(q/(1-p) / length)
    terms = [(direct, k, kd)] + [(raw*count, u, ud) for count, u, ud in paths]
    assert np.array_equal(sum(times(ud @ u, weight) for weight, u, ud in terms), I)
    return terms, p, q


def h_paths(length, a):
    # One group of six doubled paths sums to diag(3,-3).
    assert a % 3 == 0 and length % 3 == 0 and 3*a <= length
    roots = (1, W, WBAR)
    def diagonal(first, second):
        return (a//3, mat([[roots[first], 0], [0, roots[second]]]),
                mat([[roots[-first], 0], [0, roots[-second]]]))
    paths = [diagonal(0,1)] * 3 + [diagonal(0,2), diagonal(1,2), diagonal(2,2)]
    paths.append((a, X, X))
    for k, root in enumerate(roots):
        paths.append(((length-3*a)//3, times(I, root), times(I, roots[-k])))
    return paths


def phase_paths(counts):
    return [(n, mat([[phase**2, 0], [0, phase]]),
             mat([[phase, 0], [0, phase**2]]))
            for n, phase in zip(counts, (1, W, WBAR))]


def inverse_primitive(terms):
    # Physically obtained by conjugating every path phase of a phase gate,
    # retaining equal +120 degree amplification reflections.  Its branch
    # and raw channels are the Hilbert-Schmidt adjoints.
    return [(weight, ud, u) for weight, u, ud in terms]


def apply(terms, matrix, dual=False):
    if dual:
        return sum(times(ud @ matrix @ u, weight) for weight, u, ud in terms)
    return sum(times(u @ matrix @ ud, weight) for weight, u, ud in terms)


def adjoint(array):
    def conjugate(element):
        coefficients = element.to_list()
        return FIELD.convert(2 * coefficients[-1]) - element if coefficients else FIELD.zero
    return np.vectorize(conjugate, otypes=[object])(array.T)


def verify_all_flags(paths, terms):
    """Explicitly propagate both binary inputs at every flag value, then trace flags."""
    digits = 0
    length = sum(count for count, _, _ in paths)
    while 3 ** digits < length:
        digits += 1
    assert 3 ** digits == length
    bank = np.array([unitary for count, unitary, _ in paths for _ in range(count)],
                    dtype=object).reshape((3,) * digits + (2, 2))
    # Inverse qutrit Fourier on every flag digit. Initial all-zero Fourier
    # preparation gives uniform path weights. Together the normalizer is 1/L.
    for axis in range(digits):
        digit = np.moveaxis(bank, axis, 0)
        first, second, third = digit.copy()
        digit[0] = first + second + third
        digit[1] = first + times(second, WBAR) + times(third, W)
        digit[2] = first + times(second, W) + times(third, WBAR)
    prepared = times(bank.reshape(2 * length, 2), QQ(1, length))
    prepared_adjoint = adjoint(prepared)
    assert np.array_equal(prepared_adjoint @ prepared, I)
    final = prepared.copy()
    for _ in range(2):
        final[:2] = times(final[:2], W)
        final += times(prepared @ (prepared_adjoint @ final), W - 1)
    assert np.array_equal(adjoint(final) @ final, I)
    kraus = final.reshape(length, 2, 2)
    for row in range(2):
        for column in range(2):
            unit = times(I, FIELD.zero)
            unit[row, column] = FIELD.one
            raw_trace = sum(block @ unit @ adjoint(block) for block in kraus)
            assert np.array_equal(raw_trace, apply(terms, unit))


def full_score(length, a, s_counts, t_counts, verify_flags=False):
    # Every primitive takes a fresh all-zero flag; discarding all terminal flags
    # gives precisely the composition of these trace-preserving local channels.
    assert sum(s_counts) == sum(t_counts) == length
    paths = (h_paths(length, a), phase_paths(s_counts), phase_paths(t_counts))
    (h, _, qh), (s, _, qs), (t, _, qt) = [amplified(path) for path in paths]
    sd = inverse_primitive(s)
    td = inverse_primitive(t)
    if verify_flags:
        for path, channel in zip(paths, (h, s, t)):
            verify_all_flags(path, channel)
        print("PASS: every flag amplitude and the full channels agree on all four matrix units")
    source = CNOT @ np.kron(apply(h, GROUND), GROUND) @ CNOT
    assert np.trace(source) == FIELD.one
    both_sources = np.kron(source, source)

    def measurement(gates):
        effect = Z.copy()
        for gate in reversed(gates):
            effect = apply(gate, effect, dual=True)
        return effect

    alice = {'Z': Z, 'X': measurement([h]), 'Y': measurement([sd, h])}
    bob = {}
    for axis, first, second, sign in (
            ('Z', I, Z, 1), ('X', Z, I, 1), ('Y', Z, Z, -1)):
        # Bell bit b_1 is read after H on Bob's first qubit.
        bob[axis] = sign * (CNOT @ np.kron(apply(h, first, dual=True), second) @ CNOT)

    def signed_correlator(axis, charlie):
        operator = np.kron(np.kron(alice[axis], bob[axis]), charlie)
        return np.sum(operator.T * both_sources)

    # In a word, the leftmost named Clifford acts first. If C is that
    # Clifford, Charlie measures C T X T^dag C^dag, by applying its inverse
    # setting rotation then measuring X. In the ideal limit, these give
    # the sum/difference bisectors for Z/X, Z/Y and X/Y, respectively.
    settings = (('Z','X','HS','HSSS'), ('Z','Y','HSS','H'), ('X','Y','','SSS'))
    planes = []
    for first, second, plus_word, minus_word in settings:
        def charlie_for(word):
            reverse_clifford = [h if gate == 'H' else sd for gate in reversed(word)]
            return measurement(reverse_clifford + [td, h])
        plus = charlie_for(plus_word)
        minus = charlie_for(minus_word)
        planes.append(signed_correlator(first, plus + minus)
                      + signed_correlator(second, plus - minus))
    total = FIELD.to_sympy(FIELD.convert(sum(planes)))
    assert isinstance(total, Rational)
    print(f"L={length}, H numerator a={a}, S={s_counts}, T={t_counts}")
    print("single-gate unconditional failures H,S,T", *(float(q) for q in (qh,qs,qt)))
    print("CHSH planes", *(float(FIELD.to_sympy(FIELD.convert(v))) for v in planes))
    print(f"T={total}")
    print(f"T approximately {float(total):.12f}")
    return total


if __name__ == '__main__':
    score = full_score(81, 21, (41,32,8), (45,24,12), verify_flags=True)
    assert score > Rational(837, 100)
    score = full_score(729, 183, (366,288,75), (406,220,103))
    assert Rational(8475, 1000) < score < 6*sqrt(2)
