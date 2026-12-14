r"""lazy_valley_scan.py OUT -- Director Z6, 11 December 2026. Follow-up to one_valley_scan.py (V1: 0 of 32,761 non-lazy
pairs had one light valley). Gupta and Short, Phys. Rev. A 114, 012208 (2026), arXiv:2601.15885 (abstract read only,
11 December 2026), report doubler-free Dirac walks obtained by allowing a non-zero probability of staying. Lazy family
tested here: U(k) = diag(e^{-ik}, 1) R(a) diag(1, e^{ik}) R(b) (each component moves at most one site per tick, and a
walker can stay). Same grid, same gap function, same criterion as one_valley_scan.py.
Predicates, fixed before the first run:
 L0 (control) at a = b = 0, Delta(k) = |e^{-ik} - e^{ik}| = 2|sin k| to 1e-12.
 L1 (existence) at least one (a, b) with min Delta < 0.15 and Delta >= 0.8 farther than 0.5 from the argmin; count
    reported with its denominator; the best five printed. A pass shows existence in this family only.
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
ks = 2 * np.pi * np.arange(720) / 720
def gapf(a, b):
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    Ra = np.array([[ca, -sa], [sa, ca]]); Rb = np.array([[cb, -sb], [sb, cb]])
    A = np.zeros((len(ks), 2, 2), complex); A[:, 0, 0] = np.exp(-1j * ks); A[:, 1, 1] = 1
    B = np.zeros((len(ks), 2, 2), complex); B[:, 0, 0] = 1; B[:, 1, 1] = np.exp(1j * ks)
    w = np.linalg.eigvals(A @ Ra @ B @ Rb); return abs(w[:, 0] - w[:, 1])
R = {'L0': {'pass': bool(max(abs(gapf(0, 0) - 2 * abs(np.sin(ks)))) < 1e-12)}}
hits = []
grid = np.linspace(0, np.pi, 181)
for a in grid:
    for b in grid:
        d = gapf(a, b); i = int(np.argmin(d))
        if d[i] >= 0.15: continue
        far = abs(((ks - ks[i]) + np.pi) % (2 * np.pi) - np.pi) > 0.5
        if d[far].min() >= 0.8: hits.append((float(a), float(b), float(d[i]), float(ks[i]), float(d[far].min())))
R['L1'] = {'pass': bool(len(hits) > 0), 'count': len(hits), 'of': 181 * 181, 'best': sorted(hits, key=lambda h: -h[4])[:5]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
