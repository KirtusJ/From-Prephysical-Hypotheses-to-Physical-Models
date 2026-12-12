# Text given to the micro-reviewer (construction and argument only)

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


## The argument for every k (written by the director after the runs; read by no one else yet)

The gain rule makes each phase an unnormalized Hadamard on its qubit: the arc from old value o to new value z has gain (−1)^{oz}. Take the start (0, s) with S = s_S, copies r_1..r_k and A = a. Write x for the value S takes after phase 0. Every walk is then fixed by four things:

- x;
- the value y that A takes in phase 1;
- the values z_i that the copies i ∈ E take in their phases;
- the value x′ that S takes in the last phase.

After phase 1 the copies hold r_i ⊕ x. The walk's amplitude is

  (−1)^{x s_S} · (−1)^{y a} · Π_{i∈E} (−1)^{z_i (r_i ⊕ x)} · (−1)^{x x′},

and its end vertex is (x′, copies, y), where an untouched copy j holds r_j ⊕ x and an acted-on copy i holds z_i.

- **Some copy untouched (u ≥ 1).** The end vertex fixes x (x = R_j ⊕ r_j for any untouched j). Each reachable end vertex therefore has exactly one walk, with amplitude ±1. Under the square and under the count alike, the end law is uniform on the reachable set. That set is: every x′, y and z_E, together with untouched copies that all hold r_j ⊕ x for one common x. Because x′ is free and unconstrained, S is uniform given all copies (F2), for every k. The reachable set is the set of F6.
- **Every copy acted on (u = 0).** Both values of x reach each end vertex. The amplitude is (−1)^{y a + Σ z_i r_i} · Σ_x (−1)^{x (s_S ⊕ x′ ⊕ z_1 ⊕ … ⊕ z_k)}. That is ±2 when x′ ⊕ z_1 ⊕ … ⊕ z_k = s_S and 0 otherwise. So under the square, S ⊕ R1 ⊕ … ⊕ Rk = s_S with probability 1, whatever the copies' start bits (F3, and the observed f = s_S for all 120 starts). Under the count both walks add, so the end law is uniform on all 2^(k+2) end vertices (F6 with no constraint).
- **F5′ follows.** An extra untouched copy puts the carrier in the case u ≥ 1. With E proper, the law of (S, R1..Rk) was already uniform on its reachable set and stays so: total variation 0. With E full, the law moves from uniform on half the strings (parity fixed) to uniform on all of them: total variation 1/2.

The argument uses nothing about k beyond these sums, so it covers every k ≥ 1. The structural claim (the 2^max(u−1,0) closed components) is not covered by it and stays computed for k ≤ 4. ~~Its algebra could go to Lean; it has not.~~ Lean (`lean/HadamardSums.lean`, Lean 4.12.0 with Mathlib v4.12.0, exit 0, axioms propext, Classical.choice, Quot.sound only). It proves two statements. `hadamard_sum`: for every natural c, Σ_{x<2} (−1)^(x·c) = 2 if c is even and 0 otherwise. `single_term`: |(−1)^n| = 1. How they correspond: c is the integer s_S + x′ + z_1 + … + z_k, whose parity is the XOR in the text. The step that collects the exponents into x·c is exponent arithmetic done by hand and is not in Lean. Neither is the bookkeeping of which walks reach which end vertex.

