"""Verify the integer duals at the one-row fixed point and their prefix transfer."""
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from row_probe import build, check_cone, fixed_point
from verify_kernels import verify

HERE = Path(__file__).resolve().parent


def refined(t, law):
    rows = build(t, law)[0]
    masks = set().union(*rows)
    pure, _ = fixed_point(rows, masks)
    weights, = json.loads((HERE / f"{law}_refined_cone.json").read_text())
    residuals = [{m: a for m, a in row.items() if m not in pure} for row in rows]
    # check_cone computes the integer linear combination of the residual
    # equations. All surviving coefficients must be nonnegative.
    positive = check_cone([row for row in residuals if row], weights)
    assert not positive & pure
    final, stages = fixed_point(rows, masks, pure | positive)
    print(t, law, "pure", len(pure), "positive dual columns", len(positive),
          "with repeated conditional exclusions", stages)
    return pure, final


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    pure_v, final_v = refined(10, "vertex")
    pure_p, final_p = refined(10, "position")
    assert (len(pure_v), len(final_v)) == (4562, 4724)
    assert (len(pure_p), len(final_p)) == (4085, 4105)
    vertex = build(11)[0]
    rows = vertex + build(10, "position")[0]
    active = set().union(*vertex)
    transferred, stages = fixed_point(rows, active, final_p - pure_p)
    assert len(final_p - pure_p) == 20 and len(transferred) == 11519
    print("11 vertex with the 20 additional position units", stages)
    with redirect_stdout(StringIO()):
        _, all_position, _ = verify(HERE / "t10_position.json.gz")
    stronger, stages = fixed_point(rows, active, all_position)
    assert transferred <= stronger and len(stronger) == 14731
    print("11 vertex with all 5733 certified position units", stages)
