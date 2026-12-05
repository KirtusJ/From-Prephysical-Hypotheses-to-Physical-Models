"""One coherent launch inside all five printed Genske origin intervals."""
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from exact_field import ZERO, advance, norm_squared, sign


def amplitude(real, imag=0):
    # i is the square of the primitive eighth root.
    return (real, 0, imag, 0)


def main():
    # Divide all amplitudes by sqrt(77). This is a constructed witness.
    state = {
        -4: (ZERO, amplitude(1, 1)),
        -2: (amplitude(1), amplitude(-1, -1)),
         0: (amplitude(8), ZERO),
         2: (ZERO, amplitude(-1, -2)),
         4: (amplitude(1), amplitude(-1, -1)),
    }
    # Endpoints in thousandths, rounded inward from the PDF cap centers.
    bands = {0: (815, 919), 4: (381, 489), 8: (545, 630),
             12: (152, 243), 16: (181, 274)}
    for tick in range(17):
        denominator = 77 * 2**tick
        total_a, total_b = map(sum, zip(*(norm_squared(z) for pair in state.values() for z in pair)))
        if (total_a, total_b) != (denominator, 0):
            raise ArithmeticError(f"normalization failure at {tick}")
        if tick in bands:
            a, b = map(sum, zip(*(norm_squared(z) for z in state[0])))
            lo, hi = bands[tick]
            if min(sign(1000*a-lo*denominator, 1000*b),
                   sign(hi*denominator-1000*a, -1000*b)) <= 0:
                raise ArithmeticError(f"missed inward-rounded interval at {tick}")
            print(tick, Fraction(a, denominator), "+ sqrt(2) *", Fraction(b, denominator))
        if tick < 16:
            state = advance(state)


if __name__ == "__main__":
    main()
