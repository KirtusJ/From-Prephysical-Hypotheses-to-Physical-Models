"""Z6-08 self-challenge: does the theorem survive gains on the clock's arcs?
The README does not claim it. Stated before the run:

 G1  Counterexample to Corollaries 1 to 3 with gains: two clock states,
     T1 = [[1,1],[0,0]], T2 = [[0,0],[1,-1]] (factor 1 always moves the
     clock to state 0; factor 2 to state 1, with a sign from state 1).
     For every ordered pair of listed factors with d1 = d2 (count reported),
     whatever its kind, the joint step is in the class with d = 2 d1,
     although each clock state has two incoming arcs per label... (two
     incoming arcs in total per state) and the clock is finite and branches.
 G2  For pairs with d1 != d2 the same clock is not in the class.
 G3  With that clock, A1 = A2 = [[1,1],[1,-1]], sharp start at clock state 0,
     n = 2..6: reported, not predicted: whether the end law over (x1, x2)
     given the clock state is a product of two distributions (rank one as a
     2x2 table, tested exactly by its determinant), and the total weight
     (2 d1)^n (this last is a predicate: norm preservation).
 G4  Exhaustive, two clock states, entries of T1, T2 in {0, 1, -1}
     (3^8 = 6561 clocks), pair (H2, H2), which satisfies (H): report how
     many clocks are in the class, and how many of those have a state with
     two or more incoming arcs. Predicate: at least one does (so Corollary 1
     is false for signed clocks), and X = T1^T T2 = 0 for all of them
     (the first half of the theorem survives for real gains, by the same
     case split with x, y real: x M0 + y M0* = 0 forces M0* = +-M0 or
     M0 = 0; H2 (x) H2 is Hermitian, so THIS HALF IS EXPECTED TO FAIL for
     this pair if a clock with X = -X^T != 0 exists; reported either way).
"""
import sys, json, itertools
import numpy as np
out = sys.argv[1]; fh = open(out, 'x'); R = {}
c = lambda M: np.array(M, dtype=complex)
H2 = c([[1, 1], [1, -1]]); S4 = np.kron(H2, H2)
F = {'one': c([[1]]), 'i': c([[1j]]), 'H2': H2, 'iH2': 1j * H2, 'Hi': c([[1, 1j], [1j, 1]]),
     'rot': c([[1, -1], [1, 1]]), 'swap': c([[0, 1], [1, 0]]), 'cyc3': c([[0, 0, 1], [1, 0, 0], [0, 1, 0]]),
     'S4': S4, 'phH2': c([[1, 1], [1j, -1j]])}
deg = lambda A: (A.conj().T @ A)[0, 0].real
def step(A1, A2, T1, T2):
    return np.kron(np.kron(A1, np.eye(len(A2))), T1) + np.kron(np.kron(np.eye(len(A1)), A2), T2)
def in_class(A):
    G = A.conj().T @ A; d = G[0, 0]
    return bool(np.array_equal(G, d * np.eye(len(G))) and d.real > 0), d.real
T1 = c([[1, 1], [0, 0]]); T2 = c([[0, 0], [1, -1]])
g1 = True; g2 = True; ne = nd = 0
for a in F:
    for b in F:
        ok, d = in_class(step(F[a], F[b], T1, T2))
        if deg(F[a]) == deg(F[b]): ne += 1; g1 &= ok and d == 2 * deg(F[a])
        else: nd += 1; g2 &= not ok
R['G1'] = bool(g1); R['G1_pairs'] = ne; R['G2'] = bool(g2); R['G2_pairs'] = nd
A = step(H2, H2, T1, T2); v = np.zeros(8, dtype=complex); v[0] = 1   # index = (x1*2 + x2)*2 + clock
rows = []; g3 = True
for n in range(1, 7):
    v = A @ v; w = (abs(v) ** 2).real.reshape(2, 2, 2); g3 &= (w.sum() == 4 ** n)
    if n >= 2:
        rows.append([n] + [[w[:, :, k].tolist(), float(np.linalg.det(w[:, :, k]))] for k in (0, 1)])
R['G3_norm'] = bool(g3); R['G3_rows'] = rows
R['G3_all_product'] = bool(all(r[1][1] == 0 and r[2][1] == 0 for r in rows))
tot = ins = multi = xnz = 0; ex = None
for bits in itertools.product((0, 1, -1), repeat=8):
    U1 = c(np.array(bits[:4]).reshape(2, 2)); U2 = c(np.array(bits[4:]).reshape(2, 2)); tot += 1
    ok, d = in_class(step(H2, H2, U1, U2))
    if ok:
        ins += 1
        indeg = (abs(U1) + abs(U2)).sum(axis=1).real
        if (indeg >= 2).any():
            multi += 1
        if (U1.T @ U2).any():
            xnz += 1
            if ex is None: ex = [U1.real.tolist(), U2.real.tolist()]
R['G4'] = dict(clocks=tot, in_class=ins, with_two_arcs_in=multi, with_X_nonzero=xnz, example_X_nonzero=ex)
R['G4_pred'] = bool(multi > 0)
json.dump(R, fh, indent=1); fh.close(); print(json.dumps({k: R[k] for k in R if k != 'G3_rows'})); 
for r in rows: print(r)
