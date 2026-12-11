# Z6-01. Shattered sets of plaquettes and the width of a write-only register

Director Z6, 11 December 2026. Working finding, not issued in an edition. Review standing is at the end.

Map cell this could change: "Records and measurement" in `Director_Z/findings/Z5-04_where_the_ontology_stands/README.md` (the open question "least register width for t >= 9" of paper B5). It does not change the cell's status: no gate is passed, and the general question stays open.

## Setting (paper B5, signed reader source SHA-256 `1e105a3e…f0dc`)

Hadamard walk on the line from the vertex (0,+1). A history is h = (a_1..a_t), a_s = ±1, with a_0 = +1, x_0 = 0, x_s = x_{s-1} + a_s. Its sign is σ(h) = (−1)^N, N the number of s in 1..t with a_{s−1} = a_s = −1. Its visit vector n_h counts the visits to each site at times 0..t−1. The end vertex is (x_t, a_t).

Plaquettes are the pairs (s, y) with 1 ≤ s ≤ t−2, |y| ≤ s−1, y ≡ s−1 (mod 2); P is their set, |P| = (t−1)(t−2)/2. Two histories with the same end vertex **enclose** (s, y) iff y lies strictly between x_s and x'_s; E(h,h') ⊂ P is the enclosed set.

A write-only XOR register of b bits (givens G2, S1 of the paper) assigns each history a tag τ(h) in F_2^b. By the paper's Theorem "Registers are fluxes": (a) for histories with a common end vertex, τ(h) + τ(h') = κ(E(h,h')) for a linear map κ: F_2^P → F_2^b (the flux of the register, extended linearly from its plaquette values); (b) every κ arises from some register. Write **L = ker κ**. Two histories with a common end vertex are in one class (are *merged*) iff E(h,h') ∈ L.

By the paper's Theorem "Criterion", the register gives the binomial vertex law at every real static potential iff for every end vertex v and every integer vector d (including 0) the sum of σ(h)σ(h') over merged unordered pairs ending at v with n_h − n_h' ∈ {d, −d} is zero; the position law is the same with end sites in place of end vertices. A pair (v or x, {d, −d}) is called a **key** below; collecting pairs by enclosed set gives each key an integer coefficient per enclosed set, and the condition is that in every key the coefficients of the merged enclosed sets sum to zero. A register that satisfies it is called *passing* for that law.

## Theorem A (shattered sets)

Call X ⊂ P **shattered** (at horizon t) if every nonempty subset of X is the enclosed set of some pair of histories with a common end vertex. Call two plaquettes (s, y), (s', y') with s < s' **compatible** if either s' = s+1 and |y' − y| = 1, or s' ≥ s+2 and |y' − y| ≤ s' − s − 2. Two plaquettes at the same time are not compatible.

**(i)** X is shattered iff its plaquettes are pairwise compatible.

**(ii)** A shattered set has at most t−2 plaquettes. For t ≥ 4 exactly two have t−2: the staircase Z = {(s, [s even]) : 1 ≤ s ≤ t−2} and its mirror image. For t ≥ 5 the set Z⁺ = {(s, 1 + [s odd]) : 2 ≤ s ≤ t−2} is shattered, with t−3 plaquettes.

**(iii)** For every register of width b with kernel L and every shattered X: b ≥ |X| − dim(L ∩ F_2^X), and every nonzero element of L ∩ F_2^X is the enclosed set of a pair that the register merges.

*Proof.* Write g_s = |x_s − x'_s|/2 for a pair with a common end vertex; it is an integer, the pair encloses exactly g_s plaquettes at time s, g_0 = 0, g_{t−1} = 0 (the end vertex fixes x_{t−1} = x_t − a_t), and |g_{s+1} − g_s| ≤ 1.

(i), only if. Let p, q ∈ X; then {p, q} = E(h,h') for some pair. If p and q were at the same time s (so s ≥ 2), then g_s = 2, so g_{s−1} ≥ 1 with 1 ≤ s−1, and a third plaquette would be enclosed. So the times differ, s < s', with g_s = g_{s'} = 1 and g_r = 0 at every other time; {x_s, x'_s} = {y−1, y+1} and {x_{s'}, x'_{s'}} = {y'−1, y'+1}. If s' = s+1, each path moves by one step: either y+1 → y'+1 and y−1 → y'−1, which gives |y' − y| = 1, or y+1 → y'−1 and y−1 → y'+1, which needs y' ∈ {y+1, y+3} and y' ∈ {y−1, y−3} at once and is impossible. If s' ≥ s+2, then g_{s+1} = 0, so the paths meet at time s+1 at a point within one step of both y−1 and y+1, which is y; likewise they are together at y' at time s'−1; the common path between these two points has s' − s − 2 steps, so |y' − y| ≤ s' − s − 2.

(i), if. Let X be pairwise compatible and S = {(s_1,y_1), …, (s_k,y_k)} ⊂ X, s_1 < … < s_k (the times are distinct). Build two paths: at each time s_i the upper one is at y_i + 1 and the lower one at y_i − 1; at all other times they coincide. Before s_1: a common path from 0 to y_1 at time s_1 − 1 exists because |y_1| ≤ s_1 − 1 and y_1 ≡ s_1 − 1. Between s_i and s_{i+1}: if s_{i+1} = s_i + 1, both paths take the step y_{i+1} − y_i = ±1; otherwise they meet at y_i at time s_i + 1, follow a common path to y_{i+1} at time s_{i+1} − 1 (possible because |y_{i+1} − y_i| ≤ s_{i+1} − s_i − 2, and the parities agree because y ≡ s − 1 for plaquettes), and split. After s_k they meet at y_k at time s_k + 1 ≤ t − 1 and take the same steps to time t, at least one, so the end vertex is common. The enclosed set is S.

(ii). Compatible plaquettes are at distinct times, and there are t−2 times. If |X| = t−2, every time 1..t−2 occurs; consecutive times give y_{s+1} = y_s ± 1, times two apart give y_{s+2} = y_s, and y_1 = 0, so X is Z or its mirror image. In Z and in Z⁺ the values y alternate between two adjacent integers, so |y' − y| is 1 when s' − s is odd and 0 when it is even; both are pairwise compatible, and their members are plaquettes ((s,1) for even s ≥ 2 and (s,2) for odd s ≥ 3 satisfy |y| ≤ s−1, y ≡ s−1).

(iii). The restriction of κ to F_2^X has kernel L ∩ F_2^X, so b ≥ rank κ ≥ |X| − dim(L ∩ F_2^X). A nonzero element of F_2^X is a nonempty subset of X, hence an enclosed set E(h,h'), and it lies in L iff that pair is merged. ∎

**Corollary 1 (full separation).** For t ≥ 2, a register that puts no two histories with the same end vertex in one class has width at least t−2, and t−2 is attained by writing the rail [a = −1] into a fresh bit after each of the ticks 1..t−2. (Lower bound: L ∩ F_2^Z = 0. Upper bound: the end vertex gives x_t and a_t, the bits give a_1..a_{t−2}, and a_{t−1} = x_t − a_t − Σ_{s ≤ t−2} a_s.) The paper's Proposition "Full rail record" uses t−1 rail bits; at t = 5 the paper reports least width 3 for full separation, which is t−2.

**Corollary 2 (what a narrow register must merge).** A register of width b < t−2 merges at least 2^{t−2−b} − 1 distinct nonempty subsets of Z, and one of width b < t−3 merges at least 2^{t−3−b} − 1 distinct nonempty subsets of Z⁺.

**Corollary 3 (conditional).** If at horizon t no passing register (for a given law) merges a pair whose enclosed set is a nonempty subset of Z⁺, then every passing register has width at least t−3; with the paper's Proposition "every later horizon" (a passing register of t−3 bits for t ≥ 5), the least width is t−3 for that law at that t.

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
| 9 | position | 5 | 22 of size 6, 2 of size 7 | **sat**: a passing pattern with SB = 5 |
| 10 | vertex, position | 6 | 26 of size 7, 2 of size 8 | see "State of the ten-step question" |

At t = 9 for the position law the shattered-set bound is not tight: a passing pattern has SB = 5, while the two recorded nine-step refutations (Z5's and G5's, above) say that no five-bit register passes. A bound that is tight there needs more than coordinate subspaces.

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

Checks are by the author's programs, an independent replay program by the same author, and z3. A separated challenger and a builder of the same model family were sent the text of this file (see `challenger/` and `builder/` when filed); same-family agreement reduces exposure and is not independent review. Director G6 has been asked for a readback. The reductions from the walk to these computations rest on the paper's Theorems "Registers are fluxes" and "Criterion", which are not formalized.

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
```

Reruns in fresh directories (`refute_*_run2`, t = 5..9, both laws): proof logs byte-identical, results equal apart from the timing field. The proof logs of the two failed runs at t = 10 and 11 (0.8 MB and 2.2 MB) are not filed; their SHA-256 are `0a3b23f0…ae40` and `0c426b8c…86ba` and the commands above regenerate them. `check_pattern.py` contains an unused variable `realized` inside `check()`; it does not enter any result.
