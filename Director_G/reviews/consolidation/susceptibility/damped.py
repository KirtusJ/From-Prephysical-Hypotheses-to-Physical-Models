"""Exact complex-frequency observations for strictly dissipative scalar media."""
from sympy import I, Rational, cancel, prod, symbols

s = symbols("s")
nodes = (2, 3, 5, 6, 8)
numerator = ((s-1)**2 + 1) * ((s-4)**2 + 4)
probe_points = (1+I, 4+2*I)


def residues(a):
    poles = (a, *nodes)
    return {b: numerator.subs(s, b) / prod(c-b for c in poles if c != b)
            for b in poles}


half = Rational(1, 2)
baseline = {b: 1+abs(residues(half)[b]) for b in nodes}
reference = sum(f/(b-s) for b, f in baseline.items())
for n in (2, 8, 32, 128):
    a = Rational(1, n)
    increments = residues(a)
    assert sum(increments.values()) == 0
    weights = {b: baseline.get(b, 0)+inc for b, inc in increments.items()}
    assert all(f > 0 for f in weights.values())
    response = sum(f/(b-s) for b, f in weights.items())
    for point in probe_points:
        assert cancel(response.subs(s, point)-reference.subs(s, point)) == 0
        assert cancel(reference.subs(s, point)).as_real_imag()[1] > 0
    difference = cancel(response-reference)
    assert cancel(difference - numerator/prod(b-s for b in increments)) == 0
    assert difference.subs(s, 0) == Rational(n, 36)
    print(f"n={n}: static excess {difference.subs(s, 0)}, probes and strength unchanged")
