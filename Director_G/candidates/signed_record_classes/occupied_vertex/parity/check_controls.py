"""Two-bit compression, eighth-root witnesses and the finite-alphabet rival."""
import numpy as np
import sympy as sp


def test_compression():
    rng = np.random.default_rng(115)
    x_gate = np.array([[0, 1], [1, 0]])
    identity = np.eye(2)
    cnot = np.zeros((4, 4))
    cnot[:2, :2], cnot[2:, 2:] = identity, x_gate
    cases = [np.array(row, complex) for row in ([1, 0, 1j, 0], [1, 0, 0, 1], [0, 0, 1, 2j])]
    cases.extend(rng.normal(size=4) + 1j * rng.normal(size=4) for _ in range(180))
    worst = 0.
    for psi in cases:
        psi = psi / np.linalg.norm(psi)
        row0, row1 = psi.reshape(2, 2)
        if np.linalg.norm(row0) == 0 or np.linalg.norm(row1) == 0:
            assert abs(np.linalg.det(psi.reshape(2, 2))) < 1e-15
            continue
        v0, v1 = row0 / np.linalg.norm(row0), row1 / np.linalg.norm(row1)
        overlap = np.vdot(v1, v0)
        phase = np.exp(-1j * np.angle(overlap))
        difference = v1 - phase * v0
        if np.linalg.norm(difference) < 1e-12:
            reflection = 2 * np.outer(v1, v1.conj()) - identity
        else:
            axis = difference / np.linalg.norm(difference)
            reflection = identity - 2 * np.outer(axis, axis.conj())
        _, ref_basis = np.linalg.eigh(reflection)
        _, x_basis = np.linalg.eigh(x_gate)
        change = ref_basis @ x_basis.conj().T
        assert np.linalg.norm(change @ x_gate @ change.conj().T - reflection) < 1e-12
        compressed = psi.copy()
        for tick in (np.kron(identity, change.conj().T), cnot, np.kron(identity, change)):
            assert np.all(tick[:2, 2:] == 0) and np.all(tick[2:, :2] == 0)
            compressed = tick @ compressed
        rows = compressed.reshape(2, 2)
        residual = max(abs(np.linalg.det(rows)),
                       abs(np.linalg.norm(rows[1]) - np.linalg.norm(row1)))
        worst = max(worst, residual)
    assert worst < 5e-14
    print(f"Product compression across {len(cases)} input waves: worst residual {worst:.3g}")


def test_native():
    root = (1 + sp.I) / sp.sqrt(2)
    h = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)
    t = sp.diag(1, root)
    s = sp.diag(1, sp.I)
    # V sends Z to Y; V T V† is a rotation about Y through pi/4 up to global phase.
    v = s * h
    rotate = sp.simplify(v * t * v.H)
    cz = sp.diag(1, 1, 1, -1)
    c_h = sp.simplify(sp.kronecker_product(sp.eye(2), rotate) * cz
                      * sp.kronecker_product(sp.eye(2), rotate.H))
    assert sp.simplify(c_h - sp.diag(sp.eye(2), h)) == sp.zeros(4)
    reverse_cnot = sp.eye(4)[:, [0, 3, 2, 1]]
    start = sp.eye(4)[:, 0]
    prepared = sp.simplify(reverse_cnot * c_h * sp.kronecker_product(h, sp.eye(2)) * start)
    target = sp.Matrix([1 / sp.sqrt(2), sp.Rational(1, 2), sp.Rational(1, 2), 0])
    assert sp.simplify(prepared - target) == sp.zeros(4, 1)
    # The field automorphism sends the native phase root to its negative and H to -H.
    for diag, expected in ((t, (2 + sp.sqrt(2)) / 4),
                           (sp.diag(1, -root), (2 - sp.sqrt(2)) / 4)):
        bright = (h * diag * h)[0, 0]
        assert sp.simplify(bright * sp.conjugate(bright) - expected) == 0
    # Repeated native controls, using exact arithmetic in Q(sqrt(2),i).
    for sign in (1, -1):
        a, b = sp.Integer(1), sp.Integer(0)
        for _ in range(17):
            phase_b = sign * root * b
            a, b = (sp.expand((a + phase_b) / sp.sqrt(2)),
                    sp.expand((a - phase_b) / sp.sqrt(2)))
        prob = sp.simplify(b * sp.conjugate(b))
        assert prob == (179 - sign * 126 * sp.sqrt(2)) / 512
    print("Exact native sparse preparation and conjugate H T H probabilities verified.")
    print("17 repetitions of H T: output-one rates (179 +/- 126 sqrt(2))/512.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test_compression()
    test_native()
