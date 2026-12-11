#!/usr/bin/env python3
"""Cross-review program for Joint_detector_test_on_four_coins.md (digest 752c0b80...55d7).
Written from the note's text BEFORE the note's checker was opened or run.

Usage:  python3 -I own_check.py <result.json>      (refuses to overwrite <result.json>)

ARITHMETIC. Every decision in this file is made in exact arithmetic: sympy Rational, elements a+b*sqrt(2)
with a sign routine that compares a^2 with 2 b^2, Python ints (numpy int64 with a stated common denominator),
or Gaussian integers of modulus <= 256 held in complex128 and compared with == (no tolerance).  No float decides
anything here.  The semidefinite program of item 3 is in sdp_item3.py and is float-decided; it says so.

CONVENTIONS THE NOTE LEAVES TO ITS REFERENCES (varied where it can matter, see predicates tagged CONV):
  * coin basis R=|0>, L=|1>; H=(X+Z)/sqrt2; tick = H on each coin, R moves +1, L moves -1, then sign -1 on
    coincident walkers; three ticks; input basis is the coin BEFORE the first H; terminal rails summed.
  * station pair: walker 1 launched at 0, walker 2 at d (near d=2, far d=4).  CONV: d=-2 is also run.
  * outcome (u,v) = offsets of walker 1 and walker 2 from their own launch wells; s(-3)=s(1)=1, s(-1)=s(3)=-1.
  * copy order (A1,B1,A2,B2); station order (A1,A2,B1,B2); the detector acts in station order.
  * "normalized near flag" at a station = 4 s(u) s(v) (Four_walk note: it measures -Y(x)Y nominally);
    product of two normalized near flags = 16 * product of four signs.  "normalized near/far parity" is read as
    16 * product of the four signs with A near and B far (the other assignment is also reported).
  * the 81 calibrations are read as {|0>,|1>,|+>}^(x)4 on the four coins (from the Four_walk note; this note
    says only "81 real product calibrations"); the 256 bins are the near/near offsets (uA1,uA2,uB1,uB2).

PREDICATES (fixed before the first run; each can fail; failures are kept in the result file).
Item 1 (source Omega = F(x)F + c L(x)L, c=1/8; also c=1/16 and c=1/7 which the note does not report)
  1.1  Omega is Hermitian and positive semidefinite (charpoly coefficient signs, exact)   [c=1/8]
  1.2  tr Omega = 1
  1.3  both one-copy marginals of Omega equal F
  1.4  F equals (1/2)[(I+XZ)/4 + (I+ZX)/4], and (I+XZ)/2, (I+ZX)/2 are rank-2 projectors
  1.5  (I+XZ)/4 and (I+ZX)/4 are each an equal mixture of two explicit product states
  1.6  F has weights (1/2,1/4,1/4,0) on the joint eigenprojectors ++,+-,-+,-- of (XZ, ZX)
  1.7  L maps the ++ space into -+ and -+ into ++, and annihilates +- (and --)
  1.8  "phases of opposite sign": with unit vectors e++, e-+ :  <e-+|L|e++> = - <e++|L|e-+> and both nonzero
  1.9  in the two coupled 2x2 blocks the off-diagonal modulus is 1/8 and equals sqrt(product of diagonals)
  1.10 d1 = d2 = 1
  1.11 V = <(D1-I)(D2-I)> = 0
  1.12 K = <C1 C2> = 0
  1.13 <(Y_A1 Y_A2)(Z_B1 Z_B2)> = 1/2
  1.14 for G(x)G, G=(I+D/2+C/4)/4:  d1=d2=1, V=0, K=1/16
  1.15 [unreported c=1/16] Omega_c is PSD with marginals F, K=V=0, d=1, correlation 1/4
  1.16 [unreported c=1/7, one step past]  Omega_c is PSD   (EXPECTED TO FAIL if 1/8 is the boundary; kept)
Item 2 (shared-sign detector)
  2.1  walk: the 16 nominal near effects are PSD and sum to I; printed first-split table reproduced;
       far effects are products of the printed one-coin effects (I-X)/8,(3I-X-2Z)/8,(3I+X+2Z)/8,(I+X)/8
  2.2  nominal: sum 4 s(u)s(v) E_uv = -Y(x)Y (near) and = Z(x)Z (far)
  2.3  coefficient of Y(x)Y in 64 E_uv is -4uv on the four interior cells and 0 on the twelve others
  2.4  det(64E_uv + s uv YY) = (s+4)^2 (s^2-24s+16) on each of the 4 interior cells
  2.5  64E_uv + s uv YY is PSD at s in {-4, -2/3, 0, 2/3, 12-8sqrt2} and NOT PSD at s in {-5, 7/10, 30}, 4 cells
  2.6  det(64E_uv + s uv ZZ) = (s^2-16)^2 on each of the 4 interior cells; PD at s=0; PSD at s=+-3; not at +-5
  2.7  modified near effects (A: + t uv (2/3) YY/64, B: + t uv 3 ZZ/64, interior only) are PSD, 16 per station
       per sign, and complete (sum to I) for t=+1 and t=-1
  2.8  the t-average of every modified local effect equals the nominal effect (operator equality)
  2.9  tr[(a(x)b) Y(x)Y] = 0 for every product of real one-coin pure states (symbolic angles) and for the 9 probes
  2.10 sign-averaged JOINT near/near histogram = nominal on all 81 x 256 = 20736 (probe, bin) pairs, full
       16x16 computation with no factorization used; count of mismatches reported with denominator
  2.11 control for 2.10: the t=+1 conditional joint histogram differs from nominal in >0 of 20736 pairs
       (shows 2.10 can fail)
  2.12 extras, same with A near/B far, A far/B near, far/far  (3 x 20736)
  2.13 operator: E_t[(4ss)_A (4ss)_B] = Y_A Y_B + Y_A Z_B / 8  in station order
  2.14 that operator has expectation 1/16 on Omega (Omega moved from copy order to station order)
  2.15 far/far histogram of Omega equals that of G(x)G in all 256 bins
  2.16 the two science score means agree: near/near 16ssss (counterfeit detector on Omega vs nominal on G(x)G)
       both 1/16; far score -(q1-1)(q2-1)+2(q1+q2)-4 equal on both
  2.17 near/near science distributions (counterfeit on Omega vs nominal on G(x)G) differ in exactly 64 of 256
       bins, each by 1/2048 in magnitude
  2.18 [unreported amplitudes] (a,b)=(1/2,2) and the extreme admissible (12-8sqrt2, 4): hypothesis (PSD,
       complete) tested first; flag product operator = YAYB + (ab/16) YAZB; reading on Omega = ab/32
  2.18b [unreported amps (7/10,3); 7/10 > 12-8sqrt2] hypothesis 2.7 is EXPECTED TO FAIL (kept); nothing further
       is computed for it
  2.19 CONV d=-2 (reversed launch sites): 2.4, 2.6, 2.7, 2.8, 2.10, 2.11, 2.13, 2.14, 2.17 repeated
Item 3
  3.1  normalized near/far parity 16ssss (A near, B far) is -1/2 on (Omega, counterfeit detector, t-averaged)
       and 0 on (G(x)G, nominal); the opposite assignment (A far, B near) is reported
  3.2  P=(I-D+C)/4 is the projector on the -- label; (C1C2-(D1-I)(D2-I))^2 = (4(P1+P2))^2, 4(P1+P2) PSD
  3.3  cell values: defect 0 with neither copy in --, modulus 4 with one, -8 with both (16 cells)
  3.4  operator inequalities  4(P1+P2) -+ (C1C2-(D1-I)(D2-I)) are PSD
  3.5  identity d = 2(p++ - p--) as operators: D = 2(P++ - P--)
  3.6  extremal sources: equal mixture of ++,-- on each marginal paired opposite / matching gives
       K-V = +4 / -4, B = 4, and both marginals PPT
  3.7  the passive-bound quantities on the counterfeit: m_NN = 1/256, V=0, B=0, m_NQ at Q=ZZ equals -1/8,
       so the right side 4/g_min * sum|m| >= 1/256 (the counterfeit "fails a mixed setting")
  (the SDP search for a violating state is sdp_item3.py)
Item 4 (mask identity)
  4.1  dense: for T in {YYYY, IIII, XZXZ, ZXZX, XYZI, YIIY, ZZXX, IYYI} and M each of the 256 Pauli words,
       (1/256) sum_g chi_T(g) g^T M g == tr(MT)/16 T, g over {I,X,Z,XZ}^(x)4, chi_T read off g^T T g
  4.2  character table: for all 256 x 256 pairs (T,P), sum_g chi_T(g) chi_P(g) = 256 delta
  4.3  a non-Pauli Hermitian M with Gaussian-integer entries (fixed seed 20261211), T=YYYY
  4.4  common frame: g = h^(x)4, h in {I,X,Z,XZ}: chi_YYYY = +1 for all 4; and the 4-term average maps
       M=IIII to IIII (offset kept) whereas the 256-term average maps IIII to 0 for T=YYYY
  4.5  g^T T g is +-T for every g and every T (so chi is defined), 256 x 256
Item 5 (nominal graph run, brute force over the 256 masks and 256 outcomes, int64)
  5.1  number of masks with chi_YYYY=+1 is 128 of 256
  5.2  signed mean of (product of four signs) * chi_YYYY = +-1/256 exactly; modulus 1/256
  5.3  total variation between outcome laws conditioned on chi=+1 and chi=-1 equals 1/256
  5.4  half-difference at each outcome equals K tr(E_o YYYY)/16 (256 outcomes)
Item 6
  6.1  U, J commute (station order U=XZXZ, J=ZXZX)
  6.2  U J = + YYYY (sign included); J U = + YYYY
  6.3  (I-U)(I-J) is Hermitian and equals 4 times a projector (hence PSD)
  6.4  YYYY - U - J + I == (I-U)(I-J)  (operator identity giving the inequality)
  6.5  the inequality on 6 states incl. G(x)G, Omega, the |psi><psi|^(x)2 four-Y reference and tau^(x)4
Extras (numbers printed in the note; not items 1-7)
  X.1  e < 1/1536 from |m|-e > e + 4e at |m|=1/256
  X.2  (1-p)G(x)G + p I/16:  d=1-p, V=p, K=(1-p)/16;  thresholds p<1/1281 and p<1/81
  X.3  shared-label failure: F(x)F[I + t C(x)C/16] PSD, marginals F, K=V=t/16
  X.4  return matrix R_b = X Z^b H/sqrt2 from the walk; R_b R_b' proportional to I,X,Z,XZ with amplitude 1/2
  X.5  four-Y reference: return vector (1,1,-1,1)/4, probability 1/4, normalized YY=-1
  X.6  finite ceiling at eta=1e-7, eps=1e-5 is < 0.0022 (exact comparison in Q(sqrt2), squared)
  X.7  far calibration: tau=(|0><0|+|+><+|)/2 gives <X>=<Z>=1/2; the 8 far words use only I,X,Z
"""
import sys, os, json, itertools, hashlib
import sympy as sp
import numpy as np

R = sp.Rational
SQ2 = sp.sqrt(2)
I2 = sp.eye(2); X = sp.Matrix([[0, 1], [1, 0]]); Z = sp.Matrix([[1, 0], [0, -1]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
PAULI = {'I': I2, 'X': X, 'Y': Y, 'Z': Z}

def kron(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = sp.kronecker_product(out, m)
    return out

def word(w):
    return kron(*[PAULI[c] for c in w])

RESULTS = []
def pred(pid, statement, ok, detail=None):
    ok = bool(ok)
    RESULTS.append({'id': pid, 'statement': statement, 'pass': ok, 'detail': detail})
    print(('PASS ' if ok else 'FAIL ') + pid + '  ' + statement + ('' if detail is None else '   | ' + str(detail)))
    sys.stdout.flush()
    return ok

def sign_q2(e):
    """exact sign of a + b sqrt2 (a, b rational)"""
    e = sp.expand(e)
    a = e.coeff(SQ2, 0); b = e.coeff(SQ2, 1)
    assert sp.expand(a + b * SQ2 - e) == 0 and a.is_Rational and b.is_Rational, e
    sa = int(bool(a > 0)) - int(bool(a < 0)); sb = int(bool(b > 0)) - int(bool(b < 0))
    if sb == 0: return int(sa)
    if sa == 0: return int(sb)
    if sa == sb: return int(sa)
    return int(sa) if a * a > 2 * b * b else int(sb)

def is_psd(M):
    """Hermitian M with entries in Q, Q(i) or Q(sqrt2): PSD iff charpoly coefficients alternate (all roots real)."""
    M = sp.Matrix(M)
    if sp.simplify(M - M.H) != sp.zeros(*M.shape):
        return False
    lam = sp.symbols('lam')
    cs = M.charpoly(lam).all_coeffs()      # lam^n + c1 lam^(n-1) + ...
    for k, c in enumerate(cs):
        s = sign_q2(c) * (-1) ** k
        if s < 0:
            return False
    return True

def is_pd(M):
    return is_psd(M) and sign_q2(sp.Matrix(M).det()) > 0

def ptrans(M):  # partial transpose on second qubit of a 4x4
    Rm = sp.zeros(4, 4)
    for a in range(2):
        for b in range(2):
            for c in range(2):
                for d in range(2):
                    Rm[2 * a + d, 2 * c + b] = M[2 * a + b, 2 * c + d]
    return Rm

def ptrace(M, keep):  # 16x16 as (4,4): keep 0 -> first two-qubit factor
    out = sp.zeros(4, 4)
    for i in range(4):
        for j in range(4):
            if keep == 0:
                out[i, j] = sum(M[4 * i + k, 4 * j + k] for k in range(4))
            else:
                out[i, j] = sum(M[4 * k + i, 4 * k + j] for k in range(4))
    return out

# swap of the two middle qubits: copy order (A1,B1,A2,B2) <-> station order (A1,A2,B1,B2)
SW = sp.zeros(16, 16)
for bits in itertools.product(range(2), repeat=4):
    a, b, c, d = bits
    SW[8 * a + 4 * c + 2 * b + d, 8 * a + 4 * b + 2 * c + d] = 1
def to_station(M): return SW * M * SW.T

def ev(rho, op): return sp.simplify((rho * op).trace())

I4 = sp.eye(4); I16 = sp.eye(16)
XZ = word('XZ'); ZX = word('ZX'); YY = word('YY'); ZZ = word('ZZ')
D = XZ + ZX; C = YY
F = (I4 + D / 2) / 4
G = (I4 + D / 2 + C / 4) / 4
L = (word('YZ') - word('XY')) / 2
D1 = kron(D, I4); D2 = kron(I4, D); C1 = kron(C, I4); C2 = kron(I4, C)
VOP = (D1 - I16) * (D2 - I16); KOP = C1 * C2

def omega(c): return kron(F, F) + c * kron(L, L)

# ------------------------------------------------------------------ item 1
def item1():
    Om = omega(R(1, 8))
    pred('1.1', 'Omega (c=1/8) Hermitian and PSD', is_psd(Om))
    pred('1.2', 'tr Omega = 1', Om.trace() == 1, str(Om.trace()))
    pred('1.3', 'both one-copy marginals equal F', ptrace(Om, 0) == F and ptrace(Om, 1) == F)
    PXZ = (I4 + XZ) / 2; PZX = (I4 + ZX) / 2
    pred('1.4', 'F = (1/2)[(I+XZ)/4 + (I+ZX)/4]; both projectors of rank 2',
         F == (PXZ / 2 + PZX / 2) / 2 and PXZ * PXZ == PXZ and PZX * PZX == PZX and PXZ.rank() == 2 and PZX.rank() == 2)
    k0 = sp.Matrix([1, 0]); k1 = sp.Matrix([0, 1]); kp = sp.Matrix([1, 1]) / SQ2; km = sp.Matrix([1, -1]) / SQ2
    pr = lambda a, b: kron(a * a.T, b * b.T)
    okA = sp.simplify((pr(kp, k0) + pr(km, k1)) / 2 - PXZ / 2) == sp.zeros(4, 4)
    okB = sp.simplify((pr(k0, kp) + pr(k1, km)) / 2 - PZX / 2) == sp.zeros(4, 4)
    pred('1.5', '(I+XZ)/4 = (|+0><+0|+|-1><-1|)/2 and (I+ZX)/4 = (|0+><0+|+|1-><1-|)/2', okA and okB)
    proj = {}
    for a in (1, -1):
        for b in (1, -1):
            proj[(a, b)] = (I4 + a * XZ) * (I4 + b * ZX) / 4
    wts = [(F * proj[k]).trace() for k in [(1, 1), (1, -1), (-1, 1), (-1, -1)]]
    rk = [proj[k].rank() for k in proj]
    pred('1.6', 'F weights (1/2,1/4,1/4,0) on ++,+-,-+,-- (rank-1 joint eigenprojectors)',
         wts == [R(1, 2), R(1, 4), R(1, 4), 0] and rk == [1, 1, 1, 1] and
         F == sum((w * proj[k] for w, k in zip(wts, [(1, 1), (1, -1), (-1, 1), (-1, -1)])), sp.zeros(4, 4)),
         str(wts))
    z = sp.zeros(4, 4)
    ok17 = (proj[(-1, 1)] * L * proj[(1, 1)] == L * proj[(1, 1)] and proj[(1, 1)] * L * proj[(-1, 1)] == L * proj[(-1, 1)]
            and L * proj[(1, 1)] != z and L * proj[(1, -1)] == z and L * proj[(-1, -1)] == z)
    pred('1.7', 'L sends ++ to -+ and -+ to ++, annihilates +- and --', ok17)
    def unitvec(P):
        for j in range(4):
            col = P[:, j]
            n2 = sp.simplify((col.H * col)[0])
            if n2 != 0:
                return col / sp.sqrt(n2)
    epp = unitvec(proj[(1, 1)]); emp = unitvec(proj[(-1, 1)])
    a = sp.simplify((emp.H * L * epp)[0]); b = sp.simplify((epp.H * L * emp)[0])
    pred('1.8', '<-+|L|++> = -<++|L|-+> != 0 ("phases of opposite sign"), modulus 1',
         sp.simplify(a + b) == 0 and a != 0 and sp.simplify(sp.Abs(a) - 1) == 0, 'a=%s b=%s' % (a, b))
    # coupled blocks of Omega in the product eigenbasis
    def blockvals(l1, l2, m1, m2):
        v = kron(unitvec(proj[l1]), unitvec(proj[l2])); w = kron(unitvec(proj[m1]), unitvec(proj[m2]))
        return [sp.simplify((v.H * Om * v)[0]), sp.simplify((w.H * Om * w)[0]), sp.simplify(sp.Abs((v.H * Om * w)[0]))]
    b1 = blockvals((1, 1), (1, 1), (-1, 1), (-1, 1)); b2 = blockvals((1, 1), (-1, 1), (-1, 1), (1, 1))
    ok19 = all(bv[2] == R(1, 8) and bv[0] * bv[1] == R(1, 64) for bv in (b1, b2))
    pred('1.9', 'two coupled blocks: |off-diagonal| = 1/8 = sqrt(diag product)', ok19, 'blocks %s %s' % (b1, b2))
    d1 = ev(Om, D1); d2 = ev(Om, D2)
    pred('1.10', 'd1 = d2 = 1 on Omega', d1 == 1 and d2 == 1, '%s %s' % (d1, d2))
    pred('1.11', 'V = 0 on Omega', ev(Om, VOP) == 0, str(ev(Om, VOP)))
    pred('1.12', 'K = 0 on Omega', ev(Om, KOP) == 0, str(ev(Om, KOP)))
    corr = ev(Om, word('YZYZ'))    # copy order: Y_A1 Z_B1 Y_A2 Z_B2
    pred('1.13', '<(Y_A1 Y_A2)(Z_B1 Z_B2)> = 1/2 on Omega', corr == R(1, 2), str(corr))
    GG = kron(G, G)
    vals = [ev(GG, D1), ev(GG, D2), ev(GG, VOP), ev(GG, KOP)]
    pred('1.14', 'G(x)G: d1=d2=1, V=0, K=1/16; G PSD trace 1', vals == [1, 1, 0, R(1, 16)] and is_psd(G) and G.trace() == 1, str(vals))
    Oc = omega(R(1, 16))
    vals = [ev(Oc, D1), ev(Oc, D2), ev(Oc, VOP), ev(Oc, KOP), ev(Oc, word('YZYZ'))]
    pred('1.15', '[unreported c=1/16] PSD, marginals F, d=1, V=K=0, correlation 1/4',
         is_psd(Oc) and ptrace(Oc, 0) == F and ptrace(Oc, 1) == F and vals == [1, 1, 0, 0, R(1, 4)], str(vals))
    pred('1.16', '[unreported c=1/7, one step past] Omega_c PSD (expected to fail if 1/8 is the boundary)', is_psd(omega(R(1, 7))))
    return Om

# ------------------------------------------------------------------ walk
OFFS = (-3, -1, 1, 3)
def sgn(u): return 1 if u in (-3, 1) else -1
HM = [[1, 1], [1, -1]]

def walk_effects(d, contact=True, ticks=3):
    """returns {(u,v): 4x4 Rational effect on inputs RR,RL,LR,LL}"""
    kraus = {}
    for i, (c1, c2) in enumerate(itertools.product(range(2), repeat=2)):
        st = {(0, c1, d, c2): 1}
        for _ in range(ticks):
            new = {}
            for (p1, a1, p2, a2), amp in st.items():
                for b1 in range(2):
                    for b2 in range(2):
                        q1 = p1 + (1 if b1 == 0 else -1); q2 = p2 + (1 if b2 == 0 else -1)
                        am = amp * HM[b1][a1] * HM[b2][a2]
                        if contact and q1 == q2:
                            am = -am
                        key = (q1, b1, q2, b2)
                        new[key] = new.get(key, 0) + am
            st = new
        for (p1, a1, p2, a2), amp in st.items():
            kraus.setdefault((p1, p2 - d, a1, a2), [0, 0, 0, 0])[i] = amp
    E = {(u, v): sp.zeros(4, 4) for u in OFFS for v in OFFS}
    for (u, v, a1, a2), row in kraus.items():
        r = sp.Matrix([row])
        E[(u, v)] += r.T * r * R(1, 2 ** (2 * ticks))
    return E

def one_coin_far():
    return {-3: (I2 - X) / 8, -1: (3 * I2 - X - 2 * Z) / 8, 1: (3 * I2 + X + 2 * Z) / 8, 3: (I2 + X) / 8}

def interior(u, v): return abs(u) == 1 and abs(v) == 1

def modified(E, t, amp, op):
    out = {}
    for (u, v), e in E.items():
        out[(u, v)] = e + (t * u * v * amp * op / 64 if interior(u, v) else sp.zeros(4, 4))
    return out

def flag_op(E):  # sum 4 s(u) s(v) E_uv
    out = sp.zeros(4, 4)
    for (u, v), e in E.items():
        out += 4 * sgn(u) * sgn(v) * e
    return out

OUTS = list(itertools.product(OFFS, repeat=4))    # (uA1,uA2,uB1,uB2)
SIGN4 = np.array([sgn(a) * sgn(b) * sgn(c) * sgn(d) for (a, b, c, d) in OUTS], dtype=object)

def to_int(M, scale):
    M = sp.Matrix(M) * scale
    arr = np.zeros(M.shape, dtype=object)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            x = sp.nsimplify(M[i, j]) if not M[i, j].is_Rational else M[i, j]
            assert x.is_Integer, (x, scale)
            arr[i, j] = int(x)
    return arr.astype(np.int64)

def joint_int(EA, EB, sA, sB):
    """(256,16,16) int64 array of EA[(u1,u2)] (x) EB[(v1,v2)], scale sA*sB"""
    ia = {k: to_int(v, sA) for k, v in EA.items()}; ib = {k: to_int(v, sB) for k, v in EB.items()}
    return np.stack([np.kron(ia[(a, b)], ib[(c, d)]) for (a, b, c, d) in OUTS])

def hist_int(Ejoint, rho_int):
    return np.einsum('oij,ji->o', Ejoint, rho_int)

def frac_list(arr, den): return [R(int(x), den) for x in arr]

def probes81():
    k0 = sp.Matrix([[1, 0], [0, 0]]); k1 = sp.Matrix([[0, 0], [0, 1]]); kp = sp.Matrix([[1, 1], [1, 1]]) / 2
    one = [k0, k1, kp]
    return [kron(*[one[i] for i in idx]) for idx in itertools.product(range(3), repeat=4)]

def item2(Om, d_near, tag, amps=(R(2, 3), 3), full=True):
    """shared-sign detector with near spacing d_near.  Returns dict of objects for item 3/5."""
    a_amp, b_amp = amps
    En = walk_effects(d_near); Ef = walk_effects(2 * d_near)
    p = lambda s: tag + s
    if full:
        okpsd = all(is_psd(e) for e in En.values()); tot = sum(En.values(), sp.zeros(4, 4))
        e1 = one_coin_far()
        okfar = all(Ef[(u, v)] == kron(e1[u], e1[v]) for u in OFFS for v in OFFS)
        # first-split table: single walker, 2 further ticks from the first-split modes (R at +1, L at -1)
        tab = {}
        for u in OFFS:
            g = sp.zeros(2, 2)
            for fin in range(2):
                row = [0, 0]
                for m, (pos, rail) in enumerate([(1, 0), (-1, 1)]):
                    st = {(pos, rail): 1}
                    for _ in range(2):
                        new = {}
                        for (q, a), amp in st.items():
                            for b in range(2):
                                key = (q + (1 if b == 0 else -1), b); new[key] = new.get(key, 0) + amp * HM[b][a]
                        st = new
                    row[m] = st.get((u, fin), 0)
                r = sp.Matrix([row]); g += r.T * r * R(1, 4)
            tab[u] = [4 * g[0, 0], 4 * g[0, 1], 4 * g[1, 1]]
        printed = {-3: [0, 0, 1], -1: [1, -1, 2], 1: [2, 1, 1], 3: [1, 0, 0]}
        pred(p('2.1'), 'nominal near effects PSD (16/16) and complete; first-split table; far = product of printed one-coin effects',
             okpsd and tot == I4 and okfar and tab == printed, 'psd=%s complete=%s far=%s table=%s' % (okpsd, tot == I4, okfar, tab == printed))
        pred(p('2.2'), 'sum 4ss E = -YY (near) and ZZ (far)', flag_op(En) == -YY and flag_op(Ef) == ZZ)
        coef = {k: (64 * e * YY).trace() / 4 for k, e in En.items()}
        ok23 = all(coef[(u, v)] == (-4 * u * v if interior(u, v) else 0) for u in OFFS for v in OFFS)
        pred(p('2.3'), 'YY coefficient of 64E_uv is -4uv on the 4 interior cells, 0 on the other 12', ok23, str({str(k): str(v) for k, v in coef.items() if v != 0}))
    s = sp.symbols('s')
    cells = [(u, v) for u in (-1, 1) for v in (-1, 1)]
    dets = [sp.factor((64 * En[c] + s * c[0] * c[1] * YY).det()) for c in cells]
    pred(p('2.4'), 'det(64E+s uv YY) = (s+4)^2 (s^2-24s+16) on 4/4 interior cells',
         all(sp.expand(dd - (s + 4) ** 2 * (s ** 2 - 24 * s + 16)) == 0 for dd in dets), str(dets))
    if full:
        inside = [-4, R(-2, 3), 0, R(2, 3), 12 - 8 * SQ2]; outside = [-5, R(7, 10), 30]
        r_in = {str(sv): [is_psd(64 * En[c] + sv * c[0] * c[1] * YY) for c in cells] for sv in inside}
        r_out = {str(sv): [is_psd(64 * En[c] + sv * c[0] * c[1] * YY) for c in cells] for sv in outside}
        pred(p('2.5'), 'A pencil PSD at s in {-4,-2/3,0,2/3,12-8sqrt2} (20/20) and not PSD at {-5,7/10,30} (12/12)',
             all(all(v) for v in r_in.values()) and not any(any(v) for v in r_out.values()), 'in=%s out=%s' % (r_in, r_out))
    detsB = [sp.factor((64 * En[c] + s * c[0] * c[1] * ZZ).det()) for c in cells]
    okB = all(sp.expand(dd - (s ** 2 - 16) ** 2) == 0 for dd in detsB)
    pdB0 = all(is_pd(64 * En[c]) for c in cells)
    psd3 = all(is_psd(64 * En[c] + sv * c[0] * c[1] * ZZ) for c in cells for sv in (3, -3))
    not5 = not any(is_psd(64 * En[c] + sv * c[0] * c[1] * ZZ) for c in cells for sv in (5, -5))
    pred(p('2.6'), 'det(64E+s uv ZZ) = (s^2-16)^2 (4/4); PD at 0; PSD at +-3 (8/8); not PSD at +-5 (8/8)',
         okB and pdB0 and psd3 and not5, 'dets=%s pd0=%s psd3=%s not5=%s' % (detsB, pdB0, psd3, not5))
    EA = {t: modified(En, t, a_amp, YY) for t in (1, -1)}; EB = {t: modified(En, t, b_amp, ZZ) for t in (1, -1)}
    nps = sum(is_psd(e) for t in (1, -1) for st in (EA, EB) for e in st[t].values())
    comp = all(sum(st[t].values(), sp.zeros(4, 4)) == I4 for t in (1, -1) for st in (EA, EB))
    hyp = (nps == 64 and comp)
    pred(p('2.7'), 'modified effects PSD (count of 64 = 2 signs x 2 stations x 16) and complete for both signs',
         hyp, 'psd %d/64 complete=%s amps=%s' % (nps, comp, amps))
    pred(p('2.8'), 't-average of each modified local effect equals nominal (32/32)',
         all((st[1][k] + st[-1][k]) / 2 == En[k] for st in (EA, EB) for k in En))
    out = {'En': En, 'Ef': Ef, 'EA': EA, 'EB': EB, 'hyp': hyp}
    if not hyp:
        return out
    # flag product operator
    flagprod = sum(((kron(flag_op(EA[t]), flag_op(EB[t])) / 2) for t in (1, -1)), sp.zeros(16, 16))
    target = word('YYYY') + a_amp * b_amp / 16 * word('YYZZ')
    okop = sp.simplify(flagprod - target) == sp.zeros(16, 16)
    Om_st = to_station(Om)
    reading = sp.simplify((Om_st * flagprod).trace())
    out.update({'flagprod': flagprod, 'reading': reading})
    if amps == (R(2, 3), 3):
        pred(p('2.13'), 'E_t[(4ss)_A (4ss)_B] = Y_A Y_B + Y_A Z_B/8 (station order)', okop)
        pred(p('2.14'), 'reading on Omega = 1/16', reading == R(1, 16), str(reading))
    else:
        pred(p('2.18'), '[unreported amps %s] flag product = YAYB + (ab/16) YAZB and reading = ab/32' % (amps,),
             okop and sp.simplify(reading - a_amp * b_amp / 32) == 0, 'reading=%s ~ %s' % (reading, sp.N(reading, 8)))
        return out
    if full:
        th, ph = sp.symbols('theta phi', real=True)
        va = sp.Matrix([sp.cos(th), sp.sin(th)]); vb = sp.Matrix([sp.cos(ph), sp.sin(ph)])
        symb = sp.simplify((kron(va * va.T, vb * vb.T) * YY).trace())
        pred(p('2.9'), 'tr[(a(x)b) YY] = 0 for all real one-coin pure states (symbolic)', symb == 0, str(symb))
    # joint histograms on the 81 probes: full 16x16, no factorization
    sA = 192; sB = 64; sP = 16
    Jn = joint_int(En, En, sA, sB)
    Jt = {t: joint_int(EA[t], EB[t], sA, sB) for t in (1, -1)}
    Jf = joint_int(Ef, Ef, sA, sB)
    JNF = {t: joint_int(EA[t], Ef, sA, sB) for t in (1, -1)}; JNFn = joint_int(En, Ef, sA, sB)
    JFN = {t: joint_int(Ef, EB[t], sA, sB) for t in (1, -1)}; JFNn = joint_int(Ef, En, sA, sB)
    probes = np.stack([to_int(pm, sP) for pm in probes81()])
    def cmp(Jp, Jm, Jnom):
        hp = np.einsum('oij,pji->po', Jp, probes); hm = np.einsum('oij,pji->po', Jm, probes)
        hn = np.einsum('oij,pji->po', Jnom, probes)
        return int(np.sum(hp + hm != 2 * hn)), int(np.sum(hp != hn)), hn
    mis, mis_cond, hn = cmp(Jt[1], Jt[-1], Jn)
    norm_ok = bool(np.all(hn.sum(axis=1) == sA * sB * sP))
    pred(p('2.10'), 'sign-averaged joint near/near histogram nominal on all 81x256 = 20736 pairs',
         mis == 0 and norm_ok, 'mismatches %d/20736; rows normalized=%s' % (mis, norm_ok))
    pred(p('2.11'), 'control: conditional (t=+1) joint histogram differs from nominal somewhere (2.10 can fail)',
         mis_cond > 0, 'conditional mismatches %d/20736' % mis_cond)
    if full:
        m_nf, c_nf, _ = cmp(JNF[1], JNF[-1], JNFn); m_fn, c_fn, _ = cmp(JFN[1], JFN[-1], JFNn)
        pred(p('2.12'), 'extras: sign-averaged near/far and far/near histograms nominal on 2 x 20736 pairs (far/far is nominal by construction)',
             m_nf == 0 and m_fn == 0, 'near/far %d/20736 (cond %d), far/near %d/20736 (cond %d)' % (m_nf, c_nf, m_fn, c_fn))
    # science distributions
    Om_i = to_int(Om_st, 64); GG_i = to_int(to_station(kron(G, G)), 256)
    den_c = sA * sB * 64; den_g = sA * sB * 256
    h_c = (hist_int(Jt[1], Om_i) + hist_int(Jt[-1], Om_i))      # /(2 den_c)
    h_g = hist_int(Jn, GG_i)
    pc = [R(int(x), 2 * den_c) for x in h_c]; pg = [R(int(x), den_g) for x in h_g]
    okn = sum(pc) == 1 and sum(pg) == 1 and min(pc) >= 0 and min(pg) >= 0
    diffs = [a - b for a, b in zip(pc, pg)]
    nz = [dd for dd in diffs if dd != 0]
    absset = sorted(set(abs(dd) for dd in nz))
    pred(p('2.17'), 'near/near: counterfeit vs graph distributions differ in exactly 64 of 256 bins, each by 1/2048',
         okn and len(nz) == 64 and absset == [R(1, 2048)], 'differing bins %d/256, |diff| values %s, normalized=%s, TV=%s' % (len(nz), absset, okn, sum(abs(x) for x in nz) / 2))
    if full:
        f_c = hist_int(Jf, Om_i); f_g = hist_int(Jf, GG_i)
        fc = [R(int(x), den_c) for x in f_c]; fg = [R(int(x), den_g) for x in f_g]
        nfd = sum(1 for a, b in zip(fc, fg) if a != b)
        pred(p('2.15'), 'far/far histogram of Omega equals that of G(x)G in 256/256 bins', nfd == 0 and sum(fc) == 1, 'differing %d/256' % nfd)
        near_c = sum(16 * int(sg) * x for sg, x in zip(SIGN4, pc)); near_g = sum(16 * int(sg) * x for sg, x in zip(SIGN4, pg))
        xs = lambda u: 4 * ((u == 3) - (u == -3)); zs = lambda u: 2 * sgn(u)
        def farscore(o):
            a1, a2, b1, b2 = o
            q1 = xs(a1) * zs(b1) + zs(a1) * xs(b1); q2 = xs(a2) * zs(b2) + zs(a2) * xs(b2)
            return -(q1 - 1) * (q2 - 1) + 2 * (q1 + q2) - 4
        fs = [farscore(o) for o in OUTS]
        far_c = sum(sc * x for sc, x in zip(fs, fc)); far_g = sum(sc * x for sc, x in zip(fs, fg))
        pred(p('2.16'), 'science score means: near/near 1/16 on both; far score equal on both; far score range [-357,251]',
             near_c == R(1, 16) and near_g == R(1, 16) and far_c == far_g and min(fs) == -357 and max(fs) == 251,
             'near c=%s g=%s; far c=%s g=%s; range [%s,%s]' % (near_c, near_g, far_c, far_g, min(fs), max(fs)))
        # item 3.1 near/far parity
        nf_c = (hist_int(JNF[1], Om_i) + hist_int(JNF[-1], Om_i)); nf_g = hist_int(JNFn, GG_i)
        par_c = sum(16 * int(sg) * R(int(x), 2 * den_c) for sg, x in zip(SIGN4, nf_c))
        par_g = sum(16 * int(sg) * R(int(x), den_g) for sg, x in zip(SIGN4, nf_g))
        fn_c = (hist_int(JFN[1], Om_i) + hist_int(JFN[-1], Om_i)); fn_g = hist_int(JFNn, GG_i)
        par_c2 = sum(16 * int(sg) * R(int(x), 2 * den_c) for sg, x in zip(SIGN4, fn_c))
        par_g2 = sum(16 * int(sg) * R(int(x), den_g) for sg, x in zip(SIGN4, fn_g))
        pred(p('3.1'), 'near/far parity 16ssss (A near, B far): -1/2 on counterfeit, 0 on graph',
             par_c == R(-1, 2) and par_g == 0, 'A near/B far: counterfeit %s graph %s ; A far/B near: counterfeit %s graph %s' % (par_c, par_g, par_c2, par_g2))
        # 3.7 passive-bound quantities on the counterfeit
        m_NN = near_c / 16
        raw_NZZ = sum(int(sg) * R(int(x), 2 * den_c) for sg, x in zip(SIGN4, nf_c)) * 4   # raw near flag (ss) at A times far ZZ score 4ss at B
        gmin = 2 * (SQ2 - 1)
        rhs_ok = sign_q2(sp.expand((4 * abs(raw_NZZ)) ** 2 * (SQ2 + 1) ** 2 / 4 - R(1, 256) ** 2)) > 0   # (4|m|/gmin)^2 > (1/256)^2, 1/gmin=(sqrt2+1)/2
        pred(p('3.7'), 'counterfeit: m_NN=1/256, m_NQ(Q=ZZ)=-1/8, and 4|m_NQ|/g_min > 1/256 (passive bound not violated)',
             m_NN == R(1, 256) and raw_NZZ == R(-1, 8) and rhs_ok, 'm_NN=%s m_N,ZZ=%s 4|m|/gmin=%s' % (m_NN, raw_NZZ, sp.N(4 * abs(raw_NZZ) / gmin, 8)))
    out.update({'Jn': Jn, 'GG_i': GG_i})
    return out

# ------------------------------------------------------------------ item 3 (exact parts)
def item3():
    P = (I4 - D + C) / 4
    Pmm = (I4 - XZ) * (I4 - ZX) / 4; Ppp = (I4 + XZ) * (I4 + ZX) / 4
    P1 = kron(P, I4); P2 = kron(I4, P)
    Delta = KOP - VOP
    A = 4 * (P1 + P2)
    pred('3.2', 'P=(I-D+C)/4 is the -- projector; Delta^2 = (4(P1+P2))^2; 4(P1+P2) PSD; [Delta, P_i]=0',
         P == Pmm and P * P == P and P.rank() == 1 and Delta * Delta == A * A and is_psd(A) and Delta * P1 == P1 * Delta and Delta * P2 == P2 * Delta)
    proj = {(a, b): (I4 + a * XZ) * (I4 + b * ZX) / 4 for a in (1, -1) for b in (1, -1)}
    ok = True; cells = {}
    for l1 in proj:
        for l2 in proj:
            Pi = kron(proj[l1], proj[l2])
            val = (Delta * Pi).trace()       # Pi rank one
            okc = (Delta * Pi == val * Pi)
            n = (l1 == (-1, -1)) + (l2 == (-1, -1))
            exp_ok = (val == 0) if n == 0 else (abs(val) == 4 if n == 1 else val == -8)
            ok = ok and okc and exp_ok; cells[str((l1, l2))] = str(val)
    pred('3.3', 'graph cells: defect 0 / modulus 4 / -8 with 0 / 1 / 2 copies in -- (16/16 cells)', ok, str(cells))
    pred('3.4', '4(P1+P2) - Delta and 4(P1+P2) + Delta are PSD', is_psd(A - Delta) and is_psd(A + Delta))
    pred('3.5', 'D = 2(P++ - P--)', D == 2 * (Ppp - Pmm))
    Bop = lambda rho: 2 * (2 - ev(rho, D1) - ev(rho, D2))
    opp = (kron(Ppp, Pmm) + kron(Pmm, Ppp)) / 2; mat = (kron(Ppp, Ppp) + kron(Pmm, Pmm)) / 2
    res = {}
    ok = True
    for nm, rho, want in (('opposite', opp, 4), ('matching', mat, -4)):
        kv = ev(rho, Delta); bb = Bop(rho)
        m1 = ptrace(rho, 0); m2 = ptrace(rho, 1)
        ppt = is_psd(ptrans(m1)) and is_psd(ptrans(m2))
        res[nm] = 'K-V=%s K=%s V=%s B=%s marginalsPPT=%s marg=(P++ + P--)/2:%s' % (kv, ev(rho, KOP), ev(rho, VOP), bb, ppt, m1 == (Ppp + Pmm) / 2)
        ok = ok and kv == want and bb == 4 and ppt
    pred('3.6', 'extremal sources: K-V=+4 (opposite) / -4 (matching), B=4, both marginals PPT', ok, str(res))

# ------------------------------------------------------------------ item 4
def item4():
    Pn = {'I': np.eye(2, dtype=complex), 'X': np.array([[0, 1], [1, 0]], dtype=complex),
          'Y': np.array([[0, -1j], [1j, 0]]), 'Z': np.array([[1, 0], [0, -1]], dtype=complex)}
    def nword(w):
        out = np.array([[1]], dtype=complex)
        for c in w: out = np.kron(out, Pn[c])
        return out
    real1 = [Pn['I'].real, Pn['X'].real, Pn['Z'].real, (Pn['X'] @ Pn['Z']).real]
    assert np.array_equal(Pn['X'] @ Pn['Z'], real1[3])
    gs = []
    for idx in itertools.product(range(4), repeat=4):
        g = np.array([[1.0]])
        for i in idx: g = np.kron(g, real1[i])
        gs.append(g)
    gs = np.stack(gs).astype(complex)                       # (256,16,16)
    gT = np.transpose(gs, (0, 2, 1))
    words = [''.join(w) for w in itertools.product('IXYZ', repeat=4)]
    W = {w: nword(w) for w in words}
    def chi_of(T):
        conj = gT @ W[T] @ gs                                # (256,16,16)
        plus = np.all(conj == W[T], axis=(1, 2)); minus = np.all(conj == -W[T], axis=(1, 2))
        return plus.astype(int) - minus.astype(int), int(np.sum(plus | minus))
    chis = {}; defined = 0
    for T in words:
        chis[T], n = chi_of(T); defined += n
    pred('4.5', 'g^T T g = +-T for every g and T (65536 pairs)', defined == 65536, '%d/65536' % defined)
    Ts = ['YYYY', 'IIII', 'XZXZ', 'ZXZX', 'XYZI', 'YIIY', 'ZZXX', 'IYYI']
    bad = 0; tot = 0
    for T in Ts:
        ch = chis[T].astype(complex)
        for Mw in words:
            lhs = np.einsum('g,gij->ij', ch, gT @ W[Mw] @ gs)      # 256 * average
            rhs = np.trace(W[Mw] @ W[T]) / 16 * W[T] * 256
            tot += 1
            if not np.array_equal(lhs, rhs): bad += 1
    pred('4.1', 'dense mask identity for 8 target words x 256 Pauli words M', bad == 0, 'failures %d/%d' % (bad, tot))
    Cm = np.stack([chis[T] for T in words])                  # (256 T, 256 g)
    gram = Cm @ Cm.T
    pred('4.2', 'character orthogonality for all 256x256 (T,P): sum_g chi_T chi_P = 256 delta',
         np.array_equal(gram, 256 * np.eye(256, dtype=int)), 'off-diagonal nonzero %d, diagonal !=256: %d' % (int(np.sum(gram - np.diag(np.diag(gram)) != 0)), int(np.sum(np.diag(gram) != 256))))
    rng = np.random.default_rng(20261211)
    Araw = rng.integers(-3, 4, size=(16, 16)) + 1j * rng.integers(-3, 4, size=(16, 16))
    M = Araw + Araw.conj().T
    lhs = np.einsum('g,gij->ij', chis['YYYY'].astype(complex), gT @ M @ gs)
    rhs = np.trace(M @ W['YYYY']) / 16 * W['YYYY'] * 256
    pred('4.3', 'non-Pauli Hermitian Gaussian-integer M (seed 20261211), T=YYYY', np.array_equal(lhs, rhs * 1.0) and np.trace(M @ W['YYYY']) != 0,
         'tr(M YYYY)=%s' % np.trace(M @ W['YYYY']))
    common = [i for i, idx in enumerate(itertools.product(range(4), repeat=4)) if len(set(idx)) == 1]
    chc = [int(chis['YYYY'][i]) for i in common]
    avg4 = sum(gT[i] @ W['IIII'] @ gs[i] for i in common) / 4
    avg256 = np.einsum('g,gij->ij', chis['YYYY'].astype(complex), gT @ W['IIII'] @ gs) / 256
    # with a common frame the YYYY-weighted average keeps every word that commutes-evenly, e.g. IIII and ZZZZ
    keep = [w for w in words if np.array_equal(sum(chis['YYYY'][i] * (gT[i] @ W[w] @ gs[i]) for i in common) / 4, W[w])]
    pred('4.4', 'common frame h^(x)4: chi_YYYY=+1 for 4/4; 4-term average keeps IIII; 256-term average kills IIII',
         chc == [1, 1, 1, 1] and np.array_equal(avg4, W['IIII']) and np.array_equal(avg256, 0 * W['IIII']),
         'chi=%s; words passed unchanged by the common-frame average: %d/256' % (chc, len(keep)))
    return gs.real.astype(np.int64), chis['YYYY']

# ------------------------------------------------------------------ item 5
def item5(gs_int, chiY, Jn, GG_i, tag=''):
    """order of gs: station order tensor factors (masks are per coin, all 256, so order is immaterial)."""
    n_plus = int(np.sum(chiY == 1))
    pred(tag + '5.1', 'masks with chi_YYYY=+1: 128 of 256', n_plus == 128, '%d/256' % n_plus)
    den = 192 * 64 * 256
    H = np.zeros((256, 256), dtype=np.int64)
    for i in range(256):
        rg = gs_int[i] @ GG_i @ gs_int[i].T
        H[i] = np.einsum('oij,ji->o', Jn, rg)
    assert np.all(H.sum(axis=1) == den)
    sg = np.array([int(x) for x in SIGN4], dtype=np.int64)
    m = R(int(np.sum(chiY[:, None] * H * sg[None, :])), den * 256)
    pred(tag + '5.2', 'signed mean of sign product times chi_YYYY has modulus 1/256', abs(m) == R(1, 256), 'm=%s' % m)
    plus = H[chiY == 1].sum(axis=0); minus = H[chiY == -1].sum(axis=0)
    tv = R(int(np.sum(np.abs(plus - minus))), den * 128) / 2
    pred(tag + '5.3', 'total variation between chi=+ and chi=- outcome laws = 1/256', tv == R(1, 256), 'TV=%s' % tv)
    YYYYi = to_int(word('YYYY'), 1)
    trE = np.einsum('oij,ji->o', Jn, YYYYi)          # tr(E_o YYYY) * 192*64
    Kval = R(1, 16)
    ok = all(R(int(plus[o] - minus[o]), den * 128) / 2 == Kval * R(int(trE[o]), 192 * 64) / 16 for o in range(256))
    sumabs = R(int(np.sum(np.abs(trE))), 192 * 64)
    pred(tag + '5.4', 'half-difference at each outcome = K tr(E_o YYYY)/16 (256/256); sum_o |tr(E_o YYYY)| reported',
         ok, 'sum_o|tr(E_o YYYY)| = %s (bound 16); nonzero in %d/256 outcomes' % (sumabs, int(np.sum(trE != 0))))

# ------------------------------------------------------------------ item 6
def item6(Om):
    U = word('XZXZ'); J = word('ZXZX'); Y4 = word('YYYY')
    pred('6.1', 'U and J commute', U * J == J * U)
    pred('6.2', 'U J = + YYYY and J U = + YYYY', U * J == Y4 and J * U == Y4, 'UJ==-YYYY: %s' % (U * J == -Y4))
    Q = (I16 - U) * (I16 - J)
    pred('6.3', '(I-U)(I-J) Hermitian and = 4 x projector', Q == Q.H and (Q / 4) * (Q / 4) == Q / 4, 'rank %d' % (Q / 4).rank())
    pred('6.4', 'YYYY - U - J + I == (I-U)(I-J)', Y4 - U - J + I16 == Q)
    psi = sp.Matrix([1, 1, -1, 1]) / 2; ref = kron(psi * psi.T, psi * psi.T)      # station order: pair at A, pair at B
    tau = (sp.Matrix([[1, 0], [0, 0]]) + sp.Matrix([[1, 1], [1, 1]]) / 2) / 2
    states = {'G(x)G station order': to_station(kron(G, G)), 'Omega station order': to_station(Om), 'four-Y reference': ref,
              'tau^4': kron(tau, tau, tau, tau), 'maximally mixed': I16 / 16, '|0000>': kron(*[sp.Matrix([[1, 0], [0, 0]])] * 4)}
    rep = {}; ok = True
    for nm, rho in states.items():
        y = ev(rho, Y4); u = ev(rho, U); j = ev(rho, J)
        rep[nm] = 'YYYY=%s U=%s J=%s slack=%s' % (y, u, j, y - u - j + 1); ok = ok and (y - u - j + 1 >= 0)
    pred('6.5', '<YYYY> >= <U>+<J>-1 on 6 states', ok, str(rep))
    return rep

# ------------------------------------------------------------------ extras
def extras(Om):
    e = sp.symbols('e', positive=True)
    sol = sp.solve(sp.Eq(R(1, 256) - e, e + 4 * e), e)
    pred('X.1', 'resolution threshold e = 1/1536 from 1/256 - e = e + 2(2-2(1-e))', sol == [R(1, 1536)], str(sol))
    p = sp.symbols('p')
    rho = (1 - p) * kron(G, G) + p * I16 / 16
    d1 = sp.expand(ev(rho, D1)); V = sp.expand(ev(rho, VOP)); K = sp.expand(ev(rho, KOP))
    Bp = sp.expand(2 * (2 - 2 * d1))
    t1 = sp.solve(sp.Eq(K / 16, V + Bp), p); t2 = sp.solve(sp.Eq(K, V + Bp), p)
    pred('X.2', 'noise family: d=1-p, V=p, K=(1-p)/16; thresholds 1/1281 and 1/81',
         sp.expand(d1 - (1 - p)) == 0 and sp.expand(V - p) == 0 and sp.expand(K - (1 - p) / 16) == 0 and t1 == [R(1, 1281)] and t2 == [R(1, 81)], 'd=%s V=%s K=%s thresholds %s %s' % (d1, V, K, t1, t2))
    ok = True; rep = {}
    for t in (1, -1):
        st = kron(F, F) * (I16 + t * kron(C, C) / 16)
        k = ev(st, KOP); v = ev(st, VOP)
        okt = is_psd(st) and st.trace() == 1 and ptrace(st, 0) == F and ptrace(st, 1) == F and k == R(t, 16) and v == R(t, 16)
        rep[t] = 'K=%s V=%s d1=%s psd=%s' % (k, v, ev(st, D1), is_psd(st)); ok = ok and okt
    pred('X.3', 'shared-label sources F(x)F[I+tCC/16]: PSD, marginals F, K=V=t/16 (t=+-1)', ok, str(rep))
    # X.4 return matrix from the walk: 2 ticks, sign (-1)^b on the negative arm after the first split, herald at origin
    Hs = (X + Z) / SQ2
    def Rwalk(b):
        Mx = sp.zeros(2, 2)
        for cin in range(2):
            st = {(0, cin): sp.Integer(1)}
            for tick in range(2):
                new = {}
                for (q, a), amp in st.items():
                    for bb in range(2):
                        q2 = q + (1 if bb == 0 else -1)
                        am = amp * Hs[bb, a]
                        if tick == 0 and q2 == -1: am = am * (-1) ** b
                        new[(q2, bb)] = new.get((q2, bb), 0) + am
                st = new
            for fin in range(2):
                Mx[fin, cin] = st.get((0, fin), 0)
        return sp.simplify(Mx)
    okR = all(sp.simplify(Rwalk(b) - X * Z ** b * Hs / SQ2) == sp.zeros(2, 2) for b in (0, 1))
    prods = {}
    targets = {'I': I2, 'X': X, 'Z': Z, 'XZ': X * Z}; found = set()
    for b in (0, 1):
        for b2 in (0, 1):
            Pm = sp.simplify(Rwalk(b) * Rwalk(b2))
            for nm, Tm in targets.items():
                for s in (1, -1):
                    if sp.simplify(Pm - s * Tm / 2) == sp.zeros(2, 2):
                        prods['second b=%d, first b=%d' % (b, b2)] = '%s%s/2' % ('+' if s > 0 else '-', nm); found.add(nm)
    acc = all(sp.simplify((Rwalk(b) * Rwalk(b2)).H * (Rwalk(b) * Rwalk(b2)) - I2 / 4) == sp.zeros(2, 2) for b in (0, 1) for b2 in (0, 1))
    pred('X.4', 'walk return matrix = X Z^b H/sqrt2; two returns give {I,X,Z,XZ}/2 up to sign; accepted probability 1/4 state-independent',
         okR and found == {'I', 'X', 'Z', 'XZ'} and acc, str(prods))
    # X.5 four-Y reference pair: two walkers at 0 and 2, both rail R ("positive rails"), two signed-contact ticks, both back at origin
    def pair(c1, c2, d):
        st = {(0, c1, d, c2): sp.Integer(1)}
        for _ in range(2):
            new = {}
            for (p1, a1, p2, a2), amp in st.items():
                for b1 in range(2):
                    for b2 in range(2):
                        q1 = p1 + (1 if b1 == 0 else -1); q2 = p2 + (1 if b2 == 0 else -1)
                        am = amp * HM[b1][a1] * HM[b2][a2] * R(1, 2)
                        if q1 == q2: am = -am
                        new[(q1, b1, q2, b2)] = new.get((q1, b1, q2, b2), 0) + am
            st = new
        return sp.Matrix([st.get((0, f1, d, f2), 0) for f1 in range(2) for f2 in range(2)])
    rep = {}
    for (c1, c2, d) in [(0, 0, 2), (0, 0, -2), (1, 1, 2), (0, 1, 2), (1, 0, 2)]:
        v = pair(c1, c2, d); n2 = (v.T * v)[0]
        yy = sp.simplify((v.T * YY * v)[0] / n2) if n2 != 0 else None
        rep['rails (%s,%s) d=%d' % ('RL'[c1], 'RL'[c2], d)] = 'vec=%s prob=%s YY=%s' % (list(v), n2, yy)
    v = pair(0, 0, 2)
    pred('X.5', 'four-Y reference (rails R,R at 0 and +2): return vector (1,1,-1,1)/4, probability 1/4, YY=-1',
         list(v) == [R(1, 4), R(1, 4), R(-1, 4), R(1, 4)] and (v.T * v)[0] == R(1, 4) and sp.simplify((v.T * YY * v)[0] * 4) == -1, str(rep))
    # X.6 finite ceiling
    eta = R(1, 10 ** 7); eps = R(1, 10 ** 5); g0 = R(17, 40); r = 768 * eta
    b = sp.expand((2 + SQ2) ** 4 * eps); rad2 = 18 * (r / g0) ** 2          # ceiling = b + sqrt(rad2)
    # ceiling < 22/10000  <=>  sqrt(rad2) < 22/10000 - b, both sides positive
    rhs = R(22, 10000) - b
    ok = sign_q2(rhs) > 0 and sign_q2(sp.expand(rhs ** 2 - rad2)) > 0
    pred('X.6', 'finite ceiling b + sqrt(18)(r/g0) < 0.0022 at eta=1e-7, eps=1e-5 (exact in Q(sqrt2))', ok, 'ceiling ~ %s' % sp.N(b + sp.sqrt(rad2), 10))
    tau = (sp.Matrix([[1, 0], [0, 0]]) + sp.Matrix([[1, 1], [1, 1]]) / 2) / 2
    wd = ['XZXZ', 'XZZX', 'ZXXZ', 'ZXZX']
    okw = sum((word(w) for w in wd), sp.zeros(16, 16)) == D1 * D2
    resp = [ev(kron(tau, tau, tau, tau), word(w)) for w in wd + ['XZII', 'ZXII', 'IIXZ', 'IIZX']]
    pred('X.7', 'tau: <X>=<Z>=1/2; D1D2 = 4 weight-four words in I,X,Z; responses 2^-w on the 8 words',
         (tau * X).trace() == R(1, 2) and (tau * Z).trace() == R(1, 2) and okw and resp == [R(1, 16)] * 4 + [R(1, 4)] * 4, str(resp))

def main():
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    outp = sys.argv[1]
    if os.path.exists(outp):
        print('refusing to overwrite', outp); sys.exit(3)
    Om = item1()
    o = item2(Om, 2, '')
    for amps in ((R(1, 2), 2), (12 - 8 * SQ2, 4), (R(7, 10), 3)):
        item2(Om, 2, 'amps%s:' % (str(amps).replace(' ', ''),), amps=amps, full=False)
    item2(Om, -2, 'CONV(d=-2):', full=False)
    item3()
    gs_int, chiY = item4()
    item5(gs_int, chiY, o['Jn'], o['GG_i'])
    item6(Om)
    extras(Om)
    nfail = sum(1 for r in RESULTS if not r['pass'])
    summary = {'program': 'own_check.py', 'argv': sys.argv, 'predicates': len(RESULTS), 'failed': nfail,
               'failed_ids': [r['id'] for r in RESULTS if not r['pass']], 'results': RESULTS,
               'program_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest()}
    with open(outp, 'x') as f:
        json.dump(summary, f, indent=1, default=str)
    print('predicates %d, failed %d: %s' % (len(RESULTS), nfail, summary['failed_ids']))
    sys.exit(1 if nfail else 0)

if __name__ == '__main__':
    main()
