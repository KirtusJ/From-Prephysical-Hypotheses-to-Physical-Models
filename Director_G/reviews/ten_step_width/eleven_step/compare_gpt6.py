"""Compare every signed equation to GPT-6's supplied Python replay."""
from collections import Counter
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from marginal_rows import system

DIGEST = "0f80f91380370867a8b37d3901454fedafedee10e46d774a3e115e1e69791245"


def equations(rows):
    return Counter(tuple(sorted(row.items())) for row in rows)


def run(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the GPT-6 attachment identified in the review")
    spec = spec_from_file_location("gpt6_replay", path)
    supplied = module_from_spec(spec)
    spec.loader.exec_module(supplied)
    for ticks, vertex, count in [(11,True,16690), (10,False,5144)]:
        assert supplied.coords(ticks) == [(s,y) for s in range(1,ticks-1)
                                          for y in range(1-s,s,2)]
        tuples = equations(supplied.build(ticks, vertex))
        radix = equations(system(ticks, vertex, 11).values())
        assert tuples == radix and tuples.total() == count
        # A change in the multiplicity of even a single equation is visible.
        radix[next(iter(radix))] += 1
        assert tuples != radix
        print(ticks, "vertex" if vertex else "position", count,
              "signed equations agree, with multiplicity")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run without -O, with the path to neon_audit_replay.py")
    run(Path(sys.argv[1]))
