"""Fixed-sample one-sided test for the seven-step, 16-setting phase sweep."""
from math import comb

from scipy.stats import binom

SHOTS = 30_000
ALPHA = 0.05
ERROR = 0.01
SITES = (-5, -3, -1, 1, 3, 5)
GAP = 1/64 - 25*ERROR**2


def main():
    alpha_cell = ALPHA/(16*len(SITES))
    null_union_bound = 0.0
    powers = []
    for x in SITES:
        q = comb(7, (x+7)//2)/128
        cutoff = int(binom.isf(alpha_cell, SHOTS, q)) + 1
        null_tail = binom.sf(cutoff-1, SHOTS, q)
        assert null_tail <= alpha_cell < binom.sf(cutoff-2, SHOTS, q)
        power = binom.sf(cutoff-1, SHOTS, q+GAP)
        null_union_bound += 16*null_tail
        powers.append(power)
        print(f'{x:+d}: reject at count >= {cutoff}; power at boundary {power:.12f}')
    print(f'Familywise false-positive upper bound: {null_union_bound:.9f}')
    print(f'Worst-site power lower bound: {min(powers):.9f}')
    assert null_union_bound < ALPHA and min(powers) > 0.96259


if __name__ == '__main__':
    main()

