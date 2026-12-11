"""Replay the single-copy Hadamard instrument audit with integer amplitudes.

Run python -IB check_hadamard.py. A tick applies H in (R,L) order, then
shifts R right and L left. The common square-root normalizer is implicit.
"""

from fractions import Fraction
from math import comb


if not __debug__:
    raise SystemExit("Enable assertions for the instrument checks.")


def step(state):
    after = {}
    for j, (r, l) in state.items():
        after.setdefault(j + 1, [0, 0])[0] += r + l
        after.setdefault(j - 1, [0, 0])[1] += r - l
    return after


def power(state, y):
    r, l = state.get(y, (0, 0))
    return r*r + l*l


def weighted_first_tick():
    right, left = {1: (1, 0)}, {-1: (0, 1)}
    largest = Fraction(0)
    for t in range(2, 65):
        right, left = step(right), step(left)
        for y in sorted(right.keys() | left.keys()):
            rr = right.get(y, (0, 0))
            ll = left.get(y, (0, 0))
            dot = sum(a*b for a, b in zip(rr, ll))
            if t <= 10:
                largest = max(largest, Fraction(abs(dot), 2**t))
            # Symmetric launch: branch weights 1+i,1-i with common denominator
            # 2*(sqrt(2))^(t-1). A scalar register kick i on the left branch
            # multiplies its weight by i, changing (1-i) into (1+i).
            intact = sum((a+b)**2 + (a-b)**2 for a, b in zip(rr, ll))
            projective = 2*(power(right, y) + power(left, y))
            minus = sum((a-b)**2 + (a+b)**2 for a, b in zip(rr, ll))
            kick_i = sum(2*(a+b)**2 for a, b in zip(rr, ll))
            assert intact == projective == minus
            assert kick_i - intact == 4*dot
            if y == t-2:
                assert dot == t-2
            # Real sharp start has two equal, real first-tick amplitudes.
            real_intact = sum((a+b)**2 for a,b in zip(rr,ll))
            assert real_intact-power(right,y)-power(left,y) == 2*dot
    assert largest == Fraction(1, 8)


def edge_flux(state):
    flux = {}
    for j, (r, l) in state.items():
        other_r, other_l = state.get(j+2, (0, 0))
        flux[j] = (r+l)*(other_r-other_l)
    return flux


def two_clock_tags(state):
    """Compare every binary which-site marking with full traced-class replay."""
    sites = sorted(j for j in state if power(state, j))
    flux = edge_flux(state)
    baseline = step(step(state))
    for mask in range(1 << len(sites)):
        label = {j: mask >> i & 1 for i, j in enumerate(sites)}
        tagged = [step(step({j: state[j] for j in sites if label[j] == k})) for k in (0,1)]
        changes = {y: sum(power(side, y) for side in tagged)-power(baseline, y)
                   for y in baseline}
        predicted = dict.fromkeys(baseline, 0)
        for j, h in flux.items():
            if h and label[j] != label[j+2]:
                predicted[j] += 2*h
                predicted[j+2] -= 2*h
        assert predicted == changes
        separates = any(h and label[j] != label[j+2] for j,h in flux.items())
        assert bool(any(changes.values())) == separates


def coefficient_one_plus_times_even_power(n, d):
    """Coefficient of X^d in (1+X)(1-X^2)^n, d>=0."""
    j = d//2
    return (-1)**j * comb(n, j)


def check_components():
    state = {0: (1, 0)}
    reported = {}
    for s in range(257):
        if s <= 9:
            two_clock_tags(state)
        nxt = step(state)
        flux = edge_flux(state)
        assert all(flux[j] == nxt[j+1][0]*nxt[j+1][1] for j in flux)
        missing = [j for j in range(-s, s, 2) if flux[j] == 0]
        if s <= 9:
            reported[s] = missing
        if s and (s+1) & s == 0:
            assert not missing
        if s and s % 2 == 0:
            n = s//2
            sign = (-1)**(n-1)
            assert tuple(state[0]) == tuple(sign*coefficient_one_plus_times_even_power(n-1, d)
                                             for d in (n-1, n))
            if n % 2:
                assert -2 in missing
            else:
                assert {-2, 0} <= set(missing)
                assert nxt[-1][0] == 0
        if s == 2:
            assert [power(state,j) for j in (-2,0,2)] == [1,2,1]
        if s == 4:
            assert [power(state,j) for j in (-4,-2,0,2,4)] == [1,2,2,10,1]
        state = nxt
    assert reported == {0: [], 1: [], 2: [-2], 3: [], 4: [-2, 0], 5: [],
                        6: [-2], 7: [], 8: [-2, 0], 9: [-5, 3]}
    return reported


if __name__ == "__main__":
    weighted_first_tick()
    missing = check_components()
    print("Both first-tick preparations through t=64; max |Im K| through t=10 = 1/8.")
    print("Every binary two-step mark through s=9; exact edge identities through s=256.")
    print("Missing edge left sites at s=1,...,9:", [missing[s] for s in range(1, 10)])
