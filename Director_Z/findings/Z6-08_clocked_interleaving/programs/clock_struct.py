"""Z6-08, structure theorem for clocks with arbitrary complex arc weights.

Statement tested (proof in the README): let M0 not be a phase times a
Hermitian matrix (hypothesis H''; it includes M0 != 0). Then
   A*A = d I, d > 0   iff   T1* T2 = 0  and  d1 T1*T1 + d2 T2*T2 = d I.
For a finite clock the right side says: T' = sqrt(d1) T1 + sqrt(d2) T2 is
sqrt(d) times a unitary, and T_i = P_i T' / sqrt(d_i) with P1, P2
complementary orthogonal projections (a coin on the clock, then a
projective choice of the factor that advances).

Predicates, fixed before the run. Exact Gaussian-integer arithmetic.
 S0  hypothesis: for each of the three factor pairs used, M0 is tested not
     to be a phase times a Hermitian matrix. Test: M0 != 0 and there is no
     unit lam with M0* = lam M0; decided exactly by comparing M0* with
     (M0*[p]/M0[p]) M0 at a pivot p (nonzero entry of M0), entrywise by
     cross-multiplication. The two pairs of clock_indep.py and clock.py's
     (H2, H2) are used; (H2, H2) is EXPECTED TO FAIL S0 (M0 Hermitian) and
     is included as the control on which the equivalence must break.
 S1  for each pair passing S0 (d1 = d2), over all 390,625 two-state clocks
     with entries in {0, 1, -1, i, -i}: in class iff [T1*T2 = 0 and
     T1*T1 + T2*T2 = kappa I, kappa > 0]. Count of clocks in the class
     reported.
 S2  control: for (H2, H2) the equivalence fails for at least one clock.
 S3  for every in-class clock of S1: ranges of T1 and T2 are orthogonal and
     their ranks add to 2 (reported: how many have rank pattern (1,1),
     (2,0), (0,2); how many have both ranges spanned by clock basis states).
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H2 = c([[1, 1], [1, -1]]); S4 = np.kron(H2, H2)
P = c(np.roll(np.eye(4), 1, axis=0)); Q = c(np.eye(4)[[1, 0, 2, 3]]); Dg = c(np.diag([1, 1j, 1, 1]))
pairs = {'PS4,QS4D': (P @ S4, Q @ S4 @ Dg), 'H2,phH2': (H2, c([[1, 1], [1j, -1j]])), 'H2,H2': (H2, H2)}
def hpp(A1, A2):
    M = np.kron(A1.conj().T, A2); n = len(M); M0 = n * M - np.trace(M) * np.eye(n)
    if not M0.any(): return False
    p = tuple(np.argwhere(M0 != 0)[0]); a = M0.conj().T[p]; b = M0[p]
    if a == 0: return True          # M0* has a zero where M0 has not: not proportional
    prop = np.array_equal(M0.conj().T * b, a * M0)      # M0* = (a/b) M0 ?
    return not (prop and abs(a) == abs(b))
def cls(A):
    G = A.conj().T @ A; d = G[0, 0]
    return bool(np.array_equal(G, d * np.eye(len(G))) and d.real > 0)
vals = (0, 1, -1, 1j, -1j); res = {}
clocks = [(c(np.array(b[:4]).reshape(2, 2)), c(np.array(b[4:]).reshape(2, 2))) for b in itertools.product(vals, repeat=8)]
for name, (A1, A2) in pairs.items():
    h = hpp(A1, A2); K1 = np.kron(A1, np.eye(len(A2))); K2 = np.kron(np.eye(len(A1)), A2)
    agree = 0; dis = 0; nin = 0; ranks = {}; diag = 0; orth = True
    for T1, T2 in clocks:
        a = cls(np.kron(K1, T1) + np.kron(K2, T2))
        S = T1.conj().T @ T1 + T2.conj().T @ T2
        p = (not (T1.conj().T @ T2).any()) and np.array_equal(S, S[0, 0] * np.eye(2)) and S[0, 0].real > 0
        if a == p: agree += 1
        else: dis += 1
        if a:
            nin += 1
            r = (int(np.linalg.matrix_rank(T1)), int(np.linalg.matrix_rank(T2))); ranks[str(r)] = ranks.get(str(r), 0) + 1
            orth &= not (T1.conj().T @ T2).any() if p else True
            rows1 = T1.any(axis=1); rows2 = T2.any(axis=1)
            if not (rows1 & rows2).any(): diag += 1
    res[name] = dict(Hpp=bool(h), agree=agree, disagree=dis, in_class=nin, ranks=ranks, ranges_on_basis_states=diag)
R['pairs'] = res
R['S0'] = bool(res['PS4,QS4D']['Hpp'] and res['H2,phH2']['Hpp'] and not res['H2,H2']['Hpp'])
R['S1'] = bool(all(res[k]['disagree'] == 0 for k in ('PS4,QS4D', 'H2,phH2')))
R['S2'] = bool(res['H2,H2']['disagree'] > 0)
R['S3'] = bool(all(set(res[k]['ranks']) <= {'(1, 1)', '(2, 0)', '(0, 2)'} for k in ('PS4,QS4D', 'H2,phH2')))
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=0))
