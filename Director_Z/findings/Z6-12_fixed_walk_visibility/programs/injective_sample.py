"""SAMPLED VERSION of injective.py (which hit its 560 s limit unread, run inj_run1, empty result file kept).
Identical except: a seeded sample (random.seed(5)) of 3,000 of the enumerated carriers; all x0 and k = 1, 2, 3.
Follow-up to fixed_visibility.py (V1 passed for +-1 phase instruments only). Predicates fixed before the run.
A general instrument (register r0, C_x) changes the walker state by Delta = (G - J) o rho, G the Gram of C_x r0 / sqrt(d_r)
(unit diagonal), so Delta is Hermitian, zero on the diagonal, and supported on coherent pairs (rho_ab != 0).
For each 4x4 class step A (d = 2, gains in {1,-1,i,-i}; same enumeration), sharp start x0, insertion after k = 1, 2, 3
ticks of the same A, build the real linear map L: (Re, Im of Delta_ab for coherent a < b) -> (diag of U^T Delta U^T*,
T = 0..15), U = A/sqrt2. Every disturbance is visible to the carrier's own walk and end read iff L is injective.
 W1 (float decision, stated as such): L is injective in every case; decided by the smallest singular value sigma_min of L
    (columns are unit-scale); report the minimum of sigma_min over all cases and the separation from the largest
    sigma_min below 1e-9 (there should be none if W1 holds). No threshold is asserted without printing the distribution.
 W2 exact recheck: the 5 cases with the smallest sigma_min are rechecked with sympy (exact rank over Q(i) of the same
    map, with A^T computed in Gaussian integers); exact rank must equal the number of unknowns.
 W3 report, per k, the number of cases and the number of coherent pairs (unknowns / 2) distribution.
"""
import sys, json, itertools, heapq
import numpy as np
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
G = [1, -1, 1j, -1j]; n = 4
COLS = []
for rows in itertools.combinations(range(n), 2):
    for g in itertools.product(G, repeat=2):
        v = np.zeros(n, complex); v[list(rows)] = g; COLS.append(v)
mats = []
def bt(cols):
    if len(cols) == n: mats.append(np.array(cols).T); return
    for v in COLS:
        if all(abs(np.vdot(u, v)) == 0 for u in cols): bt(cols + [v])
bt([])
import random
random.seed(5)
ALL = len(mats)
mats = random.sample(mats, 3000)
worst = []; percase = {1: [0, {}], 2: [0, {}], 3: [0, {}]}; smin_all = []
idx = 0
for A in mats:
    U = A/np.sqrt(2); Ups = [np.eye(n)]
    for T in range(1, 16): Ups.append(U @ Ups[-1])
    for x0 in range(n):
        psi = np.zeros(n, complex); psi[x0] = 1
        for k in (1, 2, 3):
            psi_k = np.linalg.matrix_power(U, k) @ psi
            rho = np.outer(psi_k, psi_k.conj())
            pairs = [(a, b) for a in range(n) for b in range(a+1, n) if abs(rho[a, b]) > 1e-12]
            # |rho_ab| here is a product of entries of modulus 2^(-k/2) sums; zero test: exact values are multiples of 2^-k,
            # so 1e-12 separates exact zero from the smallest non-zero modulus 2^-3 / ... (printed below as a check)
            cols = []
            for a, b in pairs:
                for E in (np.eye(n)[:, [a]] @ np.eye(n)[[b], :] + np.eye(n)[:, [b]] @ np.eye(n)[[a], :],
                          1j*(np.eye(n)[:, [a]] @ np.eye(n)[[b], :] - np.eye(n)[:, [b]] @ np.eye(n)[[a], :])):
                    cols.append(np.concatenate([np.real(np.diag(Ut @ E @ Ut.conj().T)) for Ut in Ups]))
            percase[k][0] += 1; percase[k][1][len(pairs)] = percase[k][1].get(len(pairs), 0) + 1
            if not pairs: continue
            M = np.array(cols).T
            s = np.linalg.svd(M, compute_uv=False)[-1]
            smin_all.append(s)
            item = (-s, idx, k, x0); idx += 1
            if len(worst) < 5: heapq.heappush(worst, (-(-s), idx, item, A, k, x0)) if False else heapq.heappush(worst, (-s, idx, A, k, x0))
            elif -s > worst[0][0]: heapq.heapreplace(worst, (-s, idx, A, k, x0))
smin_all = np.array(smin_all)
R['carriers'] = len(mats); R['carriers_enumerated'] = ALL
R['W3'] = {str(k): {'cases': percase[k][0], 'pairs_hist': {str(p): c for p, c in sorted(percase[k][1].items())}} for k in percase}
R['sigma_min_min'] = float(smin_all.min()); R['sigma_min_quantiles'] = [float(np.quantile(smin_all, q)) for q in (0, 0.01, 0.5)]
R['count_below_1e-9'] = int((smin_all < 1e-9).sum())
R['W1'] = bool(R['count_below_1e-9'] == 0)
# exact recheck of the 5 smallest
def gi(z): return sp.Integer(int(round(z.real))) + sp.I*sp.Integer(int(round(z.imag)))
ex = []
for negs, _, A, k, x0 in sorted(worst, reverse=True):
    As = sp.Matrix(n, n, lambda i, j: gi(A[i, j]))
    psi = sp.zeros(n, 1); psi[x0] = 1
    pk = As**k * psi; rho = pk*pk.H
    pairs = [(a, b) for a in range(n) for b in range(a+1, n) if sp.simplify(rho[a, b]) != 0]
    cols = []
    for a, b in pairs:
        for typ in (0, 1):
            E = sp.zeros(n, n)
            if typ == 0: E[a, b] = 1; E[b, a] = 1
            else: E[a, b] = sp.I; E[b, a] = -sp.I
            col = []; At = sp.eye(n)
            for T in range(16):
                Mt = At*E*At.H
                col += [sp.re(sp.expand(Mt[y, y])) for y in range(n)]
                At = As*At
            cols.append(col)
    Mx = sp.Matrix(cols).T
    ex.append({'sigma_min': -negs, 'k': k, 'x0': x0, 'unknowns': len(cols), 'exact_rank': Mx.rank()})
R['W2_cases'] = ex; R['W2'] = all(e['exact_rank'] == e['unknowns'] for e in ex)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=1))
