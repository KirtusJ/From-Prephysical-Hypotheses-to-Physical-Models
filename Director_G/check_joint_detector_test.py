"""Joint readout, four-coin Pauli masks and adversarial source controls."""

from functools import cache
from itertools import product

import numpy as np
import sympy as sp

from check_four_walk_position_witness import (
    I,
    X,
    Y,
    Z,
    LOCAL_Y,
    LOCAL_Z,
    R,
    SIGNS,
    kron,
    parity_mean,
    propagated,
    x_score,
)

IDENT = sp.eye(16)
D = kron(X, Z) + kron(Z, X)
C = LOCAL_Y
P_MINUS = (sp.eye(4) - D + C) / 4
F = sp.eye(4) / 4 + D / 8
G = F + C / 16
K = kron(C, C)
SWAP_MIDDLE = kron(I, sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]), I)
PAULIS = (I, X, Y, Z)
FRAMES = (I, X, X * Z, Z)


def to_site_order(copy_order):
    return SWAP_MIDDLE * copy_order * SWAP_MIDDLE


def expect(state, observable):
    return sp.trace(state * observable)


def marginals(state):
    # Input ordering A1,B1,A2,B2.
    return (
        sp.Matrix(4, 4, lambda i, j: sum(state[4 * i + k, 4 * j + k] for k in range(4))),
        sp.Matrix(4, 4, lambda i, j: sum(state[4 * k + i, 4 * k + j] for k in range(4))),
    )


def moments(state):
    d1, d2 = kron(D, sp.eye(4)), kron(sp.eye(4), D)
    return tuple(expect(state, op) for op in (d1, d2, K, (d1 - IDENT) * (d2 - IDENT)))


def source_checks():
    labels = list(product((-1, 1), repeat=2))
    for (a, b), (c, d) in product(labels, repeat=2):
        defect = a * b * c * d - (a + b - 1) * (c + d - 1)
        assert abs(defect) == 4 * (int(a == b == -1) + int(c == d == -1))
    both_good = (sp.eye(4) + kron(X, Z)) * (sp.eye(4) + kron(Z, X)) / 4
    for paired, expected in [(True, -8), (False, 8)]:
        joint = (
            (kron(both_good, both_good) + kron(P_MINUS, P_MINUS))
            if paired
            else (kron(both_good, P_MINUS) + kron(P_MINUS, both_good))
        ) / 2
        d1, d2, k, v = moments(joint)
        assert 2 * (k - v) == expected and abs(k - v) == 2 * (2 - d1 - d2)
        marg = (both_good + P_MINUS) / 2
        assert marg == (sp.eye(4) + C) / 4 and marginals(joint) == (marg, marg)
    assert moments(kron(G, G)) == (1, 1, R(1, 16), 0)
    assert moments(kron(F, F)) == (1, 1, 0, 0)
    # F is the equal mixture of the +1 eigenspace densities of XZ and ZX.
    assert F == ((sp.eye(4) + kron(X, Z)) / 4 + (sp.eye(4) + kron(Z, X)) / 4) / 2
    assert all(m.is_positive_semidefinite for m in (F, G))
    # Sharing a preparation label with the detector can reverse the parity per branch.
    base = kron(F, F)
    for sign in (-1, 1):
        tagged = base * (IDENT + sign * K / 16)
        assert tagged.is_positive_semidefinite and marginals(tagged) == (F, F)
        assert moments(tagged) == (1, 1, R(sign, 16), R(sign, 16))
    print("Two-sided separable-marginal bound: all 16 cells pass, both endpoints attained.")
    print("Correlating source and detector labels can turn a true zero into 1/16.")


def as_int(matrix, scale):
    entries = matrix * scale
    assert all(n.is_Integer for n in entries)
    return np.array(entries.tolist(), dtype=np.int64)


def cell_numerators(state, a, b, scale):
    tensor = as_int(state, scale).reshape(4, 4, 4, 4)
    return np.einsum("pki,qlj,ijkl->pq", a, b, tensor)


def counterfeit():
    # L is purely imaginary and its support excludes the doubly negative graph label.
    support = sp.eye(4) - P_MINUS
    L = support * kron(Y, Z) * support
    assert L == (kron(Y, Z) - kron(X, Y)) / 2 and L.conjugate() == -L
    rival = kron(F, F) + kron(L, L) / 8
    assert rival.is_positive_semidefinite and rival == rival.conjugate()
    assert marginals(rival) == (F, F) and moments(rival) == (1, 1, 0, 0)
    fake, graph = map(to_site_order, (rival, kron(G, G)))
    assert expect(fake, kron(LOCAL_Y, LOCAL_Z)) == R(1, 2)
    near, far = propagated(2, -1), propagated(4, -1)
    keys = sorted(near)
    # Keep one common denominator for both conditional detectors and all spacings.
    scale = 256
    effects = {}
    for theta in (-1, 1):
        for site, axis, shift in [("A", LOCAL_Y, R(2, 3)), ("B", LOCAL_Z, 3)]:
            panel = []
            for u, v in keys:
                delta = theta * u * v * shift * axis / 64 if abs(u) == abs(v) == 1 else sp.zeros(4)
                effect = near[u, v] + delta
                assert effect.is_positive_semidefinite
                panel.append(effect)
            assert sum(panel, sp.zeros(4)) == sp.eye(4)
            effects[(site, theta)] = np.stack([as_int(e, 192) for e in panel])
    reference = {
        s: np.stack([as_int(panel[k], 192) for k in keys]) for s, panel in [("N", near), ("F", far)]
    }
    probes = [(I + Z) / 2, (I - Z) / 2, (I + X) / 2]
    probe_rows = np.stack([as_int(kron(a, b), 4).reshape(16) for a, b in product(probes, repeat=2)])

    def probe_response(es):
        return es.reshape(16, 16) @ probe_rows.T

    nominal = probe_response(reference["N"])
    for theta in (-1, 1):
        assert np.array_equal(probe_response(effects["A", theta]), nominal)
    assert np.array_equal(
        probe_response(effects["B", -1]) + probe_response(effects["B", 1]), 2 * nominal
    )
    joint = sum(
        np.einsum("ij,kl->ikjl", probe_response(effects["A", t]), probe_response(effects["B", t]))
        for t in (-1, 1)
    )
    assert np.array_equal(joint, 2 * np.einsum("ij,kl->ikjl", nominal, nominal))
    signs = np.array([SIGNS[u] * SIGNS[v] for u, v in keys])
    xs = np.array([x_score(u) * x_score(v) for u, v in keys])
    for (sa, sb), expected_count in zip(product("NF", repeat=2), (64, 16, 64, 0)):
        actual = sum(
            cell_numerators(
                fake,
                effects["A", t] if sa == "N" else reference["F"],
                effects["B", t] if sb == "N" else reference["F"],
                scale,
            )
            for t in (-1, 1)
        )
        ideal = 2 * cell_numerators(graph, reference[sa], reference[sb], scale)
        delta = actual - ideal
        norm = 2 * scale * 192**2
        assert delta.sum() == 0 and np.count_nonzero(delta) == expected_count
        assert R(int(abs(delta).sum()), 2 * norm) == (R(1, 64) if expected_count else 0)
        if (sa, sb) == ("N", "N"):
            assert R(int(16 * signs @ actual @ signs), norm) == R(1, 16)
            assert R(int(16 * signs @ delta @ signs), norm) == 0
        if (sa, sb) == ("N", "F"):
            assert R(int(16 * signs @ delta @ signs), norm) == -R(1, 2)
        if (sa, sb) == ("F", "N"):
            assert int(signs @ delta @ signs) == 0
            assert R(int(4 * xs @ delta @ signs), norm) == -R(1, 2)
    print("Shared real detectors: all 81 x 256 joint product calibration bins pass.")
    print("Separable marginals reproduce the ideal 1/16 score and every far/far science bin.")
    print("Near/near, near/far, far/near, far/far science TV distances: 1/64, 1/64, 1/64, 0.")
    print("Near/far normalized flag difference: -1/2.")


@cache
def tensor_word(word):
    return kron(*(PAULIS[k] for k in word))


def frame_projection():
    chars = np.array([[int(sp.trace(p * g.T * p * g) / 2) for p in PAULIS] for g in FRAMES])
    assert set(chars.flat) == {-1, 1}
    table = chars
    for _ in range(3):
        table = np.kron(table, chars)
    assert np.array_equal(table.T @ table, 256 * np.eye(256, dtype=int))
    # Check the actual conjugated matrix entries, including imaginary coherences,
    # independently of the 256-word character table.
    frames = [np.array(kron(*ops), dtype=np.int64) for ops in product(FRAMES, repeat=4)]
    rng = np.random.default_rng(97)
    raw = rng.integers(-8, 9, (16, 16)) + 1j * rng.integers(-8, 9, (16, 16))
    matrix = raw + raw.conj().T
    for word in [(2, 2, 2, 2), (0, 1, 0, 3), (1, 3, 3, 1)]:
        axis = np.array(tensor_word(word), dtype=complex)
        index = np.ravel_multi_index(word, (4, 4, 4, 4))
        filtered = sum(t * g.T @ matrix @ g for t, g in zip(table[:, index], frames)) / 256
        assert np.array_equal(filtered, np.trace(matrix @ axis) * axis / 16)
    # Incomplete averaging with a common frame preserves an identity offset.
    # Frame leakage can let a coin-independent detector output the chosen character.
    common_rows = [np.ravel_multi_index((g,)*4, (4,)*4) for g in range(4)]
    yyyy = table[:, np.ravel_multi_index((2,)*4, (4,)*4)]
    assert np.all(yyyy[common_rows] == 1) and yyyy.sum() == 0
    # On a maximally mixed input a detector informed of the mask always
    # reports its character. The unmasked four-Y moment of the state is zero.
    assert expect(IDENT/16, K) == 0 and int(yyyy @ yyyy) == 256
    near = propagated(2, -1)
    cells = [expect(kron(a, b), K) / 16 for a, b in product(near.values(), repeat=2)]
    assert sum(map(abs, cells)) == R(1, 16)
    assert sum(map(abs, cells)) * expect(kron(G, G), K) == R(1, 256)
    print("All 256 Pauli words isolated. Ideal sign-class histogram TV is 1/256.")
    print(
        "A common rail mask preserves offsets; a detector reading the mask can fake unit contrast."
    )


def real_standards():
    # One independently mixed single-coin standard covers every real-axis word.
    tau = I / 2 + (X + Z) / 4
    standard = kron(tau, tau, tau, tau)
    expected = to_site_order(kron(G, G))
    terms = [((1, 0, 3, 0), (3, 0, 1, 0)), ((0, 1, 0, 3), (0, 3, 0, 1))]
    cross = [tuple(i + j for i, j in zip(a, b)) for a, b in product(*terms)]
    u, v = (1, 3, 1, 3), (3, 1, 3, 1)
    words = [*terms[0], *terms[1], *cross, u, v]
    assert len(set(words)) == 10
    # Draw the frames and compute signed means directly from a valid joint far
    # detector: half nominal, a quarter phase-coupled across all four coins, and
    # a quarter always reporting four +3 offsets.
    mask_tuples = list(product(FRAMES, repeat=4))
    frames = np.stack([np.array(kron(*ops), dtype=np.int64) for ops in mask_tuples])
    local_signs = [[int(expect(p, g.T * p * g) / 2) for p in PAULIS] for g in FRAMES]
    mask_indices = list(product(range(4), repeat=4))
    phase = (IDENT + sp.I * kron(Z, Z, Z, Z)) / sp.sqrt(2)
    assert (phase.H * phase).applyfunc(sp.expand) == IDENT

    def frame_means(state):
        rho = as_int(state, 256)
        return frames @ rho @ frames.transpose(0, 2, 1)

    sci_states, cal_states = frame_means(expected), frame_means(standard)

    def signed_mean(signs, states, detector):
        real, imaginary = detector.as_real_imag()
        scores = np.einsum("fij,ji->f", states, as_int(real, 4))
        assert not np.any(np.einsum("fij,ji->f", states, as_int(imaginary, 4)))
        return R(int(signs @ scores), len(states) * 256 * 4)

    outcomes = {}
    for word in words:
        op = tensor_word(word)
        ref = expect(standard, op)
        assert ref == R(1, 2) ** sum(s != 0 for s in word)
        fixed_hit_score = 4 ** word.count(1) * (-2) ** word.count(3)
        detector = ((2 * op + phase.H * op * phase + fixed_hit_score * IDENT) / 4).applyfunc(
            sp.expand
        )
        signs = np.array(
            [np.prod([local_signs[g][j] for g, j in zip(gs, word)]) for gs in mask_indices]
        )
        read = signed_mean(signs, sci_states, detector)
        cal = signed_mean(signs, cal_states, detector)
        gain = expect(detector, op) / 16
        assert cal == ref * gain and gain in (R(1, 2), R(3, 4))
        outcomes[word] = ref * read / cal
    d = [sum(outcomes[w] for w in family) for family in terms]
    V = sum(outcomes[w] for w in cross) - sum(d) + 1
    assert d == [1, 1] and V == 0
    U, Vref = tensor_word(u), tensor_word(v)
    assert U * Vref == Vref * U == K and (IDENT - U - Vref + K).is_positive_semidefinite
    print(
        "One real product standard calibrates eight far science words and two reference stabilizers."
    )


def passive_panels_and_margins():
    # For a conditionally local real apparatus every joint near coefficient
    # belongs to the product of the two ten-dimensional symmetric spaces.
    visible = [kron(p, q) for p, q in product((I, X, Z), repeat=2)]
    basis = visible + [LOCAL_Y]
    axes = [kron(p, q) for p, q in product(basis, repeat=2)]
    gram = sp.Matrix([[expect(a, b) for b in basis] for a in basis])
    assert gram == 4 * sp.eye(10)
    state = to_site_order(kron(G, G))
    assert all(
        expect(state, kron(LOCAL_Y, p)) == expect(state, kron(p, LOCAL_Y)) == 0 for p in visible
    )
    assert expect(state, axes[-1]) == R(1, 16)
    # Ideal signed near product has no visible-visible coefficient.
    raw = kron(parity_mean(propagated(2, -1)), parity_mean(propagated(2, -1)))
    assert raw == K / 16
    # Check the model with colored station errors in the passive expansion.
    mixed = (K + kron(LOCAL_Y, LOCAL_Z) / 8) / 16
    weights = [expect(mixed, p) / 16 for p in axes]
    assert mixed == sum((w * p for w, p in zip(weights, axes)), sp.zeros(16))
    assert max(map(abs, weights)) <= 1
    assert sum(w**2 for w in weights) == (mixed * mixed).trace() / 16 <= 1
    # Simultaneous local probability tolerance and joint signed-mean tolerance.
    visibility = (2 + sp.sqrt(2)) ** 4 * R(1, 100000)
    mixed_error = sp.sqrt(18) * 768 * R(1, 10000000) / R(17, 40)
    assert visibility + mixed_error < R(22, 10000) < R(1, 256)
    p = sp.symbols("p", real=True)
    depolarized = (1 - p) * kron(G, G) + p * IDENT / 16
    d1, d2, k, v = map(sp.expand, moments(depolarized))
    assert (d1, d2, k, v) == (1 - p, 1 - p, (1 - p) / 16, p)
    assert sp.solve(k / 16 - (v + 2 * (2 - d1 - d2)), p) == [R(1, 1281)]
    assert sp.solve(k - (v + 2 * (2 - d1 - d2)), p) == [R(1, 81)]
    print("Passive mixed settings constrain both sets of nine hidden cross terms.")
    print(
        "Joint white-noise thresholds of the nominal tests: 1/1281 without a near standard, 1/81 with it."
    )


def routes():
    # At each return keep only the initial well, preserving its two rails.
    # The first bit selects a sign on the negative well of the preceding split.
    def two_ticks(bit):
        out = sp.zeros(2)
        for initial, first in product(range(2), repeat=2):
            last = 1 - first
            out[last, initial] += R((-1) ** (initial * first + first * last + first * bit), 2)
        return out

    blocks = [two_ticks(0), two_ticks(1)]
    matches = []
    for a, b in product(blocks, repeat=2):
        result = b * a
        assert result.T * result == I / 4
        matches.append(next(k for k, p in enumerate(FRAMES) if 2 * result in (p, -p)))
    assert sorted(matches) == list(range(4))
    # RR launch two wells apart: only opposite first rails directed inward meet.
    amps = sp.zeros(4, 1)
    for a, b in product(range(2), repeat=2):
        meet = (1 - 2 * a) == (2 + 1 - 2 * b)
        amps[2 * (1 - a) + (1 - b)] = R((-1) ** int(meet), 4)
    assert (amps.T * amps)[0] == R(1, 4) and LOCAL_Y * amps == -amps
    ref = 16 * kron(amps * amps.T, amps * amps.T)
    assert ref.trace() == 1
    assert all(
        expect(ref, tensor_word(word)) == 1 for word in [(2, 2, 2, 2), (1, 3, 1, 3), (3, 1, 3, 1)]
    )
    print("Forward-only masks: four ticks, success 1/4 per coin and 1/256 for four.")
    print("Two-tick local collision/return standard: YY=-1, success 1/4; two ideal pairs give K=1.")


if __name__ == "__main__":
    source_checks()
    counterfeit()
    frame_projection()
    real_standards()
    passive_panels_and_margins()
    routes()
