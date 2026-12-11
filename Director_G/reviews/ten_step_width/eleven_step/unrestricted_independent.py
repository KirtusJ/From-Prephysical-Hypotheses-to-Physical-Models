"""Independent seven-bit encoding and a satisfying physical eight-bit control.

Use --tuple-source FILE for the supplied GPT-6 visit-count enumeration.
Use --solve for a fresh CaDiCaL run (python-sat required). --emit DIR writes
the seven-bit DIMACS formula and, with --solve, the solver's DRAT proof.
"""
import argparse
from itertools import product
from functools import cache, reduce
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from operator import xor
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "spatial_layers")]
from check_four import physical_rows
from check_higher import proven_global_masks
from check_parity import flux, linear_value
from compare_gpt6 import DIGEST
from row_probe import fixed_point
from verify_kernels import span

ANCHORS = (8, 64, 2048, 65536, 8388608, 1073741824, 549755813888)
CNF_HASH = "cf11e21e9b5b37156d863646ea3a917c3edd5ea4c0673c9e4091aeab6eb93157"


def input_rows(path):
    rows = physical_rows()
    if path is None:
        return rows
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    spec = spec_from_file_location("supplied_tuple_rows", path)
    supplied = module_from_spec(spec)
    spec.loader.exec_module(supplied)
    vertex = supplied.build(11, True)
    earlier = supplied.build(10, False)
    independent = sorted({tuple(sorted(row.items())) for row in vertex + earlier})
    assert (len(vertex), len(earlier), len(independent)) == (16690, 5144, 16812)
    assert rows == independent
    return independent


def upper_control():
    """Change the eight output coordinates of the explicit W5 physical register."""
    labels = [v for row in flux(11, [[1], [2, 2], [1, 0, 1]]) for v in row]
    old = [linear_value(m, labels) for m in ANCHORS]
    extra = next(m for m in range(1, 256) if m not in span(old))
    basis = old + [extra]
    reverse = {reduce(xor, (v for i, v in enumerate(basis) if mask >> i & 1), 0): mask
               for mask in range(256)}
    normalized = [reverse[v] for v in labels]
    assert [linear_value(m, normalized) for m in ANCHORS] == [1 << i for i in range(7)]
    return normalized


def encode(bits, rows, excluded, control):
    """Attach expected values for a feasible register to every auxiliary variable."""
    expected = [False]  # DIMACS variable identifiers start at 1.
    clauses = []
    anchor_positions = sum(ANCHORS)
    limit = (1 << bits) - 1

    def allocate(value):
        expected.append(bool(value))
        return len(expected) - 1

    @cache
    def image(mask):
        assert mask and not (mask & anchor_positions)
        value = linear_value(mask, control)
        out = [allocate(value >> j & 1) for j in range(bits)]
        support = [1 << i for i in range(mask.bit_length()) if mask >> i & 1]
        if len(support) > 1:
            left = sum(support[:len(support) // 2])
            for a, b, c in zip(image(left), image(mask ^ left), out):
                for u, v in product((False, True), repeat=2):
                    clauses.append([-a if u else a, -b if v else b, c if u != v else -c])
        return out

    @cache
    def merged(mask):
        upper = mask & ~anchor_positions
        lower = sum(1 << j for j, a in enumerate(ANCHORS) if mask & a)
        zero = allocate((linear_value(mask, control) & limit) == 0)
        if upper:
            mismatch = [-x if lower >> j & 1 else x for j, x in enumerate(image(upper))]
            clauses.append([zero, *mismatch])
            clauses.extend([[-zero, -x] for x in mismatch])
        else:
            clauses.append([zero if lower == 0 else -zero])
        return zero

    for mask in sorted(excluded):
        clauses.append([-merged(mask)])
    remaining = sorted({tuple((m, a) for m, a in row if m not in excluded) for row in rows} - {()})
    for row in remaining:
        if len(row) <= 7:
            flags = [merged(m) for m, _ in row]
            for picked in product((False, True), repeat=len(row)):
                if sum(a * int(b) for (_, a), b in zip(row, picked)):
                    clauses.append([-v if b else v for v, b in zip(flags, picked)])
            continue
        for sign in (-1, 1):
            left = [(merged(m), a * sign) for m, a in row if a * sign > 0]
            right = [(merged(m), -a * sign) for m, a in row if a * sign < 0]
            for v, weight in left:
                clauses.append([-v, *[u for u, _ in right]])
                if len(right) <= 8:
                    for u, available in right:
                        if available < weight:
                            # This opposite term alone cannot cancel the selected weight.
                            clauses.append([-v, *[j for j, _ in right if j != u]])
    failed = sum(not any(expected[abs(v)] == (v > 0) for v in clause) for clause in clauses)
    return len(expected) - 1, clauses, failed


def dimacs(variables, clauses):
    yield f"p cnf {variables} {len(clauses)}\n".encode("ascii")
    for clause in clauses:
        yield (" ".join(map(str, clause)) + " 0\n").encode("ascii")


def replay(args):
    rows = input_rows(args.tuple_source)
    maps = [dict(row) for row in rows]
    active = set().union(*maps)
    previous = proven_global_masks()
    assert len(previous) == 14049
    excluded, stages = fixed_point(maps, active | previous, previous)
    assert stages == [14191, 15348, 15403, 15408]
    assert span(ANCHORS) - {0} <= excluded
    labels = upper_control()
    assert all(sum(a for m, a in row if linear_value(m, labels) == 0) == 0 for row in rows)
    for bits, expected in [(8, (147858, 814057, 0)), (7, (132682, 727182, 6))]:
        variables, clauses, failed = encode(bits, rows, excluded, labels)
        assert (variables, len(clauses), failed) == expected
        print(f"{bits} bits: {variables} variables, {len(clauses)} clauses, "
              f"{failed} calibration clause failures.", flush=True)
    digest = sha256()
    if args.emit is not None:
        args.emit.mkdir(exist_ok=True, parents=True)
        output = (args.emit / "alternate.cnf").open("wb")
    else:
        output = None
    try:
        for line in dimacs(variables, clauses):
            digest.update(line)
            if output is not None:
                output.write(line)
    finally:
        if output is not None:
            output.close()
    assert digest.hexdigest() == CNF_HASH
    print("Alternate seven-bit DIMACS SHA-256", CNF_HASH, flush=True)
    if args.solve:
        from pysat.solvers import Solver
        with Solver(name="cadical195", bootstrap_with=clauses, with_proof=args.emit is not None) as solver:
            assert solver.solve() is False
            print("Alternate encoding UNSAT;", solver.accum_stats()["conflicts"], "conflicts.")
            if args.emit is not None:
                with (args.emit / "alternate.drat").open("w", encoding="ascii", newline="\n") as out:
                    for line in solver.get_proof():
                        out.write(line + "\n")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tuple-source", type=Path)
    parser.add_argument("--solve", action="store_true")
    parser.add_argument("--emit", type=Path)
    replay(parser.parse_args())
