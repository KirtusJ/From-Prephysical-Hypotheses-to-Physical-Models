# Statement given to the challenger (text only; no programs, no results of the director)

A carrier is a finite digraph in which every vertex has two out-arcs, each arc carrying a gain +1 or -1, with the
columns of the gain matrix A (A[w][v] = gain of arc v->w) pairwise orthogonal, so A^T A = 2 I. A walk of T steps
from a start vertex has amplitude = product of its gains. The end law after T steps is, under the SQUARE,
w(v) = (sum of amplitudes of walks ending at v)^2 / 2^T and, under the COUNT, w(v) = (number of walks ending at v) / 2^T.

Carrier C(k, E): qubits S, R1..Rk, A (n = k + 2 bits); E a subset of {1..k}. A vertex is (phase, bits). The phases are
  phase 0: H_S;  phase 1: H_A then CNOT S->Ri for every i;  then one phase H_Ri for each i in E, increasing i;  last: H_S.
"Phase with H on qubit q, then CNOTs" means: from (p, b) there are two arcs, to (p+1 mod period, b') where b' sets
b_q := 0 or 1 and then applies the CNOTs; the gain is -1 exactly when the old b_q and the new value are both 1.
The read is the end vertex after one period (3 + |E| steps), from a sharp start (0, s).

Claims, for k = 1..4 and every E and every sharp start s:
 F2  square, E a proper subset of {1..k}: P(S = 0 | R1..Rk) = 1/2 for every reading of positive weight.
 F3  square, E = {1..k}: S XOR R1 XOR ... XOR Rk equals s_S (the start bit of S) with probability 1.
 F5' adding one extra copy R_{k+1} (CNOT S->R_{k+1} in phase 1, never acted on, any start bit) changes the square law
     of (S, R1..Rk) by total variation 0 when E is proper and by exactly 1/2 when E = {1..k}.
 F6  count: the end law is uniform on {b : b_i XOR b_j = s_i XOR s_j for every pair i, j of untouched copies}, zero
     elsewhere.
 Structure: every C(k, E) satisfies the carrier definition; it has exactly 2^max(u-1,0) strongly connected components,
     u = k - |E|, each closed.
 Reading: "under the square a record held in k copies is undone only by acting on all k; under the count the end law
     carries no trace of which copies were acted on beyond the support the digraph fixes".
