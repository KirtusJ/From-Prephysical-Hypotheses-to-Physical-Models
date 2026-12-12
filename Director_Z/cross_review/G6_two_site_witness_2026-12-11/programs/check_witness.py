"""Cross-check of Director G6's note "Finite bias response and two-site composition" (commit a909c3eb, sections
"A fixed two-site apparatus ...", "The exact copy-correlation threshold ..." and "Removing the independence assumption
with additional settings"). Written from the note's text; G6's checker was not read before this program was written.

Usage: python3 check_witness.py <new result.json>     (refuses to overwrite)

Conventions: Pauli X, Y, Z; qubit order (site 1, site 2) within a copy and (copy 1, copy 2) for two copies;
A = X(x)Z, B = Z(x)X, C = Y(x)Y, D = A + B, P = (I - D + C)/4 on one copy; M = C(x)C; U = diag(1,1,1,-1); t = 1/2.
EXACT predicates use sympy rationals/Gaussian rationals only. NUMERICAL predicates (marked) are semidefinite programs
solved with CLARABEL through cvxpy; their tolerance 1e-6 is two orders above the solver's default termination
tolerance (1e-8) and far below the margins tested (1/16, 1/32).

Predicates, fixed before the first run.
W1 (exact)  U X1 U = X1 Z2, U X2 U = Z1 X2, U Z1 U = Z1, U Z2 U = Z2; AB = BA = C; A, B, C are involutions.
W2 (exact)  rho_B := U rho_A U with rho_A = ((I + tX)/2)(x)((I + tX)/2) equals (I + tA + tB + t^2 C)/4; the least
            eigenvalue of its partial transpose is -1/16 and that of rho_A's is +1/16.
W3 (exact)  P is a rank-one projector, and on 16 dimensions
            4(P1 + P2) - [C1 C2 - (D1 - I)(D2 - I)] = 4 P1 (I - C2) + 4 (I - C1) P2 + 16 P1 P2,
            and each of the three terms on the right is 8, 8 and 16 times a Hermitian projector (so positive).
W4 (exact)  Scores: for rho_B (x) rho_B: d1 = d2 = 1, K = 1/16, V = 0, W = 1/16. For Omega = B0 (I + M/16) with
            B0 = rho_C (x) rho_C, rho_C = (I + A/2 + B/2)/4: both one-copy marginals equal rho_C, K = 1/16, V = 1/16,
            W = 0, Omega is positive (it commutes with M and its factor I + M/16 is positive), and (Omega - B0)^2 =
            (B0/16)^2, so the trace distance is tr(B0)/32 = 1/32.
W5 (exact)  rho_C is separable by an explicit decomposition: it equals the average of the four product states
            |x a><x a| (x) |z a><z a| ... (checked as: rho_C = (1/2)(I + A)/4 + (1/2)(I + B)/4 and (I + A)/4, (I + B)/4
            are each the equal mixture of two product projectors).
W6 (NUMERICAL) Over two-qubit states with positive partial transpose (= separable for two qubits), the maximum of
            <A> + <B> + <C> is 1 within 1e-6 (so <C> <= 1 - d and 4<P> <= 2(1 - d)).
W7 (NUMERICAL) Over four-qubit states Omega whose two one-copy marginals both have positive partial transpose, the
            maximum of W = K - V + 2(d1 + d2) - 4 is 0 within 1e-6. Control: without the two constraints the maximum
            exceeds 1/16.
W8 (NUMERICAL) "Beat 1/32": the minimum of the trace distance (1/2)||Omega - rho_C (x) rho_C||_1 over states Omega with
            both marginals equal to rho_C and <M> = 1/16 is 1/32 within 1e-6.
"""
import sys, os, json
import sympy as sp
out = sys.argv[1]
if os.path.exists(out): sys.exit("refuse to overwrite " + out)
R = {}
def rec(k, ok, val=None): R[k] = {"result": "PASS" if ok else "FAIL", "value": val}
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Y = sp.Matrix([[0, -sp.I], [sp.I, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
kr = lambda *m: sp.kronecker_product(*m)
I4 = sp.eye(4); I16 = sp.eye(16); U = sp.diag(1, 1, 1, -1); t = sp.Rational(1, 2)
A = kr(X, Z); B = kr(Z, X); C = kr(Y, Y); Dm = A + B; P = (I4 - Dm + C) / 4
# W1
w1 = (U * kr(X, I2) * U == kr(X, Z) and U * kr(I2, X) * U == kr(Z, X) and U * kr(Z, I2) * U == kr(Z, I2) and U * kr(I2, Z) * U == kr(I2, Z)
      and A * B == C and B * A == C and A * A == I4 and B * B == I4 and C * C == I4)
rec("W1", w1)
# W2
rA = kr((I2 + t * X) / 2, (I2 + t * X) / 2); rB = U * rA * U
def pt(r):   # partial transpose on site 2
    m = sp.zeros(4, 4)
    for i in range(2):
        for j in range(2):
            for k in range(2):
                for l in range(2): m[2 * i + l, 2 * k + j] = r[2 * i + j, 2 * k + l]
    return m
eB = sorted(pt(rB).eigenvals(multiple=True)); eA = sorted(pt(rA).eigenvals(multiple=True))
rec("W2", rB == (I4 + t * A + t * B + t**2 * C) / 4 and eB[0] == sp.Rational(-1, 16) and eA[0] == sp.Rational(1, 16), {"PT eigenvalues B": [str(e) for e in eB], "A": [str(e) for e in eA]})
# W3
P1 = kr(P, I4); P2 = kr(I4, P); C1 = kr(C, I4); C2 = kr(I4, C); D1 = kr(Dm, I4); D2 = kr(I4, Dm)
lhs = 4 * (P1 + P2) - (C1 * C2 - (D1 - I16) * (D2 - I16)); T1 = 4 * P1 * (I16 - C2); T2 = 4 * (I16 - C1) * P2; T3 = 16 * P1 * P2
proj = lambda T, c: (T / c).H == T / c and (T / c) * (T / c) == T / c
rec("W3", P * P == P and P.H == P and P.trace() == 1 and sp.simplify(lhs - (T1 + T2 + T3)) == sp.zeros(16, 16) and proj(T1, 8) and proj(T2, 8) and proj(T3, 16))
# W4
tr = lambda m: sp.simplify(m.trace())
def scores(Om):
    d1 = tr(Om * D1); d2 = tr(Om * D2); K = tr(Om * C1 * C2); V = tr(Om * (D1 - I16) * (D2 - I16)); return d1, d2, K, V, sp.simplify(K - V + 2 * (d1 + d2) - 4)
def marg(Om, which):
    m = sp.zeros(4, 4)
    for i in range(4):
        for j in range(4):
            m[i, j] = sum(Om[4 * i + k, 4 * j + k] for k in range(4)) if which == 1 else sum(Om[4 * k + i, 4 * k + j] for k in range(4))
    return m
sBB = scores(kr(rB, rB)); rC = (I4 + A / 2 + B / 2) / 4; B0 = kr(rC, rC); M = C1 * C2; Om = B0 * (I16 + M / 16)
sO = scores(Om)
w4 = (sBB == (1, 1, sp.Rational(1, 16), 0, sp.Rational(1, 16)) and sO == (1, 1, sp.Rational(1, 16), sp.Rational(1, 16), 0)
      and marg(Om, 1) == rC and marg(Om, 2) == rC and B0 * M == M * B0 and Om.H == Om and (Om - B0) * (Om - B0) == (B0 / 16) * (B0 / 16) and tr(B0) == 1)
rec("W4", w4, {"B(x)B (d1,d2,K,V,W)": [str(v) for v in sBB], "counterfeit": [str(v) for v in sO]})
# W5
def projs(Op1, Op2, s1, s2): return kr((I2 + s1 * Op1) / 2, (I2 + s2 * Op2) / 2)
mixA = (projs(X, Z, 1, 1) + projs(X, Z, -1, -1)) / 2; mixB = (projs(Z, X, 1, 1) + projs(Z, X, -1, -1)) / 2
rec("W5", mixA == (I4 + A) / 4 and mixB == (I4 + B) / 4 and rC == (mixA + mixB) / 2)
# numerical
import numpy as np, cvxpy as cp
npm = lambda m: np.array(m.tolist(), dtype=complex)
An, Bn, Cn = npm(A), npm(B), npm(C)
def pt_expr(r):   # partial transpose on the second qubit of a 4x4 cvxpy expression
    blocks = [[r[2 * i:2 * i + 2, 2 * k:2 * k + 2].T for k in range(2)] for i in range(2)]
    return cp.bmat(blocks)
r = cp.Variable((4, 4), hermitian=True)
p6 = cp.Problem(cp.Maximize(cp.real(cp.trace((An + Bn + Cn) @ r))), [r >> 0, cp.real(cp.trace(r)) == 1, pt_expr(r) >> 0]); p6.solve(solver=cp.CLARABEL)
rec("W6", abs(p6.value - 1) < 1e-6, {"maximum": float(p6.value), "status": p6.status})
Om_ = cp.Variable((16, 16), hermitian=True)
D1n, D2n, C1n, C2n = npm(D1), npm(D2), npm(C1), npm(C2); I16n = np.eye(16)
Wop = C1n @ C2n - (D1n - I16n) @ (D2n - I16n) + 2 * (D1n + D2n) - 4 * I16n
def marg_expr(O, which):
    if which == 1: return sum(O[k::4, :][:, k::4] if False else cp.bmat([[O[4 * i + k, 4 * j + k] for j in range(4)] for i in range(4)]) for k in range(4))
    return sum(O[4 * k:4 * k + 4, 4 * k:4 * k + 4] for k in range(4))
m1 = marg_expr(Om_, 1); m2 = marg_expr(Om_, 2)
base = [Om_ >> 0, cp.real(cp.trace(Om_)) == 1]
p7 = cp.Problem(cp.Maximize(cp.real(cp.trace(Wop @ Om_))), base + [pt_expr(m1) >> 0, pt_expr(m2) >> 0]); p7.solve(solver=cp.CLARABEL)
p7c = cp.Problem(cp.Maximize(cp.real(cp.trace(Wop @ Om_))), base); p7c.solve(solver=cp.CLARABEL)
rec("W7", abs(p7.value) < 1e-6 and p7c.value > 1 / 16, {"maximum with separable marginals": float(p7.value), "status": p7.status, "maximum without the constraints": float(p7c.value)})
rCn = npm(rC); B0n = np.kron(rCn, rCn); Mn = C1n @ C2n
p8 = cp.Problem(cp.Minimize(0.5 * cp.normNuc(Om_ - B0n)), base + [m1 == rCn, m2 == rCn, cp.real(cp.trace(Mn @ Om_)) == 1 / 16]); p8.solve(solver=cp.CLARABEL)
rec("W8", abs(p8.value - 1 / 32) < 1e-6, {"minimum trace distance": float(p8.value), "1/32": 1 / 32, "status": p8.status})
with open(out, "x") as fh: json.dump(R, fh, indent=1, sort_keys=True)
print(json.dumps({k: v["result"] for k, v in R.items()})); print(json.dumps({k: R[k]["value"] for k in ("W2", "W4", "W6", "W7", "W8")}))
