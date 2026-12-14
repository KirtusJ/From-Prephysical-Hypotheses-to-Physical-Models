r"""check_arrivals_followup.py OUT -- Director Z6, 11 December 2026. Follow-up to check_arrivals_own.py run2, whose V8
FAILED and is kept: the director's off-arc chain sent (2,+) to the root at tick 2, not tick 3 (an off-by-one of the
director's, not of G6's note). Written after that failure.

 V8' a stationary chain on the carrier's vertices whose transitions are not confined to its arcs:
     (1,+) -> root 1/2, (2,+) 1/2; (2,+) -> (3,+); (3,+) -> root, T(00), T(01), (4,+) each 1/4; (4,+) -> (5,+);
     (5,+) -> T(01); root -> T(1) -> T(10) -> T(101); T(00) -> T(000); T(01) -> T(010).
     Predicate: P1(root) = 1/2, P3(root) = 1/8, P3 ports (1/8, 1/8), P5 ports (0, 1/8), all exactly. Also reported:
     which of its transitions are not arcs of the modified digraph.
"""
import sys, os, json
from fractions import Fraction as Fr
from collections import defaultdict
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
def T(w): return ('T', w)
START = ('L', 1, '+')
def arcs(v):
    if v[0] == 'L':
        x, a = v[1], v[2]
        return {('L', x + 1, '+'), ('L', x - 1, '-') if x > 1 else T('')}
    w = v[1]
    return {T('00'), T('01')} if w == '100' else {T(w + '0'), T(w + '1')}
h, q, one = Fr(1, 2), Fr(1, 4), Fr(1)
P = {START: {T(''): h, ('L', 2, '+'): h}, ('L', 2, '+'): {('L', 3, '+'): one},
     ('L', 3, '+'): {T(''): q, T('00'): q, T('01'): q, ('L', 4, '+'): q}, ('L', 4, '+'): {('L', 5, '+'): one},
     ('L', 5, '+'): {T('01'): one}, T(''): {T('1'): one}, T('1'): {T('10'): one}, T('10'): {T('101'): one},
     T('00'): {T('000'): one}, T('01'): {T('010'): one}}
d = {START: one}; L = []
for _ in range(5):
    e = defaultdict(Fr)
    for v, p in d.items():
        for w, x in P.get(v, {('sink',): one}).items(): e[w] += p * x
    d = dict(e); L.append(d)
g = lambda n, v: L[n - 1].get(v, Fr(0))
vals = [g(1, T('')), g(3, T('')), g(3, T('00')), g(3, T('01')), g(5, T('00')), g(5, T('01'))]
ok = vals == [h, Fr(1, 8), Fr(1, 8), Fr(1, 8), 0, Fr(1, 8)]
off = sorted(str((v, w)) for v, row in P.items() for w in row if w not in arcs(v))
R = {"V8'": {"pass": bool(ok), "value": {"P1 root, P3 root, P3 ports, P5 ports": [str(x) for x in vals],
                                         "transitions off the carrier's arcs": off}}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
