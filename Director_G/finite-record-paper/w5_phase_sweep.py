"""Cross-check the five-step phase sweep for the unrecorded walk vs fair paths."""
from cmath import exp
from collections import defaultdict
from itertools import product
from math import pi
from w5_single_setting import weights

def discrepancy(k):
    amps = {(0, 1): 1}
    for tick in range(5):
        following = defaultdict(complex)
        for (x, rail), a in amps.items():
            phase = exp(-2j*pi*k*weights[x+4]/64)
            for step in (-1, 1):
                sign = -1 if rail == step == -1 else 1
                following[x+step, step] += sign * phase * a
        amps = following
    # At site +1 the classical count is ten out of 32 paths.
    return sum(abs(a)**2 for (x,_), a in amps.items() if x == 1) - 10

values = [discrepancy(k) for k in range(64)]
assert max(abs(v-values[-k % 64]) for k,v in enumerate(values)) < 1e-10
energies = sum(v*v for v in values)/64
# Independent path-pair expansion, computed with integers before any phase
# evaluation. Orthogonality predicts its coefficient energy as the mean.
paths = defaultdict(list)
for word in product((-1, 1), repeat=5):
    x, rail, exponent, sign = 0, 1, 0, 1
    for step in word:
        exponent += weights[x+4]
        if step == rail == -1:
            sign = -sign
        x, rail = x + step, step
    if x == 1:
        paths[rail].append((exponent, sign))

coefficients = defaultdict(int)
coefficients[0] = -10
for group in paths.values():
    for u, sign_u in group:
        for v, sign_v in group:
            coefficients[(u-v) % 64] += sign_u * sign_v
exact_energy = sum(value**2 for value in coefficients.values())
assert exact_energy == 24
assert abs(energies-exact_energy) < 1e-10
assert max(abs(v) for v in values[:33]) >= 1-1e-10
print(f"Scaled mean square {energies:.9f}; maximum probability gap {max(map(abs,values[:33]))/32:.9f}")
