"""Own extraction of Schwindt, Kwiat, Englert, arXiv:quant-ph/9908072v1, Fig. 2
(page 3, left column) from the PDF's vector drawings, written without reading
Director G6's extraction program. Usage: extract_fig2.py PDF OUT

Calibration: the six left-axis tick strokes (length 3.19 at x = 66.51) at
y = 74.33 (value 1) and 158.24 (value 0); the four between them are used as
a check of linearity (predicate X0: each within 0.002 of 0.2, 0.4, 0.6, 0.8).
Markers at the seven plate angles (columns found from the x-axis ticks):
  diamonds  = filled 4-line paths 2.59 x 2.59   -> K in the optimal basis
  triangles = filled 3-line paths 2.59 x 2.59   -> K in the H/V basis
  crosses   = the four filled 1.6 x 1.59 squares around a centre -> V
Each value is the centre of the marker's bounding box (for a triangle the
bounding-box centre is a convention; the centroid would differ by about
0.005, reported as an uncertainty, not resolved).
Predicates fixed before the run:
 X0 calibration linear as above.
 X1 seven diamonds and seven triangles are found, one per column.
 X2 at 15 and 22.5 degrees the left side of H + V sqrt((1-L)/(1+L)), with
    H = K_opt, L = K_HV, exceeds 1 by more than 0.1.
Reported: all values, and G6's printed V, K_opt, K_HV at the two angles
(0.843, 0.495, 0.214; 0.691, 0.707, 0.448) beside them.
"""
import sys, json, warnings
from math import sqrt
warnings.simplefilter('ignore')
import pymupdf
pdf, out = sys.argv[1], sys.argv[2]; fh = open(out, 'x')
p = pymupdf.open(pdf)[2]; dr = [g for g in p.get_drawings() if 60 < g['rect'].x0 < 300 and 60 < g['rect'].y0 < 165]
ticks = sorted(round(g['rect'].y0, 2) for g in dr if g['type'] == 's' and len(g['items']) == 1 and abs(g['rect'].x0 - 66.51) < 0.02 and abs(g['rect'].width - 3.19) < 0.02 and g['rect'].height < 0.05)
y1, y0 = ticks[0], ticks[-1]; val = lambda y: (y0 - y) / (y0 - y1)
R = {'ticks': ticks, 'X0': len(ticks) == 6 and all(abs(val(t) - v) < 0.002 for t, v in zip(ticks, (1, .8, .6, .4, .2, 0)))}
def centres(n):
    return sorted((round((g['rect'].x0 + g['rect'].x1) / 2, 2), val((g['rect'].y0 + g['rect'].y1) / 2)) for g in dr
                  if g['type'] == 'f' and len(g['items']) == n and all(it[0] == 'l' for it in g['items']) and abs(g['rect'].width - 2.59) < 0.02 and abs(g['rect'].height - 2.59) < 0.02)
dia = centres(4); tri = centres(3); R['X1'] = len(dia) == 7 and len(tri) == 7
sq = [g['rect'] for g in dr if g['type'] == 'f' and len(g['items']) == 5 and abs(g['rect'].width - 1.6) < 0.03 and abs(g['rect'].height - 1.59) < 0.03]
rows = []
for i, ((xd, kd), (xt, kt)) in enumerate(zip(dia, tri)):
    near = [r for r in sq if abs((r.x0 + r.x1) / 2 - xd) < 2.5]
    # the cross for V is the cluster of squares NOT centred on the diamond or the triangle
    ys = sorted(set(round((r.y0 + r.y1) / 2, 2) for r in near))
    cl = []
    for y in ys:
        if cl and y - cl[-1][-1] < 2: cl[-1].append(y)
        else: cl.append([y])
    cands = [val(sum(c) / len(c)) for c in cl]
    cands = [v for v in cands if abs(v - kd) > 0.004 and abs(v - kt) > 0.004]
    rows.append({'angle': 7.5 * i, 'K_opt': kd, 'K_HV': kt, 'V_candidates': cands})
R['rows'] = rows
def lhs(V, H, L): return H + V * sqrt((1 - L) / (1 + L))
x2 = True
for a in (15.0, 22.5):
    r = next(r for r in rows if r['angle'] == a)
    if len(r['V_candidates']) != 1: x2 = False; continue
    r['lhs'] = lhs(r['V_candidates'][0], r['K_opt'], r['K_HV']); x2 &= r['lhs'] > 1.1
R['X2'] = x2; R['G6_printed'] = {'15': [0.843, 0.495, 0.214], '22.5': [0.691, 0.707, 0.448]}
json.dump(R, fh, indent=1); fh.close()
print(R['X0'], R['X1'], R['X2']); 
for r in rows: print(r)
