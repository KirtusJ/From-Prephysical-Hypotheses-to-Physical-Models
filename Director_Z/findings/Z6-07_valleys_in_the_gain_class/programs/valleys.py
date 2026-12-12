r"""valleys.py N OUT -- Director Z6, 11 December 2026. Map cell: space/time/gravity and dynamics ("why the step is
norm-preserving"; whether matter as a light valley can live in G10's gain class). Follows the abandonment of Z4
(ledger row 8), whose criterion for "one light valley" used thresholds (0.15, 0.8, 0.5) with no basis. Here: no
thresholds; the gap function of every carrier of a small class is classified.

Class: translation-invariant gain steps on Z x {0,1}: arcs (x,a) -> (x+s,a'), s in {-1,0,1}; out-degree d; no parallel
arcs; gains in the N-th roots of unity; A(k)^* A(k) = d I for every k (A(k)[a',a] = sum of g e^{-iks} over the arcs).
Unitarity for all k is decided exactly: the entries of A^*A are Laurent polynomials in e^{ik} of degree <= 2, so
equality at 5 distinct k (k = 2 pi j/5) is equality for all k; the residual tolerance 1e-9 is reported with the
smallest failing residual (the separation).
Gap: gamma(k) = |lambda_1 - lambda_2| of U = A/sqrt d, on 720 k.

Statements tested (fixed before the first run):
 T1 (theorem to check, d = 2): every qualifying d = 2 carrier has gamma(k) >= sqrt 2 for all k. Hand argument: the
    columns force U = D_p(k) C D_q(k) with C a complex Hadamard matrix over sqrt 2, so |tr U| <= sqrt 2 and
    gamma = 2 sin(Delta/2) with cos(Delta/2) = |tr U|/2 <= 1/sqrt 2. Predicate: min over carriers and k >= sqrt 2 - 1e-9.
 T2 (classification, d = 4, reported): for each qualifying carrier, m = min_k gamma and the number of connected
    components of {k : gamma(k) < m + 0.05} on the circle (0.05 is a resolution for grouping grid points, not a
    physical threshold; the table is also given for 0.02 to show it does not matter). Table of (m rounded to 3
    places, components) -> count.
 T3 (reported) among d = 4 carriers with exactly one component: the distinct values of m, and for m = 0 the slope
    of gamma at the crossing (finite difference), i.e. the cone's speed.
 T4 (control) the count of qualifying d = 2 and d = 4 carriers at N = 4 equals the internal challenger's 160 and 256
    if strong connectivity is not imposed here -- NOT expected to match exactly (its class imposed laziness and
    strong connectivity); reported only, with this side's own counts.
"""
import sys, os, json, itertools
import numpy as np
N = int(sys.argv[1]); out = sys.argv[2]
assert not os.path.exists(out), "refusing to overwrite " + out
targets = [(s, b) for s in (-1, 0, 1) for b in (0, 1)]
roots = np.exp(2j * np.pi * np.arange(N) / N)
k5 = 2 * np.pi * np.arange(5) / 5
K = 2 * np.pi * np.arange(720) / 720
def colvec(arcs, ks):       # arcs: list of ((s,b), gain index) -> array (len ks, 2)
    v = np.zeros((len(ks), 2), complex)
    for (s, b), g in arcs: v[:, b] += roots[g] * np.exp(-1j * ks * s)
    return v
R = {'N': N}; sep = 9.0
for d in (2, 4):
    cols = []
    for T in itertools.combinations(targets, d):
        for gs in itertools.product(range(N), repeat=d):
            arcs = list(zip(T, gs)); v = colvec(arcs, k5); res = abs((abs(v) ** 2).sum(axis=1) - d).max()
            if res < 1e-9: cols.append(arcs)
            else: sep = min(sep, res)
    V5 = np.array([colvec(c, k5) for c in cols]); VK = np.array([colvec(c, K) for c in cols])
    G = np.abs(np.einsum('ikb,jkb->ijk', V5.conj(), V5)).max(axis=2)       # orthogonality residual at the 5 k
    pairs = [(i, j) for i in range(len(cols)) for j in range(len(cols)) if G[i, j] < 1e-9]
    offs = G[G >= 1e-9]; sep = min(sep, offs.min()) if len(offs) else sep
    table = {}; table2 = {}; mins = []; single_m = {}; slopes = set()
    for i, j in pairs:
        A = np.stack([VK[i], VK[j]], axis=2) / np.sqrt(d)                  # (k, a', a)
        w = np.linalg.eigvals(A); gam = abs(w[:, 0] - w[:, 1]); m = gam.min(); mins.append(m)
        def comps(eps):
            low = gam < m + eps
            if low.all(): return 0
            return int(((low != np.roll(low, 1)) & low).sum())
        c = comps(0.05); c2 = comps(0.02)
        table[(round(float(m), 3), c)] = table.get((round(float(m), 3), c), 0) + 1
        table2[(round(float(m), 3), c2)] = table2.get((round(float(m), 3), c2), 0) + 1
        if c == 1:
            single_m[round(float(m), 3)] = single_m.get(round(float(m), 3), 0) + 1
            if m < 1e-6:
                i0 = int(gam.argmin()); slopes.add(round(float((gam[(i0 + 3) % 720] - gam[i0]) / (3 * 2 * np.pi / 720)), 2))
    R[f'd={d}'] = {'unit columns': len(cols), 'qualifying carriers': len(pairs), 'min gap over all': float(min(mins)) if mins else None,
                   'table (m, components at 0.05) -> count': {str(k): v for k, v in sorted(table.items())},
                   'table (m, components at 0.02) -> count': {str(k): v for k, v in sorted(table2.items())},
                   'single-component m values -> count': {str(k): v for k, v in sorted(single_m.items())},
                   'cone slopes at m = 0, single component': sorted(slopes)}
R['T1'] = {'pass': bool(R['d=2']['min gap over all'] is not None and R['d=2']['min gap over all'] >= np.sqrt(2) - 1e-9)}
R['separation of the 1e-9 unitarity decision (smallest failing residual)'] = float(sep)
with open(out, 'x') as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))
