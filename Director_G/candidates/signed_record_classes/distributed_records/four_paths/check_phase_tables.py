"""Enumerate every eighth-root diagonal correction for the fixed optimal marker read."""
from itertools import product

# Coefficients in the basis 1, w, w², w³, with w⁴ = -1.
def root(power):
    exponent = power % 8
    row = [0] * 4
    row[exponent % 4] = 1 if exponent < 4 else -1
    return tuple(row)


def add(*rows):
    return tuple(map(sum, zip(*rows)))


def rotate(row, power):
    return add(*(tuple(c*x for x in root(j+power)) for j, c in enumerate(row)))


def norm_squared(row):
    terms = [tuple(a*b*x for x in root(i-j))
             for i, a in enumerate(row) for j, b in enumerate(row)]
    a, b, c, d = add(*terms)
    assert c == 0 and d == -b
    return a, b  # a + b sqrt(2)


def nonnegative(a, b):
    if a >= 0 and b >= 0:
        return True
    if a < 0 and b <= 0:
        return False
    return a*a >= 2*b*b if a >= 0 else 2*b*b >= a*a


def main():
    for sign, target in ((1, (24, 12)), (-1, (24, -4))):
        pm = 0 if sign == 1 else 4
        rt2 = add(root(1), root(-1))
        twice_overlap = (rt2, rotate(rt2, pm-1), add(root(0), root(pm-1)),
                         add(root(0), root(pm+1)))
        maximizers = []
        for shifts in product(range(8), repeat=3):
            amplitude = add(*(rotate(row, k) for row, k in zip(twice_overlap, (0, *shifts))))
            a, b = norm_squared(amplitude)
            assert nonnegative(target[0]-a, target[1]-b)
            if (a, b) == target:
                maximizers.append((0, *shifts))
        assert len(maximizers) == 2
        print(f"Outcome {sign:+d}, 64 times branch fidelity = {target[0]} "
              f"+ ({target[1]}) sqrt(2), maximizing exponents {maximizers}")
    print("Fixed binary read and one eighth-root table: 3/4 + sqrt(2)/8.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
