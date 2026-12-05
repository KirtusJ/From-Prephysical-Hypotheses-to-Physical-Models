"""Capacity of the clean two-bit register for the fully recorded walker state."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json


def check(rows):
    # Full vertex dephasing after each balanced tick gives integer counts.
    # Keys are (site, final rail direction); total weight is 2**t.
    vertices = {(0, 1): 1}
    for t, row in enumerate(rows):
        positions = {}
        for (site, rail), count in vertices.items():
            positions[site] = positions.get(site, 0) + count
        if positions != {s["x"]: s["count"] for s in row["sites"]}:
            raise ArithmeticError(f"archived position count differs at {t}")
        spectrum = sorted(vertices.values(), reverse=True)
        previous = [comb(t-1, k) for k in range(t)] if t else []
        closed_form = sorted(previous * 2, reverse=True) if t else [1]
        if spectrum != closed_form or sum(spectrum) != 2**t:
            raise ArithmeticError(f"vertex spectrum differs at {t}")
        missing = Fraction(sum(spectrum[4:]), 2**t)
        if t in (2, 3, 4, 8, 16, 32):
            print(t, len(spectrum), missing)
        vertices = {(site+rail, rail): count
                    for site, count in positions.items() for rail in (-1, 1)}


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[1] / "results" / "result.json"
    check(json.loads(source.read_text(encoding="utf-8"))["exact"]["rows"])
