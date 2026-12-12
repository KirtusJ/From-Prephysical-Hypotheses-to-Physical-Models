"""Replay of ACR14's example (GPTAuditor1, PR 322, 7629264556). Predicates fixed before the run; exact (sympy).
U = A/sqrt2, A = [[1,1,0,0],[0,0,1,1],[1,-1,0,0],[0,0,1,-1]].
 A1 A*A = 2I, two non-zero entries per column, gains in {1,-1}; support digraph strongly connected.
 A2 from e0, one tick gives (e0 + e2)/sqrt2; the ambient off-diagonal observation map (Re, Im of Delta_02 -> diag of
    U^T Delta U^T*, T = 0..15) has rank 1 of 2 over R.
 A3 for overlap g = x + iy, two further ticks give Delta P = (x-1, x-1, 1-x, 1-x)/4 exactly.
 A4 the invisible ambient direction (purely imaginary Delta_02) added to the pure state gives a 2x2 principal minor
    -eps^2 < 0 (not a state).
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
A = sp.Matrix([[1, 1, 0, 0], [0, 0, 1, 1], [1, -1, 0, 0], [0, 0, 1, -1]]); U = A/sp.sqrt(2)
reach = [[A[i, j] != 0 for j in range(4)] for i in range(4)]
import itertools
def reachable(s):
    seen = {s}; fr = [s]
    while fr:
        v = fr.pop()
        for w in range(4):
            if reach[w][v] and w not in seen: seen.add(w); fr.append(w)
    return seen
R['A1'] = bool(A.H*A == 2*sp.eye(4) and all(sum(1 for i in range(4) if A[i, j] != 0) == 2 for j in range(4)) and all(len(reachable(s)) == 4 for s in range(4)))
psi = U*sp.Matrix([1, 0, 0, 0]); R['A2_psi'] = [str(sp.nsimplify(v)) for v in psi]
cols = []
for typ in (0, 1):
    E = sp.zeros(4, 4)
    if typ == 0: E[0, 2] = 1; E[2, 0] = 1
    else: E[0, 2] = sp.I; E[2, 0] = -sp.I
    col = []; Ut = sp.eye(4)
    for T in range(16):
        M = Ut*E*Ut.H; col += [sp.nsimplify(sp.re(sp.expand(M[y, y]))) for y in range(4)]; Ut = U*Ut
    cols.append(col)
rk = sp.Matrix(cols).T.rank()
R['A2'] = bool(psi == sp.Matrix([1, 0, 1, 0])/sp.sqrt(2) and rk == 1); R['A2_rank'] = rk
x, y = sp.symbols('x y', real=True)
rho = psi*psi.H; rhop = rho.copy(); rhop[0, 2] = rho[0, 2]*(x + sp.I*y); rhop[2, 0] = rho[2, 0]*(x - sp.I*y)
U2 = U*U; dP = [sp.simplify(sp.expand((U2*(rhop - rho)*U2.H)[k, k])) for k in range(4)]
R['A3_dP'] = [str(v) for v in dP]
R['A3'] = bool(all(sp.simplify(a - b) == 0 for a, b in zip(dP, [(x-1)/4, (x-1)/4, (1-x)/4, (1-x)/4])))
eps = sp.Symbol('eps', positive=True)
bad = rho.copy(); bad[0, 2] += sp.I*eps; bad[2, 0] -= sp.I*eps
minor = sp.simplify(bad[0, 0]*bad[2, 2] - bad[0, 2]*bad[2, 0])
R['A4_minor'] = str(minor); R['A4'] = bool(sp.simplify(minor + eps**2) == 0)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R))
