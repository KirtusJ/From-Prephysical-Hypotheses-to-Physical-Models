"""Replay the printed optical data in optics.md. Standard-library Python 3.8+."""

from fractions import Fraction
from math import sqrt
import sys


if not __debug__:
    sys.exit("Run without -O or -OO.")


def verify(label, condition):
    if not condition:
        raise ValueError(label)


def parity(counts):
    """The four counts follow ++, +-, -+, --, with identical arm conventions."""
    pp, pm, mp, mm = counts
    return Fraction(pp + mm - pm - mp, sum(counts))


def bell_reference():
    # Altepeter, James and Kwiat, Fig. 7b. Already corrected counts.
    za = (40230, 150, 220, 39094)
    xa = (333, 39918, 38011, 440)
    ya = (38717, 401, 483, 39382)
    z, x, held_out_y = map(parity, (za, xa, ya))
    aligned_sum = z - x
    lower = aligned_sum - 1
    upper = 1 - abs(z + x)
    threshold = sqrt(6 - 2 * aligned_sum) - 1
    verify("ZZ parity", z == Fraction(39477, 39847))
    verify("XX parity", x == Fraction(-38578, 39351))
    verify("YY lower bound", lower == Fraction(1522657696, 1568019297))
    verify("unused circular setting lies in interval", lower < held_out_y < upper)
    verify("threshold", round(threshold, 9) == 0.434523779)

    # This scale treats adjusted counts as independent counting samples.
    # It does not incorporate uncertainty in the subtractions or corrections.
    sampling_scale = sqrt((1 - z**2) / sum(za) + (1 - x**2) / sum(xa))
    # Sensitivity to an additional bounded multiplicative efficiency ratio.
    z_bad = za[1] + za[2]
    x_bad = xa[0] + xa[3]
    worst_bad_z = Fraction(2 * z_bad, sum(za) + z_bad)
    worst_bad_x = Fraction(2 * x_bad, sum(xa) + x_bad)
    ratio_two_lower = 1 - 2 * (worst_bad_z + worst_bad_x)
    verify("twofold residual-gain sensitivity", ratio_two_lower > Fraction(94, 100))
    print(f"ZZ {float(z):+.9f}; XX {float(x):+.9f}; h {float(aligned_sum):.9f}")
    print(f"YY [{float(lower):.9f}, {float(upper):.9f}]; "
          f"held-out circular {float(held_out_y):+.9f}")
    print(f"sqrt(6-2h)-1 {threshold:.9f}; conditional shot scale on h {sampling_scale:.9f}")
    print(f"YY lower bound with hypothetical residual gain ratio 2: {float(ratio_two_lower):.9f}")


def residual_squared(y_magnitude, similarity):
    return (1 + y_magnitude)**2 / (2 * similarity**2) - 1 - y_magnitude**2


def cfr_completions():
    # Prasannan et al., Fig. 2 (Hilbert-Schmidt similarities), and Eq. (11).
    for q, signed_y, similarity in [
        (1, Fraction("0.9634"), Fraction("0.99639")),
        (0, Fraction("-0.9631"), Fraction("0.99667")),
    ]:
        magnitude = abs(signed_y)
        u = residual_squared(magnitude, similarity)
        factor = 1 - sqrt(3 * u)
        verify("both central completions ±0.79 are physical",
               0 <= 3 * u < (1 - Fraction("0.79"))**2)

        # u increases with |y| in [0,1] and decreases with S in this range.
        # The rectangle is a sensitivity check with no joint coverage assigned.
        u_worst = residual_squared(magnitude + 3 * Fraction("0.0006"),
                                   similarity - 3 * Fraction("0.00011"))
        worst_factor = 1 - sqrt(3 * u_worst)
        verify("both sensitivity completions ±0.78 are physical",
               0 <= 3 * u_worst < (1 - Fraction("0.78"))**2)
        print(f"CFR q={q}: y {float(signed_y):+.4f}; residual squared {float(u):.9f}; "
              f"guaranteed |t| up to {factor:.9f}; sensitivity {worst_factor:.9f}")


if __name__ == "__main__":
    bell_reference()
    cfr_completions()
