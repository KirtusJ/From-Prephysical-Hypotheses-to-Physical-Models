"""Replay a two-copy marginal-separability witness from labeled position outcomes."""

from collections import defaultdict
from functools import cache
from itertools import product

import numpy as np
import sympy as sp

from check_two_coin_contact import path_effects


I, X, Y, Z = (
    sp.eye(2),
    sp.Matrix([[0, 1], [1, 0]]),
    sp.Matrix([[0, -sp.I], [sp.I, 0]]),
    sp.diag(1, -1),
)
kron = sp.kronecker_product
R = sp.Rational
OFFSETS = (-3, -1, 1, 3)
SIGNS = {-3: 1, -1: -1, 1: 1, 3: -1}
LOCAL_Y, LOCAL_Z = kron(Y, Y), kron(Z, Z)


@cache
def propagated(separation, phase, pointer=False):
    """Integer path numerators. Orthogonal final rails and pointer words are traced out."""
    states = {
        (0, separation, a, b, ()): sp.eye(4).row(2 * a + b) for a, b in product((0, 1), repeat=2)
    }
    for tick in range(3):
        nxt = {}
        for (x, z, a, b, marks), row in states.items():
            for c, d in product((0, 1), repeat=2):
                xx, zz = x + 1 - 2 * c, z + 1 - 2 * d
                hit = int(xx == zz)
                key = (xx, zz, c, d, marks + (hit,) if pointer else ())
                amp = (-1) ** (a * c + b * d) * (phase if hit else 1)
                nxt[key] = nxt.get(key, sp.zeros(1, 4)) + amp * row
        states = nxt
    events = defaultdict(lambda: sp.zeros(4))
    for (x, z, a, b, marks), row in states.items():
        events[x, z - separation] += row.H * row / 64
    effects = {key: m.applyfunc(sp.expand) for key, m in events.items()}
    assert len(effects) == 16 and sum(effects.values(), sp.zeros(4)) == sp.eye(4)
    return effects


def parity_mean(effects):
    return sum((SIGNS[u] * SIGNS[v] * m for (u, v), m in effects.items()), sp.zeros(4))


def calibration_checks():
    for d in (2, -2, 4):
        native = path_effects(d, {1, 2, 3}, 3)
        assert propagated(d, -1) == {k: sp.Matrix(v) / 64 for k, v in native.items()}
    # The post-split parity is XX in units of 4. Trace a contact marker with
    # arbitrary complex overlap and average the two locations of the marked mode.
    re, im = sp.symbols("re im", real=True)
    coin = kron(X + Z, X + Z) / 2
    split = kron(X, X)
    orientations = []
    for marked in (1, 2):
        kernel = sp.ones(4)
        for other in range(4):
            if other != marked:
                kernel[marked, other] = re - sp.I * im
                kernel[other, marked] = re + sp.I * im
        orientations.append(coin * split.multiply_elementwise(kernel) * coin)
    assert (sum(orientations, sp.zeros(4)) - (1 + re) * LOCAL_Z + (1 - re) * LOCAL_Y).applyfunc(
        sp.expand
    ) == sp.zeros(4)
    for phase, pointer, g in [(1, False, 1), (-1, False, -1), (sp.I, False, 0), (1, True, 0)]:
        nplus = parity_mean(propagated(2, phase, pointer))
        nminus = parity_mean(propagated(-2, phase, pointer))
        a, b = R(1 + g, 2), R(1 - g, 2)
        assert 2 * (nplus + nminus) == a * LOCAL_Z - b * LOCAL_Y
        assert 4 * parity_mean(propagated(4, phase, pointer)) == LOCAL_Z
        if phase == sp.I:
            assert nplus != nminus and nplus.H == nplus
            # A shared orientation choice leaves a cross term in the two-station mean.
            shared = (kron(nplus, nplus) + kron(nminus, nminus)) / 2
            indep = kron((nplus + nminus) / 2, (nplus + nminus) / 2)
            assert shared - indep == kron(nplus - nminus, nplus - nminus) / 4 and shared != indep
    # Contact monitor and deterministic phase have distinct position effects.
    assert propagated(2, 1, True) != propagated(2, -1)
    one = {
        u: (sp.eye(2) + X) / 8
        if u == 3
        else (sp.eye(2) - X) / 8
        if u == -3
        else (3 * sp.eye(2) + (X + 2 * Z) * (1 if u == 1 else -1)) / 8
        for u in OFFSETS
    }
    assert all(kron(one[u], one[v]) == E for (u, v), E in propagated(4, 1).items())
    assert sum((x_score(u) * E for u, E in one.items()), sp.zeros(2)) == X
    assert sum((2 * SIGNS[u] * E for u, E in one.items()), sp.zeros(2)) == Z


def x_score(offset):
    return {-3: -4, -1: 0, 1: 0, 3: 4}[offset]


def lift(u, v, i):
    # Order A1,A2,B1,B2; i selects the physical copy.
    return kron(u, I, v, I) if i == 0 else kron(I, u, I, v)


def full_score():
    ident = sp.eye(16)
    d1, d2 = [lift(X, Z, i) + lift(Z, X, i) for i in (0, 1)]
    K = kron(LOCAL_Y, LOCAL_Y)
    rest = -(d1 - ident) * (d2 - ident) + 2 * (d1 + d2) - 4 * ident
    # Integer numerators suffice. At most 256 signed terms of magnitude below 2^31 here.
    reconstructed = np.zeros((16, 16), dtype=np.int64)
    far = propagated(4, -1)
    coefficients = []
    for (a1, a2), ma in far.items():
        for (b1, b2), mb in far.items():
            d = [
                x_score(a) * 2 * SIGNS[b] + 2 * SIGNS[a] * x_score(b)
                for a, b in ((a1, b1), (a2, b2))
            ]
            value = -(d[0] - 1) * (d[1] - 1) + 2 * sum(d) - 4
            coefficients.append(value)
            ea, eb = sp.Matrix(64 * ma), sp.Matrix(64 * mb)
            assert all(v.is_Integer for v in [*ea, *eb])
            reconstructed += value * np.kron(
                np.array(ea, dtype=np.int64), np.array(eb, dtype=np.int64)
            )
    assert sp.Matrix(reconstructed) / 4096 == rest
    assert 16 * kron(parity_mean(propagated(2, -1)), parity_mean(propagated(2, -1))) == K
    print("Far score range:", min(coefficients), max(coefficients))
    return K, rest


def response_matrix(a, b, c):
    """a,b are mean ZZ coefficients at A,B; c is their shared second moment."""
    return sp.Matrix(
        [
            [1, 0, 0, 0],
            [a, 0, -(1 - a), 0],
            [b, -(1 - b), 0, 0],
            [c, -(a - c), -(b - c), 1 - a - b + c],
        ]
    )


def noisy_response(K, rest):
    # Coordinates (ZZ, ZY, YZ, YY) refer to Z⊗Z or Y⊗Y within each lab.
    obs = [kron(a, b) for a, b in product((LOCAL_Z, LOCAL_Y), repeat=2)]
    a, b, c = sp.symbols("a b c")
    T = response_matrix(a, b, c)
    assert sp.factor(T.det() + (1 - a) * (1 - b) * (1 - a - b + c)) == 0
    half = R(1, 2)
    angle = (I + (X + Z) / sp.sqrt(2)) / 2
    rho = kron(angle, angle, angle, angle).applyfunc(sp.expand)
    assert rho.trace() == 1 and (rho * rho - rho).applyfunc(sp.expand) == sp.zeros(16)
    target = sp.Matrix([(rho * o).trace().simplify() for o in obs])
    assert target == sp.Matrix([R(1, 4), 0, 0, 0])
    assert sp.simplify((rho * rest).trace()) == 0
    # Perfectly shared on/off contact, equally often. Marginal calibrations are identical.
    joint = response_matrix(half, half, half)
    data = joint * target
    assert joint.inv() * data == target
    naive = response_matrix(half, half, half**2).inv() * data
    assert naive[-1] == R(1, 4)
    # Compute the four *measured* parity-product means from actual walk POVMs.
    sf = 4 * parity_mean(propagated(4, -1))
    for j, (ga, gb) in enumerate(((False, False), (True, False), (False, True), (True, True))):
        E = sp.zeros(16)
        for ph in (1, -1):
            sn = 4 * parity_mean(propagated(2, ph))
            E += kron(sn if ga else sf, sn if gb else sf) / 2
        assert sp.simplify((rho * E).trace() - data[j]) == 0
    rail = kron(*([sp.diag(1, 0)] * 4))
    assert sp.Matrix([(rail * o).trace() for o in obs]) == sp.Matrix([1, 0, 0, 0])
    assert joint * sp.Matrix([1, 0, 0, 0]) == sp.Matrix([1, half, half, half])
    assert response_matrix(half, half, 0).rank() == 3
    print("Shared fluctuations: separable input score 0; marginal-only calibration reports 1/4.")
    print("Opposite contact switching: single-station contrasts 1/2, joint YY contrast 0.")


def histogram_checks(rest, K):
    bare = sp.eye(4) / 4 + (kron(X, Z) + kron(Z, X)) / 8
    graph = bare + LOCAL_Y / 16
    swap = kron(I, sp.Matrix([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]]), I)
    source = [swap * kron(r, r) * swap for r in (graph, bare)]
    assert [(r * (rest + K)).trace() for r in source] == [R(1, 16), 0]
    # Vectorize exact trace against all 16x16 pairs of terminal effects.
    # The numerator of each input density has denominator at most 256.
    delta = 256 * (source[0] - source[1])
    assert all(v.is_Integer for v in delta)
    tensor = np.array(delta, dtype=np.int64).reshape(4, 4, 4, 4)

    def cells(sa, sb):
        def effects(pair):
            rows = [np.array(64 * m, dtype=np.int64) for k, m in sorted(propagated(*pair).items())]
            return np.array(rows)

        return np.einsum("pki,qlj,ijkl->pq", effects(sa), effects(sb), tensor)

    norm = 256 * 64 * 64
    diff = cells((2, -1), (2, -1))
    assert np.count_nonzero(diff) == 16 and diff.sum() == 0
    assert {abs(int(n)) for n in diff.flat if n} == {norm // 4096}
    assert R(int(abs(diff).sum()), 2 * norm) == R(1, 512)
    for sa, sb in product((2, 4), repeat=2):
        assert not np.any(cells((sa, -1), (sb, 1)) + cells((sa, 1), (sb, -1)))
    assert not np.any(cells((4, -1), (4, -1)))
    print(
        "Near/near: 16 of 256 bins differ for independently repeated graph vs separable states; TV 1/512."
    )
    print("Anticorrelated on/off switching: all 256 cells agree in all four spacing settings.")


def calibration_from_positive_effects():
    # Projectors on 0, 1, + independently span the real one-coin effects.
    probes = [(I + Z) / 2, (I - Z) / 2, (I + X) / 2]
    dual = [probes[0] - X / 2, probes[1] - X / 2, X]
    assert sp.Matrix([[(p * d).trace() for d in dual] for p in probes]) == sp.eye(3)
    assert (
        sp.simplify(sum(max(abs(v) for v in d.eigenvals()) for d in dual) - (2 + sp.sqrt(2))) == 0
    )
    rows = [kron(a, b) for a, b in product(probes, repeat=2)]
    assert sp.Matrix([list(m) for m in rows]).rank() == 9
    assert all((m * LOCAL_Y).trace() == 0 for m in rows)
    effects = propagated(2, -1)
    vmin = 2 * (sp.sqrt(2) - 1)
    s = sp.symbols("s", real=True)
    for (u, v), E in effects.items():
        coeff = (64 * E * LOCAL_Y).trace() / 4
        if abs(u) == 3 or abs(v) == 3:
            assert coeff == 0
            # A real product vector with zero probability must remain in the PSD kernel.
            # Here the extreme-offset kernel contains a product of X eigenvectors.
            assert any(
                E * kron(sp.Matrix([1, i]), sp.Matrix([1, j])) == sp.zeros(4, 1)
                for i, j in product((-1, 1), repeat=2)
            )
            continue
        assert coeff == -4 * u * v and E.is_positive_definite
        # s is shift at u*v=+1. Reflected cells use the opposite sign.
        poly = (64 * E + s * u * v * LOCAL_Y).det()
        assert sp.expand(poly - (s + 4) ** 2 * (s * s - 24 * s + 16)) == 0
    for gain in (vmin, 1, 2):
        alt = {k: E + (gain - 1) * (E * LOCAL_Y).trace() * LOCAL_Y / 4 for k, E in effects.items()}
        assert sum(alt.values(), sp.zeros(4)) == sp.eye(4)
        assert all(m.is_positive_semidefinite for m in alt.values())
        assert all(
            ((alt[k] - E) * P).trace().simplify() == 0 for k, E in effects.items() for P in rows
        )
        assert (4 * parity_mean(alt) + gain * LOCAL_Y).applyfunc(sp.expand) == sp.zeros(4)
    cell = effects[-1, -1]
    for gain in (0, R(4, 5), R(21, 10)):
        assert (
            cell + (gain - 1) * (cell * LOCAL_Y).trace() * LOCAL_Y / 4
        ).is_positive_semidefinite is False
    print(
        "Product-probe calibration of the full near histogram: sharp YY gain range [2(sqrt(2)-1), 2]."
    )
    print(
        "Factorized real detectors: the ideal measured W=1/16 yields W>=1/64 over this entire range."
    )

    # Finite per-probe probability tolerance. Infeasible endpoints delimit an interval
    # because the PSD cone is convex and contains the nominal shift zero.
    eta = R(1, 100000)
    radius = 12 * eta
    g_lo, g_hi = R(4, 5), R(21, 10)
    for (u, v), E in effects.items():
        if max(abs(u), abs(v)) == 3:
            shifts = (-R(1, 128), R(1, 128))
        else:
            shifts = tuple((g - 1) * (E * LOCAL_Y).trace() / 4 for g in (g_lo, g_hi))
        assert all(
            (E + radius * sp.eye(4) + s * LOCAL_Y).is_positive_semidefinite is False for s in shifts
        )
    lower, upper = g_lo - R(48, 128), g_hi + R(48, 128)
    error = 64 * radius
    assert lower == R(17, 40) and upper == R(99, 40)
    witness_bound = (R(1, 16) - 2 * upper * error - error**2) / upper**2
    assert witness_bound > R(39, 10000)
    print(
        "Calibration tolerance 1e-5 per cell/probe: W>0.0039 for exact ideal science means and trusted far read."
    )


def shared_detector_with_exact_local_calibration(K, rest):
    """Retain every marginal effect while a common detector sign biases the score."""
    near = propagated(2, -1)
    zero = (I + Z) / 2
    plus = (I + X) / 2
    inputs = [kron(zero, zero), kron(plus, plus)]
    state = kron(*inputs)
    assert (state * (K + rest)).trace() == 0
    flags = []
    for projector in inputs:
        by_sign = []
        for theta in (-1, 1):
            conditional = {
                (u, v): effect + theta * u * v * projector / 64 if abs(u) == abs(v) == 1 else effect
                for (u, v), effect in near.items()
            }
            assert sum(conditional.values(), sp.zeros(4)) == sp.eye(4)
            assert all(effect.is_positive_semidefinite for effect in conditional.values())
            assert 4 * parity_mean(conditional) == -LOCAL_Y + theta * projector / 4
            by_sign.append(conditional)
        assert all(
            by_sign[0][cell] + by_sign[1][cell] == 2 * effect for cell, effect in near.items()
        )
        flags.append([4 * parity_mean(panel) for panel in by_sign])
    observed = sum((kron(fa, fb) for fa, fb in zip(*flags)), sp.zeros(16)) / 2
    assert observed == K + state / 16
    assert (state * (observed + rest)).trace() == R(1, 16)
    # An independently prepared four-zero probe has ideal near product zero.
    four_zero = kron(zero, zero, zero, zero)
    assert (four_zero * K).trace() == 0
    assert (four_zero * observed).trace() == R(1, 64)
    print(
        "Exact marginal histograms on every local probe: a shared sign fakes the full 1/16 score."
    )
    print("Four zero rails in a joint calibration read 1/64 for this counterfeit and zero ideally.")


if __name__ == "__main__":
    calibration_checks()
    print(
        "Three ticks: native path tables match propagated amplitudes; phase and unread pointer controls pass."
    )
    K, rest = full_score()
    noisy_response(K, rest)
    histogram_checks(rest, K)
    calibration_from_positive_effects()
    shared_detector_with_exact_local_calibration(K, rest)
