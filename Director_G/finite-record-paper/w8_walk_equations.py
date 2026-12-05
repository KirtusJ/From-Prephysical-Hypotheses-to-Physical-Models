"""Integer density-matrix audit of finite-horizon position equations."""
from collections import Counter, defaultdict
from math import comb


def check_walk_equations(encoder):
    # Form a gauge representative directly on edges. Right edges and the
    # left boundary have zero weight. The other left edge is determined by
    # the desired flux around its diamond and the left edge one tick earlier.
    horizon = encoder["T"]
    edges = {}
    bit = 1
    for tick in range(2, horizon):
        for site in range(2-tick, tick-1, 2):
            edges[tick, site] = edges.get((tick-1, site-1), 0) ^ bit
            bit <<= 1
    assert bit == 1 << ((horizon-1)*(horizon-2)//2)

    # Each power is a separate formal site variable. Balanced base 2T+1
    # distinguishes all visit differences in [-T,T] at every visited site.
    powers = {x: (2*horizon+1)**(x+horizon-1) for x in range(1-horizon, horizon)}
    state = Counter({(0, 1, 0, 1, 0, 0): 1})
    for tick in range(1, horizon+1):
        nxt = Counter()
        for (x, rail, y, other_rail, phase, mask), amplitude in state.items():
            exponent = phase + powers[x] - powers[y]
            for a in (-1, 1):
                left = edges.get((tick, x+a), 0) if a == -1 else 0
                for b in (-1, 1):
                    right = edges.get((tick, y+b), 0) if b == -1 else 0
                    key = x+a, a, y+b, b, exponent, mask ^ left ^ right
                    sign = (-1 if a == rail == -1 else 1) * (-1 if b == other_rail == -1 else 1)
                    nxt[key] += amplitude * sign
        state = nxt

    calculated = Counter()
    for (x, a, y, b, phase, mask), value in state.items():
        if (x, a) == (y, b):
            calculated[x, abs(phase), mask] += value
    for j in range(horizon+1):
        x = 2*j-horizon
        assert calculated.pop((x, 0, 0)) == comb(horizon, j)

    expected = Counter()
    for (x, difference), terms in encoder["EQ"].items():
        phase = abs(sum(d * powers[y] for y, d in zip(encoder["sites"], difference, strict=True)))
        for mask, weight in terms.items():
            expected[x, phase, mask] += 2*weight  # density matrix uses ordered pairs
    assert calculated == expected
    print("Density-matrix propagation matches every signed site/phase/flux coefficient.")
