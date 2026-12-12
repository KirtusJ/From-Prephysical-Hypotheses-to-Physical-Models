"""Generate independently replayable certificates for width-free kernel membership."""
import argparse
from pathlib import Path
import gzip
import json

from probe_kernel import make_test, stairs, span


def basis(vectors):
    generated = {0}
    independent = []
    for v in sorted(vectors):
        if v not in generated:
            independent.append(v)
            generated |= {v ^ u for u in generated}
    assert generated == vectors
    return independent


def generate(steps, scope, output, law="vertex"):
    test, rows = make_test(steps, law)
    active = set().union(*rows)
    targets = active if scope == "all" else set.union(
        *(span(stairs(steps, y)) - {0} for y in range(-5, 5)))
    excluded, witnesses, passed = [], [], set()
    schedule = [(1, 100), (2, 100), (3, 200), (4, 400), (5, 800), (7, 2000)]
    if steps == 10 and law == "position":
        schedule.extend([(9, 5000), (11, 20000)])
    if steps == 11 and scope == "stairs":
        schedule.extend([(9, 3000), (10, 18000)])
    for depth, budget in schedule:
        unresolved = sorted(targets - test.excluded - passed)
        if not unresolved:
            break
        for k in unresolved:
            if k in passed:
                continue
            result, proof = test.test(k, depth, budget)
            if result == "excluded":
                test.excluded.add(k)
                excluded.append((k, proof))
            elif result == "witness":
                passed.update(proof)
                witnesses.append(basis(proof))
        print(depth, len(targets & test.excluded), len(targets & passed),
              len(targets - test.excluded - passed), flush=True)
        data = dict(steps=steps, law=law, scope=scope, exclusions=excluded, kernels=witnesses)
        output.write_bytes(gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0))
    if targets - test.excluded - passed:
        print("Search limit reached; the file is a partial certificate.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("steps", type=int)
    parser.add_argument("scope", choices=["all", "stairs"])
    parser.add_argument("output", type=Path)
    parser.add_argument("--law", choices=["position", "vertex"], default="vertex")
    args = parser.parse_args()
    generate(args.steps, args.scope, args.output, args.law)
