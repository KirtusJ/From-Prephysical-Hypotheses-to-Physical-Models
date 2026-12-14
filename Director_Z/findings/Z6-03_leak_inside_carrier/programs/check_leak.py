r"""check_leak.py OUT -- Director Z6, 11 December 2026. A register made of the carrier: a half-line with a tree.
Map cell this could change: "Records and measurement" (missing: an account of an apparatus inside the carrier).

Carrier D(m), m in {'--', '++'} (which diagonal entry of the coin carries the sign -1; the text of the source
used for the known answer fixes one convention and this program runs both):
  line vertices (x, a), x >= 1, a = +1 or -1; tree vertices ('T', w), w a word over {0, 1}.
  arcs from (x, a): to (x+1, +1) and to L(x), where L(x) = (x-1, -1) if x >= 2 and L(1) = ('T', '') (the root).
  gains: +1 except the arc (x,-1) -> L(x) for m = '--' and the arc (x,+1) -> (x+1,+1) for m = '++', which are -1.
  arcs from ('T', w): to ('T', w0) and ('T', w1), gains +1.
Every vertex has out-degree two and gains are +1 or -1. Amplitudes are integers (the factor 2^(-t/2) is kept apart).

Predicates, fixed before the first run:
 Z1 (exact) norm-preserving of degree two: over all vertices within 10 ticks of (1,+1) or (1,-1), any two distinct
    columns of the step matrix are orthogonal and every column has squared norm 2. Reported: number of columns
    and of pairs with a common successor.
 Z2 (exact) the end-vertex read at one time gives the statistics of a measurement repeated at every tick.
    Independent computation: the process of Bach et al. (arXiv quant-ph/0207008, section "Absorbing boundaries
    and exit probabilities"): apply the step on the full line, ask "is the particle at site 0?", stop on yes,
    otherwise project and continue; done here on a dense vector with exact rationals for squared amplitudes.
    For both m, both starts (1,+1), (1,-1) and every t <= 14: the weight (sum of squares / 2^t) at time t on
    tree vertices of depth k equals the probability that the measured walk stops at tick t - k, for k = 0..t-1,
    and the weight left on the line equals the probability of not having stopped.
 Z3 (exact) in the tree nothing merges and at the root things do: every tree vertex of depth k >= 1 at any time
    t <= 14 receives exactly as many histories as the root received at tick t - k (each once more per path);
    and at some tick <= 14 the root receives two histories of opposite sign. Reported: the first such tick.
 Z4 (exact against a formula not computed by the same loop) under the count (weight = number of histories / 2^t)
    the weight on the tree by tick T is 1 - C(T, floor(T/2)) / 2^T for T = 1..60 (the ballot count for a simple
    walk from 1 not having reached 0), for both m and both starts.
 Z5 (known answer from the source, read in full text: "p1 = 2/pi ... q1 = 2/pi ... a particle starting at location
    1 has a 1 - 2/pi ~ 0.3634 probability of escaping the absorbing boundary at location 0"): for both m and
    both starts, with a_T = weight on the tree by tick T under the square: 2/pi - a_T is positive and strictly
    decreasing along T = 100, 200, 400, 800. No rate is assumed; the gaps and their ratios are reported. The
    comparison with 2/pi uses 50-digit arithmetic on exact rationals a_T.
"""
import sys, os, json
from fractions import Fraction as Fr
from math import comb
from mpmath import mp, mpf, pi
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
mp.dps = 50; R = {}
def succ(v, m):
    if v[0] == 'T': return [(('T', v[1] + '0'), 1), (('T', v[1] + '1'), 1)]
    x, a = v
    L = (x - 1, -1) if x >= 2 else ('T', '')
    gR = -1 if (m == '++' and a == 1) else 1
    gL = -1 if (m == '--' and a == -1) else 1
    return [((x + 1, 1), gR), (L, gL)]
def run(m, start, T, hist=False):
    st = {start: ([1] if hist else 1)}; res = []
    for _ in range(T):
        new = {}
        for v, amp in st.items():
            for w, g in succ(v, m):
                if hist: new.setdefault(w, []).extend([g * z for z in amp])
                else: new[w] = new.get(w, 0) + g * amp
        st = new; res.append(st)
    return res
MS = ('--', '++'); STARTS = ((1, 1), (1, -1))
# Z1
ncol = 0; npair = 0; bad = 0
for m in MS:
    verts = set()
    for s in STARTS:
        verts.add(s)
        for st in run(m, s, 10): verts.update(st.keys())
    cols = {v: dict(succ(v, m)) for v in verts}
    vs = sorted(cols, key=repr); ncol += len(vs)
    for v in vs:
        if len(cols[v]) != 2 or sum(g * g for g in cols[v].values()) != 2: bad += 1
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            common = set(cols[vs[i]]) & set(cols[vs[j]])
            if common:
                npair += 1
                if sum(cols[vs[i]][w] * cols[vs[j]][w] for w in common) != 0: bad += 1
R["Z1"] = {"pass": bad == 0, "value": {"columns": ncol, "pairs with a common successor": npair, "violations": bad}}
# Z2: measured walk on the full line, sites -20..40, component order (site, rail)
def measured(m, start, T):
    lo, hi = -T - 2, T + 4
    vec = {start: 1}; stop = []; 
    for t in range(1, T + 1):
        new = {}
        for (x, a), amp in vec.items():
            gR = -1 if (m == '++' and a == 1) else 1
            gL = -1 if (m == '--' and a == -1) else 1
            new[(x + 1, 1)] = new.get((x + 1, 1), 0) + gR * amp
            new[(x - 1, -1)] = new.get((x - 1, -1), 0) + gL * amp
        yes = sum(amp * amp for (x, a), amp in new.items() if x == 0)
        stop.append(Fr(yes, 2**t))
        vec = {k: amp for k, amp in new.items() if k[0] != 0}
    return stop
bad = 0; cmpn = 0
for m in MS:
    for s in STARTS:
        stop = measured(m, s, 14); res = run(m, s, 14)
        for t in range(1, 15):
            st = res[t - 1]; depthw = {}
            for v, amp in st.items():
                if v[0] == 'T': depthw[len(v[1])] = depthw.get(len(v[1]), 0) + Fr(amp * amp, 2**t)
            for k in range(t):
                cmpn += 1
                if depthw.get(k, Fr(0)) != stop[t - k - 1]: bad += 1
            line = sum(Fr(amp * amp, 2**t) for v, amp in st.items() if v[0] != 'T')
            cmpn += 1
            if line != 1 - sum(stop[:t]): bad += 1
R["Z2"] = {"pass": bad == 0, "value": {"comparisons": cmpn, "mismatches": bad}}
# Z3
bad = 0; first = {}
for m in MS:
    for s in STARTS:
        res = run(m, s, 14, hist=True); rootn = {}
        for t in range(1, 15):
            h = res[t - 1].get(('T', ''), [])
            rootn[t] = len(h)
            if (m, s) not in first and any(z > 0 for z in h) and any(z < 0 for z in h): first[(m, s)] = t
        for t in range(1, 15):
            for v, h in res[t - 1].items():
                if v[0] == 'T' and len(v[1]) >= 1 and len(h) != rootn[t - len(v[1])]: bad += 1
        if (m, s) not in first: bad += 1
R["Z3"] = {"pass": bad == 0, "value": {"violations": bad, "first tick with opposite signs at the root": {"%s %s" % (m, s): t for (m, s), t in first.items()}}}
# Z4: the count
bad = 0
for m in MS:
    for s in STARTS:
        st = {s: 1}; tree = 0
        for T in range(1, 61):
            new = {}
            for v, n in st.items():
                for w, g in succ(v, m):
                    if w[0] == 'T': tree += n * 2**(60 - T)      # histories entering the root at tick T, weight 2^-T
                    else: new[w] = new.get(w, 0) + n
            st = new
            if Fr(tree, 2**60) != 1 - Fr(comb(T, T // 2), 2**T): bad += 1
R["Z4"] = {"pass": bad == 0, "value": {"mismatches": bad, "checks": 240}}
# Z5
z5 = {}; ok = True
for m in MS:
    for s in STARTS:
        st = {s: 1}; a = Fr(0); gaps = {}
        for T in range(1, 801):
            new = {}; root = 0
            for (x, r), amp in st.items():
                gR = -1 if (m == '++' and r == 1) else 1
                gL = -1 if (m == '--' and r == -1) else 1
                new[(x + 1, 1)] = new.get((x + 1, 1), 0) + gR * amp
                if x >= 2: new[(x - 1, -1)] = new.get((x - 1, -1), 0) + gL * amp
                else: root += gL * amp
            st = new; a += Fr(root * root, 2**T)
            if T in (100, 200, 400, 800): gaps[T] = 2 / pi - mpf(a.numerator) / mpf(a.denominator)
        g = [gaps[T] for T in (100, 200, 400, 800)]
        okk = all(x > 0 for x in g) and g[0] > g[1] > g[2] > g[3]; ok &= bool(okk)
        z5["%s %s" % (m, s)] = {"gaps at 100,200,400,800": [mp.nstr(x, 8) for x in g], "ratios": [mp.nstr(g[i + 1] / g[i], 6) for i in range(3)], "a_800": mp.nstr(mpf(a.numerator) / mpf(a.denominator), 12), "pass": bool(okk)}
R["Z5"] = {"pass": bool(ok), "value": {"2/pi": mp.nstr(2 / pi, 12), "cases": z5}}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R))
