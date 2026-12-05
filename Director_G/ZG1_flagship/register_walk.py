"""Finite register extension of the archived infinite-line walk at pi/4."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from exact_field import ZERO, advance, norm_squared, phase

ONE = (1, 0, 0, 0)


def tick(sectors):
    """The same exact walker step acts on every occupied register sector."""
    return {bits: advance(walker) for bits, walker in sectors.items()}


def permute(sectors, gate):
    """Apply a basis permutation without mixing distinct apparatus histories."""
    result = {}
    for (memory, record), walker in sectors.items():
        for x, rails in walker.items():
            for rail, amplitude in enumerate(rails):
                if amplitude == ZERO:
                    continue
                y, out_rail, m, r = gate(x, rail, memory, record)
                pair = result.setdefault((m, r), {}).setdefault(y, [ZERO, ZERO])
                if pair[out_rail] != ZERO:
                    raise ValueError("gate did not act injectively on occupied vertices")
                pair[out_rail] = amplitude
    return result


def read_origin(x, rail, m, r):
    return x, rail, m, r ^ int(x == 0)


def copy_rail(x, rail, m, r):
    return x, rail, m ^ rail, r


def controlled_shift(x, rail, m, r):
    out = rail ^ m
    return x + 1 - 2*out, out, m, r


def weights(sectors, label):
    """Sum square numerators a+b*sqrt(2) by the requested terminal event."""
    totals = {}
    for (m, r), walker in sectors.items():
        for x, rails in walker.items():
            for rail, amplitude in enumerate(rails):
                if amplitude != ZERO:
                    event = label(x, rail, m, r)
                    a, b = norm_squared(amplitude)
                    old_a, old_b = totals.get(event, (0, 0))
                    totals[event] = old_a + a, old_b + b
    return totals


def check_idle(rows):
    state = {(0, 0): {0: (ONE, ZERO)}}
    for t, row in enumerate(rows):
        expected = {s["x"]: tuple(s["square"]) for s in row["sites"] if any(s["square"])}
        recorded = permute(state, read_origin)
        if weights(recorded, lambda x, rail, m, r: x) != expected:
            raise ArithmeticError(f"archived position weights differ at tick {t}")
        joint = weights(recorded, lambda x, rail, m, r: (x, m, r))
        if joint != {(x, 0, int(x == 0)): value for x, value in expected.items()}:
            raise ArithmeticError(f"invalid terminal encoding at tick {t}")
        if t == 8 and (expected[0], row["denominator"]) != ((226, 0), 256):
            raise ArithmeticError("tick-eight witness differs")
        # Every stopping time uses a fresh final read. Continue the unread state.
        if t + 1 < len(rows):
            state = tick(state)


def check_record_retention():
    # In this control the memory starts clean and can hold a duplicate.
    def copy_record(x, rail, m, r):
        return x, rail, m ^ r, r

    start = {(0, 0): {0: (ONE, ZERO)}}
    for _ in range(4):
        start = tick(start)
    recorded = permute(start, read_origin)
    duplicated = permute(recorded, copy_record)
    joint = weights(duplicated, lambda x, rail, m, r: (m, r))
    if joint != {(0, 0): (10, 0), (1, 1): (6, 0)}:
        raise ArithmeticError("record copies disagree or their weights changed")

    def final_law(state):
        for _ in range(4):
            state = tick(state)
        return weights(state, lambda x, rail, m, r: x)

    baseline = final_law(start)
    retained = final_law(recorded)
    only_duplicate = permute(duplicated, read_origin)
    both_undone = permute(permute(duplicated, copy_record), read_origin)
    if final_law(only_duplicate) != retained or final_law(duplicated) != retained:
        raise ArithmeticError("which register retains the origin tag affected the position law")
    if final_law(permute(recorded, read_origin)) != baseline or final_law(both_undone) != baseline:
        raise ArithmeticError("uncomputing the record failed to restore the position law")
    if (retained[0], baseline[0]) != ((118, 0), (226, 0)):
        raise ArithmeticError("tick-eight record-retention witness differs")


def check_rail_records(rows):
    # Pack the rail-write bits into the existing memory index. No new walker
    # dynamics: both words below use the same tick() and permute() as W1-W5.
    fresh = reused = {(0, 0): {0: (ONE, ZERO)}}
    for t, row in enumerate(rows[1:], 1):
        reused = permute(tick(reused), copy_rail)
        joint = weights(reused, lambda x, rail, m, r: (x, m))
        expected = {
            (s["x"], ((t-s["x"])//2) % 2): tuple(s["square"])
            for s in row["sites"] if any(s["square"])
        }
        if joint != expected:
            raise ArithmeticError(f"reused rail bit or square law differs at {t}")

        if t <= 8:
            # Test this stopping time BEFORE its next write: the last rail is
            # already distinguished by the terminal joint vertex.
            final = tick(fresh)
            by_site = weights(final, lambda x, rail, m, r: x)
            if by_site != {s["x"]: (s["count"], 0) for s in row["sites"]}:
                raise ArithmeticError(f"fresh rail bits or count law differs at {t}")
            by_history = weights(final, lambda x, rail, m, r: (m, rail))
            if len(by_history) != 2**t or any(v != (1, 0) for v in by_history.values()):
                raise ArithmeticError(f"fresh records do not separate all histories at {t}")
            if t < 8:
                def write_next(x, rail, bits, r):
                    return x, rail, bits ^ (rail << (t-1)), r

                fresh = permute(final, write_next)


def check_outside_read():
    # Independent oracle: enumerate histories and square each of the two
    # projected branches separately. Combine weights only after squaring.
    for stop in range(1, 8):
        sums = {}
        for history in product((0, 1), repeat=8):
            x = rail = exponent = 0
            for t, out in enumerate(history, 1):
                exponent += 4*rail*out - x
                x += 1 - 2*out
                rail = out
                if t == stop:
                    at_origin = x == 0
            coeffs = sums.setdefault((x, rail, at_origin), [0]*4)
            turns, k = divmod(exponent, 4)
            coeffs[k] += -1 if turns % 2 else 1
        outside = {}
        for (x, rail, branch), coeffs in sums.items():
            a, b = norm_squared(coeffs)
            c, d = outside.get(x, (0, 0))
            outside[x] = (a+c, b+d)
        actual = {(0, 0): {0: (ONE, ZERO)}}
        for t in range(1, 9):
            actual = tick(actual)
            if t == stop:
                actual = permute(actual, read_origin)
        expected = {x: pair for x, pair in outside.items() if pair != (0, 0)}
        if weights(actual, lambda x, rail, m, r: x) != expected:
            raise ArithmeticError(f"outside-read mismatch at stop {stop}")


def zero_field_tick(sectors):
    # Undo the fixed departure phase before using the frozen walker kernel.
    rephased = {
        bits: {x: tuple(phase(a, x) for a in pair) for x, pair in walker.items()}
        for bits, walker in sectors.items()
    }
    return tick(rephased)


def check_memory(center, walk_tick=tick):
    # Equal mixture of H|+> at -1 and H|-> at +1. Their initial norm
    # denominator is two, and the single call to tick contributes another two.
    sources = ({center-1: (ONE, ONE)}, {center+1: (ONE, (-1, 0, 0, 0))})
    right = (center+1, int(center+1 == 0))
    left = (center-1, int(center-1 == 0))
    ideal = {}
    for source in sources:
        independent = permute(walk_tick(walk_tick({(0, 0): source})), read_origin)
        for event, (a, b) in weights(independent, lambda x, rail, m, r: (x, r)).items():
            if b:
                raise ArithmeticError("unexpected irrational ideal weight")
            ideal[event] = ideal.get(event, 0) + Fraction(a, 16)
    if ideal != {right: Fraction(1, 2), left: Fraction(1, 2)}:
        raise ArithmeticError("ideal two-tick memory reference differs")
    no_copy = {}
    for source in sources:
        actual = permute(walk_tick({(0, 0): source}), controlled_shift)
        for x, (a, b) in weights(actual, lambda x, rail, m, r: x).items():
            if b:
                raise ArithmeticError("unexpected irrational no-copy weight")
            no_copy[x] = no_copy.get(x, 0) + Fraction(a, 8)
    if no_copy != {center+1: Fraction(1, 2), center-1: Fraction(1, 2)}:
        raise ArithmeticError("no-copy memory control differs")
    for flip_probability in (Fraction(0), Fraction(1, 2), Fraction(1)):
        probabilities = {}
        for source in sources:
            correlated = permute(walk_tick({(0, 0): source}), copy_rail)
            for toggle, chance in ((0, 1-flip_probability), (1, flip_probability)):
                toggled = {(m ^ toggle, r): walker for (m, r), walker in correlated.items()}
                final = permute(permute(toggled, controlled_shift), read_origin)
                for event, (a, b) in weights(final, lambda x, rail, m, r: (x, r)).items():
                    if b:
                        raise ArithmeticError("unexpected irrational branch weight")
                    probabilities[event] = probabilities.get(event, 0) + chance*a/8
        if probabilities != {right: 1-flip_probability, left: flip_probability}:
            raise ArithmeticError(f"incorrect memory control at q={flip_probability}")


if __name__ == "__main__":
    archive = Path(__file__).parent / "results" / "result.json"
    rows = json.loads(archive.read_text(encoding="utf-8"))["exact"]["rows"]
    check_idle(rows)
    check_rail_records(rows)
    check_record_retention()
    check_outside_read()
    check_memory(0, zero_field_tick)  # Pinned W5 specifies V=0.
    check_memory(0)
    check_memory(-1)  # At this translation the clean origin bit detects the discrepancy.
    print(f"{len(rows)} stopping times agree with archived positions and the origin record.")
    print("Fresh rail bits give the count through tick 8; the reused rail bit gives the square through tick 32.")
    print("Tick 8 gives 226/256. Held, randomized and inverted memory controls passed.")
