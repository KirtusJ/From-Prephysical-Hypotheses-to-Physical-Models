"""Check extensions of Neon's particular ten-step flux map using physical paths."""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from check_witness import FLUX, make_writes


def check_extension():
    table = make_writes(FLUX)
    histories = defaultdict(list)
    # Radix 23 also separates all signed differences at the eleven-step control.
    for moves in product((-1,1), repeat=10):
        site, previous, tag, sign, visits = 0, 1, 0, 1, 0
        for tick,direction in enumerate(moves,1):
            visits += 23**(site+10)
            site += direction
            if direction == previous == -1:
                sign = -sign
            tag ^= table[tick,site,direction]
            previous = direction
        histories[site,previous].append((tag,sign,visits))
    counts = {}
    for x in range(-8,9,2):
        cross = defaultdict(Counter)
        for a, sa, va in histories[x,1]:
            for b, sb, vb in histories[x,-1]:
                cross[a^b][abs(va-vb)] += sa*sb
        counts[x] = sum(not any(cross[c].values()) for c in range(128))
    # Explicit direct eight-bit extension: copy the incoming rail to a fresh
    # bit at the tenth write; take one further Hadamard step with no new write.
    final = defaultdict(list)
    for (x,prev),paths in histories.items():
        for tag, sign, visits in paths:
            for direction in (-1,1):
                key = x+direction, direction, tag | (128 if prev == -1 else 0)
                final[key].append((visits+23**(x+10), -sign if prev == direction == -1 else sign))
    totals = defaultdict(Counter)
    for (x,direction,_),paths in final.items():
        polynomial = totals[x,direction]
        for va,sa in paths:
            for vb,sb in paths:
                polynomial[va-vb] += sa*sb
    assert len(totals) == 22
    for (x,rail),poly in totals.items():
        poly[0] -= comb(10,(10+x-rail)//2)
        assert not any(poly.values())
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    result = check_extension()
    print("Valid offsets out of 128 at the nine sites with both incoming rails:", result)
    print("The explicit eight-bit extension passes at all 22 eleven-step vertices.")
