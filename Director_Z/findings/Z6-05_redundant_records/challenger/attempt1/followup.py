"""Follow-up (predicates fixed before run):
 Q1 under convention (1,1) (the text's), E full: deterministic parity value == s_S for all starts (restates P4).
 Q2 under each uniform convention c, E full: the deterministic parity is a function f_c(k, s_S) only (not of s_R, s_A);
    print f_c as a table.  (Q2 fails if it depends on s_R or s_A.)
 Q3 k=5 run of P0-P8 (as in challenge.py) is done by: python3 challenge.py 5 result_k5_run1.txt (separate command).
Usage: python3 followup.py OUTFILE
"""
import sys, itertools
from challenge import run, bit
out = open(sys.argv[1], 'x')
convs = [(1, 1), (0, 1), (1, 0), (0, 0)]
q1 = [0, 0]; q2fail = []
for c in convs:
    for k in range(1, 5):
        E = set(range(1, k + 1)); n = k + 2
        table = {}
        for s in range(1 << n):
            sq, _, _ = run(k, E, s, conv=[c] * (3 + k))
            par = {}
            for b, w in sq.items():
                pv = sum(bit(b, i) for i in range(k + 1)) % 2
                par[pv] = par.get(pv, 0) + w
            det = [p for p, w in par.items() if w == 1]
            val = det[0] if det else None
            table.setdefault(bit(s, 0), set()).add(val)
            if c == (1, 1): q1[0 if val == bit(s, 0) else 1] += 1
        dep = all(len(v) == 1 for v in table.values())
        if not dep: q2fail.append((c, k))
        line = 'conv %s k=%d: s_S=0 -> parity %s ; s_S=1 -> parity %s' % (c, k, sorted(table[0], key=str), sorted(table[1], key=str))
        print(line); print(line, file=out)
line = 'Q1 pass %d fail %d ; Q2 failures %s' % (q1[0], q1[1], q2fail)
print(line); print(line, file=out); out.close()
