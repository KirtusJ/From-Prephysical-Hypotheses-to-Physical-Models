"""Z6-12, general instruments, insertion after tick 1 (replaces the timed-out injective.py at k = 1). Predicates fixed first.
Same carriers as fixed_visibility.py (every 4x4 class step, d = 2, gains in {1,-1,i,-i}; integer enumeration).
Sharp start x0; after one tick the occupied vertices are the support {a, b} of column x0, rho_ab = A[a,x0] conj(A[b,x0]).
A general instrument (any register, any C_x) changes the walker by Delta with Delta_ab = delta = (g - 1) rho_ab, |g| <= 1
(g the record overlap), Delta_ba = conj(delta), zero elsewhere. The end read after T more ticks changes at y by
2 Re(alpha_{T,y} delta), alpha_{T,y} = (A^T)[y,a] conj((A^T)[y,b]) (unnormalised; scale irrelevant). Exact Gaussian ints.
 Invisible delta != 0 exists iff the non-zero alphas (T = 0..15, all y) are real-collinear (rank over R <= 1); T <= 15
 suffices by Cayley-Hamilton on the 16-dim superoperator. With reference alpha_r, the invisible line is delta = lambda i conj(alpha_r).
 It is admissible (some |g| <= 1, g != 1, gives it) iff u = delta / rho_ab is not purely imaginary, i.e. iff
 Re(i conj(alpha_r) / rho_ab) != 0  <=>  Im(alpha_r rho_ab) != 0  (multiply by |rho_ab|^2 > 0: Re(i conj(alpha_r rho_ab)) = Im(alpha_r rho_ab)).
 If all alphas are zero (rank 0), every delta is invisible and admissible.
 J1 hypothesis under test: no case has an admissible invisible change.
 J2 report the counts: rank 2; rank 1 admissible; rank 1 inadmissible; rank 0. PRINT up to 5 admissible-invisible cases.
 J3 control: for g = -1 (delta = -2 rho_ab) every case is visible (agrees with fixed_visibility.py run1).
 J4 control (forced): restricted to T = 0, every alpha is 0 (a != b), so every case is rank 0.
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
G = [(1, 0), (-1, 0), (0, 1), (0, -1)]; n = 4
def colvecs():
    for rows in itertools.combinations(range(n), 2):
        for g in itertools.product(G, repeat=2):
            v = [(0, 0)]*n
            for r, gg in zip(rows, g): v[r] = gg
            yield tuple(v)
COLS = list(colvecs())
def ip(u, v):
    re = im = 0
    for (a, b), (c, d) in zip(u, v): re += a*c + b*d; im += a*d - b*c
    return re, im
mats = []
def bt(cols):
    if len(cols) == n: mats.append(list(cols)); return
    for v in COLS:
        if all(ip(u, v) == (0, 0) for u in cols): bt(cols + [v])
bt([])
def mul(X, Y): return X[0] @ Y[0] - X[1] @ Y[1], X[0] @ Y[1] + X[1] @ Y[0]
counts = {'rank2': 0, 'rank1_adm': 0, 'rank1_inadm': 0, 'rank0': 0}; shown = []; j3 = True; j4 = True; cases = 0
for cols in mats:
    Re = np.zeros((n, n), dtype=np.int64); Im = np.zeros((n, n), dtype=np.int64)
    for j, v in enumerate(cols):
        for i, (a, b) in enumerate(v): Re[i, j] = a; Im[i, j] = b
    A = (Re, Im); P = [(np.eye(n, dtype=np.int64), np.zeros((n, n), dtype=np.int64))]
    for T in range(1, 16): P.append(mul(A, P[-1]))
    for x0 in range(n):
        cases += 1
        a, b = [i for i in range(n) if Re[i, x0] or Im[i, x0]]
        pa = (int(Re[a, x0]), int(Im[a, x0])); pb = (int(Re[b, x0]), int(Im[b, x0]))
        rho = (pa[0]*pb[0] + pa[1]*pb[1], pa[1]*pb[0] - pa[0]*pb[1])  # pa * conj(pb)
        al = []
        for T in range(16):
            Xr, Xi = P[T]
            for y in range(n):
                ar, ai = int(Xr[y, a]), int(Xi[y, a]); br, bi = int(Xr[y, b]), int(Xi[y, b])
                al.append((T, ar*br + ai*bi, ai*br - ar*bi))  # A^T[y,a] * conj(A^T[y,b])
        if any(x or z for T, x, z in al if T == 0): j4 = False
        nz = [(x, z) for T, x, z in al if x or z]
        d = (-2*rho[0], -2*rho[1])
        if not any(x*d[0] - z*d[1] for x, z in nz): j3 = False  # Re(alpha delta) = x dr - z di
        if not nz: counts['rank0'] += 1; continue
        r0 = nz[0]
        if any(r0[0]*z - r0[1]*x for x, z in nz):  # Im(alpha conj(r0)) != 0 -> not collinear
            counts['rank2'] += 1; continue
        imag = r0[0]*rho[1] + r0[1]*rho[0]  # Im(alpha_r * rho)
        if imag != 0:
            counts['rank1_adm'] += 1
            if len(shown) < 5: shown.append({'A': [[f"{c[i][0]}+{c[i][1]}i" for c in cols] for i in range(n)], 'x0': x0, 'a': a, 'b': b, 'rho_ab': rho, 'alpha_ref': r0})
        else: counts['rank1_inadm'] += 1
R['carriers'] = len(mats); R['cases'] = cases; R['J2'] = counts; R['J2_examples'] = shown
R['J1'] = counts['rank1_adm'] == 0 and counts['rank0'] == 0; R['J3'] = j3; R['J4'] = j4
json.dump(R, fh, indent=1); fh.close(); print(json.dumps({k: R[k] for k in R if k != 'J2_examples'})); [print(json.dumps(e)) for e in shown]
