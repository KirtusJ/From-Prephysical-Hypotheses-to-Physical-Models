"""Exact last-tick extension checks for the B5 Hadamard walk; standard library only."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
import json


# Deposited nine-step six-bit columns, in time order and increasing plaquette height.
# Director_Z/papers/write_only_records/checks/widths/r_t9_b6.json at 7f788393.
DEPOSITED = (
    63, 31, 31, 63, 15, 63, 15, 23, 23, 43, 63, 27, 46, 15,
    51, 31, 23, 46, 53, 3, 63, 63, 29, 33, 0, 54, 5, 31,
)


def prefixes(t, tag_rule):
    """Encode the departure-visit vector in base 2t+3; differences never alias."""
    groups = defaultdict(list)
    base = 2 * t + 3
    for steps in product((1, -1), repeat=t):
        x, old, sign, frequency = 0, 1, 1, 0
        sites = []
        for rail in steps:
            frequency += base ** (x + t)
            if old == rail == -1:
                sign *= -1
            x += rail
            sites.append(x)
            old = rail
        groups[x].append((old, tag_rule(steps, sites), frequency, sign))
    return groups


def flux_label(columns, t, sites):
    color = 0
    k = 0
    for s in range(1, t - 1):
        for y in range(1 - s, s, 2):
            if y < sites[s - 1]:
                color ^= columns[k]
            k += 1
    assert k == len(columns)
    return color


def paper_label(steps, sites):
    color = int(sites[1] == 0) | (int(sites[1] == 0 and steps[1] == 1) << 1)
    if steps[2] == -1 and sites[2] != -1:
        color ^= 2
    for s in range(5, len(steps)):
        if steps[s - 1] == -1:
            color ^= 1 << (s - 3)
    return color


def coefficient_tables(rows, width):
    same = Counter()
    cross = [Counter() for _ in range(1 << width)]
    for h, k in combinations(rows, 2):
        rail, color, frequency, sign = h
        other_rail, other_color, other_frequency, other_sign = k
        mode = abs(frequency - other_frequency)
        if rail != other_rail:
            cross[color ^ other_color][mode] += sign * other_sign
        elif color == other_color:
            same[mode] += sign * other_sign
    return same, cross


def double_mean_square(row):
    # Distinct nonzero frequencies modulo global sign have cosine inner product 1/2.
    return sum(value * value for value in row.values()) + row[0] ** 2


def exact_field_read(t, site, rows, offset, phases, mark_rail=False):
    """Amplitudes at both children; fourth-root site phases, in units of 2^(-(t+1)/2)."""
    base = 2 * t + 3
    children = [defaultdict(complex), defaultdict(complex)]
    for rail, label, frequency, sign in rows:
        exponent = phases[site + t]  # common departure phase on the last tick
        for phase in phases:
            frequency, visits = divmod(frequency, base)
            exponent += visits * phase
        assert frequency == 0
        amp = sign * (1j ** (exponent % 4))
        if rail == -1:
            label ^= offset
        if mark_rail:
            label = (label, rail)
        children[0][label] += amp
        children[1][label] += rail * amp
    # Binary64 exactly represents the small Gaussian-integer amplitude components and squares here.
    return [sum(int(a.real) ** 2 + int(a.imag) ** 2 for a in child.values())
            for child in children]


def field_cos(mode, base, phases):
    # Balanced digits recover the signed vector up to the already-chosen global sign.
    exponent = 0
    for phase in phases:
        mode, digit = divmod(mode, base)
        if 2 * digit > base:
            digit -= base
            mode += 1
        exponent += digit * phase
    assert mode == 0
    return (1, 0, -1, 0)[exponent % 4]


def analyze(t, width, rule):
    groups = prefixes(t, rule)
    base = 2 * t + 3
    fields = [[0] * (2 * t + 1), [(i * i + i // 3) % 4 for i in range(2 * t + 1)],
              [((5 * i + 1) ^ (i // 2)) % 4 for i in range(2 * t + 1)]]
    counts, energies, zero_field_counts = {}, {}, {}
    passing_prefix = True
    for site, rows in sorted(groups.items()):
        expected = comb(t, (site + t) // 2)
        assert len(rows) == expected
        same, cross = coefficient_tables(rows, width)
        passing_prefix &= not any(same.values())
        counts[site] = sum(not any(row.values()) for row in cross)
        zero_field_counts[site] = sum(sum(row.values()) == 0 for row in cross)
        energies[site] = min(map(double_mean_square, cross))
        for phases in fields:
            cosines = {d: field_cos(d, base, phases) for row in [same, *cross] for d in row}
            same_sum = sum(n * cosines[d] for d, n in same.items())
            for offset, row in enumerate(cross):
                interference = sum(n * cosines[d] for d, n in row.items())
                predicted = [expected + 2 * (same_sum + sign * interference) for sign in (1, -1)]
                assert exact_field_read(t, site, rows, offset, phases) == predicted
            if passing_prefix:
                fresh = exact_field_read(t, site, rows, 0, phases, mark_rail=True)
                assert fresh == [expected] * 2
    return dict(prefix_all_fields=passing_prefix, legal_offsets=counts,
                zero_field_offsets=zero_field_counts, twice_minimum_mean_squares=energies)


# Pairs (sites receiving a pi departure phase, integer contrast weight).
# Proposed by a numerical search; the certificate is checked with integer arithmetic.
CONTRAST = (
    ((-5,), 5), ((-1,), 5), ((-5, -4), -8), ((-5, -3), 2),
    ((-5, 0), 2), ((-5, 3), -12), ((-5, 4), 5), ((-4, 0), -2),
    ((-4, 1), 2), ((-4, 3), 9), ((-3, -2), 2), ((-3, 2), -4),
    ((-3, 4), -4), ((-2, 1), 3), ((-2, 3), 6), ((-2, 4), -5),
    ((-1, 1), 4), ((0, 1), -2),
)


def write_mask(kind, tick, x, rail):
    if kind == "paper":
        if tick == 2 and x == 0:
            return 1 | (int(rail == 1) << 1)
        if tick == 3 and x != -1 and rail == -1:
            return 2
        if 5 <= tick <= 8 and rail == -1:
            return 1 << (tick - 3)
    elif kind == "deposited" and tick <= 7:
        start = tick * (tick - 1) // 2
        color = 0
        for j, y in enumerate(range(1 - tick, tick, 2)):
            if y < x:
                color ^= DEPOSITED[start + j]
        return color
    return 0


def step_amplitudes(state, tick, sites, kind, offset=0):
    following = defaultdict(int)
    for (x, rail, color), amplitude in state.items():
        value = -amplitude if x in sites else amplitude
        if tick == 10 and x == -1 and rail == -1:
            color ^= offset
        for out in (1, -1):
            new_x = x + out
            key = (new_x, out, color ^ write_mask(kind, tick, new_x, out))
            following[key] += -value if rail == out == -1 else value
    return following


def test_position_contrast(kind, rule, mixture):
    # Two independent representations: Fourier coefficients of unordered prefix
    # pairs; then integer amplitudes propagated locally through ten full ticks.
    t, site = 9, -1
    groups = prefixes(t, rule)
    _, cross = coefficient_tables(groups[site], 6)
    fields = list(dict.fromkeys([(), (-3, 2)] + [field for field, _ in CONTRAST]))
    responses = {}
    for field in fields:
        state = {(0, 1, 0): 1}
        for tick in range(1, 10):
            state = step_amplitudes(state, tick, field, kind)
        prefix_hist = Counter()
        for (x, rail, color), amp in state.items():
            prefix_hist[x] += amp * amp
        assert prefix_hist == Counter({x: comb(t, (t+x)//2) for x in range(-t, t+1, 2)})
        phases = [2 * int(x in field) for x in range(-t, t+1)]
        signs = {d: field_cos(d, 21, phases) for row in cross for d in row}
        values = []
        for offset, row in enumerate(cross):
            predicted = sum(n * signs[d] for d, n in row.items())
            tenth = step_amplitudes(state, 10, field, kind, offset)
            hist = Counter()
            right_count = 0
            for (x, rail, color), amp in tenth.items():
                hist[x] += amp * amp
                if x == site + 1 and rail == 1:
                    right_count += amp * amp
            assert sum(hist.values()) == 1024
            right_from_positions = (2 * sum(v for x, v in prefix_hist.items() if x <= site)
                                    - sum(v for x, v in hist.items() if x < site))
            assert right_from_positions == right_count == 126 + 2 * predicted
            values.append(predicted)
        responses[field] = values

    two_fields = list(zip(responses[()], responses[(-3, 2)]))
    assert min(max(abs(a), abs(b)) for a, b in two_fields) == 2
    assert [two_fields[j] for j in mixture] == [(-2, 4), (2, -4)]
    per_color = [sum(w * responses[f][j] for f, w in CONTRAST) for j in range(64)]
    assert sum(abs(w) for _, w in CONTRAST) == 82
    # Adaptive control: a field-dependent lottery can cancel this single cut.
    assert all(min(v) <= 0 <= max(v) for v in responses.values())
    return dict(fixed_two_field_minimum=2, mixed_control=list(mixture),
                contrast_minimum=min(per_color), contrast_maximum=max(per_color),
                number_of_fields=len(fields))


def main():
    runs = {
        "deposited": analyze(9, 6, lambda _, xs: flux_label(DEPOSITED, 9, xs)),
        "paper": analyze(9, 6, paper_label),
        "empty_t2": analyze(2, 0, lambda *_: 0),
        "unwritten_t4": analyze(4, 0, lambda *_: 0),
    }
    assert runs["deposited"]["prefix_all_fields"] and runs["paper"]["prefix_all_fields"]
    assert runs["empty_t2"]["prefix_all_fields"] and runs["empty_t2"]["legal_offsets"][0] == 0
    assert not runs["unwritten_t4"]["prefix_all_fields"]
    for name, rule, mixture in [
        ("deposited", lambda _, xs: flux_label(DEPOSITED, 9, xs), (3, 59)),
        ("paper", paper_label, (5, 51)),
    ]:
        run = runs[name]
        assert [x for x, count in run["legal_offsets"].items() if count == 0] == [-3, -1, 1, 3]
        assert all(run["zero_field_offsets"].values())
        run.update(test_position_contrast(name, rule, mixture))
    assert min(runs[k]["contrast_minimum"] for k in ("paper", "deposited")) == 2
    print(json.dumps(runs, indent=2))


if __name__ == "__main__":
    main()
