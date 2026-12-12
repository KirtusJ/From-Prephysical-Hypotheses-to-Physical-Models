"""Exact two-qubit native-wave and hidden-history cross-check (SymPy)."""
from itertools import product
from math import comb
from sympy import I, Matrix, Rational, diag, eye, kronecker_product as tensor, simplify, sqrt


H = Matrix([[1, 1], [1, -1]]) / sqrt(2)
Z = diag(1, -1)
S = diag(1, I)
T = diag(1, (1 + I) / sqrt(2))
CNOT = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
start = Matrix([1, 0, 0, 0])
bell = CNOT * tensor(H, eye(2)) * start
wave00 = tensor(eye(2), S * H * T.H * H * S.H) * bell
update_a = tensor(H, eye(2))
update_b = tensor(eye(2), H * Z)
assert update_a * update_b == update_b * update_a
t = 1 / sqrt(2)
for i, j in product(range(2), repeat=2):
    wave = update_a**i * update_b**j * wave00
    probabilities = [simplify(a * a.conjugate()) for a in wave]
    target = [((1 + t * (-1)**(k+l+i*j))/4).expand()
              for k,l in product(range(2), repeat=2)]
    assert all(simplify(a - b) == 0 for a,b in zip(probabilities, target))
    print(f"Born {i}{j} (00,01,10,11):", probabilities)


e = (1 - t) / 2
r = simplify(e / (1 - e))
def transition(old, new):
    if old == 1:
        return 1 - new
    return r if new else 1-r


laws = [{}, {}]
for a0,b0,a1,b1 in product(range(2), repeat=4):
    u = a0 ^ b0
    v = 1 ^ a1 ^ b1
    m = a1 ^ b0
    w = a0 ^ b1
    assert u ^ v ^ m ^ w == 1
    start_mass = (e if u else 1-e) / 2
    key = a0,b0,a1,b1
    for law, middle in zip(laws, (m,w)):
        law[key] = simplify(start_mass * transition(u, middle) * transition(middle, v))
for law in laws:
    assert simplify(sum(law.values())) == 1
tv = simplify(sum(abs(laws[0][k] - laws[1][k]) for k in laws[0]) / 2)
assert simplify(tv - (4 - 5*sqrt(2)/2)) == 0
both_were_bad = sum(p for (a0,b0,a1,b1), p in laws[0].items()
                    if a0 != b0 and a1 == b0 and a1 == b1)
assert simplify(both_were_bad - e**2/(1-e)) == 0
conjugate = simplify(both_were_bad.subs(sqrt(2), -sqrt(2)))
assert conjugate > 1
print("Bernoulli kernel when previous edge correct:", r)
print("Markov optimum and history-dependent optimum:", tv, sqrt(2)-1)
print("Joint-history event and Galois conjugate:", simplify(both_were_bad), conjugate)

# Exact-marginal finite native samplers approaching the optimum. On each
# n-bit Hamming sphere biject the two first-bit classes with minimal overlap.
# Fresh flags supply the n-1 Bernoulli(e) inputs at every update. Such
# full-vertex reversible sampling need not factor between separated labs.
for n in (2, 4, 8, 16):
    adjacent = simplify(sum(
        Rational(comb(n, h) * (2*h - n), n) * e**h * (1-e)**(n-h)
        for h in range(n//2+1, n+1)))
    k1 = simplify(adjacent / e)
    k0 = simplify((e - adjacent) / (1-e))
    assert simplify((1-e)*k0 + e*k1 - e) == 0
    # The two laws exchange M and W. For unequal endpoints U,V, M=W.
    # For equal endpoints compare the two probabilities at M=0 versus 1.
    tv_native = simplify(abs((1-e)*(1-k0)**2 - e*(1-k1)**2)
                         + abs((1-e)*k0**2 - e*k1**2))
    assert tv_native > tv
    print(f"n={n} adjacent error overlap={float(adjacent):.9g}; TV={float(tv_native):.9g}")
