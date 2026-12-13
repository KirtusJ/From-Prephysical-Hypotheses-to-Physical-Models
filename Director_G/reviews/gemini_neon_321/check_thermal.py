"""Exact checks for the OP-22 two-copy thermal witness. Requires Python 3.9+ and SymPy.

Run from any directory with python check_thermal.py (use the path to this file).
The last section prints numerical temperatures in units of J/k_B for J > 0.
"""

from itertools import combinations, combinations_with_replacement, product

import sympy as sp


t = sp.symbols("t", real=True)
quartic = sp.Poly(t**4 - 4*t**2 + 12*t - 5, t)
lower, upper = sp.Rational(49, 100), sp.Rational(1, 2)
contact_facet = (1, -1, 2, -4)
expected_facets = {
    (-2, -1, -1, -1), (-2, 1, 1, -3),
    (-1, 1, 0, -4), (-1, 1, 2, -4),
    (1, -1, -4, -4), contact_facet, (1, 0, 0, -1),
}


def at_contact(poly):
    """Remainder at the algebraic contact, using its minimal polynomial."""
    return sp.rem(sp.expand(poly), quartic.as_expr(), t)


def coordinates(cell):
    """K, V and S=d1+d2 on a D-eigenvalue pair."""
    u, v = cell
    cu, cv = (1 if u else -1), (1 if v else -1)
    return sp.Matrix([cu*cv, (u-1)*(v-1), u+v])


def check_facets():
    # Twice a feasible table is a two-unit bipartite network flow. Integer
    # capacities (1,2,1) on rows and columns imply integral flow vertices.
    cells = list(product((-2, 0, 2), repeat=2))
    points = set()
    for first, second in combinations_with_replacement(cells, 2):
        if any(u == v and u != 0 for u, v in zip(first, second)):
            continue
        points.add(tuple((coordinates(first) + coordinates(second)) / 2))
    assert len(points) == 15
    points = [sp.Matrix(p) for p in sorted(points)]
    assert sp.Matrix.hstack(*(p-points[0] for p in points[1:])).rank() == 3

    # All projected coordinates are integers. Three non-collinear generators
    # determine each supporting plane of this full-dimensional polytope.
    assert all(x.is_Integer for point in points for x in point)
    facets = set()
    for a, b, c in combinations(points, 3):
        normal = (b-a).cross(c-a)
        if normal.is_zero_matrix:
            continue
        offsets = [normal.dot(point-a) for point in points]
        if min(offsets) >= 0:
            normal = -normal
        elif max(offsets) > 0:
            continue
        row = (*normal, -normal.dot(a))
        divisor = sp.igcd(*row)
        facets.add(tuple(x // divisor for x in row))
    assert facets == expected_facets

    thermal = sp.Matrix([t**4, (2*t-1)**2, 4*t, 1])
    for row in sorted(facets):
        polynomial = sp.Poly(sp.Matrix(row).dot(thermal), t)
        if row == contact_facet:
            assert polynomial == quartic
        else:
            assert polynomial.count_roots(lower, upper) == 0
            assert polynomial.eval(lower) < 0
    print("15 projected generators, seven facets (K,V,S,1); only W touches at t*.")
    for row in sorted(facets):
        print("  ", row)


def check_contact():
    identity = sp.eye(2)
    x = sp.Matrix([[0, 1], [1, 0]])
    y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    z = sp.diag(1, -1)
    paulis = {"I": identity, "X": x, "Y": y, "Z": z}
    kron = sp.kronecker_product
    eye = sp.eye(4)
    a_op, b_op, c_op = kron(x, z), kron(z, x), kron(y, y)
    d_op = a_op + b_op
    assert a_op*b_op == c_op and d_op**2 == 2*eye + 2*c_op

    plus, minus = (eye+d_op+c_op)/4, (eye-d_op+c_op)/4
    zero = eye - plus - minus
    projectors = (plus, zero, minus)
    assert [p.rank() for p in projectors] == [1, 2, 1]
    assert all(p**2 == p for p in projectors)
    atoms = (plus, zero/2, minus)
    assert all(p.trace() == 1 for p in atoms)

    # Rows and columns are ordered (+,0,-). The isolating interval below
    # gives b>0, c>0 and a>lower-1/4>0, hence table is a probability law.
    b = (1-t**4)/4
    a, c = t-b, sp.Rational(1, 2)-t
    table = sp.Matrix([[a,b,c], [b,a,0], [c,0,0]])
    ones = sp.ones(3, 1)
    assert table == table.T and sum(table) == 1
    assert table*ones == sp.Matrix([sp.Rational(1, 2), t, c])
    # Splitting the rank-two sector gives graph-Bell weights (1/2,t/2,t/2,c).
    # Their maximum is 1/2 in our isolating interval. Check the partial
    # transpose explicitly: each eigenvalue is 1/2 minus one Bell weight.
    marginal = plus/2 + t*zero/2 + c*minus
    partial_transpose = sp.Matrix(4, 4, lambda i, j:
        marginal[2*(i//2) + j%2, 2*(j//2) + i%2])
    h = sp.symbols("h")
    assert sp.expand(partial_transpose.charpoly(h).as_expr()
                     - h*(h-t)*(h-(1-t)/2)**2) == 0

    d = sp.Matrix([2, 0, -2])
    parity = sp.Matrix([1, -1, 1])
    measured = ((parity.T*table*parity)[0], ((d-ones).T*table*(d-ones))[0],
                (d.T*table*ones)[0], (ones.T*table*d)[0])
    target = (t**4, (2*t-1)**2, 2*t, 2*t)
    assert all(at_contact(observed-wanted) == 0
               for observed, wanted in zip(measured, target))
    print("Contact counterfeit has PPT two-qubit marginals; K, V, d1, d2 match.")

    # Compare every Pauli coefficient in copy order A1,B1,A2,B2.
    thermal = (eye + t*d_op + t**2*c_op)/4
    fidelity = (plus*thermal).trace().expand()
    assert sp.expand(fidelity - (1+t)**2/4) == 0
    critical_t = sp.sqrt(2) - 1
    assert sp.simplify(fidelity.subs(t, critical_t)) == sp.Rational(1, 2)
    assert 0 < critical_t < lower < upper == sp.Rational(1, 2)
    # A trusted measurement of single-copy YY gives 4*P+ = I+D+YY.
    # In positive temperature order, t decreases as T increases.
    responses = {}
    for left, right in product(paulis, repeat=2):
        op = kron(paulis[left], paulis[right])
        responses[left+right] = (sp.Matrix([(op*atom).trace() for atom in atoms]),
                                 (op*thermal).trace())
    differing = {}
    real_count = 0
    for first, second in product(responses, repeat=2):
        u, eu = responses[first]
        v, ev = responses[second]
        delta = at_contact((u.T*table*v)[0] - eu*ev)
        if delta != 0:
            differing[first, second] = delta
        # A two-qubit Pauli word is real symmetric exactly when it has
        # even Y parity. Each station sees one factor from each copy.
        if all((first[site]+second[site]).count("Y") % 2 == 0 for site in (0, 1)):
            real_count += 1
            assert delta == 0
    single_delta = 1 - 2*t - t**2
    mixed_delta = 2 - 5*t + 2*t**2 - t**3
    expected = {}
    for word, delta in (("II", single_delta), ("XZ", mixed_delta), ("ZX", mixed_delta)):
        expected["YY", word] = expected[word, "YY"] = delta
    assert differing == expected
    assert len(responses)**2 == 256 and real_count == 100
    print("256 coefficients compared, six hidden differences, 100 real station pairs match.")

    # Independent real Pauli conjugations at station A flip the stabilizer
    # signs separately. Apply independent copies of this channel to extend
    # the counterfeit to t = r*t* for every r in [0,1].
    r = sp.symbols("r", real=True)
    no_flip, flip = (1+r)/2, (1-r)/2
    operations = [(kron(op, identity), probability) for op, probability in
                  ((identity, no_flip**2), (x, flip*no_flip),
                   (z, flip*no_flip), (x*z, flip**2))]
    assert sum(weight for _, weight in operations).expand() == 1
    for obs, gain in ((eye, 1), (a_op, r), (b_op, r), (c_op, r**2)):
        output = sum((weight*op.T*obs*op for op, weight in operations), sp.zeros(4))
        assert (output-gain*obs).applyfunc(sp.expand) == sp.zeros(4)
    print("Real local sign-flip channel extends the counterfeit to 0 <= t <= t*.")


def print_temperatures():
    # The algebraic isolation and facet/PPT checks above use no floating point.
    root = next(z for z in sp.real_roots(quartic) if lower < z < upper)
    def temperature(u):
        return 1/sp.atanh(u)
    baseline = temperature(sp.Rational(1, 2))
    cutoff = temperature(root)
    critical = temperature(sp.sqrt(2)-1)
    covered = 100*cutoff/critical
    shift = 100*(cutoff/baseline-1)
    print("Numerical comparisons (temperatures in J/k_B):")
    for name, value in [("t*", root), ("T at t=1/2", baseline),
                        ("T*", cutoff), ("Tc", critical),
                        ("detected length (%)", covered), ("missed length (%)", 100-covered),
                        ("T* increase over baseline (%)", shift)]:
        print(f"  {name}: {float(value.evalf(25)):.10f}")
    print("For positive T: detected (0,T*), entangled (0,Tc), missed [T*,Tc).")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled (omit -O).")
    assert quartic.is_irreducible and quartic.count_roots(0, 1) == 1
    assert quartic.eval(lower) < 0 < quartic.eval(upper)
    check_facets()
    check_contact()
    print_temperatures()
