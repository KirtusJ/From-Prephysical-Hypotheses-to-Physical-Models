# A finite homogeneous carrier for the complete ideal independent-source network

## Statement and credit

Within Z5's stipulated square rule, there is an explicitly defined finite gain carrier with a single time-homogeneous step, equal in-degree and out-degree **16**, and gains among the **eighth roots of unity**, whose sharp-start six-tick end read gives the complete ideal distribution of Renou et al., Appendix E, for all eighteen setting pairs. Its network functional is exactly **6√2**. The two Bell sources are prepared independently inside the carrier before any operation couples their Bob halves. No source, Bob outcome, padding outcome or clock outcome is postselected.

G6 supplied the H/S/T/CNOT gate route and private-Hadamard padding proposal at commit `285e12927eb9f2381c4f621a842a9227e474812d`; Z6's pinned G4 examination at `18400a70b5c2f58aa58d236be4c0bb00deb5e8ef` identified writing the network on one homogeneous carrier as the outstanding construction. This artifact supplies that explicit carrier, its local clock schedule and its complete exact output table. It does not claim the gate synthesis, the clock-block lemma or the ideal network distribution is new to mathematics.

The statement is about a chosen mathematical construction. Source independence, setting independence, the square rule and the tensor interpretation of the network are identified premises, not conclusions about a laboratory or the world's composition law.

## 1. Vertex set and one fixed step

Write ζ = exp(iπ/4). Label the data qubits in order A, B1, B2, C, and give each data qubit j its own private padding qubit e_j and local clock q_j ∈ Z/7Z. Include conserved setting labels x ∈ {1,2,3} and z ∈ {1,…,6}. These labels are initialized externally, sharply, for a run. They are part of the input, not dynamically chosen outcomes.

A full vertex is

\[
v=(x,z,q_A,q_{B1},q_{B2},q_C,d_A,d_{B1},d_{B2},d_C,e_A,e_{B1},e_{B2},e_C).
\]

There are **18·7⁴·2⁸ = 11,063,808 vertices**. A fixed-setting invariant sector has **7⁴·2⁸ = 614,656 vertices**. These dimensions are not claimed minimal, and the carrier is not required to be connected. The formulas below define every vertex and arc, including clock tuples that the chosen start never reaches; a dense matrix is unnecessary.

Let H be the normalized Hadamard and P_r = diag(1,ζʳ). Use one of these two normalized local operators on `(data j,padding j)`:

\[
L(H)=H\otimes I_2,\qquad L(r)=P_r\otimes H,\quad r\in\mathbb Z/8\mathbb Z.
\]

Thus a real data-Hadamard uses the padding qubit as a spectator. Every phase gate or data identity instead applies a Hadamard to that qubit's private padding register. Each local operator has exactly two nonzero entries per row and column, each of magnitude 1/√2 with an eighth-root phase.

The data instruction g_j(q_j;x,z) is defined below. Set

\[
B_{x,z,q}=P_q\left(\bigotimes_{j=A,B1,B2,C}L(g_j(q_j;x,z))\right),
\]

where P_q acts on data only and is the following ordered product of permutations:

\[
P_q=\operatorname{CNOT}_{B1\to B2}^{[q_{B1}=2]}
\operatorname{CNOT}_{B2\to C}^{[q_{B2}=1]}
\operatorname{CNOT}_{A\to B1}^{[q_A=1]}.
\]

The rightmost factor acts first. This order also specifies the off-schedule cases in which more than one flag is active. Tensor factors can be interleaved as `(d_A,e_A,…,d_C,e_C)` or permuted to the displayed vertex order; the fixed relabeling has no effect on the argument.

Finally define one normalized operator

\[
U\bigl(|x,z,q\rangle\otimes|\psi\rangle\bigr)
=|x,z,q+(1,1,1,1)\rangle\otimes B_{x,z,q}|\psi\rangle,
\]

with clock addition modulo seven, and define the gain matrix **A=4U**. The settings never change. This is one fixed operator for all eighteen settings; changing a setting means choosing another declared sharp initial vertex. No external gate is switched between ticks.

### General membership proof

For every allowed local instruction, `L†L=I₄`. Each tensor block is therefore unitary, has exactly 2⁴=16 nonzero entries in each row and column, and each nonzero entry is ζʳ/4. Left multiplication by the data permutation P_q preserves these properties. The clock map is a bijection. Consequently different clock input blocks have disjoint output clock blocks, while within each block orthogonality is that of B. It follows that **U†U=I**, **A†A=16I**, and every row and column of A has exactly sixteen unit-modulus eighth-root entries.

This proof covers **every** setting and **every** clock tuple. It does not infer a global matrix identity from the orbit checks. In particular, adding the padding is necessary: without it a clock block containing an identity or phase gate has a different degree from a block containing a data Hadamard.

An explicit arc generator is `edges(vertex)` in `check_network_carrier.py`. The sixteen branch labels select the output bit of each local Hadamard. The gain exponent is the sum modulo eight of the four local Hadamard signs and phase exponents. The three conditional CNOT permutations and deterministic clock increment then give the destination. The sixteen endpoints are distinct because the local outputs are distinct and P_q is bijective.

## 2. Gate instructions and finite schedule

All words below are in **chronological order**. An empty word means the data identity; the private padding still receives H on those ticks.

For Alice, the x=1,2,3 observables are Z, X and Y. Start their respective read words at local clock value 2:

| x | Observable | Chronological word |
|---|---|---|
| 1 | Z | empty |
| 2 | X | H |
| 3 | Y | P₆, H |

For Charlie, start the following word at local clock value 2:

| z | Observable | Chronological word |
|---|---|---|
| 1 | (Z+X)/√2 | P₆, H, P₇, H |
| 2 | (Z−X)/√2 | P₂, H, P₇, H |
| 3 | (Z+Y)/√2 | P₄, H, P₇, H |
| 4 | (Z−Y)/√2 | H, P₇, H |
| 5 | (X+Y)/√2 | P₇, H |
| 6 | (X−Y)/√2 | P₁, H |

Here P₂=S, P₆=S†, P₁=T, P₇=T† and P₄=Z. If W is the matrix product of a chronological word, exact multiplication gives W†ZW equal to the listed observable. Thus each word followed by the same computational end read implements the required local measurement. This includes the sign of Y, which matters for the functional.

The remaining data instructions are:

- At q_A=0 and q_B2=0, apply H to the corresponding data qubit.
- At q_B1=3, apply H to Bob's B1 data qubit.
- At all other local clock values not covered by a read word, use P₀=I on data and H on private padding.

Start sharply at **all clocks zero, all eight qubits zero**, with the selected x,z labels. The synchronized clock orbit has this schedule:

| Departure clock/tick | Data work before post-permutation | Post-permutation |
|---|---|---|
| 0 | H_A and H_B2 | none |
| 1 | data identities | CNOT_A→B1 and CNOT_B2→C |
| 2 | first Alice/Charlie read gates, where present | CNOT_B1→B2 |
| 3 | second local read gates, where present; H_B1 | none |
| 4 | third local read gate, where present | none |
| 5 | fourth local read gate, where present | none |
| Arrival at 6 | complete end-vertex read | no additional evolution |

The clock does not wrap before this read. Although the clocks are seven-periodic, **no exact projective period of the complete U is claimed**. Later cyclic execution can act on the data again; this is a six-tick experiment on a finite homogeneous carrier, not an irreversible halt.

## 3. Source independence and locality at the preparation cut

Immediately after two ticks, before the Bob interaction, the normalized state is exactly

\[
|x,z\rangle\otimes |2,2,2,2\rangle_q\otimes
|\Phi^+\rangle_{AB1}\otimes|\Phi^+\rangle_{B2C}\otimes
|+\rangle_{e_A}|0\rangle_{e_{B1}}|+\rangle_{e_{B2}}|0\rangle_{e_C},
\]

where |Φ⁺⟩=(|00⟩+|11⟩)/√2. The source preparation instructions do not use x or z. The two sources, including their assigned local clocks and padding systems, are in a tensor product. The synchronized clocks are four definite local states, not an entangled shared clock or a shared quantum phase-reference state.

After the cut, and through tick six, Alice's instruction uses only her data, padding, clock and setting x. Charlie's uses only his corresponding systems and z. Bob's instruction uses only B1,B2 and his local auxiliaries; his Bell-read circuit is

\[
B_{\rm Bell}=(H_{B1}\otimes I_{B2})\operatorname{CNOT}_{B1\to B2}.
\]

It can be moved past the Alice/Charlie operations in the probability calculation because they act on disjoint systems. Bob's data bits are not subsequently changed. There is no intermediate collapse or selected herald in the implementation: the Bell basis is rotated coherently, and all four Bob outputs are included at the terminal read.

The mathematical preparation independence is explicit and is checked on the **complete source factors**, not just on observed marginal counts. Experimental independence of actual devices, or the rule assigning tensor products to independently prepared real competitors, is not derived from this construction. A real theory with an unrestricted shared joint source is outside the independently prepared competitor class.

## 4. Complete ideal distribution and the functional

Let a,c∈{−1,+1}; Bob's computational bits after his inverse Bell circuit are b1,b2. They label Φ⁺, Ψ⁺, Φ⁻, Ψ⁻ as 00,01,10,11. The sign convention for the ket Ψ⁻ itself has no effect on its projector.

Let P_x∈{Z,X,Y} be Alice's axis and let n_{z,P_x} be the coefficient of that Pauli operator in Charlie's listed bisector. It is zero or ±1/√2. Define

\[
r_b(Z)=(-1)^{b2},\qquad r_b(X)=(-1)^{b1},\qquad
r_b(Y)=-(-1)^{b1+b2}.
\]

Then the full end distribution is

\[
\boxed{P(a,b1,b2,c\mid x,z)=\frac1{16}
\left[1+ac\,r_b(P_x)n_{z,P_x}\right].}
\]

This can be derived by expanding the two independent Bell sources in Bob's Bell basis, or by applying the three local read rotations to the four-qubit source state. Every entry is either 1/16 or (2±√2)/32. The exact arc propagation produces this formula for **all 18×16=288 entries**, not just the functional or sampled settings. Summing over a,c gives P(b)=1/4 for each b and every x,z.

Use Renou's unnormalized correlators

\[
S^b_{xz}=\sum_{a,c}ac\,P(a,b,c\mid x,z).
\]

These contain the Bob probability already. With the signs in Appendix E, Eq. (E3), each contribution is **T_b=3√2/2 = 6√2·P(b)**, so summing all four b yields **T=6√2**. Multiplying by P(b) a second time is incorrect. No Bob branch is discarded in this calculation.

The terminal read records every full carrier vertex. The displayed data probability is its marginal over all padding outcomes. All clock outcomes are included; their common value at this horizon is certain. Selecting the externally supplied x,z input labels is the ordinary definition of a conditional setting distribution, not outcome postselection.

Since the **whole** ideal distribution is realized, the comparison can invoke Renou et al.'s analytic Proposition 1 for the real independent-source model (E1). It need not depend on accepting or recomputing the separate numerical 7.6605 robustness bound. The published impossibility result and its composition assumptions require their own source review; this construction does not prove all of that theorem anew.

## 5. Exact verification and scope

The fresh program imports no repository code. Gate/clock ingredients are checked with exact finite matrices and combinatorics. Direct carrier propagation uses integer coefficients in Z[ζ₈], with ζ₈⁴=−1; the probability denominator at tick t is 16ᵗ. It generated the full `all_288_probabilities.json` and passed **91 predicates** on the first run.

Controls include H²=I, the order of ζ₈, all nine local measurement words, all used padded local blocks, all eight CNOT-permutation combinations, the complete 2,401-state clock bijection, exact source factorization, and complete probability normalization. Some orbit/arc controls exercise selected off-schedule clock contexts; they corroborate the universal block proof rather than certify the eleven-million-dimensional matrix by exhaustive multiplication.

Adverse controls make the calculation distinguish nearby incorrect constructions:

- Omitting the right source's CNOT gives T=0 and a different full distribution.
- Removing the eighth-root rotations gives T=6 and a different full distribution.
- Adding a cross-source CNOT before the cut raises the complete source-cut Schmidt rank from one to two.
- Omitting padding destroys the equal-degree normalization.
- Multiplying by Bob's probability twice fails the required score.

No laboratory correspondence, single-outcome mechanism, source-independence certification, connectedness, minimal carrier size, minimum root order, all-time network interpretation or exact full-unitary period is claimed. The construction answers a finite in-class existence question under the explicitly stipulated square rule.

## Primary and repository sources

- [Renou et al., arXiv:2101.10873v2](https://arxiv.org/pdf/2101.10873): Appendix E, Eqs. (E1)–(E3), Proposition 1, and the distinction from Theorem 3; main-text tensor-composition postulate (iv). This primary source was read, not inferred from its abstract.
- [G6 gate route and padding proposal, pinned `285e129`](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/285e12927eb9f2381c4f621a842a9227e474812d/Director_G/candidates/signed_record_classes/z6_comparison.md).
- [G6 gate checker, same pin](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/285e12927eb9f2381c4f621a842a9227e474812d/Director_G/candidates/signed_record_classes/three_arm_calibration/check_network_gates.py).
- [Z5 stipulations, pinned `18400a7`](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/18400a70b5c2f58aa58d236be4c0bb00deb5e8ef/Director_Z/candidate/Z5_Gram_Records/CASE_G2.md).
- [Z6 G4 network question, same pin](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/18400a70b5c2f58aa58d236be4c0bb00deb5e8ef/Director_Z/candidate/Z5_Gram_Records/G4/README.md).
