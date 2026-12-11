# ACR15 addendum: fourth-root local read and full-network continuation

## Disposition

**Neon's displayed local matrices are correct.** They implement a sharp binary qubit read with Bloch vector `(2,−2,−1)/3`. The complete five-qubit network constructed from those reads gives the exact rational score **T=8**, with all four Bob outcomes included. This is an achieved score, not an optimum or a minimum-depth result. The reported real-model numerical upper bound `7.6605` is not certified by these scripts; the comparison with that bound retains its published-model and numerical-source dependency.

**The displayed 12-vertex clock implements the local analyzer only.** Its two ticks do not include Clifford setting rotations, Bell-source preparation, or Bob's joint read. The audit supplies a separate, unoptimized full-network homogeneous construction: one fourth-root gain operator of degree **48**, **eight ticks**, four private nine-state clocks, eleven qubits and eighteen conserved setting sectors. All **288** terminal joint probabilities were independently recomputed by Gaussian-integer arc propagation and match the five-qubit matrix calculation exactly.

**A fourth-root local carrier does not by itself exclude a real carrier.** The 12-vertex clock has an explicit **24-vertex signed-real degree-three emulator**. The network comparison requires the conjunction of the stipulated real tensor composition, appropriate product-source preparation and local measurements. A flat realification does not preserve that conjunction automatically: assigning its common phase flag to one site makes other complex local gates access it nonlocally; distributed correlated flags change the source-resource assumptions.

## 1. Local derivation and the rank convention

Let

```
A1 = [[1, 1, 1, 0], [1,−1, 0, 1], [1, 0,−1,−1], [0, 1,−1, 1]],
A2 = A1 diag(1,i,−i,−1),      U = A2 A1 / 3.
```

Every row and column of either gain matrix has three nonzero fourth-root entries, and `Ak† Ak=3I`. Embed a system qubit with a clean ancilla using `J|b⟩=|b,0⟩`. Exact multiplication gives

\[
E=J^\dagger U^\dagger(Z\otimes I)UJ=(2X-2Y-Z)/3,
\qquad U^\dagger(Z\otimes I)UJ=JE.
\]

Thus `E²=I`. The observable E has **rank two**, not rank one. Its two effects `(I±E)/2` are rank-one projectors. The no-leakage identity shows that the sharpness is exact rather than an artifact of compressing a general unsharp measurement.

The block clock

\[
M=\begin{pmatrix}0&0&A_1\\A_1&0&0\\0&A_2&0\end{pmatrix}
\]

satisfies `M†M=MM†=3I₁₂`. Starting in clock zero, its second step arrives in clock two with data action U. The third block only closes the finite clock; no period of the complete data evolution is asserted.

## 2. Six settings and the exact Bell-network distribution

Write `S=diag(1,i)` and `H=(X+Z)/√2`. The table's words are in **chronological order**, followed by the fixed A1, A2 read. If W is the resulting pre-rotation, the implemented observable is `W† E W`.

| z | Charlie observable | Chronological pre-rotation |
|---|---|---|
| 1 | `(2X+Y+2Z)/3` | `S,H` |
| 2 | `(−2X+Y+2Z)/3` | `S²,H,S,H` |
| 3 | `(X+2Y+2Z)/3` | `S³,H,S,H` |
| 4 | `(X−2Y+2Z)/3` | `S²,H` |
| 5 | `(2X+2Y+Z)/3` | `H,S²,H` |
| 6 | `(2X−2Y+Z)/3` | `S,H,S²,H` |

Alice reads Z, X, Y using chronological words empty, H, and `S³,H`. Prepare independent Bell pairs on `(A,B1)` and `(B2,C)`. Bob applies CNOT from B1 to B2 and then H on B1 before the final computational read. Charlie's extra ancilla begins sharply at zero. Both its final outcomes are included.

For Alice's axis `P_x`, Charlie's coefficient `n[z,P_x]`, output signs a,c, and Bob bits b1,b2,

\[
P(a,b_1,b_2,c\mid x,z)=\frac{1+a c\,r_b(P_x)n_{z,P_x}}{16},
\]

where `r_b(Z)=(−1)^b2`, `r_b(X)=(−1)^b1`, and `r_b(Y)=−(−1)^(b1+b2)`. Each coefficient is `±1/3` or `±2/3`. All 288 probabilities are rational; their distinct values are `1/48,1/24,1/12,5/48`. The source weights are `P(b)=1/4`. The unnormalized Renou functional contribution of each Bob output is **2**, yielding **T=8**. No second multiplication by `P(b)` is made.

The unused `1/3` component of each analyzer affects other entries of the full probability table, although it does not contribute to that analyzer's selected CHSH plane. This is **not** the ideal distribution at `T=6√2`; the original paper's exact ideal-distribution proposition cannot simply be applied to it. Exclusion at T=8 uses an appropriate real-model bound below eight, such as the paper's separately reported numerical result.

Exact adverse controls distinguish the intended experiment: deleting the right Bell-source CNOT changes T to **2/3**, deleting the phase diagonal in A2 changes T to **0**, and multiplying Bob's weights twice changes T to **2**.

## 3. One finite homogeneous fourth-root carrier for the entire network

The architecture follows the disclosed ACR15 private-clock/private-padding method. This is a constructive completion supplied by this audit, not a claim that Neon's displayed local M already has this full-network meaning.

### Vertex factors

Each of A, B1 and B2 has a data qubit and one private padding qubit. Charlie has five qubits in order `(C,a,h,g0,g1)`: his data C, the clean analyzer ancilla a, a private Hadamard padding qubit h, and a private two-qubit degree-three padding register g. There are eleven qubits total.

Each party has a private clock `q_j∈Z/9Z`. Two conserved, sharply initialized setting labels have values `x∈{1,2,3}` and `z∈{1,…,6}`. The full dimension is

\[
18\cdot9^4\cdot2^{11}=241,864,704,
\]

or 13,436,928 per fixed-setting sector. This is not a size or degree optimum. The carrier need not be connected.

### Constant-degree local gain blocks

Let `H0=√2 H`, so its entries are ±1. For each of A,B1,B2 use either

\[
K_H=H_0\otimes I_2,\qquad K_r=S^r\otimes H_0\quad(r=0,1,2,3).
\]

Both have row/column degree two, fourth-root entries, and `K†K=2I`. Charlie's **unnormalized gain blocks** are

\[
\begin{aligned}
K_H^C&=H_0\otimes I_a\otimes I_h\otimes A_{1,g},\\
K_r^C&=S_C^r\otimes I_a\otimes H_{0,h}\otimes A_{1,g},\\
K_{C1}^C&=A_{1,Ca}\otimes H_{0,h}\otimes I_g,\\
K_{C2}^C&=A_{2,Ca}\otimes H_{0,h}\otimes I_g.
\end{aligned}
\]

Every Charlie block has row/column degree six and `K†K=6I`. The extra private register g supplies the factor three during Charlie's phase/H instructions; it is left alone during A1/A2. It is not a shared phase-reference resource.

For each clock tuple, take the tensor product of the four local blocks, then apply the conditional data permutations in this fixed order: CNOT A→B1 when `q_A=1`; CNOT B2→C when `q_B2=1`; CNOT B1→B2 when `q_B1=2`. This order also defines all off-schedule clock tuples. Finally increment every private clock modulo nine. The settings remain unchanged.

The local tensor gain block has exactly `2·2·2·6=48` entries per row/column, each a fourth root, and its Gram matrix is `48I`. The CNOT product is a row permutation. Clock shift is a bijection of blocks. Consequently the full gain matrix A obeys **A†A=48I**, and `U=A/√48` is one fixed unitary for every setting and clock tuple. This is an algebraic proof for the entire carrier; it is not inferred merely from the chosen orbit samples.

### Schedule and source cut

| Departure clock | Data instruction |
|---|---|
| 0 | H on A and B2 |
| 1 | Independent source CNOTs A→B1 and B2→C |
| 2 | Alice/Charlie words start; Bob CNOT B1→B2 |
| 3 | Read words continue; Bob H on B1 |
| 4,5 | Read words continue or private padding |
| 6 | Charlie A1 on C,a |
| 7 | Charlie A2 on C,a |
| Arrival 8 | Computational read of every vertex, then marginalize private auxiliaries |

Start with all clocks and all eleven qubits zero. At the source cut after tick two, the four data qubits are exactly the two independent Bell pairs. The special ancilla a is zero; A's and B2's padding qubits are `|+⟩`; B1's padding, h, and g are zero. All clocks are the sharp local state two. After factoring out the declared external setting labels, the complete source state, including auxiliaries, has Schmidt rank one across `(A,B1)|(B2,C)` and is identical for every x,z. The conserved setting labels themselves of course differ between runs. No shared quantum clock is introduced.

From that cut to the specified end read, Alice and Charlie's instructions are local and depend only on their own setting; Bob's operation couples his two halves locally. The general homogeneous operator may have a different interpretation after clock wrap or for arbitrary unsynchronized starts. No all-time network interpretation is asserted.

`check_fourth_root_carrier.py` propagates all amplitudes directly as Gaussian-integer pairs. At tick t the common squared normalization is `48^t`. Its 288 marginal output probabilities exactly equal the independently computed five-qubit matrix table. All ancilla, padding and Bob outcomes are retained. The largest occupied set on these sharp-start runs has 512 vertices; the whole 241-million-dimensional matrix is not materialized.

## 4. Realification is an explicit adverse control on the local interpretation

For a complex matrix B define

\[
R(B)=\begin{pmatrix}\operatorname{Re}B&-\operatorname{Im}B\\
\operatorname{Im}B&\operatorname{Re}B\end{pmatrix}.
\]

`R(BC)=R(B)R(C)` and `R(B†)=R(B)^T`. If B has fourth-root-or-zero entries and `B†B=dI`, then R(B) has signed-real-or-zero entries, **the same degree d**, and `R(B)^T R(B)=dI`. Each nonzero fourth-root entry becomes a signed 2×2 permutation block.

For a sharp input j and a complex terminal vertex r,

\[
|(B^t)_{rj}|^2=(R(B)^t)_{rj}^2+(R(B)^t)_{r+n,j}^2.
\]

Therefore the local 12-vertex M is exactly emulated by a 24-vertex signed-real degree-three carrier, with the two output flag values summed. The algebra proves every finite tick, while the checker additionally verifies all sharp columns and output vertices at ticks one through four.

This emulator is not a counterexample to a network theorem requiring **both** independent real tensor-product sources and local measurements. It uses a common realification flag. Keeping a single flag at one site can leave initially real Bell preparations product, but gates representing other complex local analyzers then access that flag nonlocally. Localizing it through correlated flags changes the source resources. Thus the accurate statement is that flat realification need not preserve the full conjunction of source preparation and locality—not that every possible realification necessarily violates only the source-product condition.

## 5. Finite fourth-root scores are rational; eight is not a maximum

For a finite G10 carrier `A∈M_N(Z[i])` with `A†A=dI`, sharp basis start j, and finite horizon t, every entry `(A^t)_{rj}` is a Gaussian integer. Hence every computational probability is

\[
p_r=\frac{a_r^2+b_r^2}{d^t}\in\mathbb Q.
\]

Any finite coarse read and any integer-weighted functional of those probabilities, including T, is rational. Thus **exact `T=6√2` is impossible at finite t** in this strict fourth-root, sharp-start, terminal-vertex-read setting. This assertion does not cover arbitrary irrational initial states or freely supplied irrational effects. Finite conditional ratios, when defined, remain rational, but they represent a different read protocol and must be kept distinct from the unpostselected functional here.

The same argument holds for third-/sixth-root gains: `A^t` lies in the Eisenstein ring `Z[ω]` and

\[
|a+b\omega|^2=a^2-ab+b^2\in\mathbb Z.
\]

It does **not** decide whether those alphabets exceed 7.6605 or achieve eight. Fourth roots are sufficient in the displayed construction, not established as the smallest root order among all alphabets.

The separately sourced universality of Clifford+CS can support arbitrarily close finite approximations to the ideal score, so the supremum can be `6√2` while no finite fourth-root realization attains it. The isolated irrational-eigenphase calculation establishes infinite order only; universality needs its own theorem. A table headed “Max T” cannot list eight as the fourth-root maximum. Random searches that stopped at 7.5 do not bound the full attainable set.

## 6. Werner-source robustness and limits

For independent Werner sources with visibilities `v_L,v_R`, exact matrix contraction gives **T=8 v_L v_R**. At equal visibility and against the *reported* decimal bound,

\[
v>\sqrt{7.6605/8}=0.9785512250260586\ldots
\]

is the strict crossing condition. For the ideal eighth-root score it is

\[
v>\sqrt{7.6605/(6\sqrt2)}=0.9501571358885458\ldots.
\]

These calculations preserve Neon's rounded 0.9786 and 0.9502. They are conditional predictions for the specified noise model, not device tolerances measured in a laboratory. They do not certify experimental source independence, complex numbers as ontology, the square rule, universal real-theory exclusion, or a physical closure of Z5's identification gate.

## Verification and provenance

- `check_fourth_roots.py`: **140** exact predicates; 32-dimensional full circuit; 288 probabilities; local and realification controls; exact symbolic Werner contraction.
- `check_fourth_root_carrier.py`: **78** predicates; complete local gain-block identities; generic tensor/permutation clock proof; source-cut check including all auxiliaries; exact Gaussian-integer arc replay of all 288 outputs.
- No first-run mathematical failure occurred in these two scripts. The second local run added controls requested by the parent; it is an expanded run, not a separate independent replication.
- `all_288_probabilities.json` uses zero-based setting indices; `carrier_probabilities.json` uses one-based setting indices, with the offset explicitly checked.
- Credit: the incoming Neon note supplied A1,A2 and the candidate score-eight idea. The parent supplied the realification and finite-ring rationality challenge. The full constant-degree bridge adapts the already disclosed ACR15 clock/padding architecture. The functional/sign convention was read from the source-bound Renou-network work. No author/repository executable was imported into these new checkers.
- This is a source-aware, same-family mathematical audit and construction. It is not a laboratory result, a blinded replication, a minimum-root-order theorem, or an independently re-certified SDP bound.
