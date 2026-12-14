"""Follow-up to check_own.py, whose N4 failed: it expanded the copy marginal
in the standard Bell basis (XX, YY, ZZ), which the note does not use. The
note's Bell basis is the joint eigenbasis of A = X(x)Z and B = Z(x)X. The
failed run is kept (runs/run1).

Predicates, fixed before this run (exact, symbol s, identically in s):
 N4a Q_{ab} = (I + aA)(I + bB)/4, a, b = +-1, are four orthogonal rank-one
     projectors, each with reduced state I/2; P+ = Q++, P- = Q--,
     P0 = Q+- + Q-+.
 N4b each copy marginal of the lifted state equals
     (1/2) Q++ + (s/2) Q+- + (s/2) Q-+ + (1/2 - s) Q--.
 N4c its partial transpose has eigenvalues 1/2 - w for the four weights w,
     i.e. {0, (1-s)/2, (1-s)/2, s}: non-negative for 0 <= s <= 1, with a zero
     (the marginal is on the boundary of the PPT set).
 N4d control: with weight 1/2 + e, e = 1/100, moved from Q-- to Q++, the
     partial transpose has the eigenvalue -e.
"""
import sys, json
import sympy as sp
out = sys.argv[1]; fh = open(out, 'x'); R = {}
s = sp.symbols('s'); h = sp.Rational(1, 2)
I2 = sp.eye(2); X = sp.Matrix([[0,1],[1,0]]); Z = sp.Matrix([[1,0],[0,-1]]); Y = sp.Matrix([[0,-sp.I],[sp.I,0]])
kr = lambda *m: sp.kronecker_product(*m); I4 = sp.eye(4)
A = kr(X, Z); B = kr(Z, X); C = kr(Y, Y); D = A + B
Q = {(a, b): (I4 + a*A)*(I4 + b*B)/4 for a in (1, -1) for b in (1, -1)}
Pp = (D*D + 2*D)/8; Pm = (D*D - 2*D)/8; P0 = I4 - Pp - Pm
red1 = lambda P: sp.Matrix(2, 2, lambda i, j: sum(P[2*i+k, 2*j+k] for k in range(2)))
R['N4a'] = bool(all(q*q == q and q.trace() == 1 and red1(q) == I2/2 for q in Q.values())
                and all(Q[x]*Q[y] == sp.zeros(4, 4) for x in Q for y in Q if x != y)
                and Pp == Q[1, 1] and Pm == Q[-1, -1] and P0 == Q[1, -1] + Q[-1, 1])
PR = [Pp, P0, Pm]; rk = [1, 2, 1]
b = (1 - s**4)/4; c = h - s; a = s - b; T = [[a, b, c], [b, a, 0], [c, 0, 0]]
sig = sp.zeros(16, 16)
for i in range(3):
    for j in range(3):
        if T[i][j] != 0: sig += T[i][j]*kr(PR[i], PR[j])/(rk[i]*rk[j])
m1 = sp.Matrix(4, 4, lambda i, j: sum(sig[4*i+k, 4*j+k] for k in range(4)))
m2 = sp.Matrix(4, 4, lambda i, j: sum(sig[4*k+i, 4*k+j] for k in range(4)))
tgt = h*Q[1, 1] + s/2*Q[1, -1] + s/2*Q[-1, 1] + c*Q[-1, -1]
z = sp.zeros(4, 4)
R['N4b'] = bool((m1 - tgt).applyfunc(sp.expand) == z and (m2 - tgt).applyfunc(sp.expand) == z)
def pt(M): return sp.Matrix(4, 4, lambda i, j: M[2*(i//2) + j % 2, 2*(j//2) + i % 2])
def eigs(M): return {sp.factor(k): v for k, v in M.eigenvals().items()}
e = eigs(pt(tgt)); R['N4c_eigs'] = {str(k): v for k, v in e.items()}
want = {sp.Integer(0): 1, sp.factor((1 - s)/2): 2, s: 1}
R['N4c'] = bool({sp.expand(k): v for k, v in e.items()} == {sp.expand(k): v for k, v in want.items()})
ee = sp.Rational(1, 100)
e2 = eigs(pt(tgt + ee*Q[1, 1] - ee*Q[-1, -1])); R['N4d'] = bool(any(sp.expand(k + ee) == 0 for k in e2))
json.dump(R, fh, indent=1); fh.close(); print(R)
