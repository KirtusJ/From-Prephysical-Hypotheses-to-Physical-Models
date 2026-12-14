"""Compare separately calculated ideal joint probabilities to carrier output.

No builder executable is imported or run. Its rational/radical JSON columns
are parsed independently from the symbolic Bell-projector output here.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
BUILDER = HERE.parent / "network_builder"
left_path = HERE / "ideal_joint_probabilities.json"
right_path = BUILDER / "all_288_probabilities.json"
left = json.loads(left_path.read_text())
rows = json.loads(right_path.read_text())

expected_keys = {
    f"{x},{z},{b},{a},{c}"
    for x in range(3) for z in range(6) for b in range(4)
    for a in (-1, 1) for c in (-1, 1)
}
assert set(left) == expected_keys
right = {}
for row in rows:
    key = f"{row['x']-1},{row['z']-1},{2*row['b1']+row['b2']},{row['a']},{row['c']}"
    assert key not in right
    rational = Fraction(row["p"]["rational"])
    radical = Fraction(row["p"]["sqrt2"])
    right[key] = (sp.Rational(rational.numerator, rational.denominator)
                  + sp.Rational(radical.numerator, radical.denominator)*sp.sqrt(2))
assert set(right) == expected_keys

def unequal_entries(other):
    return [key for key in sorted(expected_keys)
            if sp.simplify(sp.sympify(left[key])-other[key]) != 0]

differences = unequal_entries(right)
assert not differences
# An actual altered probability must be detected; this is not a self-comparison.
corrupted = dict(right)
first_key = sorted(expected_keys)[0]
corrupted[first_key] += sp.Rational(1, 65536)
assert unequal_entries(corrupted) == [first_key]

result = {
    "status": "PASS",
    "exact_entries_compared": len(expected_keys),
    "differing_entries": differences,
    "index_map": "x,z: builder one-based to challenger zero-based; b=2*b1+b2; a,c unchanged",
    "input_files": {
        str(left_path): hashlib.sha256(left_path.read_bytes()).hexdigest(),
        str(right_path): hashlib.sha256(right_path.read_bytes()).hexdigest(),
    },
    "adverse_control": {"corruption": "add 1/65536 to one entry", "detected_entries": [first_key]},
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Independent mathematical implementations within one model family, source-aware; not external independent replication",
}
(HERE / "builder_comparison.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
