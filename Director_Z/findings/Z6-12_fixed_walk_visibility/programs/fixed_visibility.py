"""Z6-12: is every disturbance by a phase instrument visible to the carrier's OWN later evolution and the end read?
Map cell: records row (Z6-10's open limit). Predicates fixed before the first run.
Carriers: every 4x4 class step A with d = 2 and gains in {1,-1,i,-i} (A*A = 2I, two non-zero entries per column),
enumerated by column backtracking. Walker starts sharp at x0, takes one tick (psi = A e_x0, unnormalised), then a
pure phase instrument D = diag(c), c in {+1,-1}^4 (trivial register), then the SAME step A for T = 0..15 more ticks,
then the end-vertex read. Delta = D rho D* - rho with rho = psi psi*. Exact: Gaussian integers as int64 pairs.
A change is INVISIBLE if diag(A^T Delta A^T*) = 0 for T = 0..15. By Cayley-Hamilton on the 16-dimensional superoperator
X -> A X A*, the sequence M_T = A^T Delta A^T* obeys a linear recurrence of order <= 16, so zero diagonals for
T = 0..15 imply zero diagonals for every T.
 V0 control (forced): with T = 0 only, every case with Delta != 0 is invisible (a phase changes no diagonal at once).
 V1 hypothesis under test: no case with Delta != 0 is invisible for T = 0..15. (May fail; failures kept.)
 V2 report the number of carriers, of cases, of changed cases and of invisible changed cases, and PRINT up to 5
    invisible cases (A, x0, c, Delta) before any statement about their shape is written.
 V3 every enumerated A satisfies A*A = 2I exactly (hypothesis checked per carrier).
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
G = [(1, 0), (-1, 0), (0, 1), (0, -1)]
n = 4
def colvecs():
    for rows in itertools.combinations(range(n), 2):
        for g in itertools.product(G, repeat=2):
            v = [(0, 0)]*n
            for r, gg in zip(rows, g): v[r] = gg
            yield tuple(v)
COLS = list(colvecs())
def ip(u, v):  # <u, v> = sum conj(u) v
    re = im = 0
    for (a, b), (c, d) in zip(u, v):
        re += a*c + b*d; im += a*d - b*c
    return re, im
mats = []
def bt(cols):
    if len(cols) == n: mats.append(list(cols)); return
    for v in COLS:
        if all(ip(u, v) == (0, 0) for u in cols): bt(cols + [v])
bt([])
def tonp(cols):
    Re = np.zeros((n, n), dtype=np.int64); Im = np.zeros((n, n), dtype=np.int64)
    for j, v in enumerate(cols):
        for i, (a, b) in enumerate(v): Re[i, j] = a; Im[i, j] = b
    return Re, Im
def mul(X, Y):
    return X[0] @ Y[0] - X[1] @ Y[1], X[0] @ Y[1] + X[1] @ Y[0]
def adj(X): return X[0].T.copy(), -X[1].T.copy()
v3 = True
ncases = nchanged = ninvis = 0; ctrl_ok = True; shown = []
for cols in mats:
    A = tonp(cols); Ah = adj(A)
    P = mul(Ah, A)
    if not (np.array_equal(P[0], 2*np.eye(n, dtype=np.int64)) and not P[1].any()): v3 = False
    for x0 in range(n):
        psi = (A[0][:, x0:x0+1], A[1][:, x0:x0+1])
        rho = mul(psi, adj(psi))
        for c in itertools.product([1, -1], repeat=n):
            Dm = (np.diag(c).astype(np.int64), np.zeros((n, n), dtype=np.int64))
            rp = mul(mul(Dm, rho), adj(Dm))
            Delta = (rp[0] - rho[0], rp[1] - rho[1])
            ncases += 1
            if not (Delta[0].any() or Delta[1].any()): continue
            nchanged += 1
            if np.diagonal(Delta[0]).any() or np.diagonal(Delta[1]).any(): ctrl_ok = False
            M = Delta; vis = False
            for T in range(16):
                if np.diagonal(M[0]).any() or np.diagonal(M[1]).any(): vis = True; break
                M = mul(mul(A, M), Ah)
            if not vis:
                ninvis += 1
                if len(shown) < 5:
                    shown.append({'A': [[f"{a}+{b}i" for (a, b) in [(int(A[0][i, j]), int(A[1][i, j])) for j in range(n)]] for i in range(n)],
                                  'x0': x0, 'c': c, 'Delta_re': Delta[0].tolist(), 'Delta_im': Delta[1].tolist()})
R['carriers'] = len(mats); R['V3'] = v3
R['cases'] = ncases; R['changed'] = nchanged; R['invisible_changed'] = ninvis
R['V0'] = ctrl_ok; R['V1'] = ninvis == 0; R['V2_examples'] = shown
json.dump(R, fh, indent=1); fh.close()
print(json.dumps({k: R[k] for k in R if k != 'V2_examples'}))
for e in shown: print(json.dumps(e))
