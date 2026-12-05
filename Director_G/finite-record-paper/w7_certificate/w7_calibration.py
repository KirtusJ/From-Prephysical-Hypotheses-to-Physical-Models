"""Numerical cross-check of the analytic phase calibration bound."""
from collections import defaultdict
from cmath import exp
from itertools import product
from math import pi
from random import Random

from w7_phase_response import MASKS, POSITIONS


def propagate(binary, error, scale):
    state = {(0, 1, 0): 1}
    for tick in range(1, 8):
        updated = defaultdict(complex)
        for (site, rail, tag), value in state.items():
            if site in binary:
                value = -value
            value *= exp(-1j * scale * error[tick, site])
            updated[site+1, 1, tag] += value
            updated[site-1, -1, tag ^ MASKS.get(tick, {}).get(site-1, 0)] += rail * value
        state = updated
    law = defaultdict(float)
    for (site, rail, tag), value in state.items():
        law[site] += abs(value)**2/128
    return [law[x] for x in POSITIONS]


def tv(a, b):
    return sum(abs(p-q) for p, q in zip(a, b))/2


random = Random(293)
for case in range(12):
    errors = {}
    length = 0
    for tick in range(1, 8):
        sites = range(1-tick, tick, 2)
        offset = random.uniform(-pi, pi)
        for x in sites:
            # Include cases where only the first and last tick vary spatially.
            spread = 0 if case == 0 and 1 < tick < 7 else .03
            errors[tick, x] = offset + random.uniform(-spread, spread)
        if 1 < tick < 7:
            values = [errors[tick, x] for x in sites]
            length += (max(values)-min(values))/2
    for bits in product((0, 1), repeat=4):
        binary = {x for x, bit in zip((-2, -1, 0, 1), bits) if bit}
        ideal, plus, minus = [propagate(binary, errors, s) for s in (0, 1, -1)]
        assert tv(plus, minus) < 1e-13
        assert tv(plus, ideal) <= length**2 + 1e-13
print('192 perturbed phase configurations checked')
