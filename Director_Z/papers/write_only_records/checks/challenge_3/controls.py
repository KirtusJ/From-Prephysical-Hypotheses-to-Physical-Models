"""Controls for the exact criterion code of chal_every.py (predicates fixed before run):
C1 no register, t=7: exact per-site criterion must FAIL.
C2 full rail record (bit s-1 = [a_s=-1], s=1..t-1), t=7: must PASS.
C3 EVERY_7 with the tick-5 write dropped: must FAIL.
C4 EVERY_7 with the fresh bits written BEFORE the tick (W_{s-1}, records a_{s-1}) i.e. off-by-one
   indexing s=4..t-2: report pass/fail (tests whether the indexing matters)."""
import sys, runpy
src = open(sys.argv[1]).read().split("# ---- P0 control")[0]
src = src.replace('fout = open(OUT, "x")', 'fout = open("/dev/null", "w")')
full = open(sys.argv[1]).read()
ext = full.split("def merged_pairs")[1].split("for t in range(5, 10):")[0]
src += "\ndef merged_pairs" + ext
g = {}; exec(src, g)
from collections import defaultdict
def ok(t, run):
    cl = g['classes'](t, run); _, ps = g['csums'](t, cl)
    return all(v == 0 for v in ps.values()), len(cl)
t = 7
print("C1 none", ok(t, []))
print("C2 full rail", ok(t, [(s, s-1, lambda x, a: a == -1) for s in range(1, t)]))
print("C3 drop5", ok(t, [w for w in g['EVERY'](t) if w[0] != 5]))
print("C4 shifted", ok(t, g['COR10'] + [(s-1, 2+s-5, lambda x, a: a == -1) for s in range(5, t)]))
