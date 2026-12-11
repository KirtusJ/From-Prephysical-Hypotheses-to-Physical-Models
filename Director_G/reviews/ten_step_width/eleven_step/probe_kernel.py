"""Test whether a B5 kernel can contain a specified mask, independent of width.

Every node is a proposed subspace U of the register kernel. An imbalanced
Fourier row must acquire at least one term of the opposite sign. Branch on
all compatible cosets carrying that sign. A balanced node gives an actual
register: use the quotient by U. A cutoff never certifies an exclusion.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cancellation import build, peel, span


class KernelTest:
    def __init__(self, rows, excluded):
        self.rows = [r for r in rows if r]
        self.excluded = excluded
        self.touches = defaultdict(list)
        for i, row in enumerate(self.rows):
            for mask in row:
                self.touches[mask].append(i)
        self.nodes = 0

    def search(self, subspace, depth):
        self.nodes += 1
        if self.nodes > self.limit:
            return "cutoff", None
        touched = {i for u in subspace for i in self.touches.get(u, ())}
        best = None
        best_row = None
        for i in sorted(touched):
            row = self.rows[i]
            imbalance = sum(row.get(u, 0) for u in subspace)
            if imbalance == 0:
                continue
            totals = Counter()
            for mask, coefficient in row.items():
                coset = min(mask ^ u for u in subspace)
                if coset:
                    totals[coset] += coefficient
            eligible = [c for c, weight in totals.items()
                        if weight * imbalance < 0 and
                        all((c ^ u) not in self.excluded for u in subspace)]
            if sum(abs(totals[c]) for c in eligible) < abs(imbalance):
                return "excluded", [i]
            if best is None or len(eligible) < len(best):
                best, best_row = eligible, i
        if best is None:
            return "witness", subspace
        if depth <= 0:
            return "cutoff", None
        unknown = False
        children = []
        for coset in sorted(best):
            status, witness = self.search(subspace | {coset ^ u for u in subspace}, depth - 1)
            if status == "witness":
                return status, witness
            if status == "excluded":
                children.append([coset, witness])
            unknown |= status == "cutoff"
            if self.nodes > self.limit:
                break
        if unknown:
            return "cutoff", None
        return "excluded", [best_row, children]

    def test(self, mask, depth=3, limit=500):
        self.nodes, self.limit = 0, limit
        if mask in self.excluded:
            return "excluded", None
        return self.search({0, mask}, depth)


def stairs(steps, lower):
    return [1 << i for i, (s, y) in enumerate(
        (s, y) for s in range(1, steps - 1) for y in range(1 - s, s, 2))
            if y in (lower, lower + 1)]


def make_test(steps, law):
    rows, _, _ = build(steps, law)
    if law == "vertex" and steps > 2:
        rows += build(steps - 1, "position")[0]
    rows = [dict(items) for items in sorted({tuple(sorted(row.items())) for row in rows if row})]
    reduced, excluded, _ = peel(rows)
    return KernelTest(reduced, excluded), rows


def verify_witness(rows, kernel):
    assert len(kernel) == 1 << (len(kernel).bit_length() - 1)
    assert 0 in kernel and all((u ^ v) in kernel for u in kernel for v in kernel)
    assert all(sum(row.get(u, 0) for u in kernel) == 0 for row in rows)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("steps", type=int)
    ap.add_argument("law", choices=["vertex", "position"])
    ap.add_argument("--depth", type=int, default=3)
    ap.add_argument("--limit", type=int, default=500)
    ap.add_argument("--layers", nargs="+", type=int, default=[-3, -2, -1, 0, 1, 2])
    args = ap.parse_args()
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    test, rows = make_test(args.steps, args.law)
    print("Sign exclusions", len(test.excluded), flush=True)
    for y in args.layers:
        basis = stairs(args.steps, y)
        counts, first = Counter(), None
        work = 0
        for k in sorted(span(basis) - {0}):
            status, witness = test.test(k, args.depth, args.limit)
            counts[status] += 1
            work += test.nodes
            if status == "excluded":
                test.excluded.add(k)
            elif status == "witness" and first is None:
                verify_witness(rows, witness)
                first = k, sorted(witness)
        print(y, "dimension", len(basis), dict(counts), "nodes", work,
              "first passing kernel", first, flush=True)
