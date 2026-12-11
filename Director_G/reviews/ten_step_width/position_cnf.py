"""Generate the five- or six-bit position query by summing the two rail laws."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
from build_proof_cnf import BASIS, deductions, generate, path_rows
from cancellation import build, check_cone, peel, span


def position_input():
    rows, raw_masks, pairs = build(law="position")
    def multiset(system):
        return Counter(tuple(sorted(row.items())) for row in system)
    assert multiset(rows) == multiset(path_rows("position"))
    assert sum(bool(row) for row in rows) == 5144
    remaining, forbidden, _ = peel(rows)
    active = [row for row in remaining if row]
    weights = json.loads(Path(__file__).with_name("position_cone.json").read_text())
    added = check_cone(active, weights)
    assert (len(rows), raw_masks, pairs, len(forbidden), len(added)) == (5263,7917,48108,2722,55)
    assert span(BASIS)-{0} <= forbidden
    forbidden.update(added)
    while extra := deductions(active, forbidden):
        forbidden.update(extra)
    return active, forbidden, sorted(forbidden)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int, choices=(5,6))
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    rows, exclusions, order = position_input()
    variables, clauses = generate(rows, exclusions, order, width=args.width)
    with args.output.open("x", encoding="ascii", newline="\n") as out:
        out.write(f"p cnf {variables} {len(clauses)}\n")
        for clause in clauses:
            out.write(" ".join(map(str,clause)) + " 0\n")
    print(len(exclusions), "proven exclusions;", variables, "variables;", len(clauses), "clauses")
    print(hashlib.sha256(args.output.read_bytes()).hexdigest())
