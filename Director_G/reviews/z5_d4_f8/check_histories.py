"""Exact endpoint sums for the history-event counterexample in the Z5 review."""
from fractions import Fraction
from itertools import product


def signed_histories(ticks):
    for path in product((0, 1), repeat=ticks):
        edges = zip((0,) + path[:-1], path)
        sign = (-1) ** sum(a * b for a, b in edges)
        yield path, sign


def endpoint_weights(histories, ticks):
    sums = [0, 0]
    for path, sign in histories:
        sums[path[-1]] += sign
    return tuple(Fraction(s * s, 2**ticks) for s in sums)


def main():
    for ticks in range(2, 13, 2):
        histories = list(signed_histories(ticks))
        full = endpoint_weights(histories, ticks)
        positives = endpoint_weights([h for h in histories if h[1] == 1], ticks)
        predicted = (Fraction(2)**(ticks - 3) + Fraction(2)**(ticks//2 - 2)
                     + Fraction(1, 4))
        assert full == (1, 0) and sum(positives) == predicted
        print(f"{ticks:2} ticks, full weights {full}, positive-event total {predicted}")
    histories = list(signed_histories(2))
    assert endpoint_weights([h for h in histories if h[1] == 1], 2) == (1, Fraction(1, 4))
    a = [histories[0]]
    weight = sum(endpoint_weights(a, 2))
    assert weight - 3 * weight + 3 * weight == Fraction(1, 4)
    # One walker site, one H on the register, retain register endpoint zero.
    selected = endpoint_weights([h for h in signed_histories(1) if h[0] == (0,)], 1)
    assert sum(selected) == Fraction(1, 2)
    assert sum(endpoint_weights(signed_histories(1), 1)) == 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
