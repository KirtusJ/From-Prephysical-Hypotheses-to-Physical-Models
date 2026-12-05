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


def satisfying_rows(gates, variables):
    """Enumerate the models of a small clause block in the given bit order."""
    assert {abs(lit) for clause in gates for lit in clause} == set(variables)
    for bits in product((False, True), repeat=len(variables)):
        values = dict(zip(variables, bits, strict=True))
        if all(any(values[abs(lit)] == (lit > 0) for lit in clause) for clause in gates):
            yield bits


def check_merge_flags(data, gates):
    # Follow parity expressions in the actual certificate, with every input
    # represented by its own basis vector in the space of register maps.
    width = data["Bb"]
    plaquettes = len(data["kap"])
    basis = {lit: 1 << (width*p+j) for p, row in enumerate(data["kap"]) for j, lit in enumerate(row)}
    assert len(basis) == width*plaquettes
    known = set(basis)
    cursor = 0
    for mask, flag in sorted(data["m"].items()):
        while len(gates[cursor]) == 3:
            block = gates[cursor:cursor+4]
            variables = {abs(lit) for clause in block for lit in clause}
            output, = variables - known
            a, b = sorted(variables & known)
            models = set(satisfying_rows(block, (a, b, output)))
            assert models == {(x, y, x ^ y) for x, y in product((False, True), repeat=2)}
            basis[output] = basis[a] ^ basis[b]
            known.add(output)
            cursor += 4
        block = gates[cursor:cursor+width+1]
        outputs = sorted({abs(lit) for clause in block for lit in clause} - {flag})
        assert len(outputs) == width and flag not in known
        expressions = {basis[z] for z in outputs}
        expected = {sum(1 << (width*p+j) for p in range(plaquettes) if mask & (1 << p)) for j in range(width)}
        assert expressions == expected
        models = set(satisfying_rows(block, (*outputs, flag)))
        assert models == {(*v, not any(v)) for v in product((False, True), repeat=width)}
        known.add(flag)
        cursor += width+1
    assert cursor == len(gates)
    print(f"All {len(data['m'])} merge flags compute equality of their {width} output bits.")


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
    check_merge_flags(data, clauses[:offsets[0]])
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
