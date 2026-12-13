"""Three coherent circulations of a single plaquette, with identical Gauss reads."""
from sympy import I, Matrix, Rational, diag, eye, simplify, sqrt, zeros
from check_records import charges, configs

w = (-1 + I * sqrt(3)) / 2
cycle = Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
gate = (eye(3) + w * (cycle + cycle**2)) / sqrt(3)
assert (gate.H * gate).applyfunc(simplify) == eye(3)
launch = diag(1, 0, 0)
coherent = (gate * launch * gate.H).applyfunc(simplify)
electric_mix = diag(*coherent.diagonal())
assert electric_mix == eye(3) / 3
assert (gate.H * coherent * gate - launch).applyfunc(simplify) == zeros(3)
assert simplify((gate.H * electric_mix * gate)[0, 0]) == Rational(1, 3)

for sector in (0, 1):
    # Incrementing the left height circulates the four links of its plaquette.
    fields = configs(sector)[::3]
    assert len(set(fields)) == 3
    assert len({charges(field) for field in fields}) == 1
    assert all((field[0] + field[4]) % 3 == sector for field in fields)
print("Identical electric histograms and cut labels. Return after inverse: 1 vs 1/3.")
