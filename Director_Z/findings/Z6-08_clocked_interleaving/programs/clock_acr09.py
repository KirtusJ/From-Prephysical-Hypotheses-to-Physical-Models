"""Replay of two constructions reported by GPTAuditor1 (ACR09, PR 322 comment
7621606832) against Z6-08, written from the comment's text. The comment is a
relayed report; this is this side's own check.

Predicates, fixed before the run (exact Gaussian-integer arithmetic):
 R1  A1 = A2 = H, T1 = X, T2 = Z: A*A = 4 I; both clock states branch; the
     pair fails (H'') (so Theorem 2 does not apply); independent given the
     clock state at every tick 1..12 from both clock starts and all four
     factor starts.
 R2  B = H (x) P3 (P3 a 3-cycle): B*B = 2 I, B^6 = 8 I. For M = B* (x) B:
     trace 0 and M0 is not a phase times a Hermitian matrix ((H'') holds;
     decided exactly as in clock_struct.py).
 R3  twelve-state clock (r, c), r in Z_6, c in {0,1}:
     T1 = S6 (x) (P0 H), T2 = I6 (x) (P1 H). Then T1*T2 = 0,
     T1*T1 + T2*T2 = 2 I, A*A = 4 I, and every clock state has one outgoing
     arc of each label.
 R4  independent given the clock state at every tick 1..24 (four times the
     period) from all 12 clock starts and factor start (0, 0), and from
     clock start (0,0) for all 36 factor starts.
 R5  this side's conjecture in the README ("no finite clock keeps
     independence for all time") is therefore false as worded if R2..R4
     pass and the period argument holds: recorded as the outcome.
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H = c([[1, 1], [1, -1]]); X = c([[0, 1], [1, 0]]); Z = c([[1, 0], [0, -1]])
def scal(G, d): return bool(np.array_equal(G, d * np.eye(len(G))))
def hpp(A1, A2):
    M = np.kron(A1.conj().T, A2); n = len(M); M0 = n * M - np.trace(M) * np.eye(n)
    if not M0.any(): return False
    p = tuple(np.argwhere(M0 != 0)[0]); a = M0.conj().T[p]; b = M0[p]
    if a == 0: return True
    return not (np.array_equal(M0.conj().T * b, a * M0) and abs(a) == abs(b))
def indep(A, n1, n2, m, start, N):
    v = np.zeros(n1 * n2 * m, dtype=complex); v[start] = 1
    for _ in range(N):
        v = A @ v; W = (v.real ** 2 + v.imag ** 2).reshape(n1, n2, m)
        for s in range(m):
            T = W[:, :, s]
            if not np.array_equal(np.einsum('ij,kl->ijkl', T, T), np.einsum('il,kj->ijkl', T, T)): return False
    return True
A = np.kron(np.kron(H, np.eye(2)), X) + np.kron(np.kron(np.eye(2), H), Z)
R['R1'] = bool(scal(A.conj().T @ A, 4) and not hpp(H, H) and all(X[:, s].any() and Z[:, s].any() for s in (0, 1))
               and all(indep(A, 2, 2, 2, (x1 * 2 + x2) * 2 + c0, 12) for x1 in (0, 1) for x2 in (0, 1) for c0 in (0, 1)))
P3 = c(np.roll(np.eye(3), 1, axis=0)); B = np.kron(H, P3)
R['R2'] = bool(scal(B.conj().T @ B, 2) and scal(np.linalg.matrix_power(B, 6), 8) and np.trace(np.kron(B.conj().T, B)) == 0 and hpp(B, B))
S6 = c(np.roll(np.eye(6), 1, axis=0)); P0 = c([[1, 0], [0, 0]]); P1 = c([[0, 0], [0, 1]])
T1 = np.kron(S6, P0 @ H); T2 = np.kron(np.eye(6), P1 @ H)
A = np.kron(np.kron(B, np.eye(6)), T1) + np.kron(np.kron(np.eye(6), B), T2)
R['R3'] = bool(not (T1.conj().T @ T2).any() and scal(T1.conj().T @ T1 + T2.conj().T @ T2, 2) and scal(A.conj().T @ A, 4)
               and all(np.count_nonzero(T1[:, s]) == 1 and np.count_nonzero(T2[:, s]) == 1 for s in range(12)))
r4 = all(indep(A, 6, 6, 12, s, 24) for s in range(12)) and all(indep(A, 6, 6, 12, (x1 * 6 + x2) * 12, 24) for x1 in range(6) for x2 in range(6))
R['R4'] = bool(r4); R['R5_conjecture_false_as_worded'] = bool(R['R2'] and R['R3'] and R['R4'])
json.dump(R, fh, indent=1); fh.close(); print(R)
