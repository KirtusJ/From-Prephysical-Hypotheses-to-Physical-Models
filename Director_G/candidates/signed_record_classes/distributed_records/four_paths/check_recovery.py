"""Exact algebra for four tagged arms, a protected reference, and the native writer."""
from itertools import combinations

import sympy as sp

I = sp.I
sqrt = sp.sqrt
H = sp.Matrix([[1, 1], [1, -1]]) / sqrt(2)
X = sp.Matrix([[0, 1], [1, 0]])
Z = sp.diag(1, -1)
S = sp.diag(1, I)
T = sp.diag(1, (1 + I)/sqrt(2))
one = sp.eye(2)
zero = one[:, 0]


def equal(left, right):
    assert sp.simplify(left - right) == sp.zeros(*left.shape)


def native_writer():
    # Entries within each tick have one common nonzero magnitude, on every arm.
    # The product R Z R† equals H with its global phase fixed.
    R = sp.simplify(S * H * T * H * S.H)
    equal(R * Z * R.H, H)
    blocks = []
    for arm in range(4):
        prepare_one = X if arm == 1 else one
        controlled_z = Z if arm >= 2 else one
        final_s = S if arm == 3 else one
        block = sp.simplify(final_s * R * controlled_z * R.H * prepare_one)
        blocks.append(block)
    W = sp.diag(*blocks)
    equal(W.H * W, sp.eye(8))
    marks = [U * zero for U in (one, X, H, S * H)]
    # Choi launch with two path-address bits and an untouched four-level reference.
    incident = sp.zeros(32, 1)
    tagged = sp.zeros(32, 1)
    for arm, mark in enumerate(marks):
        offset = 2 * (4 * arm + arm)
        incident[offset, 0] = sp.Rational(1, 2)
        tagged[offset:offset+2, 0] = mark / 2
    full = sp.kronecker_product(sp.eye(4), W)
    equal(full * incident, tagged)
    equal(full.H * tagged, incident)
    return marks


def directions_and_scores():
    x, y, z = sp.eye(3).columnspace()
    native = (z, -z, x, y)
    frame = sum(((a-b) * (a-b).T for a, b in combinations(native, 2)), sp.zeros(3))
    assert frame == sp.Matrix([[3, -1, 0], [-1, 3, 0], [0, 0, 8]])
    assert sorted(frame.eigenvals()) == [2, 4, 8]
    for triple in combinations(native, 3):
        a, b, c = triple
        normal = (b-a).cross(c-a)
        assert normal.norm() > 0 and normal.dot(a) == normal.dot(b) == normal.dot(c)
    direction = (x+y)/sqrt(2)
    lower = sum(sum(sqrt((1 + sign*direction.dot(tag))/2) for tag in native)**2
                for sign in (1, -1)) / 16
    assert sp.simplify(sp.expand(lower) - (1+sp.cos(sp.pi/8))/2) == 0
    tetra = [sp.Matrix(v)/sqrt(3) for v in ((1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1))]
    assert sum(tetra, sp.zeros(3, 1)) == sp.zeros(3, 1)
    assert sum((v*v.T for v in tetra), sp.zeros(3)) == 4*sp.eye(3)/3
    score = sum(sum(sqrt((1 + outcome.dot(tag))/2) for tag in tetra)**2
                for outcome in tetra) / 32
    assert sp.simplify(score - (2+sqrt(3))/4) == 0
    # Check the scalar majorant identity including its denominator.
    v, s = sp.symbols("v s", real=True)
    difference = (1+v**2)/2 - (v**2-1)**2/(2*(1+s)**2) - v
    assert sp.factor(2*(1+s)**2*difference - (v-1)**2*((1+s)**2-(1+v)**2)) == 0
    print(f"Tetrahedron {float(score):.12f}; asymmetric optimal binary protocol "
          f"{float(lower):.12f}; coherent inverse 1.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    native_writer()
    directions_and_scores()
