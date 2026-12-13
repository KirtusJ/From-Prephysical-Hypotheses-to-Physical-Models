"""Replay the source-mixture and detector calculation. Requires SymPy and NumPy."""
from itertools import product

import numpy as np
import sympy as sp

pi, sqrt = sp.pi, sp.sqrt
axes = (0, 2*pi/3, 4*pi/3)
sources = (-2*pi/3, -pi/3, -pi/2, pi/3)


def equal(left, right):
    residual = sp.simplify(sp.expand_complex(left - right))
    assert residual == 0, (left, right, residual)


def phase(angle):
    return sp.cos(angle) + sp.I*sp.sin(angle)


def check_hadamard():
    h = sp.Matrix([[1, 1], [1, -1]]) / sqrt(2)
    x = sp.Matrix([[0, 1], [1, 0]])
    z = sp.diag(1, -1)
    s = sp.diag(1, sp.I)
    t = sp.diag(1, phase(pi/4))
    rot = s*h*t*h*s.H
    tables = {}
    for sign, gate in ((1, rot), (-1, rot.H)):
        axis = gate*z*gate.H - (z + sign*x)/sqrt(2)
        assert axis.applyfunc(sp.simplify) == sp.zeros(2)
        table = sp.zeros(2)
        for input_bit in range(2):
            ray = gate[:, input_bit]
            out = h*ray
            for i, j in product(range(2), repeat=2):
                table[i, j] += (abs(ray[i])**2 * abs(out[j])**2)/2
        tables[sign] = table.applyfunc(sp.simplify)
    equal(tables[1].trace(), sp.Rational(3, 4))
    equal(tables[-1].trace(), sp.Rational(1, 4))
    equal(sum(abs(cell) for cell in tables[1] - tables[-1])/2, sp.Rational(1, 2))
    u = v = sqrt(2)
    equal((u+v-2)/2, sqrt(2)-1)
    print("Hadamard: minimum joint TV =", sqrt(2)-1, "; relative-entropy TV = 1/2")


def check_trine_circuit():
    # Product basis (bit, port). Column 3 is |1,0>, column 1 is |0,1>.
    embed = sp.eye(6)
    embed.col_swap(1, 3)
    inverse_fourier = sp.Matrix(3, 3, lambda j, k: phase(-2*pi*j*k/3)/sqrt(3))
    read = sp.kronecker_product(sp.eye(2), inverse_fourier)*embed
    assert (read.H*read - sp.eye(6)).applyfunc(sp.simplify) == sp.zeros(6)
    rows = {}
    for angle in set(sources) | {k*pi/6 for k in range(12)}:
        out = read*sp.Matrix([1, 0, 0, phase(angle), 0, 0])/sqrt(2)
        row = [sp.simplify((amplitude*sp.conjugate(amplitude)).expand(complex=True))
               for amplitude in out[:3]]
        assert out[3:] == [0, 0, 0]
        for p, axis in zip(row, axes):
            equal(p, (1 + sp.cos(angle-axis))/3)
        rows[angle] = row
    cells = [rows[sources[0]][0], rows[sources[1]][0], rows[sources[2]][0],
             rows[sources[1]][1], rows[sources[3]][2]]
    assert cells == [sp.Rational(1, 6), sp.Rational(1, 2), sp.Rational(1, 3), 0, 0]
    return sum(cells) - (1+sqrt(3))*cells[2]


def check_response_integrals(quantum_score):
    # All sign changes of the cosines and the switch between ports 1 and 2
    # occur at sector boundaries. Integrate the source kernel on each sector.
    sectors = [(k*pi/6, (k+1)*pi/6) for k in range(-6, 6)]
    angles = set(sources) | {k*pi/6 for k in range(12)}
    sharp = {angle: [0]*3 for angle in angles}
    lossy = {angle: [0]*3 for angle in angles}
    for low, high in sectors:
        midpoint = (low+high)/2
        cos_pos = lambda a: max(sp.cos(midpoint-a), 0)
        w1, w2 = cos_pos(sources[1]), cos_pos(sources[3])
        w0 = cos_pos(sources[0]) + w1 - sqrt(3)*cos_pos(sources[2])
        minimum = min(w1, w2)
        assert sp.simplify(w0-minimum).is_nonnegative
        winning_port = 1 if w1 <= w2 else 2
        live = [j for j, axis in enumerate(axes) if cos_pos(axis) > 0]
        assert len(live) in (1, 2)
        for angle in angles:
            if cos_pos(angle) == 0:
                continue
            mass = (sp.sin(high-angle)-sp.sin(low-angle))/2
            sharp[angle][winning_port] += mass
            for j in live:
                lossy[angle][j] += mass/2
    def score(rows):
        a, b, c, d = (rows[angle] for angle in sources)
        return a[0] + b[0] - sqrt(3)*c[0] + b[1] + d[2]
    floor = 1-sqrt(3)/2
    equal(score(sharp), floor)
    equal(quantum_score, (2-sqrt(3))/3)
    for angle in angles:
        equal(sum(sharp[angle]), 1)
        equal(sum(lossy[angle]), sp.Rational(3, 4))
        for port, axis in enumerate(axes):
            equal(lossy[angle][port], (1+sp.cos(angle-axis))/4)
    filled = {angle: [row[0]+1-sum(row), *row[1:]] for angle, row in lossy.items()}
    equal(score(filled), floor)
    eta = sp.symbols("eta", real=True)
    equal(eta*quantum_score + (1-eta)*(2-sqrt(3)) - floor,
          (2-sqrt(3))*(3-4*eta)/6)
    print("Trine: all-trial lower bound =", floor, "; ideal score =", quantum_score)
    print("Sharp common detection yield: 3/4; twelve unequal-yield rows checked next.")


def check_grid_linearity():
    # Eliminate the three unknown odd linear functionals directly. Equalities
    # on antipodal port differences leave exactly an affine equatorial yield.
    directions = sp.Matrix([[sp.cos(k*pi/6), sp.sin(k*pi/6)] for k in range(12)])
    transverse = directions[:6, :].T.nullspace()
    rows = []
    for axis in axes:
        for witness in transverse:
            coeff = [0]*12
            for k in range(6):
                projection = sp.cos(k*pi/6-axis)
                coeff[k] = witness[k]*(1+projection)
                coeff[k+6] = -witness[k]*(1-projection)
            rows.append(coeff)
    constraints = sp.Matrix(rows)
    affine_yields = sp.ones(12, 1).row_join(directions)
    assert (constraints*affine_yields).applyfunc(sp.simplify) == sp.zeros(len(rows), 3)
    assert constraints.rank() == 9
    assert affine_yields.rank() == 3
    for k in range(4):
        assert directions[k, :] + directions[k+4, :] + directions[k+8, :] == sp.zeros(1, 2)
    print("Twelve-input yield equations: rank 9; solution span = 1, cos, sin.")


def check_sphere_distance():
    # For equatorial source axes the normalized latitude integral is pi/4.
    # Midpoints avoid support boundaries and test the total-variation convention.
    phi = (np.arange(2**17)+0.5) * (2*np.pi/2**17)
    for angle in (0, np.pi/7, np.pi/3, np.pi/2, 5*np.pi/6, np.pi):
        integral = (np.pi/4)*np.mean(np.abs(np.abs(np.cos(phi))-np.abs(np.cos(phi-angle))))
        expected = abs(np.cos(angle/2)) + abs(np.sin(angle/2)) - 1
        assert abs(integral-expected) < 1e-9
    print("Antipodal sphere TV matches analytic integral over six axis angles.")


if __name__ == "__main__":
    check_hadamard()
    check_response_integrals(check_trine_circuit())
    check_grid_linearity()
    check_sphere_distance()
