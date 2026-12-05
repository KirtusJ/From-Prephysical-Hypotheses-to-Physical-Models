"""All-sheet integer path sums from one incident sharp site, rail and sheet."""

from collections import defaultdict
from fractions import Fraction


def tick(state, gain):
    out = defaultdict(int)
    for (x, rail, s), weight in state.items():
        arrival_sheet = (s + gain*x) % 16
        out[x+1, 0, arrival_sheet] += weight
        out[x-1, 1, arrival_sheet] += (-1 if rail else 1) * weight
    return out


def slope(state, gain):
    return {(x, rail, (s+gain*x) % 16): w for (x, rail, s), w in state.items()}


def overlaps(a, b, denominator):
    return tuple(Fraction(sum(w * b.get((x, rail, (s+r) % 16), 0)
                              for (x, rail, s), w in a.items()), denominator)
                 for r in (0, 4, -4, 8))


def position(state, ticks):
    if sum(w*w for w in state.values()) != 2**ticks:
        raise ValueError("wrong incident normalization")
    return Fraction(sum(x*w*w for (x, _, _), w in state.items()), 2**ticks)


def run(pre_ticks, gain, j):
    source = {(0, 0, 0): 1}
    for _ in range(pre_ticks):
        source = tick(source, gain)
    first = tick(source, gain)
    second = tick(first, gain)
    means = tuple(position(state, pre_ticks+i)
                  for i, state in enumerate((source, first, second)))
    a = tick(slope(tick(slope(source, -j), gain), j), gain)
    b = slope(tick(slope(first, -j), gain), j)
    position(a, pre_ticks+2)
    position(b, pre_ticks+2)
    return means, overlaps(a, b, 2**(pre_ticks+2))


def marked_read(marked):
    source = {(0, 0, 0): 1}
    for _ in range(3):
        source = tick(source, 1)
    result = [Fraction(0), Fraction(0)]
    for flag in (False, True):
        g = {key: v for key, v in source.items() if (key in marked) == flag}
        first = tick(g, 1)
        final = tick(first, 1)
        a = tick(slope(tick(slope(g, -4), 1), 4), 1)
        b = slope(tick(slope(first, -4), 1), 4)
        means = [Fraction(sum(x*v*v for (x, _, _), v in z.items()), 2**(3+i))
                 for i, z in enumerate((g, first, final))]
        echo = overlaps(a, b, 32)
        result[0] += means[2] - 2*means[1] + means[0]
        result[1] += echo[1]-echo[2]
    return tuple(result)


if __name__ == "__main__":
    for pre_ticks in (2, 3):
        for gain, tag in ((1, 4), (1, 0), (0, 4)):
            means, echoes = run(pre_ticks, gain, tag)
            d = means[2] - 2*means[1] + means[0]
            print(pre_ticks, gain, tag, "X", *means, "d", d, "echo", *echoes)
            if gain == 1 and tag == 4:
                desired = (0, Fraction(1, 4)) if pre_ticks == 2 else (
                    Fraction(-1, 8), Fraction(1, 16))
                if (d, echoes[1]) != desired:
                    raise ValueError((means, echoes))
    for flag, expected in (
        (set(), (Fraction(-1, 8), Fraction(1, 8))),
        ({(1, 1, 3), (-1, 1, 1)}, (0, Fraction(1, 8))),
        ({(3, 0, 3), (-1, 1, 15), (1, 1, 3), (-1, 0, 13)},
         (Fraction(-1, 8), 0)),
    ):
        observed = marked_read(flag)
        if observed != expected:
            raise ValueError((flag, observed))
        print("marked cells", len(flag), "d and signed echo", *observed)
