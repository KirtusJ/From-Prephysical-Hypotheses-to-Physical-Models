"""Z6-08, the point left open: is there a finite clock in the class that
branches and leaves the two factors independent given the clock state?

Exhaustive over all two-state clocks with arc gains in {0, 1, -1, i, -i}
(5^8 = 390,625 pairs T1, T2). Factors, chosen 4x4 so that their powers do
not repeat with period 2 (period reported): A1 = P S4, A2 = Q S4 D with S4
the Sylvester matrix, P the 4-cycle, Q a transposition, D = diag(1, i, 1, 1).
Both have d = 4 (tested).

Definitions used by the program.
 in class:   A*A = d I, d > 0.
 branches:   some clock state reachable from state 0 or 1 has an outgoing
             arc of each label (nonzero entries in its column of T1 and T2).
 independent to depth N from a sharp start (x1 = x2 = 0, clock c0): for
             every n <= N and every clock state c, the 4x4 integer table
             W[x1, x2] = |amplitude(x1, x2, c)|^2 has all 2x2 minors zero.
             N = 6; both c0 tried; "independent" needs both.
 Exact: amplitudes are Gaussian integers below 2^53 in floats.

Predicates, fixed before the run:
 I0  both factors are in the class with d = 4; the least p <= 64 with
     A^p proportional to I is reported for each (None if none).
 I1  control: the gain-free fixed alternating schedule (T1 = [[0,0],[1,0]],
     T2 = [[0,1],[0,0]]) is in the class, does not branch, is independent.
 I2  control: the last-mover clock of clock_gain.py is in the class,
     branches, and is NOT independent.
 Reported, no prediction: the number of clocks in the class; of those the
 number that branch; of those the number independent to depth 6; and up to
 five examples of the last kind.
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H2 = c([[1, 1], [1, -1]]); S4 = np.kron(H2, H2)
P = c(np.roll(np.eye(4), 1, axis=0)); Q = c(np.eye(4)[[1, 0, 2, 3]]); Dg = c(np.diag([1, 1j, 1, 1]))
A1 = P @ S4; A2 = Q @ S4 @ Dg; I4 = np.eye(4)
def cls(A):
    G = A.conj().T @ A; d = G[0, 0]
    return bool(np.array_equal(G, d * np.eye(len(G))) and d.real > 0)
def period(A):
    B = np.eye(len(A), dtype=complex)
    for p in range(1, 65):
        B = B @ A
        if np.array_equal(B, B[0, 0] * np.eye(len(A))) and B[0, 0] != 0: return p
    return None
R['I0'] = bool(cls(A1) and cls(A2) and (A1.conj().T @ A1)[0, 0] == 4 and (A2.conj().T @ A2)[0, 0] == 4)
R['periods'] = [period(A1), period(A2)]
K1 = np.kron(A1, I4); K2 = np.kron(I4, A2)
def step(T1, T2): return np.kron(K1, T1) + np.kron(K2, T2)
def branches(T1, T2):
    reach = {0, 1}   # both starts are tried, so both states count
    return any(T1[:, s].any() and T2[:, s].any() for s in reach)
def independent(A, N=6):
    for c0 in (0, 1):
        v = np.zeros(32, dtype=complex); v[c0] = 1
        for n in range(1, N + 1):
            v = A @ v
            W = (v.real ** 2 + v.imag ** 2).reshape(4, 4, 2)
            for k in (0, 1):
                T = W[:, :, k]
                # rank <= 1 iff T[i,j]T[k,l] == T[i,l]T[k,j] for all
                if not np.array_equal(np.einsum('ij,kl->ijkl', T, T), np.einsum('il,kj->ijkl', T, T)): return False
    return True
def classify(T1, T2):
    A = step(T1, T2)
    if not cls(A): return (False, None, None)
    b = branches(T1, T2); return (True, b, independent(A))
R['I1'] = classify(c([[0, 0], [1, 0]]), c([[0, 1], [0, 0]])) == (True, False, True)
R['I2'] = classify(c([[1, 1], [0, 0]]), c([[0, 0], [1, -1]])) == (True, True, False)
vals = (0, 1, -1, 1j, -1j); nin = nbr = nind = nfixed_ind = 0; ex = []
# cheap necessary filter first: clock-only Gram must make A*A diagonal on the clock part is not assumed; test fully
for bits in itertools.product(vals, repeat=8):
    T1 = c(np.array(bits[:4]).reshape(2, 2)); T2 = c(np.array(bits[4:]).reshape(2, 2))
    A = step(T1, T2)
    if not cls(A): continue
    nin += 1
    if branches(T1, T2):
        nbr += 1
        if independent(A):
            nind += 1
            if len(ex) < 5: ex.append([[[str(z) for z in r] for r in T1.tolist()], [[str(z) for z in r] for r in T2.tolist()]])
    else:
        nfixed_ind += independent(A)
R['clocks'] = 5 ** 8; R['in_class'] = nin; R['branching'] = nbr; R['branching_independent'] = nind
R['nonbranching_independent'] = nfixed_ind; R['examples'] = ex
json.dump(R, fh, indent=1); fh.close(); print(json.dumps(R, indent=0))
