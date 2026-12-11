"""Follow-up to nsit.py (run1). Two predicates failed there; both failed runs are kept.
Diagnoses written before this run:
 C0 failed because the planted fault sat at site 0, where the walker from (0, 0) has no amplitude at t = 1
    (it is at sites 1 and 2); a fault where the walker is absent cannot act. The control was badly placed.
 P5's square half ("changes for at least one choice") failed: with instrument 2 reading site 0 at tick 3, no
    instrument 1 at tick 1 changes the register-2 law. The predicate was a guess about one later read, with no
    basis; P1 says only that SOME later evolution and read sees the disturbance.
Predicates, fixed before this run (same model and code as nsit.py, imported by path):
 C0b the non-uniform fault placed where the walker is: C_1 = [[1,1],[1,-1]], C_x = I elsewhere, start (0, 0),
     t = 1: the count end law at T = 5 is proportional to neither 1 nor 2 times the law without it.
 P5b instrument 2 = X at site x*, I elsewhere, at t2 = 5 (the end), on register 2, for x* in {0, 1, 2};
     instrument 1 any of F1 at t1 = 1: count, register-2 law unchanged for every choice (32,768 x 3); square,
     changed for at least one (instrument 1, x*). If it fails, it is recorded with the list of laws.
 P5c the number of F1 instruments 1 that change the square register-2 law for some x* is printed, beside the
     number whose records differ on the walker's support at t1 (P1's right-hand side false).
"""
import sys, json, itertools, importlib.util, os, io, contextlib
out = sys.argv[1]; fh = open(out, 'x'); R = {}
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'nsit.py')).read()
cut = src.index("P1 = P2 = P3 = True")          # reuse definitions only, not nsit.py's own run
ns = {'__name__': 'nsit_defs', 'sys': sys}
code = src[:cut].replace("out = sys.argv[1]; fh = open(out, 'x'); R = {}", "R = {}")
exec(compile(code, 'nsit_defs', 'exec'), ns)
run, end_law, scale, F1, ONE, ZERO, col0, rho_at = (ns[k] for k in ('run', 'end_law', 'scale', 'F1', 'ONE', 'ZERO', 'col0', 'rho_at'))
I2 = [[ONE, ZERO], [ZERO, ONE]]; X2 = [[ZERO, ONE], [ONE, ZERO]]; Hc = [[ONE, ONE], [ONE, (-1, 0)]]
s0 = (0, 0)
base = end_law(run(s0, [], True), True)
lc = end_law(run(s0, [(1, [I2, Hc, I2], 0)], True), True)
R['C0b'] = bool(lc != base and lc != scale(base, 2))
def reg2(insts, count): return end_law(run(s0, insts, count), count, idx=(3,))
p5c = True; changed = 0; records = 0
_, support = rho_at(s0, 1, None)
for Cs in itertools.product(range(len(F1)), repeat=3):
    C = [F1[i] for i in Cs]; ch = False
    for xs in range(3):
        C2 = [X2 if x == xs else I2 for x in range(3)]
        p5c &= reg2([(1, C, 0), (5, C2, 1)], True) == reg2([(5, C2, 1)], True)
        ch |= reg2([(1, C, 0), (5, C2, 1)], False) != reg2([(5, C2, 1)], False)
    changed += ch; records += len({col0(C[x]) for x in support}) > 1
R['P5b'] = bool(p5c and changed > 0); R['P5b_parts'] = dict(count_unchanged_all=bool(p5c), square_changed=changed)
R['P5c'] = dict(instruments=32 ** 3, change_square_reg2_for_some_site=changed, record_on_support=records)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
