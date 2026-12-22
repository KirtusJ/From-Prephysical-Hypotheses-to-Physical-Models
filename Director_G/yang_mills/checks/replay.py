"""Replay the five finite studies, comparing records without relying on assert."""
from pathlib import Path
from subprocess import run
import json
import math
import sys
from flint import arb, ctx

ROOT = Path(__file__).resolve().parent
ctx.prec = 256

def verify(a, b, path, kind):
    if type(a) is not type(b):
        raise TypeError(path)
    if isinstance(a, dict):
        if set(a) != set(b):
            raise ValueError("schema " + path)
        for key in a:
            verify(a[key], b[key], f"{path}.{key}", kind)
    elif isinstance(a, list):
        if len(a) != len(b):
            raise ValueError("length " + path)
        for i, pair in enumerate(zip(a, b)):
            verify(*pair, f"{path}[{i}]", kind)
    elif isinstance(a, float):
        if not (math.isfinite(a) and math.isfinite(b) and
                math.isclose(a, b, rel_tol=1e-8, abs_tol=1e-8)):
            raise ValueError(path)
    elif kind == 'intervals' and isinstance(a, str) and '+/-' in a:
        x, y = arb(a), arb(b)
        if not (x.is_finite() and y.is_finite() and x.overlaps(y)
                and y.rad() <= 8*x.rad()):
            raise ValueError("interval " + path)
    elif a != b:
        raise ValueError(path)

def main():
    for kind in ("exact", "paths", "lattice", "switch", "intervals"):
        expected = json.loads((ROOT / (kind+".json")).read_bytes())
        proc = run([sys.executable, "-IBO", str(ROOT/(kind+".py"))],
                   cwd=ROOT, stdout=-1, check=True, timeout=150)
        verify(expected, json.loads(proc.stdout), kind, kind)
        print("PASS", kind, flush=True)
    faults = [({}, {"extra":1}), ([1], []), (2, 1), (True, 1),
              (0.0, float("nan")), (0.0, 0.25),
              ("[1 +/- 0.01]", "[2 +/- 0.01]"),
              ("[1 +/- 0.01]", "[1 +/- 9999]")]
    for expected, wrong in faults:
        try:
            verify(expected, wrong, "adverse", "intervals")
        except (TypeError, ValueError):
            continue
        raise RuntimeError("accepted bad result")
    print("PASS", len(faults), "comparator controls")

if __name__ == "__main__":
    main()
