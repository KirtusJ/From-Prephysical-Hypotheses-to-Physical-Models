r"""check_cesium_own.py PDF OUT -- Director Z6, 11 December 2026. Own check of the cesium part of Director G6's note
"Two matched detector bins for a terminal power" (commit 61a0f32): Robens, Alt, Meschede, Emary, Alberti, Phys. Rev.
X 5, 011003 (2015), Fig. 3, author-hosted PDF (sha256 513fb6d398c0c6c5...). Map cell: the probability rule (external
grounding of "square, not another power"). Written without G6's extractor or statistics program. The PDF is read as
data with PyMuPDF; nothing from it is executed.

Predicates, fixed before the first run:
 X1 the PDF digest is 513fb6d398c0c6c51523e5154def4c154c8b35809f1348765d3ea3735b232c31.
 X2 page 5 has three panels with five y ticks each (0, 40, ..., 160 atoms); every light-green bar's height divided by
    the panel's pitch is within 0.15 of an integer (reported: the largest deviation); the panel totals, including the
    bars marked "rejected", are 230, 404, 404 (the caption says 404 for (b) and (c)).
 X3 in panels (b) and (c) the counts at sites -1 and +1 are (107, 31) and (27, 115) in some order of panels (as G6
    reports), site 0 being located from the bottom-axis label "0" of each panel.
 X4 (exact, own implementation of Fisher's noncentral hypergeometric law, conditional on the margins of the 2x2
    table [[107, 31], [27, 115]]) the sample odds ratio is 12305/837 = 14.70...; the upper limit theta_U with
    P(K <= 107; theta_U) = 0.05 rounds up to 24.828; with level 0.05/60 it rounds up to 40.014 (G6: "both
    directions, three row pairs and ten well pairs"; 60 is the director's reading of that count, tested here);
    log_4 of these round outward to 2.317 and 2.662.
 X5 (exact) P(K <= 107; theta) for theta = 16, 64, 256, 25 is 0.4221, 2.75e-6, 6.67e-17, 0.0477 (to the digits G6
    gives).
 X6 (structure, exact) in a three-step Hadamard walk (coin (1/sqrt2)[[1, 1], [1, -1]], spin 0 moves +1, spin 1
    moves -1) from a sharp spin at -1 and from the other sharp spin at +1 (the arms of the first step), there are two
    common end sites where one arm has spin magnitudes 2 and 1 (units 1/(2 sqrt2)) and the other arm has magnitude 1
    on the first arm's primary spin and 0 on its minor spin, with roles exchanged between the two sites.
"""
import sys, os, json, hashlib, itertools
from fractions import Fraction as Fr
from math import comb
import mpmath as mp
pdf, out = sys.argv[1], sys.argv[2]
assert not os.path.exists(out), "refusing to overwrite " + out
R = {}
data = open(pdf, 'rb').read()
dig = hashlib.sha256(data).hexdigest()
R['X1'] = {'pass': dig == '513fb6d398c0c6c51523e5154def4c154c8b35809f1348765d3ea3735b232c31', 'value': dig}
import pymupdf
pg = pymupdf.open(stream=data, filetype='pdf')[4]
ticks = sorted(((d['rect'].y0 + d['rect'].y1) / 2) for d in pg.get_drawings()
               if 73 < d['rect'].x0 < 75 and d['rect'].width < 4 and d['rect'].height < 1 and d['rect'].y1 < 300)
bars = [d['rect'] for d in pg.get_drawings() if d.get('fill') and d['rect'].y1 < 300 and d['rect'].x1 < 300
        and tuple(round(c, 3) for c in d['fill']) == (0.753, 0.988, 0.455)]
zeros = []
for b in pg.get_text('dict')['blocks']:
    for l in b.get('lines', []):
        for s in l['spans']:
            r = pymupdf.Rect(s['bbox'])
            if s['text'].strip() == '0' and r.y1 < 300 and r.x0 > 150 and r.x1 < 300: zeros.append(r)
panels = []; maxdev = 0; ok2 = len(ticks) == 15
for i in range(3):
    t5 = ticks[5 * i:5 * i + 5]; base = t5[-1]; pitch = (t5[-1] - t5[0]) / 160
    z = [r for r in zeros if base < r.y0 < base + 12]
    ok2 &= len(z) == 1
    x0 = (z[0].x0 + z[0].x1) / 2 if z else None
    counts = {}
    for b in bars:
        if abs(b.y1 - base) > 0.3: continue
        h = (b.y1 - b.y0) / pitch; maxdev = max(maxdev, abs(h - round(h)))
        site = ((b.x0 + b.x1) / 2 - x0) / 12.777
        counts[round(site)] = counts.get(round(site), 0) + round(h)
    panels.append(counts)
ok2 &= maxdev < 0.15 and [sum(p.values()) for p in panels] == [230, 404, 404]
R['X2'] = {'pass': bool(ok2), 'value': {'largest deviation from an integer': round(maxdev, 4),
           'panel totals': [sum(p.values()) for p in panels], 'panels (site: count)': [dict(sorted(p.items())) for p in panels]}}
pairs = sorted([(p.get(-1, 0), p.get(1, 0)) for p in panels[1:]])
R['X3'] = {'pass': pairs == sorted([(107, 31), (27, 115)]), 'value': {'(b), (c) at sites -1, +1': [(p.get(-1, 0), p.get(1, 0)) for p in panels[1:]]}}
mp.mp.dps = 50
nA, nB, m, kobs = 138, 142, 134, 107
lo, hi = max(0, m - nB), min(nA, m)
def cdf(theta, k=kobs):
    w = [mp.mpf(comb(nA, j) * comb(nB, m - j)) * mp.mpf(theta) ** j for j in range(lo, hi + 1)]
    return sum(w[:k - lo + 1]) / sum(w)
def upper(alpha):
    a, b = mp.mpf(1), mp.mpf(1000)
    for _ in range(200):
        c = (a + b) / 2
        if cdf(c) > alpha: a = c
        else: b = c
    return b
odds = Fr(107 * 115, 31 * 27)
u1, u2 = upper(mp.mpf('0.05')), upper(mp.mpf('0.05') / 60)
ceil3 = lambda x: mp.ceil(x * 1000) / 1000
x4 = {'odds': str(odds), 'odds float': mp.nstr(mp.mpf(odds.numerator) / odds.denominator, 6),
      'theta_U(0.05)': mp.nstr(u1, 10), 'theta_U(0.05/60)': mp.nstr(u2, 10),
      'p bounds': [mp.nstr(mp.log(u1, 4), 8), mp.nstr(mp.log(u2, 4), 8)]}
ok4 = odds == Fr(12305, 837) and mp.nstr(ceil3(u1), 8) == '24.828' and mp.nstr(ceil3(u2), 8) == '40.014'
ok4 &= mp.nstr(ceil3(mp.log(u1, 4)), 6) == '2.317' and mp.nstr(ceil3(mp.log(u2, 4)), 6) == '2.662'
R['X4'] = {'pass': bool(ok4), 'value': x4}
tails = {th: cdf(th) for th in (16, 64, 256, 25)}
x5 = {str(th): mp.nstr(v, 6) for th, v in tails.items()}
ok5 = mp.nstr(tails[16], 4) == '0.4221' and mp.nstr(tails[64], 3) == '2.75e-6' and mp.nstr(tails[256], 3) == '6.67e-17' \
      and mp.nstr(tails[25], 3) == '0.0477'
R['X5'] = {'pass': bool(ok5), 'value': x5}
def walk(x0, s0, n):
    st = {(x0, s0): 1}
    for _ in range(n):
        new = {}
        for (x, s), a in st.items():
            for o in (0, 1):
                g = -1 if (s == 1 and o == 1) else 1
                key = (x + (1 if o == 0 else -1), o); new[key] = new.get(key, 0) + g * a
        st = new
    return st
found = []
for sA in (0, 1):
    A = walk(-1, sA, 3); B = walk(1, 1 - sA, 3)
    sites = {x for x, _ in A} & {x for x, _ in B}
    rec = {}
    for x in sites:
        a = (abs(A.get((x, 0), 0)), abs(A.get((x, 1), 0))); b = (abs(B.get((x, 0), 0)), abs(B.get((x, 1), 0)))
        rec[x] = (a, b)
    def good(first, second):
        if sorted(first) != [1, 2]: return False
        prim = first.index(2)
        return second[prim] == 1 and second[1 - prim] == 0
    ws = [x for x, (a, b) in rec.items() if good(a, b)]; wsB = [x for x, (a, b) in rec.items() if good(b, a)]
    found.append({'arm spins (A at -1, B at +1)': (sA, 1 - sA), 'cells (A magnitudes, B magnitudes)': {str(x): rec[x] for x in sorted(rec)},
                  'A bright sites': ws, 'B bright sites': wsB})
ok6 = any(f['A bright sites'] and f['B bright sites'] and set(f['A bright sites']) != set(f['B bright sites']) for f in found)
R['X6'] = {'pass': bool(ok6), 'value': found}
with open(out, 'x') as fh: json.dump(R, fh, indent=1, default=str)
print(json.dumps({k: v['pass'] for k, v in R.items()}))
