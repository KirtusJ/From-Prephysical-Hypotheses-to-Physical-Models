"""Replay both integer certificates against Kirchmair et al., Supplementary Table 1."""
from fractions import Fraction
from math import exp, log


# Rows are outcome codes 0,...,7. The low bit is the first measured sign.
# A set bit denotes +1. Columns are R1, R2, R3, C1, C2, C3.
COUNTS = (
    (17, 3, 20, 11, 13, 1010),
    (520, 516, 495, 281, 298, 8),
    (511, 529, 511, 250, 276, 14),
    (8, 18, 8, 11, 18, 9),
    (9, 15, 23, 237, 264, 26),
    (4, 7, 16, 16, 13, 11),
    (13, 10, 11, 17, 14, 22),
    (18, 2, 16, 277, 204, 0),
)

# Each 9-bit word is a context-independent square in row-major order.
PACKING = {
    17: 20, 66: 3, 73: 13, 74: 17, 75: 8, 79: 8, 80: 17,
    81: 16, 82: 18, 98: 14, 137: 11, 138: 13, 145: 14,
    146: 11, 154: 18, 172: 7, 183: 2, 201: 8, 266: 11,
    277: 4, 305: 8, 335: 5, 396: 2, 417: 1, 442: 2, 466: 15,
}
COVER = (
    {0, 3}, {0, 3, 4, 5, 6, 7}, {0, 3},
    {0, 3, 5, 6}, {0, 3, 5, 6}, {1, 4, 5},
)


def context_codes(word):
    rows = [(word >> (3 * r)) & 7 for r in range(3)]
    columns = [sum(((word >> (3*r + c)) & 1) << r for r in range(3))
               for c in range(3)]
    return rows + columns


def main():
    tables = tuple(zip(*COUNTS))
    assert all(sum(table) == 1100 for table in tables)
    errors = [sum(n for code, n in enumerate(table)
                  if (-1)**(3-code.bit_count()) != (1 if j < 5 else -1))
              for j, table in enumerate(tables)]
    assert errors == [42, 38, 55, 55, 58, 48]
    score = 6 - 2*Fraction(sum(errors), 1100)
    used = [[0]*8 for _ in range(6)]
    for word, weight in PACKING.items():
        assert word in range(512) and isinstance(weight, int) and weight > 0
        for j, event in enumerate(context_codes(word)):
            used[j][event] += weight
    assert all(used[j][v] <= tables[j][v] for j in range(6) for v in range(8))
    assert all(any(v in COVER[j] for j, v in enumerate(context_codes(word)))
               for word in range(512))
    cap = sum(tables[j][v] for j, bins in enumerate(COVER) for v in bins)
    assert cap == sum(PACKING.values()) == 266
    plus_row = sum(n for k,n in enumerate(tables[0]) if k & 4)
    plus_col = sum(n for k,n in enumerate(tables[5]) if k & 1)
    assert (plus_row, plus_col) == (44, 28)

    # Fixed parity witness only. Independent Bernoulli trials can have
    # unequal error probabilities. Bound the log Chernoff tail by Jensen.
    low = observed = sum(errors)/6600
    high = 0.5
    for _ in range(55):
        q = (low + high)/2
        kl = observed*log(observed/q) + (1-observed)*log((1-observed)/(1-q))
        if exp(-6600*kl) > 0.05:
            low = q
        else:
            high = q
    assert 0.6918 < 1 - 6*high < 0.6919
    print(f"Wrong parities {errors}; score {score} = {float(score):.8f}")
    print(f"Common mass {cap}/1100; complementary mass {1100-cap}/1100")
    print(f"ZZ + counts {plus_row}, {plus_col}; fixed parity 95% lower {1-6*high:.6f}")


if __name__ == "__main__":
    main()
