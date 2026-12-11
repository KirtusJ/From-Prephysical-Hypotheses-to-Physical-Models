r"""check_arrivals_own.py OUT -- Director Z6, 11 December 2026. Own check of Director G6's note "Reading two stopping
times on a finite part of the walk" (commit 61a0f32), written from the note's text and Z6-03's definition of D('--'),
without G6's checker. Map cell: "Records and measurement" (Z6-03 Prop 5: no finite part that only receives; whether
the stopping record of Z6-03 can be acted on inside a finite carrier).

Carrier (Z6-03, D('--')): line vertices (x, a), x >= 1, a in {+,-}; from (x, a) the right arc goes to (x+1, +) with
gain +1; the left arc goes to (x-1, -), or to the root T() when x = 1, with gain -1 iff a = '-'. Tree T(w) -> T(w0),
T(w1), gains +1. Sharp start (1, +). Weights at clock t: |amplitude|^2 / 2^t. "Tagged" model: the walk carries an
orthogonal label = the tick at which it left the line (unread); weights are summed over labels incoherently.
Passive read with sign phase in {+1, -1}: the arcs of T(100) are replaced by T(100) -> T(00) gain phase, -> T(01) gain -phase.

Predicates, fixed before the first run (exact rationals):
 V1 (both models, original tree) P_1(root) = 1/2, P_3(root) = 1/8; on the original tree the end law by vertex at
    t = 1..8 is the same in both models (every tree vertex at fixed t has one exit tick).
 V2 switched read: after tick 3, in units 1/sqrt8, root = -1, T(00) = +1, T(0) = 0. Swap T(00) and T(0); Hadamard
    on (root, T(0)) as (r + t, r - t)/sqrt2: coherent probabilities (0, 1/4), tagged (1/8, 1/8); negating the
    T(00) component exchanges the coherent pair; all other vertices agree between the models.
 V3 passive read: columns of T(0) and T(100) are orthogonal; in the modified digraph (truncated at depth 8) no other
    column has an arc to T(00) or T(01); amplitudes of (T(0), T(100)) at tick 2 are (1, 0)/2 and at tick 4 (-1, 1)/4.
 V4 passive read, clock 5: coherent (T00, T01) = (0, 1/8) for phase +1 and (1/8, 0) for phase -1; tagged
    (1/16, 1/16); the sum is 1/8 in all four cases; every other vertex has equal weight in the two models.
 V5 own finite completion by the note's recipe (every vertex reached through tick 4 keeps its column; the rest
    completed with signed columns): the number of vertices is 40 (as G6 reports); every column has two distinct
    successors with gains +-1; A^T A = 2I; V4's numbers hold on it for both phases.
 V6 classical control (fixed phase +1): the stationary chain of the note (launch -> root 1/2, (2,+) 1/2; root and
    T(0) split fairly; (2,+) -> (3,+); T(1) -> T(10); T(10) -> T(100) 1/2; T(100) -> T(01)) gives port
    probabilities (1/8, 1/8) at tick 3 and (0, 1/8) at tick 5, and P_3(root) differs from 1/8.
 V7 the note's inequality P5(T00) >= P3(root) P3(T00) / P1(root) holds for every stationary chain whose transitions
    are carried by the arcs of the modified digraph (argument checked on the route structure: every route of
    length 3 from (1,+) to T(00) is (1,+), root, T(0), T(00)).
 V8 (scope, director's construction) a stationary chain on the same vertices whose transitions are NOT confined to
    the carrier's arcs reproduces all five numbers P1(root) = 1/2, P3(root) = 1/8, P3 ports (1/8, 1/8),
    P5 ports (0, 1/8). Predicate: the director's chain below gives exactly these.
"""
import sys, os, json, itertools
from fractions import Fraction as Fr
from collections import defaultdict
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
def T(w): return ('T', w)
def succ(v, phase=None):
    if v[0] == 'L':
        x, a = v[1], v[2]
        left = ('L', x - 1, '-') if x > 1 else T('')
        return [(('L', x + 1, '+'), 1), (left, -1 if a == '-' else 1)]
    w = v[1]
    if phase is not None and w == '100':
        return [(T('00'), phase), (T('01'), -phase)]
    return [(T(w + '0'), 1), (T(w + '1'), 1)]
START = ('L', 1, '+')
def evolve(t, phase=None, succf=None):
    """returns per clock: coherent amplitudes {v: amp} and tagged {(v, label): amp}"""
    sf = succf or (lambda v: succ(v, phase))
    coh = {START: 1}; tag = {(START, 0): 1}; hist = []
    for clock in range(1, t + 1):
        c2 = defaultdict(int); t2 = defaultdict(int)
        for v, a in coh.items():
            for w, g in sf(v): c2[w] += g * a
        for (v, lab), a in tag.items():
            for w, g in sf(v):
                l2 = clock if (v[0] == 'L' and w[0] == 'T') else lab
                t2[(w, l2)] += g * a
        coh = {k: v for k, v in c2.items()}; tag = {k: v for k, v in t2.items()}
        hist.append((dict(coh), dict(tag)))
    return hist
def laws(h, clock):
    coh, tag = h[clock - 1]
    pc = defaultdict(Fr); pt = defaultdict(Fr)
    for v, a in coh.items(): pc[v] += Fr(a * a, 2**clock)
    for (v, l), a in tag.items(): pt[v] += Fr(a * a, 2**clock)
    return pc, pt
# V1
h = evolve(8); ok1 = True
pc1, _ = laws(h, 1); pc3, _ = laws(h, 3)
ok1 &= pc1[T('')] == Fr(1, 2) and pc3[T('')] == Fr(1, 8)
for c in range(1, 9):
    pc, pt = laws(h, c)
    ok1 &= all(pc[v] == pt[v] for v in set(pc) | set(pt))
R['V1'] = {'pass': bool(ok1), 'value': {'P1(root)': str(pc1[T('')]), 'P3(root)': str(pc3[T('')]), 'clocks compared': 8}}
# V2 switched read (amplitudes in units 1/sqrt8 at clock 3)
coh3, tag3 = h[2]
ok2 = coh3.get(T(''), 0) == -1 and coh3.get(T('00'), 0) == 1 and coh3.get(T('0'), 0) == 0
def switched(vec):  # vec: {v: amp} units 1/sqrt8; returns probabilities (exact, x2 normalization from Hadamard)
    v = dict(vec); v[T('00')], v[T('0')] = v.get(T('0'), 0), v.get(T('00'), 0)
    r, t0 = v.get(T(''), 0), v.get(T('0'), 0)
    v[T('')], v[T('0')] = r + t0, r - t0           # unnormalized Hadamard: extra factor 1/2 in probability
    return {k: Fr(a * a, 8 * 2) if k in (T(''), T('0')) else Fr(a * a, 8) for k, a in v.items()}
pcs = switched(coh3)
pts = defaultdict(Fr)
labels = {l for (_, l) in tag3}
for l in labels:
    for k, p in switched({v: a for (v, ll), a in tag3.items() if ll == l}).items(): pts[k] += p
ok2 &= (pcs.get(T(''), 0), pcs.get(T('0'), 0)) == (0, Fr(1, 4))
ok2 &= (pts.get(T(''), 0), pts.get(T('0'), 0)) == (Fr(1, 8), Fr(1, 8))
neg = dict(coh3); neg[T('00')] = -neg[T('00')]; pn = switched(neg)
ok2 &= (pn.get(T(''), 0), pn.get(T('0'), 0)) == (Fr(1, 4), 0)
ok2 &= all(pcs.get(v, 0) == pts.get(v, 0) for v in set(pcs) | set(pts) if v not in (T(''), T('0')))
ok2 &= sum(pcs.values()) == 1 and sum(pts.values()) == 1
R['V2'] = {'pass': bool(ok2), 'value': {'coherent': [str(pcs.get(T(''), 0)), str(pcs.get(T('0'), 0))],
                                       'tagged': [str(pts[T('')]), str(pts[T('0')])]}}
# V3
ok3 = True; v3 = {}
for phase in (1, -1):
    c0 = dict(succ(T('0'), phase)); c1 = dict(succ(T('100'), phase))
    ok3 &= sum(c0[w] * c1.get(w, 0) for w in c0) == 0
    verts = {START}; fr = {START}
    for _ in range(8):
        fr = {w for v in fr for w, _ in succ(v, phase)}; verts |= fr
    into = [v for v in verts if any(w in (T('00'), T('01')) for w, _ in succ(v, phase))]
    ok3 &= sorted(into) == sorted([T('0'), T('100')])
    hp = evolve(4, phase)
    a2 = (hp[1][0].get(T('0'), 0), hp[1][0].get(T('100'), 0)); a4 = (hp[3][0].get(T('0'), 0), hp[3][0].get(T('100'), 0))
    ok3 &= a2 == (1, 0) and a4 == (-1, 1)   # numerators over 2^(t/2): 2 and 4
    v3[phase] = {'tick2 numerators /2': a2, 'tick4 numerators /4': a4, 'columns into ports': [str(x) for x in into]}
R['V3'] = {'pass': bool(ok3), 'value': {str(k): v for k, v in v3.items()}}
# V4
ok4 = True; v4 = {}
for phase in (1, -1):
    hp = evolve(5, phase); pc, pt = laws(hp, 5)
    cp = (pc[T('00')], pc[T('01')]); tp = (pt[T('00')], pt[T('01')])
    ok4 &= cp == ((0, Fr(1, 8)) if phase == 1 else (Fr(1, 8), 0)) and tp == (Fr(1, 16), Fr(1, 16))
    ok4 &= sum(cp) == Fr(1, 8) and sum(tp) == Fr(1, 8)
    ok4 &= all(pc[v] == pt[v] for v in set(pc) | set(pt) if v not in (T('00'), T('01')))
    v4[phase] = {'coherent': [str(x) for x in cp], 'tagged': [str(x) for x in tp]}
R['V4'] = {'pass': bool(ok4), 'value': {str(k): v for k, v in v4.items()}}
# V5 own completion
ok5 = True; v5 = {}
for phase in (1, -1):
    cols = {}; act = {START}
    for _ in range(5):
        for v in act: cols[v] = dict(succ(v, phase))
        act = {w for v in act for w in cols[v]}
    V = set(cols) | act
    if len(V) % 2: V.add(('aux', 0))
    nV = len(V)
    sup = defaultdict(list)
    for v, c in cols.items(): sup[frozenset(c)].append(v)
    used = set(); single = []
    for s, vs in sup.items():
        if used & s: ok5 = False
        used |= s
        if len(vs) == 1: single.append((s, vs[0]))
        elif len(vs) != 2: ok5 = False
    spare = sorted(V - set(cols), key=str)
    for s, v in sorted(single, key=lambda z: str(z[1])):
        x, y = sorted(s, key=str); u = spare.pop(0); cols[u] = {x: cols[v][x], y: -cols[v][y]}
    rows = sorted(V - used, key=str)
    for i in range(0, len(rows), 2):
        x, y = rows[i], rows[i + 1]
        cols[spare.pop(0)] = {x: 1, y: 1}; cols[spare.pop(0)] = {x: 1, y: -1}
    ok5 &= not spare and set(cols) == V
    ok5 &= all(len(c) == 2 and set(c.values()) <= {1, -1} for c in cols.values())
    vl = sorted(V, key=str)
    ok5 &= all(sum(cols[a].get(w, 0) * cols[b].get(w, 0) for w in vl) == (2 if a == b else 0) for a in vl for b in vl)
    hp = evolve(5, succf=lambda v: list(cols[v].items())); pc, pt = laws(hp, 5)
    ok5 &= (pc[T('00')], pc[T('01')]) == ((0, Fr(1, 8)) if phase == 1 else (Fr(1, 8), 0))
    ok5 &= (pt[T('00')], pt[T('01')]) == (Fr(1, 16), Fr(1, 16))
    v5[phase] = {'vertices': nV, 'aux added': ('aux', 0) in V}
ok5 &= all(v['vertices'] == 40 for v in v5.values())
R['V5'] = {'pass': bool(ok5), 'value': {str(k): v for k, v in v5.items()}}
# V6, V7, V8: chains. A chain is {v: {w: p}}; probabilities after n steps from START.
def chain_law(P, n):
    d = {START: Fr(1)}
    out = []
    for _ in range(n):
        e = defaultdict(Fr)
        for v, p in d.items():
            for w, q in P.get(v, {('sink',): Fr(1)}).items(): e[w] += p * q
        d = e; out.append(dict(d))
    return out
h2 = Fr(1, 2)
P6 = {START: {T(''): h2, ('L', 2, '+'): h2}, T(''): {T('0'): h2, T('1'): h2}, T('0'): {T('00'): h2, T('01'): h2},
      ('L', 2, '+'): {('L', 3, '+'): Fr(1)}, T('1'): {T('10'): Fr(1)}, T('10'): {T('100'): h2, T('101'): h2},
      T('100'): {T('01'): Fr(1)}}
L6 = chain_law(P6, 5)
g = lambda L, n, v: L[n - 1].get(v, Fr(0))
v6 = {'P3 ports': [str(g(L6, 3, T('00'))), str(g(L6, 3, T('01')))], 'P5 ports': [str(g(L6, 5, T('00'))), str(g(L6, 5, T('01')))],
      'P1 root': str(g(L6, 1, T(''))), 'P3 root': str(g(L6, 3, T('')))}
ok6 = (g(L6, 3, T('00')), g(L6, 3, T('01')), g(L6, 5, T('00')), g(L6, 5, T('01'))) == (Fr(1, 8), Fr(1, 8), 0, Fr(1, 8))
ok6 &= g(L6, 3, T('')) != Fr(1, 8)
R['V6'] = {'pass': bool(ok6), 'value': v6}
# V7: routes of length 3 from START to T(00) in the modified digraph (either phase: same arcs)
routes = [[START]]
for _ in range(3): routes = [r + [w] for r in routes for w, _ in succ(r[-1], 1)]
r00 = [r for r in routes if r[-1] == T('00')]
ok7 = r00 == [[START, T(''), T('0'), T('00')]]
R['V7'] = {'pass': bool(ok7), 'value': {'routes of length 3 to T(00)': [[str(x) for x in r] for r in r00]}}
# V8: director's chain off the arcs: the line is used as a clock
q = Fr(1, 4)
P8 = {START: {T(''): h2, ('L', 2, '+'): h2}, T(''): {T('1'): Fr(1)}, T('1'): {T('10'): Fr(1)}, T('10'): {T('101'): Fr(1)},
      ('L', 2, '+'): {T(''): q, T('00'): q, T('01'): q, ('L', 3, '+'): q}, ('L', 3, '+'): {('L', 4, '+'): Fr(1)},
      ('L', 4, '+'): {T('01'): Fr(1)}, T('00'): {T('000'): Fr(1)}, T('01'): {T('010'): Fr(1)}}
L8 = chain_law(P8, 5)
v8 = [str(x) for x in (g(L8, 1, T('')), g(L8, 3, T('')), g(L8, 3, T('00')), g(L8, 3, T('01')), g(L8, 5, T('00')), g(L8, 5, T('01')))]
ok8 = v8 == ['1/2', '1/8', '1/8', '1/8', '0', '1/8']
R['V8'] = {'pass': bool(ok8), 'value': {'P1 root, P3 root, P3 ports, P5 ports': v8}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k: v['pass'] for k, v in R.items()}))
