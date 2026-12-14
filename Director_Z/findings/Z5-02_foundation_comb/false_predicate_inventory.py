"""Inventory of every JSON value that is exactly `false`, or a string starting FAIL/False, in result files.
Scope: all *.json under Director_Z/computation and edition/COMPUTATION (argv[1] = repository root).
Output: CSV rows (path, sha256, key path, value) on stdout, sorted. No judgement of which keys are predicates
is made here; the key path is given in full so that grouped labels are not merged.
"""
import json, sys, hashlib, pathlib, csv
root = pathlib.Path(sys.argv[1]); w = csv.writer(sys.stdout); w.writerow(["path", "sha256", "key_path", "value"])
def walk(o, p):
    if o is False or (isinstance(o, str) and o.strip().lower().startswith(("fail", "false"))): yield p, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + f"[{i}]")
n = bad = 0
for base in ("Director_Z/computation", "edition/COMPUTATION"):
    for f in sorted((root / base).rglob("*.json")):
        n += 1; b = f.read_bytes()
        try: o = json.loads(b)
        except Exception: bad += 1; w.writerow([f.relative_to(root), hashlib.sha256(b).hexdigest(), "(not JSON)", ""]); continue
        for p, v in walk(o, ""): w.writerow([f.relative_to(root), hashlib.sha256(b).hexdigest(), p, str(v)[:80]])
print(f"files_scanned={n} unparsable={bad}", file=sys.stderr)
