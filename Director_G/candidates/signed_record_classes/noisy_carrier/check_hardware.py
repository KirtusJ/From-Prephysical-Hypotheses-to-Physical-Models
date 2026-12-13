"""Exact comparisons of a nonlinear Boolean write and three channels with its truth table."""

from fractions import Fraction
from itertools import product


if not __debug__:
    raise SystemExit("Run without -O or -OO.")


def toffoli(x):
    return x ^ int(x >> 1 == 3)


def process_reads(signs, labels):
    """|x> -> signs[x] |P(x)> |labels[x]>. Distinct labels are orthogonal."""
    size = len(signs)
    gram = [[(signs[i].conjugate() * signs[j] if labels[i] == labels[j] else 0)
             for j in range(size)] for i in range(size)]
    # Input |+++> is uniform. Each output basis amplitude has the same prefactor.
    plus = sum(gram[i][j].real for i in range(size) for j in range(size))
    all_plus = Fraction(plus) / size**2
    # Input |1,+,+>. X on the second control connects each output P(i)
    # to P(j) exactly when they differ on that control bit alone.
    active = range(4, 8)
    x_read = sum(gram[i][j].real for i in active for j in active
                 if toffoli(i) ^ toffoli(j) == 2)
    return all_plus, Fraction(x_read) / 4


def main():
    words = list(range(8))
    assert [toffoli(toffoli(x)) for x in words] == words
    assert sum(x != toffoli(x) for x in words) == 2
    # For the open-control write, t toggles iff both tested bits are zero.
    for a, b, t in product(range(2), repeat=3):
        closed_word = ((a ^ 1) << 2) | ((b ^ 1) << 1) | t
        assert (toffoli(closed_word) & 1) == (t ^ int(a == b == 0))

    cases = [
        ("ordinary Toffoli", [1]*8, [0]*8, (1, 1)),
        ("active sign minus", [1]*6 + [-1]*2, [0]*8, (Fraction(1,4), -1)),
        ("active phase i", [1]*6 + [1j]*2, [0]*8, (Fraction(5,8), 0)),
        ("orthogonal copy of every input", [1]*8, words, (Fraction(1,8), 0)),
    ]
    for name, phase, tags, expected in cases:
        assert all(abs(g) == 1 for g in phase)
        observed = process_reads(phase, tags)
        assert observed == expected
        print(f"{name}: all-plus probability = {observed[0]}, selected X = {observed[1]}")

    # Equal-time, success-weighted state fidelities as printed by Micuda et al.
    f1, f2, f3, f3p = map(Fraction, ["0.928", "0.947", "0.955", "0.921"])
    assert f1 + f2 + f3 - 2 == Fraction(83,100)
    assert f3 + f3p - 1 == Fraction(219,250)
    print("Photonic CCZ central process bounds:",
          float(f1+f2+f3-2), float(f3+f3p-1), float(min(f1,f2,f3,f3p)))

    # With chance 1/16, flip a fixed output bit of an otherwise ideal permutation.
    # The uniform input always passes. The two Choi branches are orthogonal.
    good, flip = Fraction(15,16), Fraction(1,16)
    assert good > (1-Fraction(1,4))**2 == Fraction(9,16)
    projection = good
    for x in range(1,8):
        pair = {toffoli(0), toffoli(x)}
        flipped_pair = {v ^ 1 for v in pair}
        w = good + flip * (pair == flipped_pair)
        # For an erroneous swap each crossing has the same probability, flip.
        crossing = flip * (toffoli(x) == (toffoli(0) ^ 1))
        projection += w - crossing
    assert projection**2 / (64 * good) == good
    print("Single-bit output noise: F_chi = 15/16, all-plus lower = 9/16, paired lower = 15/16")


if __name__ == "__main__":
    main()
