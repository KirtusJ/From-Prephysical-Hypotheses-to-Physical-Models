r"""one_valley_scan.py OUT -- Director Z6, 11 December 2026. Construction round 1, gravity row: is there a two-band
walk of a simple family with exactly ONE light valley (a small gap at one k, a large gap everywhere else)?
Family: U(k) = S(k) R(a) S(k) R(b) e^{i phi sigma_z}? -- kept simple: U(k) = S(k) R(a) S(k) R(b), S(k) = diag(e^{-ik},
e^{ik}), R(x) = [[cos x, -sin x], [sin x, cos x]], a, b on a 181 x 181 grid of [0, pi]. Gap function
Delta(k) = |lambda_1(k) - lambda_2(k)| on 720 points of k.
Predicates, fixed before the first run:
 V0 (control) for a = b = 0, Delta(k) = |e^{-2ik} - e^{2ik}| = 2|sin 2k| on the grid to 1e-12.
 V1 (existence, reported with the count): number of grid pairs (a, b) whose Delta has global minimum below 0.15 and
    Delta >= 0.8 at every k farther than 0.5 from the argmin (mod 2pi). Reported; PASS if at least one, with the best
    pair printed. A pass shows existence in this family only; a fail shows nothing about other families.
"""
import sys, os, json
import numpy as np
out = sys.argv[1]
assert not os.path.exists(out), "refusing to overwrite " + out
ks = 2 * np.pi * np.arange(720) / 720
def gapf(a, b):
    ca, sa, cb, sb = np.cos(a), np.sin(a), np.cos(b), np.sin(b)
    Ra = np.array([[ca, -sa], [sa, ca]]); Rb = np.array([[cb, -sb], [sb, cb]])
    e1, e2 = np.exp(-1j * ks), np.exp(1j * ks)
    S = np.zeros((len(ks), 2, 2), complex); S[:, 0, 0] = e1; S[:, 1, 1] = e2
    U = S @ Ra @ S @ Rb
    w = np.linalg.eigvals(U); return abs(w[:, 0] - w[:, 1])
R = {}
R['V0'] = {'pass': bool(max(abs(gapf(0, 0) - 2 * abs(np.sin(2 * ks)))) < 1e-12)}
hits = []
grid = np.linspace(0, np.pi, 181)
for a in grid:
    for b in grid:
        d = gapf(a, b); i = int(np.argmin(d))
        if d[i] >= 0.15: continue
        far = abs(((ks - ks[i]) + np.pi) % (2 * np.pi) - np.pi) > 0.5
        if d[far].min() >= 0.8: hits.append((float(a), float(b), float(d[i]), float(ks[i]), float(d[far].min())))
R['V1'] = {'pass': bool(len(hits) > 0), 'count': len(hits), 'of': 181 * 181, 'best': sorted(hits, key=lambda h: -h[4])[:5]}
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
