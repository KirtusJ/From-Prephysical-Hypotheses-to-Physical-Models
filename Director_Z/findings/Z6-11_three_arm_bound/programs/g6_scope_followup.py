"""Follow-up to g6_scope.py. S6 failed: the source (-2,1,1)/sqrt6, sent through the class's own analyzer diag(s) then F3/sqrt3,
gives (1/2, 5/18, 5/18, 5/18) at port 1. G6's check_banks.py (400d156, read) instead takes each arm's net contribution at the
port as a definite real signed number: rate = mean over sources of (sum_i v_i s_i)^2 / 18. Predicates fixed before the run:
 S6a  G6's reading reproduces (0, 4/9, 4/9, 4/9) exactly.
 S6b  under G6's reading, an equal-strength single-mark assignment has an all-plus rate of at least 1/9 (minimum over
      every sign triple and mark allocation of 3 arms into 3 classes, sum of squared class sums / 9).
 S6c  the two readings differ on this source: S6's class-analyzer rates are not equal to S6a's.
"""
import sys, json, itertools
from fractions import Fraction as Q
from collections import Counter
out = sys.argv[1]; fh = open(out, 'x'); R = {}
src = [(-2, 1, 1), (1, -2, 1), (1, 1, -2)]
sets = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
g6 = [sum(Q(sum(v*s for v, s in zip(row, st))**2, 18) for row in src)/3 for st in sets]
R['S6a_rates'] = [str(x) for x in g6]; R['S6a'] = g6 == [0, Q(4, 9), Q(4, 9), Q(4, 9)]
floor = min(Q(sum(x*x for x in Counter({}).values()) if False else sum(v*v for v in (lambda c: c)(sum((Counter({m: z}) for m, z in zip(marks, signs)), Counter())).values()) if False else 0, 1) for marks in [()] for signs in [()])
vals = []
for signs in itertools.product((-1, 1), repeat=3):
    for marks in itertools.product(range(3), repeat=3):
        cl = {}
        for m, z in zip(marks, signs): cl[m] = cl.get(m, 0) + z
        vals.append(Q(sum(x*x for x in cl.values()), 9))
R['S6b_min'] = str(min(vals)); R['S6b'] = min(vals) == Q(1, 9)
R['S6c'] = [str(x) for x in g6] != ['1/2', '5/18', '5/18', '5/18']
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
