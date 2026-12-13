"""Exact first-order spectra of two finite spinor walks (SymPy)."""

from collections import Counter
from itertools import product
from math import prod
from sympy import I, Matrix, cos, diag, eye, pi, simplify, sin, sqrt, symbols, zeros

one = eye(2)
X, Y, Z = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1)
pauli = (X, Y, Z)
H = Matrix([[1, 1], [1, -1]]) / sqrt(2)
S = diag(1, I)


def at_node(factors, point, phase=1):
    """Factors are (Pauli generator, momentum index x/y/z, integer shift)."""
    rotations = []
    for axis, index, count in factors:
        angle = count * point[index]
        rotations.append(cos(angle)*one + I*sin(angle)*axis)
    value = simplify(phase * prod(rotations, start=one))
    assert value == one or value == -one
    jacobian = zeros(3)
    for col in range(3):
        derivative = zeros(2)
        for n, (axis, index, count) in enumerate(factors):
            if index == col:
                terms = rotations.copy()
                terms[n] = I*count*axis*terms[n]
                derivative += phase * prod(terms, start=one)
        tangent = simplify(value.H*derivative/I)
        assert tangent.trace() == 0 and tangent == tangent.H
        for row, axis in enumerate(pauli):
            jacobian[row,col] = simplify((axis*tangent).trace()/2)
    return value[0,0], jacobian


# Every factor is a real-space signed permutation Z_j(n) or H Z_j(n) H.
assert H*Z*H == X
real_walk = [(Z,2,4), (Z,2,1), (X,1,4), (Z,2,-1), (X,0,4)]
for sign in (-1, 1):
    value, jac = at_node(real_walk, (0,0,sign*pi/4), phase=-1)
    assert value == 1 and jac == diag(4, -4*sign, 4)
    print("real valley kz =", sign*pi/4, "Jacobian =", jac.diagonal(), "det =", jac.det())

# Euler walk W=exp(i kz Z) exp(i ky Y) exp(i kx X).
cx, cy, cz, sx, sy, sz = symbols("cx cy cz sx sy sz", real=True)
W = (cz*one+I*sz*Z)*(cy*one+I*sy*Y)*(cx*one+I*sx*X)
assert (W.trace()/2).expand() == cx*cy*cz - sx*sy*sz
# By Cauchy-Schwarz in (cz,sz), unit trace magnitude requires
# cx^2 cy^2+sx^2 sy^2=1, hence sx^2 cy^2+cx^2 sy^2=0.
# This forces x,y both 0 modulo pi or both pi/2 modulo pi. The trace
# formula then forces z to lie in the matching set, exhausting the torus.
euler_walk = [(Z,2,1), (Y,1,1), (X,0,1)]
counts = Counter()
for angles, orientation in (((-pi,0),1), ((-pi/2,pi/2),-1)):
    for point in product(angles, repeat=3):
        value, jac = at_node(euler_walk, point)
        assert jac == diag(1,orientation,1)
        counts[value, jac.det()] += 1
assert counts == Counter({(v,h):4 for v,h in product((-1,1), repeat=2)})
print("Euler nodes, keyed by (central sign, orientation):", sorted(counts.items()))

# With u_j=exp(i k_j), the Y shift really is S H Z_y H S^dagger.
ux,uy,uz = symbols("ux uy uz", nonzero=True)
Dx,Dy,Dz = (diag(u,1/u) for u in (ux,uy,uz))
word = Dz*S*H*Dy*H*S.H*H*Dx*H
ticks4 = (Dz*S*H, Dy*H, S.H*H*Dx, H)
phase8 = (1+I)/sqrt(2)
ticks3 = (Dz*S*H, Dy*(one+I*X)/sqrt(2), Dx*H)
assert simplify(prod(ticks4,start=one)-word) == zeros(2)
assert simplify(prod(ticks3,start=one)-phase8*word) == zeros(2)
coefficient = word[0,0].expand().coeff(ux,1).coeff(uy,1).coeff(uz,1)
assert coefficient == (1-I)/4
for h_count in range(4):
    # With h balanced layers the scaled Laurent coefficients are Gaussian integers.
    real, imag = (coefficient*sqrt(2)**h_count).as_real_imag()
    assert not (real.is_integer and imag.is_integer)
print("Euler word: exactly four balanced ticks; three up to phase", phase8)
