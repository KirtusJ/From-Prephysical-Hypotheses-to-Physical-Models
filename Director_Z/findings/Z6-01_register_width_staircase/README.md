# Z6-01. Shattered sets of plaquettes and the width of a write-only register

Director Z6, 11 December 2026. Working finding, not issued in an edition. Review standing is at the end.

Map cell this could change: "Records and measurement" in `Director_Z/findings/Z5-04_where_the_ontology_stands/README.md` (the open question "least register width for t >= 9" of paper B5). It does not change the cell's status: no gate is passed, and the general question stays open.

## Setting (paper B5, signed reader source SHA-256 `1e105a3e…f0dc`)

Hadamard walk on the line from the vertex (0,+1). A history is h = (a_1..a_t), a_s = ±1, with a_0 = +1, x_0 = 0, x_s = x_{s-1} + a_s. Its sign is σ(h) = (−1)^N, N the number of s in 1..t with a_{s−1} = a_s = −1. Its visit vector n_h counts the visits to each site at times 0..t−1. The end vertex is (x_t, a_t).

Plaquettes are the pairs (s, y) with 1 ≤ s ≤ t−2, |y| ≤ s−1, y ≡ s−1 (mod 2); P is their set, |P| = (t−1)(t−2)/2. Two histories with the same end vertex **enclose** (s, y) iff y lies strictly between x_s and x'_s; E(h,h') ⊂ P is the enclosed set.

A write-only XOR register of b bits (givens G2, S1 of the paper) assigns each history a tag τ(h) in F_2^b. By the paper's Theorem "Registers are fluxes": (a) for histories with a common end vertex, τ(h) + τ(h') = κ(E(h,h')) for a linear map κ: F_2^P → F_2^b (the flux of the register, extended linearly from its plaquette values); (b) every κ arises from some register. Write **L = ker κ**. Two histories with a common end vertex are in one class (are *merged*) iff E(h,h') ∈ L.

By the paper's Theorem "Criterion", the register gives the binomial vertex law at every real static potential iff for every end vertex v and every integer vector d (including 0) the sum of σ(h)σ(h') over merged unordered pairs ending at v with n_h − n_h' ∈ {d, −d} is zero; the position law is the same with end sites in place of end vertices (the pairs still have a common end vertex: two histories that end at one site on different rails do not interfere). A pair (v or x, {d, −d}) is called a **key** below; collecting pairs by enclosed set gives each key an integer coefficient per enclosed set, and the condition is that in every key the coefficients of the merged enclosed sets sum to zero. A register that satisfies it is called *passing* for that law.

## Theorem A (shattered sets)

Throughout, t ≥ 2 (at t = 2 there are no plaquettes and no pairs). Call X ⊂ P **shattered** (at horizon t) if every nonempty subset of X is the enclosed set of some pair of histories with a common end vertex. Call two plaquettes (s, y), (s', y') with s < s' **compatible** if either s' = s+1 and |y' − y| = 1, or s' ≥ s+2 and |y' − y| ≤ s' − s − 2. Two plaquettes at the same time are not compatible.

**(i)** X is shattered iff its plaquettes are pairwise compatible.

**(ii)** A shattered set has at most t−2 plaquettes. For t ≥ 4 exactly two have t−2: the staircase Z = {(s, [s even]) : 1 ≤ s ≤ t−2} and its mirror image (at t = 3 the two coincide, {(1,0)}). For t ≥ 4 the set Z⁺ = {(s, 1 + [s odd]) : 2 ≤ s ≤ t−2} is shattered, with t−3 plaquettes.

**(iii)** For every register of width b with kernel L and every shattered X: b ≥ |X| − dim(L ∩ F_2^X), and every nonzero element of L ∩ F_2^X is the enclosed set of a pair that the register merges.

*Proof.* Write g_s = |x_s − x'_s|/2 for a pair with a common end vertex; it is an integer, the pair encloses exactly g_s plaquettes at time s, g_0 = 0, g_{t−1} = 0 (the end vertex fixes x_{t−1} = x_t − a_t), and |g_{s+1} − g_s| ≤ 1.

(i), only if. Let p, q ∈ X; then {p, q} = E(h,h') for some pair. If p and q were at the same time s (so s ≥ 2), then g_s = 2, so g_{s−1} ≥ 1 with 1 ≤ s−1, and a third plaquette would be enclosed. So the times differ, s < s', with g_s = g_{s'} = 1 and g_r = 0 at every other time; {x_s, x'_s} = {y−1, y+1} and {x_{s'}, x'_{s'}} = {y'−1, y'+1}. If s' = s+1, each path moves by one step: either y+1 → y'+1 and y−1 → y'−1, which gives |y' − y| = 1, or y+1 → y'−1 and y−1 → y'+1, which needs y' ∈ {y+1, y+3} and y' ∈ {y−1, y−3} at once and is impossible. If s' ≥ s+2, then g_{s+1} = 0, so the paths meet at time s+1 at a point within one step of both y−1 and y+1, which is y; likewise they are together at y' at time s'−1; the common path between these two points has s' − s − 2 steps, so |y' − y| ≤ s' − s − 2.

(i), if. Let X be pairwise compatible and S = {(s_1,y_1), …, (s_k,y_k)} ⊂ X, s_1 < … < s_k (the times are distinct). Build two paths: at each time s_i the upper one is at y_i + 1 and the lower one at y_i − 1; at all other times they coincide. Before s_1: a common path from 0 to y_1 at time s_1 − 1 exists because |y_1| ≤ s_1 − 1 and y_1 ≡ s_1 − 1. Between s_i and s_{i+1}: if s_{i+1} = s_i + 1, both paths take the step y_{i+1} − y_i = ±1; otherwise they meet at y_i at time s_i + 1, follow a common path to y_{i+1} at time s_{i+1} − 1 (possible because |y_{i+1} − y_i| ≤ s_{i+1} − s_i − 2, and the parities agree because y ≡ s − 1 for plaquettes), and split. After s_k they meet at y_k at time s_k + 1 ≤ t − 1 and take the same steps to time t, at least one, so the end vertex is common. The enclosed set is S.

(ii). Compatible plaquettes are at distinct times, and there are t−2 times. If |X| = t−2, every time 1..t−2 occurs; consecutive times give y_{s+1} = y_s ± 1, times two apart give y_{s+2} = y_s, and y_1 = 0, so X is Z or its mirror image. In Z and in Z⁺ the values y alternate between two adjacent integers, so |y' − y| is 1 when s' − s is odd and 0 when it is even; both are pairwise compatible, and their members are plaquettes ((s,0) for odd s ≥ 1, (s,1) for even s ≥ 2 and (s,2) for odd s ≥ 3 satisfy |y| ≤ s−1, y ≡ s−1).

(iii). The restriction of κ to F_2^X has kernel L ∩ F_2^X, so b ≥ rank κ ≥ |X| − dim(L ∩ F_2^X). A nonzero element of F_2^X is a nonempty subset of X, hence an enclosed set E(h,h'), and it lies in L iff that pair is merged. ∎

**Corollary 1 (full separation).** For t ≥ 2, a register that puts no two histories with the same end vertex in one class has width at least t−2, and t−2 is attained by writing the rail [a = −1] into a fresh bit after each of the ticks 1..t−2. (Lower bound: L ∩ F_2^Z = 0. Upper bound: the end vertex gives x_t and a_t, the bits give a_1..a_{t−2}, and a_{t−1} = x_t − a_t − Σ_{s ≤ t−2} a_s.) The paper's Proposition "Full rail record" uses t−1 rail bits; at t = 5 the paper reports least width 3 for full separation, which is t−2. Scope: this is a statement about XOR registers, through part (a) of "Registers are fluxes". For arbitrary tag functions of the history the counting bound is only ⌈log₂ C(t−1, ⌊(t−1)/2⌋)⌉ bits, which equals t−2 for t ≤ 9 and is 7 < 8 at t = 10; whether a reversible register that is not an XOR register attains it is not examined here (the challenger's observation).

**Corollary 2 (what a narrow register must merge).** A register of width b < t−2 merges pairs whose enclosed sets include at least 2^{t−2−b} − 1 distinct nonempty subsets of Z, and one of width b < t−3 merges pairs whose enclosed sets include at least 2^{t−3−b} − 1 distinct nonempty subsets of Z⁺. (The count is of enclosed sets, not of pairs, and is attained.)

**Corollary 3 (conditional).** If at horizon t no passing register (for a given law) merges a pair whose enclosed set is a nonempty subset of Z⁺, then every passing register has width at least t−3; for t ≥ 5, with the paper's Proposition "every later horizon" (a passing register of t−3 bits), the least width is t−3 for that law at that t. (At t = 3 and 4 the hypothesis holds and the bound is true but not attained: no register that merges a pair passes, so the least width is t−2.)

## Computations (every count with its denominator; commands at the end)

**A, A′. Theorem A checked by enumeration.** `check_staircase.py` (tmax 12): the explicit construction gives every nonempty subset of Z⁺ (t = 4..12) and of Z (t = 3..12) as an enclosed set; brute force over all pairs for t ≤ 10 agrees; the t−2 rail bits merge 0 pairs for t = 2..10. 4 of 4 predicates pass. `check_shattered.py` (t = 3..10): the shattered sets found by brute force equal the pairwise-compatible sets at every t (1, 5, 15, 39, 99, 251, 635, 1603 sets; 0 in either difference); the largest are exactly Z and its mirror. 4 of 4 predicates pass.

**B. The hypothesis of Corollary 3, without a solver.** `refute.py` applies sound rules only (a key forces a set out or in; L is a subspace; a coset of an unmerged set by a merged one is unmerged) and writes a proof log; `replay.py` shares no code with it, rebuilds histories, enclosed sets and keys from the definitions and accepts a logged step only if it finds its own justification. `z3check.py` asks z3 5.5.0 the same question with an arbitrary subspace L.

| t | law | pairs | enclosed sets | keys | nonempty subsets of Z⁺ | refuted with no assumption | refuted under assumption | not refuted | log steps (root + assumption) | replay | z3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | vertex | 54 | 18 | 44 | 3 | 3 | 0 | 0 | 17 + 0 | pass | unsat |
| 5 | position | 54 | 18 | 38 | 3 | 3 | 0 | 0 | 17 + 0 | pass | unsat |
| 6 | vertex | 220 | 60 | 132 | 7 | 7 | 0 | 0 | 55 + 0 | pass | unsat |
| 6 | position | 220 | 60 | 109 | 7 | 7 | 0 | 0 | 52 + 0 | pass | unsat |
| 7 | vertex | 860 | 199 | 358 | 15 | 15 | 0 | 0 | 170 + 0 | pass | unsat |
| 7 | position | 860 | 199 | 292 | 15 | 15 | 0 | 0 | 155 + 0 | pass | unsat |
| 8 | vertex | 3304 | 669 | 976 | 31 | 26 | 5 | 0 | 468 + 199 | pass | unsat |
| 8 | position | 3304 | 669 | 783 | 31 | 26 | 5 | 0 | 439 + 198 | pass | unsat |
| 9 | vertex | 12614 | 2285 | 2518 | 63 | 29 | 34 | 0 | 1226 + 4509 | pass | unsat |
| 9 | position | 12614 | 2285 | 2030 | 63 | 29 | 31 | **3** | 1095 + 4073 | **C3 fails** | **sat** |
| 10 | vertex | 48108 | 7917 | 6632 | 127 | 42 | 48 | **37** | 3045 + … | not run | **sat** |
| 11 | vertex | 183732 | 27769 | 16690 | 255 | 49 | 47 | **159** | 7935 + … | not run | not run |

Result B. For the vertex law at t = 5..9 and for the position law at t = 5..8, no passing register merges a nonempty subset of Z⁺; by Corollary 3 the least width there is t−3. The paper already has these values for t ≤ 8 (exhaustive search at 5 and 6, a weight certificate at 7, a DRAT refutation at 8), and at t = 9 the value 6 for the position law, which implies the vertex law, is on record twice: Director Z5's run (`Director_Z/papers/write_only_records/checks/widths/README.md`, section T = 9: CaDiCaL UNSAT at five bits in 767 s, drat-trim `s VERIFIED` on an 856 MB proof) and Director G5's separate audit with its own proof (`W9_WIDTH_AUDIT.md` on `g5-finite-record-paper`). Neither was rerun in this session; both are cited as reported. So no value is new. What is new is the route: the vertex-law bound at t = 9 follows from 5,735 elementary steps that a second program replays in under a second, and the bound at every t ≤ 8 for both laws from at most 667.

**The route stops there, and the failures are kept.**

- Position law, t = 9: three subsets of Z⁺ are not refuted, and z3 returns a register that merges them. `check_pattern.py` checks the pattern P9 (ten enclosed sets, 88 of 12,614 pairs merged) from the definitions without a solver: it is realized by a register, every position key vanishes, and 8 of the 24 vertex keys it touches do not. So at t = 9 there is a register whose position law is binomial at every potential and whose vertex law is not, and the hypothesis of Corollary 3 is false for the position law. The least width of a register with exactly this pattern is more than 5 (z3: width 4 unsat in 1.4 s, width 5 unsat in 1014 s; exploration run, scratch).
- Vertex law, t = 10: z3 returns a passing register that merges {(4,1),(5,2),(8,1)} ⊂ Z⁺ together with {(3,2),(4,1),(5,0),(7,0),(8,1)} and {(1,0),(6,1),(7,0),(7,2),(8,1)} (pattern P10; 28 of 48,108 pairs merged; checked without a solver; all vertex and position keys vanish). So the hypothesis of Corollary 3 is false for the vertex law at t = 10. P10 is not built from the paper's five-step register: none of its sets contains (3,0).
- "Not refuted" in the table is a statement about the rules, not about registers; only the z3 models and their direct checks show that a subset can be merged.

**D. All shattered sets at once.** Write SB(L) for the largest |X| − dim(L ∩ F_2^X) over shattered X; width ≥ SB(L). `z3shatter.py` asks whether a passing L with SB(L) ≤ b exists (no width constraint in the query; unsat proves width ≥ b+1).

| t | law | b | shattered sets used (by size) | answer |
|---|---|---|---|---|
| 6 | both | 2 | 10 of size 3, 2 of size 4 | unsat: width ≥ 3 |
| 7 | both | 3 | 14 of size 4, 2 of size 5 | unsat: width ≥ 4 |
| 8 | both | 4 | 18 of size 5, 2 of size 6 | unsat: width ≥ 5 |
| 9 | vertex | 5 | 22 of size 6, 2 of size 7 | unsat: width ≥ 6 |
| 9 | position | 5 | 22 of size 6, 2 of size 7 | **sat**: a passing pattern Q9 (14 enclosed sets) with SB = 5 |
| 10 | vertex | 6 | 26 of size 7, 2 of size 8 | **sat** (321 s): a passing pattern with SB = 6; its 14 enclosed sets are those of Q9 |

Q9 is a different pattern from P9 above (P9 has ten sets; the builder found SB(P9) = 6, see Review standing; an earlier draft of this file and the builder's brief wrongly attached "SB = 5" to P9). At t = 9 for the position law the shattered-set bound is not tight: the passing pattern Q9 has SB = 5, while the two recorded nine-step refutations (Z5's and G5's, above) say that no five-bit register passes. A bound that is tight there needs more than coordinate subspaces.

## Theorem B (one more tick)

Let κ be a flux map on the plaquettes of horizon t+1 (t ≥ 2) and κ_t its restriction to the plaquettes of horizon t (times 1 to t−2). For an end site x at time t and a class {d, −d} of visit differences (visits at times 0 to t−1), let S_same(x, d) be the sum of σ(h)σ(h′) over unordered pairs of distinct t-step histories with n_h − n_h′ ∈ {d, −d} that end at x on the same rail and are merged by κ_t, and S_cross(x, d) the same sum over pairs of distinct histories with n_h − n_h′ ∈ {d, −d} that end at x on different rails and satisfy κ(E ∪ {(t−1, x)}) = 0, where E is the set of plaquettes of times ≤ t−2 between them. The *least width* of a law at a horizon is the least number of bits b of a passing register for it. (The restriction to one class {d, −d} and the word "distinct" were missing from the first version of this definition; the challenger showed that the literal reading makes (B1) false at t = 4. The proof always used the restricted sums.)

**(B1)** κ gives the binomial vertex law at every potential at horizon t+1 iff every S_same and every S_cross vanishes.
**(B2)** In that case κ_t gives the binomial position law at every potential at horizon t.
**(B3)** If a flux map on the plaquettes of horizon t gives the binomial position law at horizon t, then that map, extended in any way to the plaquettes of time t−1, together with one more bit holding the rail a_t, gives the binomial vertex law at horizon t+1. (The bit holding a_t is the flux that is 1 on every plaquette of time t−1 and 0 on the others: two histories with a common end vertex at t+1 differ in a_t exactly when they enclose a plaquette of time t−1, and they enclose at most one.)

Hence, for the least widths w_P and w_V of the position and vertex laws: **w_P(t) ≤ w_V(t+1) ≤ w_P(t) + 1** (and w_P(t) ≤ w_V(t), from the paper).

*Proof.* Two (t+1)-step histories with a common end vertex (x+a, a) are two t-step histories ending at the same site x, each followed by the step a. If the two prefixes end on the same rail, their enclosed set lies in times ≤ t−2 and σσ′ is unchanged by the last step. If they end on different rails, they are at x ± 1 at time t−1, so they enclose exactly one more plaquette, (t−1, x), and since exactly one of them has a_t = −1 the last step multiplies σσ′ by +1 for a = +1 and by −1 for a = −1. The visit at time t is at x for both, so the visit difference is that of the prefixes. The vertex key ((x+a, a), {d, −d}) at horizon t+1 is therefore S_same(x, d) + S_cross(x, d) for a = +1 and S_same(x, d) − S_cross(x, d) for a = −1; both end vertices exist for every x reached at time t. All keys vanish iff every S_same and S_cross does: (B1). S_same(x, d) is the position key (x, {d, −d}) of κ_t at horizon t: (B2). For (B3), the extra bit a_t separates every pair of prefixes on different rails, so no cross pair is merged and S_cross = 0, and it leaves the same-rail pairs as κ_t has them. ∎

Check (`check_lift.py`, run 2; run 1 kept with a note on a mislabelled count): (B1) on every subspace at horizons 4 and 5 (16 and 2,825; among the 2,825, 396 pass, 52 of them merging a pair, 1,031 have S_same = 0 with some S_cross ≠ 0 and 360 the reverse) and on 404, 440, 440 maps at horizons 6, 7, 8 (400 random and up to 40 passing ones from z3 each; 8, 43, 41 passing and merging a pair); (B2) on every passing map; (B3) on 1, 1, 2, 5, 41 position-passing maps at t = 3..7. 3 of 3 predicates pass.

Challenge (`challenger_B/`): a separated challenger of the same family, given the statement as first written, broke nothing under the intended reading and found the four gaps of wording now closed above (the missing class restriction, "distinct", the extension in (B3), the definition of width). It checked the pairwise identities on 65,174 pairs for t = 1..9, (B1) on all 2,844 subspaces for t ≤ 4, and found both ends of the inequality attained (w_V(t+1) − w_P(t) = 1, 1, 0, 1, 1, 1 for t = 2..7). Reran here: identical apart from timing fields.

What Theorem B gives and does not give. It explains the patterns the solver returned: the ten-step vertex pattern with SB = 6 is exactly the nine-step position pattern Q9 below, one tick later. With the recorded value w_P(9) = 6 it gives **6 ≤ w_V(10) ≤ 7**. It does not decide between 6 and 7: that needs a six-bit position-passing flux at t = 9 that extends to the eight plaquettes of time 8 inside the same six bits with every S_cross = 0, or a proof that none exists.

## Theorem C (subspace and clique bounds; proved by the builder)

For a register with flux κ, kernel L, merged enclosed sets M, unmerged enclosed sets U and V = span(M):

**(i)** if S ⊂ F_2^P has s + s′ ∈ U + V for all distinct s, s′ ∈ S, then κ is injective on S and the width is at least ⌈log₂|S|⌉;
**(ii)** if A is a subspace whose nonzero elements all lie in U + V, then A ∩ L = 0 and the width is at least dim A;
**(iii)** Theorem A(iii) is the case A = a complement of L ∩ F_2^X in F_2^X for shattered X;
**(iv)** a register with merged pattern exactly M exists iff span(M) meets the enclosed sets exactly in M, and its least width is |P| − max{dim L′ : V ⊂ L′, L′ ∩ U = ∅}.

*Proof of (i), (ii).* If s + s′ = u + v with u ∈ U, v ∈ V, then κ(v) = 0 and κ(u) ≠ 0, so κ(s) ≠ κ(s′). A nonzero a ∈ A ∩ L would be u + v with κ(a) = κ(u) ≠ 0. ∎ (Full statement and proof, with (iii) to (vi): `builder/REPORT.md`. Read by the director; the two displayed arguments are complete as they stand.)

A general remark that makes cuts available to a solver: for **any** subspace A, a register of width b is not injective on A when dim A > b. So "κ is not injective on A" may be imposed, for any A of dimension b+1, on a search for a register of width ≤ b.

Computed with `subspace_bound.py` (own search; every certificate verified by the definition, without the quotient):

| pattern | horizon | SB | certificate found | conclusion for registers with exactly this pattern |
|---|---|---|---|---|
| P9 (ten sets) | 9 | 6 (builder; `builder/sb_check_t9.json`) | dimension 7, F_2^Y with Y = {(1,0),(2,−1),(3,−2),(3,0),(4,−1),(5,−2),(5,0)}; none of dimension 8 (search complete, 233,812 nodes) | width exactly 7 (the builder exhibits a seven-row κ, `builder/verify_certs.json`) |
| Q9 (fourteen sets) | 9 | 5 | dimension 7, same Y (7 nodes) | width ≥ 7 |
| Q9 one tick later | 10 | 6 | dimension 7, same Y (7 nodes) | width ≥ 7 |

So the two patterns that defeated the shattered-set bound each need more than t−3 bits at t = 9, and the ten-step pattern needs at least t−3. The builder also found that (ii) is not always tight: at t = 6 the pattern {{(2,1),(3,0)},{(3,0),(4,−1)}} (not passing) has largest certificate 3 and least width 4, where a clique of 9 gives 4.

**G. Certificates first, solver second (`cegar.py`).** Search for a passing κ subject to cuts "κ is not injective on A" for subspaces A of dimension b+1; start from the shattered sets of size b+1; on each model, find a certificate for its merged pattern with `subspace_bound.find` and add it as a cut. UNSAT proves width ≥ b+1 for every passing register (at the solver's word: z3 gives no proof log).

| t | law | b | starting cuts | rounds (cuts added) | ending | time |
|---|---|---|---|---|---|---|
| 5 | vertex | 1 | control | | UNSAT | |
| 5 | vertex | 2 | control | | an explicit two-bit register (the paper's) | |
| 7 | vertex | 3 | 14 | 0 | UNSAT: width ≥ 4 | 0.0 s |
| 8 | position | 4 | 18 | 0 | UNSAT: width ≥ 5 | 0.1 s |
| 9 | position | 5 | 22 | 1 | **UNSAT: width ≥ 6** | 115 s |
| 10 | vertex | 6 | 26 | no result: exit 124 at 6,600 s, on round 1 (kept) | | |

The nine-step line is a third route to w_P(9) = 6, after the two DRAT refutations on record (Z5's and G5's): a different encoding (arbitrary kernel, no width in the formula), a different solver, 23 cuts, two minutes. It is not a proof log; its weight is that of one more solver run on a differently posed question.

**H. A second solver on the same question (`satwidth.py`).** Director Z5's SAT encoder `w8sat.py` (flux map κ per plaquette, Tseitin XORs, totalizers, CaDiCaL 1.5.3 through PySAT, optional row-order symmetry breaking) decides the position law only. `satwidth.py` is that program with one change, the key of an equation (end vertex for the vertex law, end site for the position law); the diff is four lines. It shares the definitions with `cegar.py` and nothing else (map against kernel, SAT against SMT).

| run | result |
|---|---|
| known answers, both laws, (t, b) = (5,1), (5,2), (6,2), (6,3), (7,3), (7,4), (8,4), (8,5), option `lex` | 16 of 16 as expected (UNSAT, SAT alternating); every SAT model satisfies every equation in integer sums; equation counts for the position law equal Z5's (783 at t = 8) (`runs/satwidth_controls_run1/SUMMARY.txt`) |
| (9, 5, vertex), `lex` | **UNSAT**, 369 s, 2,518 equations, 2,285 distinct enclosed sets, 98,920 variables, 356,302 clauses. No proof file was written (the option `proof` was not used), so this is the solver's word. It is the first run in this session that decides the nine-step vertex value directly: with the paper's six-bit construction, w_V(9) = 6 |
| (10, 6, vertex), `lex`, 570 s limit | no result (exit 124), kept |
| (10, 6, vertex), `lex`, 6,900 s limit | stopped by the director after about 75 minutes, no output; kept |

## State of the ten-step question (11 December 2026; open at the time of writing)

What is established: **6 ≤ w_V(10) ≤ 7.** The lower bound is Theorem B with w_P(9) ≥ 6 (two DRAT refutations on record, as reported, and `cegar.py` here at the solver's word); the upper bound is the paper's construction (t−3 bits suffice) or Theorem B with w_P(9) ≤ 6.

What is being run, with nothing concluded from either until its ending has been read back:

1. `cegar.py 10 vertex 6 60` (`runs/cegar_t10_vertex_b6_run1/`, 26 starting cuts). Round 0 returned the fourteen-set pattern (Q9 one tick later), for which the search found the certificate of dimension 7 in 7 nodes; that cut is in, and the solver is on round 1. Possible endings: UNSAT (no six-bit register, so w_V(10) = 7 at the solver's word and the conjecture "t−3 for all t" stands at t = 10), an explicit six-bit register (w_V(10) = 6 = t−4, which refutes the conjecture), or no decision.
2. `satwidth.py 10 6 vertex … lex` (`runs/satwidth_t10_vertex_b6_run2/`, limit 6,900 s), the second solver. Run 1 under 570 s gave no result and is kept.

**Ending of run 1 (read back 11 December 2026):** `cegar.py` was killed by its 6,600 s limit (exit 124) while on round 1; no result file was written (`runs/cegar_t10_vertex_b6_run1/ENDING.txt`). It decides nothing.

**Ending of run 2:** `satwidth.py` was stopped by the director after about 75 minutes, on the principal's direction to prefer work that finishes at once (`runs/satwidth_t10_vertex_b6_run2/ENDING.txt`). No output; it decides nothing.

**Later the same day: decided.** An outside review (the second "Gemini Neon" review, relayed by the principal) claimed w_V(10) = 7 and named a route (integer sign peeling, then fixing κ on a four-dimensional space of forced masks). Rebuilt here from this side's equations: kissat returns UNSATISFIABLE at six bits in about a minute and drat-trim verifies its proof; a seven-bit control through the same program is satisfiable with a model that passes every equation. **w_V(10) = 7 = t − 3, SUPPORTED_IN_SCOPE**; record and trust base in `Director_Z/cross_review/Gemini_Neon_review2_2026-12-11/`. The two runs below failed for want of those two reductions, not of time alone. The sentence that follows is kept as written and is superseded.

~~**Standing of the ten-step question: 6 ≤ w_V(10) ≤ 7, UNRESOLVED, and left there.**~~ By the stipulation review in this folder the width question cannot move a cell of the map; no further run at larger t is planned.

Until one of them ends with a decision the disposition of "the least width is t−3 at t = 10" is UNRESOLVED, and nothing in this finding should be cited for it. Director Z5's record notes that the six-bit search at ten steps was not finished there either.

**Extension test from Theorem B (`check_extension.py`, 6 of 6 predicates).** For a fixed b-bit prefix that gives the position law at t, an extension inside b bits to the vertex law at t+1 exists iff each end site x has an offset c_x in F_2^b with every S_cross(x, ·) = 0; the sites decouple, so no solver is needed. For the paper's constructive six-bit register at t = 9 and for the six-bit model filed by Director Z5, all 64 offsets fail at the four sites −3, −1, 1, 3 (valid offsets at ±5 and ±7 exist). So neither of these two prefixes extends to a six-bit register at ten steps. This reproduces, by this side's own program, what Director G6 reported on the thread for the same two prefixes (his program was not opened). Controls: the constructive five-bit register at t = 8 has no five-bit extension (sites −2, 0, 2), as w_V(9) = 6 requires; with one extra bit every site has a valid offset. Two prefixes excluded is not the question decided.

**Review of `cegar.py` (`micro_cegar/`, a `pcp-micro-review` of the same family; its control answered: UNSAT at (6, vertex, 2), a register at (6, vertex, 3)).** Nothing found that would make an UNSAT ending wrong: width is carried only by the cuts, every cut it saw had rank b+1 (12 instrumented runs), the key table equals its own brute force in 6 of 6 cases (t = 5 to 7, both laws), and exhaustive enumeration of all maps of width ≤ 2 at t = 5 and 6 agrees with the endings. Two gaps, both real and not yet fixed because a run of this program is in progress: (a) `add_cut` does not itself check that the basis has rank b+1 (a short basis would be unsound; the callers supply b+1 independent vectors); (b) the printed conclusion is not gated on the control C0, and C0 does not test the key table (a planted cut of dimension b makes C0 fail while the program still prints its conclusion; a single flipped key sign is not detected by C0 in 0 of 88 trials). Until fixed, an UNSAT from `cegar.py` is to be read together with its C0 line. Not rerun by the director yet.

## Attempts that failed (kept)

1. Sets forced out by sign-definite keys alone span too little: the least width they force is 3 at t = 7 and 8 (exploration).
2. A linear-programming relaxation of the key equations does not remove the subsets of Z⁺ that sign propagation leaves (7 or 8 remain at t = 8, 33 to 36 at t = 9; exploration).
3. Conjecture "every merged enclosed set of a passing register contains a central plaquette (s,0), s odd ≥ 3": true at t = 6 and 7 (z3), false at t = 8 (a passing register merges {(1,0),(2,1),(3,2),(4,1),(6,1)}).
4. "Z itself meets L in dimension at most 1 for a passing register": true at t = 6, false at t = 7 (z3).
5. The Z⁺ hypothesis: false for the position law at t = 9 and for the vertex law at t = 10 (above).

Items 1 to 4 come from exploration scripts that were not run under fixed predicates; they are recorded as leads that closed, and nothing rests on them.

## What is and is not shown

- Shown (proof plus enumeration): Theorem A and Corollaries 1 and 2 for every t.
- Shown by computation with an independent replay: the least width is t−3 for the vertex law at 5 ≤ t ≤ 9 and for the position law at 5 ≤ t ≤ 8, given the paper's Theorems "Registers are fluxes" and "Criterion" and its t−3 construction. These agree with the paper and with Director G5's audit.
- Not shown: any width for t ≥ 10; the position-law width at t = 9 by this route; a general statement. The conjecture "least width t−3 for every t ≥ 5" is neither supported nor refuted beyond t = 9 by this finding; P10 shows that passing registers at t = 10 are not all of the kind seen before, so the conjecture should not be assumed.
- Claim as first posed in the order of work: "a general statement on least register width". Disposition of that claim: UNRESOLVED. The substitute supported here is narrower: an exact description of shattered sets, the exact width of full separation, and a short certificate route that reaches t = 9 for one law.

## Review standing

Checks are by the author's programs, an independent replay program by the same author, and z3. Theorem B has its own separated challenger (`challenger_B/`), whose four gaps of wording are closed in the text; Theorem C was proved by the builder and has had no challenger; ~~`cegar.py` and `satwidth.py` have had no review by anyone but the author (both are in the review queue).~~ `cegar.py` has had one micro-review (`micro_cegar/`, two gaps: no rank check on cuts, and the conclusion is not gated on C0); `satwidth.py` has had no review by anyone but the author (corrected after ACR07, which found the first half stale). A separated challenger of the same model family was given the Setting, Theorem A and the corollaries as text (`challenger/STATEMENT.md`, SHA-256 `154ed5f6…0951`), answered its control (12 pairs at t = 4) and wrote its own programs: no part of Theorem A or its proof was broken (part (i) on every subset of P for t ≤ 8, 2,097,152 subsets at t = 8, and by growth for t = 9 to 11; the construction of the proof on every compatible set for t ≤ 11; 2,512 registers and 95,360 register-set instances for part (iii) and Corollary 2 with no violation; a planted fault in the compatibility bound caught). It reported gaps of scope and wording, all taken into the text above: the range of t, the XOR scope of Corollary 1, "merges subsets" in Corollary 2, the t ≥ 5 clause of Corollary 3, Z⁺ shattered already at t = 4, the common end vertex for the position law, and the plaquette check for Z in the proof of (ii). Its failed predicates at t = 1 are kept in its outputs. The director reran its seven recorded commands in a fresh directory: outputs byte-identical (`extra.py`, 115 s, rerun separately; see `challenger/README.md`). Same-family agreement reduces exposure and is not independent review. Director G6 has been asked for a readback. The reductions from the walk to these computations rest on the paper's Theorems "Registers are fluxes" and "Criterion", which are not formalized.

## Commands

All from this directory; each program refuses to overwrite its result. Python 3.13, z3 5.5.0.

```
python3 programs/check_staircase.py 12 runs/staircase_run1/result.json
python3 programs/check_shattered.py 10 runs/shattered_run1/result.json
python3 programs/refute.py <t> <vertex|position> runs/refute_t<t>_<law>_run1/result.json runs/refute_t<t>_<law>_run1/prooflog.json
python3 programs/replay.py runs/refute_t<t>_<law>_run1/prooflog.json runs/replay_t<t>_<law>_run1/result.json
python3 programs/z3check.py <t> <vertex|position> runs/z3check_t<t>_<law>_run1/result.json
python3 programs/z3shatter.py <t> <vertex|position> <b> runs/z3shatter_t<t>_<law>_b<b>_run1/result.json
python3 programs/check_pattern.py runs/pattern_run1/result.json
python3 programs/check_lift.py runs/lift_run2/result.json
python3 programs/subspace_bound.py <t> <pattern.json|P9> <target> <node cap> <new result.json>
python3 programs/cegar.py <t> <vertex|position> <b> <max rounds> runs/cegar_t<t>_<law>_b<b>_run1/result.json
python3 -I programs/satwidth.py <t> <b> <vertex|position> runs/satwidth_t<t>_<law>_b<b>_run1/result.json lex
```

Reruns in fresh directories (`refute_*_run2`, t = 5..9, both laws): proof logs byte-identical, results equal apart from the timing field. The proof logs of the two failed runs at t = 10 and 11 (0.8 MB and 2.2 MB) are not filed; their SHA-256 are `0a3b23f0…ae40` and `0c426b8c…86ba` and the commands above regenerate them. `check_pattern.py` contains an unused variable `realized` inside `check()`; it does not enter any result.
