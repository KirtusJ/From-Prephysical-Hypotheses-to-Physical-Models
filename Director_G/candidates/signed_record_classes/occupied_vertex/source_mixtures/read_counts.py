"""Reconcile both Mazurek et al. count workbooks and score their primary data.

Usage: python read_counts.py <integrated.xlsx> <100-runs.xlsx>
See experiment.md for the public supplementary archive and the relabelling.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from pathlib import Path
from statistics import mean, stdev
from xml.etree import ElementTree
from zipfile import ZipFile


INTEGRATED = "be168293d7755c273fbaff71c9c3d66f54773aa9d40f0ec46c39bd3765a64bfb"
BY_RUN = "11d000550a4248135a2032a2712c24a118cdf529fb0c01a1e11e4bf76993cd5e"
NS = {"s": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def records(path, expected_digest, run_count):
    if sha256(path.read_bytes()).hexdigest() != expected_digest:
        raise ValueError(f"Unexpected workbook digest for {path}")
    with ZipFile(path) as workbook:
        strings = ["".join(item.itertext()) for item in ElementTree.fromstring(
            workbook.read("xl/sharedStrings.xml"))]
        sheet = ElementTree.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
    data = [{} for _ in range(run_count)]
    for row in sheet.findall("s:sheetData/s:row", NS):
        index = int(row.get("r"))
        if not 3 <= index < 3 + run_count * 8:
            continue
        cells = {c.get("r")[:-len(str(index))]: c for c in row}
        def value(column):
            cell = cells[column]
            val = cell.findtext("s:v", namespaces=NS)
            return strings[int(val)] if cell.get("t") == "s" else int(val)
        multiple = run_count > 1
        run = value("A") - 1 if multiple else 0
        axis, bit = map(int, value("B" if multiple else "A").removeprefix("P_").split(","))
        columns = "CDEFGHIJ" if multiple else "BCDEFGHI"
        for i in range(4):
            key = (axis, bit, i + 1)
            assert key not in data[run]
            data[run][key] = (value(columns[2*i]), value(columns[2*i + 1]))
    assert all(len(run) == 32 for run in data)
    return data


def probabilities(data):
    return {key: Fraction(counts[0], sum(counts)) for key, counts in data.items()}


def score(prob, a, b):
    c = 6 - a - b
    r = lambda i, t: prob[t, 0, i] - prob[t, 1, i]
    return Fraction(1, 2) + (r(a, a) - r(a, b) - r(c, a) - r(c, b))/8


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("integrated", type=Path)
    parser.add_argument("by_run", type=Path)
    args = parser.parse_args()
    pooled, = records(args.integrated, INTEGRATED, 1)
    runs = records(args.by_run, BY_RUN, 100)
    for (axis, bit, i), totals in pooled.items():
        # These published workbooks give opposite labels to the auxiliary pair.
        run_key = (axis, 1 - bit if axis == 4 else bit, i)
        assert tuple(sum(run[run_key][b] for run in runs) for b in (0, 1)) == totals
    print("All 64 counts reconcile after swapping auxiliary P4 labels; total:",
          sum(map(sum, pooled.values())))
    pairs = tuple(permutations((1, 2, 3), 2))
    prob = probabilities(pooled)
    for a, b in pairs:
        print(f"pair ({a},{b}): {float(score(prob, a, b)):.10f}")
    print("six-pair mean, integrated:", float(mean(score(prob, a, b) for a, b in pairs)))
    run_probs = (probabilities(run) for run in runs)
    run_scores = [float(mean(score(table, a, b) for a, b in pairs)) for table in run_probs]
    print("equal-run six-pair mean and standard error:", mean(run_scores), stdev(run_scores)/10)
    print("pair (1,2) contributing coincidences:",
          sum(sum(pooled[t, bit, i]) for t in (1, 2) for bit in (0, 1) for i in (1, 3)))
    for i in (1, 2, 3, 4):
        parity_gap = sum(prob[1, bit, i] - prob[2, bit, i] for bit in (0, 1))/2
        print(f"pair (1,2), M{i}, even minus odd outcome-0 probability: {float(parity_gap):+.10f}")


if __name__ == "__main__":
    main()
