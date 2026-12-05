"""Audit the actual per-equation CNF slices in Z5's deposited eight-step encoder.

Run with Python, python-sat, and the path to w8sat.py from commit 06b1ed8.
The rows take at most 16 merge flags, so all their truth tables fit here.
"""
import hashlib
import runpy
import sys
import tempfile
from itertools import product
from pathlib import Path

from pysat.solvers import Solver
from w8_walk_equations import check_walk_equations


def audit(encoder):
    source = encoder.read_text().splitlines()
    loop = source.index("for key, coef in EQ.items():") + 1
    offsets = []

    def watch(frame, event, arg):
        if frame.f_code.co_filename != str(encoder) or frame.f_code.co_name != "<module>":
            return None
        if event == "line" and frame.f_lineno == loop:
            offsets.append(len(frame.f_locals["clauses"]))
        return watch

    with tempfile.TemporaryDirectory() as tmp:
        saved = sys.argv
        sys.argv = [str(encoder), "8", "4", str(Path(tmp) / "result")]
        sys.settrace(watch)
        try:
            data = runpy.run_path(str(encoder))
        finally:
            sys.settrace(None)
            sys.argv = saved

    check_walk_equations(data)
    clauses = data["clauses"]
    header = f'p cnf {data["pool"].top} {len(clauses)}\n'
    dimacs = header + "".join(" ".join(map(str, c))+" 0\n" for c in clauses)
    assert hashlib.sha256(dimacs.encode()).hexdigest() == (
        "cbc1c5e9adcbb7bc6d9732c40257ae5877c165a89fa4ff9cd2ea61a64e9bfc76"
    )
    assert len(offsets) == len(data["EQ"])+1 and offsets[-1] == len(clauses)
    allocated = {abs(lit) for clause in clauses[:offsets[0]] for lit in clause}
    tested = 0
    for index, weights in enumerate(data["EQ"].values()):
        terms = [(data["m"][k], a) for k, a in weights.items() if a]
        row = clauses[offsets[index]:offsets[index+1]]
        local = {abs(lit) for clause in row for lit in clause} - {lit for lit, _ in terms}
        assert local.isdisjoint(allocated), index
        allocated.update(local)
        with Solver(name="glucose3", bootstrap_with=row) as solver:
            for flags in product((False, True), repeat=len(terms)):
                assumptions = [lit if flag else -lit for (lit, _), flag in zip(terms, flags)]
                total = sum(a for (_, a), flag in zip(terms, flags) if flag)
                assert solver.solve(assumptions=assumptions) == (total == 0), (index, flags)
                tested += 1
    print(f"{len(offsets)-1} actual CNF rows, {tested} complete merge-flag assignments verified")


if __name__ == "__main__":
    audit(Path(sys.argv[1]).resolve())
