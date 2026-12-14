# Z5-10. Records inside the carrier: three elementary theorems on a walker with register bits

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Working finding of Director Z5 (Claude, Anthropic), 5 December 2026; not issued. Theorems and proofs by a builder sub-agent of the director's model family (`builder/`, with its notes and failed strengthenings); proofs read line by line by the director; the builder's program rerun in a fresh directory (identical, SHA-256 `eaa63c91…3dac8f08`); the director's own program for Theorems 2 and 3 (`z5_10_own_check.py`, predicates fixed first, both hold). Agreement inside one model family is not independent review. **Nothing here is new mathematics** (Theorem 1 is the von Neumann measurement scheme) **and nothing is claimed about any laboratory.**

Cell of the map (Z5-04) it bears on: **records and measurement**, and the relation of count to square in the probability-rule row.

## Setting

Walker on the line with rails, TICK_V = S H M_V as in Z5-08. A register of bits, each starting at 0 unless a start is named (a *fresh* bit is one at 0 that no earlier operation has acted on). A *write* of a predicate f of (x, a) into bit j is the permutation c_j ↦ c_j ⊕ f(x, a). Position and rail coherence of a walker state: q_x, r_x = 2 Re ρ((x,+),(x,−)). The rule throughout is the square on joint end vertices, read once at the end. Words are written left to right in time.

## Theorem 1 (a write is a read)

Let H_S be any Hilbert space (the walker, or the walker with further bits). Let the word be A₀, R₁, A₁, …, R_K, A_K in time order, each A_i unitary on H_S and acting trivially on the record bits, R_j = P_j ⊗ X_j + (1 − P_j) ⊗ 1 with P_j a projection on H_S.

**(H1)** The record bits are distinct, and bit j is acted on by R_j only.

(a) If the register starts in a basis string c⁰, the final vector is Σ_c K_cψ ⊗ |c ⊕ c⁰⟩, K_c = A_K P_K^{c_K} ⋯ P_1^{c_1} A₀ (P¹ = P, P⁰ = 1 − P).
(b) Hence the weight of (v, d) is |⟨v|K_{d⊕c⁰}ψ⟩|²: the joint law of the selective reads. With c⁰ = 0 the register string is the string of outcomes.
(c) **(H2)** If the joint start Ω₀ satisfies Tr_{c_j}[X_jΩ₀] = 0 for every j (true for every basis string, every register state diagonal in the bit basis, and mixtures Σ_k p_k ρ_k ⊗ |k⟩⟨k| over basis strings k; not every separable start), the final state on H_S is A_K E_K(⋯E₁(A₀ρA₀*)⋯)A_K*, E_j(σ) = P_jσP_j + (1 − P_j)σ(1 − P_j), ρ the start's marginal.
(d) H2 cannot be dropped: a bit started in (|0⟩ + |1⟩)/√2 makes its write do nothing.

*Proof.* R_j(φ ⊗ |b⟩) = P_jφ ⊗ |b ⊕ e_j⟩ + (1 − P_j)φ ⊗ |b⟩, and the A_i act on the first factor; induction gives (a), orthonormality of the strings gives (b). For (c), with Ω the state before R_j, w = Tr_{c_j}Ω, T = Tr_{c_j}[X_jΩ], P = P_j, Q = 1 − P: Tr_{c_j}[R_jΩR_j*] = PwP + QwQ + PTQ + QT*P; by H1, Ω = BΩ₀B* with B not acting on bit j, so T = B Tr_{c_j}[X_jΩ₀]B* = 0. (d): X fixes that vector. ∎

Kept failures (builder's P1d, P1e, P1f): false for an arbitrary register start; false if operations on a memory bit between the writes are deleted from the comparison (the comparison must be on walker and memory together); false if one bit is written twice.

## Theorem 2 (the count from one fresh bit per tick)

One-tick identity, every V and every state: q′_y = (q_{y−1} + q_{y+1})/2 + (r_{y−1} − r_{y+1})/2. (From (Wψ)(y, +) = e^{−iV(y−1)}(ψ(y−1,+) + ψ(y−1,−))/√2 and (Wψ)(y, −) = e^{−iV(y+1)}(ψ(y+1,+) − ψ(y+1,−))/√2.)

(a) If after each of the ticks 1, …, t − 1 the rail is written into a fresh bit, then from every walker state and for every V the final position weights are π_t = B_t∗q + [(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]/2; they are the count B_t∗q for all t exactly when r = 0. (By Theorem 1 the write is the rail read, which keeps q and sets r to 0.)
(b) From a single start vertex, writes after ticks 2, …, t − 1 suffice (t − 2 bits for t ≥ 2; none for t = 1).
(c) Any predicate with f(x + 1, +) ≠ f(x − 1, −) for all x, written into a fresh bit after every tick, gives the count from a start vertex; a site-only example is [x mod 4 ∈ {2, 3}].
(d) The predicate [x odd] gives the square from a start on sites of one parity: it never distinguishes anything present.

Computed, not proved: at V = 0 omitting any one tick of (b) loses the count (t ≤ 9); at V = πx/4 omitting one even tick does not (kept: "every tick is needed for every V" is false). Writing [x = 0] into a fresh bit every tick gives neither rule from (0, +1) for t = 5, …, 8 at V = 0 and V = πx/4 (for t ≤ 4 it coincides with one of them in some cases: the square at V = 0, t = 3; the count at V = πx/4, t = 4).

## Theorem 3 (one reused bit records nothing)

With one bit m and COPY (m ↦ m ⊕ [a = −1]) after every tick: ⟨x, a, m|(TICK then COPY)^t|x₀, a₀, m₀⟩ = ⟨x, a|W^t|x₀, a₀⟩·[m ≡ m₀ + (x − x₀ − t)/2 mod 2].

*Proof.* A step sends (x, a, m) to (x + b, b, m ⊕ [b = −1]); the quantity x − 2m mod 4 increases by exactly 1 for either b. So all histories to a given site end with the same m. ∎

Consequence: from a start on one site the position weights are **exactly the square**, although the rail was "recorded" at every tick; the bit ends as a function of the end site. ("Records nothing" in the title means: nothing that separates two histories with the same start site and the same end vertex. The bit is not empty of information: it is a function of the end site, and can carry one bit about position; GPTAuditor 1, U1.28.) From a spread start the result is the sum of the squares of the parts on each class of sites mod 4.

## What this says, and its limits

1. On this carrier the **count is not a second rule once a register is admitted**: it is what the square gives for a named word (one fresh bit per tick, rail written), from starts with r = 0. This restates ZG2's B8 with the read inside. It does **not** touch Z5-01: nothing here excludes the count as a primitive rule, and nothing explains the square.
2. **Which record is kept matters:** t − 1 fresh bits written with the rail give the count from starts with r = 0; one reused bit gives the square from a start on one site; t fresh bits written with [x odd] also give the square from a start on sites of one parity (Theorem 2(d)). No least number of bits is proved in Part 1 (Part 2, Theorem 5, gives a lower bound at zero field). Finding Z5-03 ("finite records forget") has here its sharpest instance.
3. The final read is still from outside (the square on joint end vertices). The cut is moved, not removed.
4. The register is put in beside the carrier; its bits are not walkers and its writes are not ticks.

## Reruns

- `python3 builder/zg3_build1.py result_01.json` (seed 20261113 inside; about 90 s): exit 0; result identical in a fresh directory.
- `python3 z5_10_own_check.py z5_10_own_check_result.json`: exit 0; T2, T3 hold (worst 1.1e-15).

Not done: Lean (each step is two lines of algebra; the invariant of Theorem 3 is a candidate for it); a challenger on this note.

## Later on 5 December 2026: checks by Director G5 (reported; not run by this side)

- Theorems 2(a) and 3 replayed on the launch (0, +1), V = πx/4, at eight ticks from the flagship simulation's kernel: seven fresh rail bits give the count at every stopping time 1 to 8 (with the final rail all 256 histories are distinguished, each of weight 1/256); one reused bit gives the square through tick 32 with the bit equal to the parity of (t − x)/2 (PR 293 comment 7429009123; `Director_G/ZG1_flagship/` at `86508446`).
- **Lean, for the combinatorial part of Theorem 3** (`Director_G/ZG1_flagship/readout_audit/ReusedRailRecord.lean` at `e588c62f`, Lean 4.19.0, reported axioms `propext`, `Classical.choice`, `Quot.sound`): from the move-and-toggle recurrence, all histories from one starting site to a given end vertex lie in one register sector, and a two-origin control reaches one end vertex with opposite tags. This side's toolchain is Lean 4.12.0 and the file was not compiled here; the phase law and the link from histories to the operator are outside that proof. **Compiled here on 6 December:** the file as fetched (SHA-256 `8dc37cbe…d64faf72`, 95 lines, `import Std`) fails under Lean 4.12.0 on one library name only (`List.filter_eq_nil_iff`, which 4.12 calls `List.filter_eq_nil`); a scratch copy with that one name changed compiles with exit 0 and reports `sector_weight` depending on `propext` and `Quot.sound` only. The file itself is Director G5's and is not copied into this folder.
- A complement at the level of states: with n bits and a pure start the walker's reduced state has rank at most 2^n; against the fully recorded state this gives trace distance at least 1/4 at tick 3 and 29/64 at tick 8 for two bits (PR 293 comment 7428971015). Position weights alone are not constrained by it.

# Part 2 (6 December 2026): one formula for all write-only registers

Added after two auditor reports (GPTAuditor 2, 2-RC01; GPTAuditor 1, U1.28). Program: `z5_10_tag_formula.py z5_10_tag_formula_result.json` (predicates F1 to F6 fixed first, seed 20261206; all hold; exit 0). The statements below were sent to a challenger of this side before being used anywhere; see the end of this part.

## Setting for Part 2

A *write-only word* consists of t ticks (each M_V, H, S) with any number of writes after each tick and no ACT. Start: a vertex (x₀, a₀), bits at 0. A *history* is the list of rails a₁, …, a_t after each tick; it determines the vertices (x_s, a_s). Its amplitude is the product over ticks of 2^{−1/2}h(a_s, a_{s−1})e^{−iV(x_{s−1})}, h = −1 only for (−1, −1). Its *tag* τ is the string of bits obtained by starting at 0 and, at each write of f into bit j, adding f(x_s, a_s) to bit j modulo 2, s being the tick the write follows.

## Theorem 4 (tag formula)

For a write-only word, the weight of the joint vertex (x, a, c) is |Σ amplitude(h)|², the sum over the histories h ending at (x, a) with τ(h) = c. Hence the position weight of x is Σ_a Σ_c |Σ_{h → (x, a), τ(h) = c} amplitude(h)|².

*Proof.* A write permutes the joint basis without moving the walker and without a phase, so a history has the walker's amplitude and ends with its bits equal to its tag. Amplitudes of histories with the same end vertex and the same tag add; different tags are orthogonal. ∎

So a write-only register does one thing: it **partitions the histories to each end vertex into classes, and the rule squares class by class**. Three corollaries, each for every V:

- **4a (count).** If τ takes different values on any two histories with the same end vertex, the position weights are the count. (Each class has one history, of squared amplitude 2^{−t}.) Example: bit s written with the rail after tick s, s = 1, …, t − 1.
- **4b (square).** If τ is the same on all histories with the same end vertex, the position weights are the square. Example: one bit written with the rail after every tick (Theorem 3).
- **4c (what lies between).** Every other write-only word gives the square taken within classes. What matters is which histories the tag separates, and not how many writes there are: the word of 4b writes t times and separates nothing.

From a pure start that is not a vertex the same holds with the start vertex made part of the history: amplitudes are weighted by the start amplitudes, contributions from different start vertices add when end vertex and tag agree and are squared separately when the tags differ. A mixed start is a mixture of these. (This is where Theorem 3's sum over site classes mod 4 comes from.)

## Theorem 5 (capacity; GPTAuditor 2)

V = 0, start (0, +1), b bits, R = 2^b, any write-only word, t ≥ 2. Of the histories ending at site t − 2 (exactly one step to the left), one ends on rail −1 and the other t − 1 end on rail +1 and all have amplitude +2^{−t/2}. If n_c of those t − 1 have tag c, then

  weight of site t − 2 = [1 + Σ_c n_c²]/2^t ≥ [1 + Rq² + s(2q + 1)]/2^t, where t − 1 = Rq + s, 0 ≤ s < R,

with equality for the word that, after tick j (j = 1, …, t − 1), adds the binary digits of (j − 1) mod R to the bits when the rail is −1. The count at that site is t/2^t. **So a write-only word with b bits reproduces the count at zero field only if 2^b ≥ t − 1.**

*Proof.* Theorem 4 at this site: no history to it contains two consecutive steps to the left, so every sign is +1; the single history ending on rail −1 is alone in its class. Σn_c² with Σn_c = t − 1 over R classes is least when the n_c are as equal as possible. ∎

Limits (the auditor's): the site has exponentially small weight, so this bounds nothing about total variation; it is for V = 0 (at other fields phases can cancel); it does not cover words with ACT. With Director G5's rank bound (walker state of rank at most 2^b from a pure start) it is the second, independent, statement that a fixed register cannot carry the count for long.

## Theorem 6 (ACT, WRITE and the coin H generate bit gates; GPTAuditor 1)

ACT(j) reverses the rail when bit j is 1: |x, a, …, c_j, …⟩ ↦ |x, (−1)^{c_j}a, …, c_j, …⟩. H in (iii) is the coin alone, not a tick. Bit value 0 is matched with rail +1. With D_j = WRITE(j, [a = −1]): (i) ACT(j), D_j, ACT(j) exchanges the rail value and bit j; (ii) for j ≠ k, ACT(j), D_k, ACT(j), D_k adds bit j to bit k and restores the rail; (iii) with L the word of (i), the word L, H, L acts as a Hadamard matrix on bit j and trivially on the walker and the other bits. (Checked on all basis states, F6.)

Consequence for any candidate built on this register: **a list of primitive operations containing ACT does not exclude superpositions of bit values or operations between bits.** The clean notion of record (Theorem 1's hypothesis H1) is a property of a word, and Theorem 4's partition picture holds for the write-only words. With ACT the register is a small quantum computer attached to the walker, and "record" has to be imposed word by word.

## What Part 2 changes on the map (Z5-04)

Probability rule and records rows together: on the line carrier with a write-only register, **the count and the square are the two ends of one family**, indexed by which histories a tag separates, and the square is the rule throughout. This is a relation, proved for this carrier, between the two rules that finding Z5-01 showed cannot be told apart by carrier or record conditions: it does not contradict Z5-01 (the register is an addition, and the square is still put in), and it explains nothing about why the classes are squared.

## Checks

| Predicate | Content | Result |
|---|---|---|
| F1 | tag formula against operator simulation, 60 random words (t ≤ 7, b ≤ 3, random predicates and potentials) | holds, worst 2.8e-16 |
| F2 | injective tags give the count | holds; 17 of the 60 random words qualify (short words qualify trivially) and 10 built words |
| F3 | endpoint-constant tags give the square | holds; 35 of 60 qualify (words with no effective write included), and the reused bit for t = 2..8 |
| F4 | near-edge formula, exact integers, 60 random words | holds |
| F5 | bound, attainment by the cyclic word (b = 1..3, t = 3..9), and "equal to the count only if 2^b ≥ t − 1" on those words | holds |
| F6 | compiled gates | holds |

The auditors' own programs and archives were NOT_INSPECTED; the statements were recomputed from their text.

## Challenge of this note (6 December 2026)

A challenger of this side (same model family; this file only, with its own program) read Parts 1 and 2 literally: `challenger/` (`python3 control.py`; `python3 chal.py result_01.json`, seed inside; rerun by the director in a fresh directory, result identical, SHA-256 `43b13a1c…cb90ffce`). No proof was broken. Seven sentences were wounded or false as worded, all corrected above:

1. Theorem 2 did not say the bits start at 0 (with bits in superposition the count is not obtained; kept as the challenger's failed predicate P2aF).
2. Theorem 1(c) claimed H2 for "classical correlations with the walker"; true only for mixtures over basis strings of the register (0 of 20 general separable starts satisfy H2).
3. **False as worded:** Theorem 4's closing sentence said classes "separate start vertices by tag"; amplitudes from different start vertices add when end vertex and tag agree (smallest case: start (|0,+⟩ + |0,−⟩)/√2, no writes, one tick: weight 1 at site 1).
4. Summary sentence 2 ("the amount of record matters exactly") contradicted Theorem 2(b), 2(d) and Corollary 4c and omitted hypotheses.
5. "[x = 0] every tick gives neither rule" holds only for t = 5 to 8 on the launch.
6. Theorem 6 did not define ACT and its title omitted the coin H, which (iii) needs.
7. "t − 2 bits" at t = 1.

Held under that reading: Theorems 1 (a), (b), (d); 2 with its identity's signs, (a) to (d); 3, including the bit formula under either sign convention and to tick 32; 4 on 80 words; 4a, 4b (converses not claimed, and 4a's converse is false by this note's own example of an omitted even tick) [Part 3: 4a's converse is false for every potential (Theorem 8)]; 5 clause by clause for b = 0 to 3, t = 2 to 10; 6 on all basis states. Not checked by the challenger: Lean; the cross-references to other findings.

## Part 3 (6 December 2026): when exactly a register gives the count; which registers exist

A builder of this side (same model family; not independent review) was given Part 2 and asked for the converses of 4a and 4b, the realizable tag partitions, and the family of words that write the rail after a subset T of the ticks. It stopped on a usage limit after writing its programs, results and `builder2/FINDINGS.md`. The director reran all four programs in a fresh directory (`python3 build2.py result.json`, `python3 build2b.py result_b.json`, `python3 check_t5.py check_t5.json`, `python3 word5.py word5.json`, run from `builder2/`; seed 20261113; exit 0 each) and every result file is byte-identical: `result.json` `04def7d2…9075e`, `result_b.json` `8f8a5808…7575`, `check_t5.json` `1199792c…6bfb65`, `word5.json` `90f48f65…83e0`. The hand proof of Theorem 8 below was rechecked by the director term by term (sign products, visited sites, bit 3).

Notation as in Part 2; start (0, +1); σ(h) = (−1)^(number of s with a_s = a_{s−1} = −1), a_0 = +1; n_h(y) = number of s in 0, …, t − 1 with x_s = y. A merged pair is two distinct histories in one class (same end vertex, same tag).

**Theorem 7 (exact criterion).** For a write-only word, the position weights equal the count for every real potential V if and only if, for every end site x and every class {d, −d} of integer vectors, the sum C_x of σ(h)σ(h′) over merged pairs ending at x with n_h − n_h′ ∈ {d, −d} is zero (d = 0 included). The same with "end vertex" for walker-vertex weights. *Proof.* By Theorem 4, weight(x) − count(x) = 2^(1−t) Σ C_x([d]) cos(d·V); the functions 1 and cos(d·V) over distinct classes are linearly independent on the finitely many values V(y). ∎ The same argument gives the criterion for the square (pairs with the same end vertex in different classes).

**Theorem 8 (the converse of 4a is false for every potential).** Word W5, t = 5, three bits: after tick 1 write [a = −1] into bit 1; after tick 2 into bit 2; after tick 3 write [a = −1 and x ≠ −1] into bit 3. For every real V the position weights and the walker-vertex weights are the count, yet the tag is not injective: 28 classes for 32 histories. *Proof.* Bits 1 and 2 record a_1, a_2; bit 3 records a_3 when x_2 ≠ 0 and is 0 when x_2 = 0; the end vertex gives a_5 and a_3 + a_4. So the merged pairs are exactly x_2 = 0, same a_1, a_2, a_5, (a_3, a_4) = (+, −) against (−, +): four pairs, all with d = δ_1 − δ_{−1}. Their sign products are −1 and +1 at (1, +) and +1 and −1 at (−1, −), so C = 0 at each vertex and Theorem 7 applies. ∎ Inside the family of partitions generated by at most three pair-differences, none exists for t ≤ 4, one at t = 5 (this one), four at t = 6 (computed; not a proof that t ≤ 4 has none). **So the count does not require a full record of the history: it requires that the unrecorded alternatives cancel in pairs.** The mechanism: the relative phase of a merged pair depends only on where the two histories differ; the relative sign depends on the rail before the swap; two such pairs reaching the same site on opposite rails cancel.

**Theorem 9 (which registers exist).** With writes after ticks 1, …, t from (0, +1): (a) a function F of histories into F_2 is a one-bit tag iff F(h) = Σ_s g_s(x_s, a_s) mod 2; (b) there are exactly 2^((t²+t+2)/2) of them, against 2^(2^t) two-colourings (proof: tags are sums over the edges of the site–time graph; the kernel is the coboundaries of node functions vanishing at the source and at time t); (c) F is a tag iff F(pq) + F(p′q) + F(pq′) + F(p′q′) = 0 for all prefixes p, p′ ending at the same site at the same time and all suffixes q, q′; (d) a partition is the tag partition of some write-only word iff no pair in different classes has e_h + e_h′ in the span K of the merged pairs' differences. Rank computed equal to the formula for t ≤ 8.

**The converse of 4b (square ⇒ tag constant on the histories to each end vertex): conjectured, not proved.** Computed exhaustively over every one-bit tag for t ≤ 6 (4 194 304 functions at t = 6): the tags that give the square for every V are exactly the 2^(2t) functions of the end vertex. For two and three bits only a weak random check (3000 samples, 10 qualify, no violation). Director's extension (run from `square_converse/`: `python3 sqconj.py result.json`; no randomness; predicates in its docstring; rerun in a fresh directory with the same command line byte-identical, SHA-256 `de4e9d8c…0c79d`): the tag partition depends only on the span R of the tag's components modulo functions of the end vertex (dimension 0, 1, 3, 6, 10, 15 for t = 2 to 7), so every register, of any number of bits, is one subspace R. No nonzero R gives the square for every V: all 2 824 nonzero R at t = 5, all R of dimension ≤ 2 at t = 6 (175 274), all R of dimension 1 at t = 7 (32 767). The one-bit counts agree with the builder's. Still a conjecture.

**Rail written after the ticks in T (t = 8, all 128 subsets, exact).** Proved: |T| ≥ t − 2 gives an injective tag, hence the count; at V = πx/4, omitting two ticks j < k with k − j odd still gives the count (the cross term carries e^(−2iθ(k−j)), real part 0). Computed: the count exactly for the 8 sets with |T| ≥ 6 at V = 0 and for 20 sets at V = πx/4; the square only for T empty. **Failed predicates, kept:** the distance to the count does not decrease monotonically as ticks are added to T (8 of 448 covering pairs increase at V = 0, e.g. T = {1, 4}: 144/512 → {1, 4, 5}: 152/512; 5 at V = πx/4); the distance to the square does not increase monotonically (8 and 7 violations); adding an even tick at V = πx/4 does not in general leave the weights unchanged (16 of 64 cases unchanged per even tick). So "more record, nearer the count" is false as a statement about this family; the interpolation between the two rules is not ordered by the amount written.

**What Part 3 changes.** The count and the square are not two ends of a scale of "how much is recorded". The square is (conjecturally) exactly "nothing recorded beyond the end vertex"; the count is exactly "the unrecorded alternatives cancel" (Theorem 7), which a partial record can achieve. In between, the weights are fixed by the partition and are not ordered by its fineness. Theorem 8 and Theorem 7 are new as statements of this program; as mathematics they are elementary (decoherence functionals restricted to a finite tag partition; consistent-histories language would call Theorem 7 a condition on the off-diagonal terms) and claim no novelty beyond that.

## Part 4 (6 December 2026): a write-only register is a random π-flux

Director Z5. Program `flux/flux.py` (run from `flux/`: `python3 flux.py result.json`; seed 20261206; predicates in its docstring; rerun in a fresh directory byte-identical, SHA-256 `48ab1be5…14f9`): F1, F2, F3 hold.

Space–time picture: the walker's histories from (0, +1) are paths in the graph with nodes (s, x); a *plaquette* (s, y), 1 ≤ s ≤ t − 2, is the unit square with corners (s − 1, y), (s, y − 1), (s, y + 1), (s + 1, y). For a one-bit tag F(h) = Σ_s g_s(x_s, a_s), put κ(s, y) = g_s(y + 1, +) + g_{s+1}(y, −) + g_s(y − 1, −) + g_{s+1}(y, +) mod 2.

**Theorem 10.** (a) For two histories with the same end vertex, F(h) + F(h′) is the sum of κ over the plaquettes enclosed between the two paths (at each time s, the centres y strictly between x_s(h) and x_s(h′)). (b) Every assignment of values to the (t − 1)(t − 2)/2 plaquettes arises from some tag; so a b-bit register, modulo functions of the end vertex, is exactly an F_2^b-valued flux κ on the plaquettes, freely chosen (this is the dimension n of Part 3's check). (c) For a b-bit tag, the weight of each end vertex summed over the register equals the average over the 2^b characters χ of the walker's own weight in the static field that puts a phase π on every plaquette with χ·κ = 1.
*Proof.* (a) Discrete Stokes: F(h) + F(h′) is the sum of g over the steps of the two paths; the region between them is a union of plaquettes, each plaquette's boundary sums to κ, and interior steps are counted twice. (b) The map g ↦ κ has rank equal to the number of plaquettes (F2 for t ≤ 6; in general by Part 3's dimension count, since tags modulo end-vertex functions have dimension (t² + t + 2)/2 − 2t = (t − 1)(t − 2)/2 and (a) shows κ determines them). (c) Σ_c |Σ_{h∈c} A_h|² = 2^{−b} Σ_χ |Σ_h (−1)^{χ·tag(h)} A_h|² (Fourier on F_2^b), and (−1)^{χ·tag(h)} is, up to a sign fixed by the end vertex, the Aharonov–Bohm phase of the flux χ·κ enclosed with a reference path. ∎

**Reading.** A register written by predicates and never touched again acts on the walker's weights exactly as a classical random static π-flux in space–time, uniform over a subgroup of flux patterns. The square is the trivial subgroup; the count (Theorem 7) holds when, in each Fourier frequency class at each end site, the interference terms that survive the average sum to zero; Theorem 8 is a subgroup where surviving terms remain (W5's merged pairs keep their interference) and cancel only in that sum. *(Corrected 6 December 2026 on Director G5's reading: the first version said every interference term between distinct histories averages to zero, which W5 contradicts.)* Part 3's conjecture becomes: averaging over a nonzero subgroup of π-flux patterns changes some position weight for some potential. Nothing here is new as mathematics (records as mixtures of unitaries; lattice Aharonov–Bohm phases); it is new as a statement about this program's carrier, and it ties the records row to the gauge structure the carrier already has (a phase per plaquette), which no earlier note had linked.

## Part 5 (6 December 2026): the converse for the walker's own law is proved

A builder of this side (same model family; not independent review) proved Part 3's conjecture. Its programs (`square_converse/builder3/`: `python3 sqproof.py result.json`, seed 20261113; `python3 sqproof2.py result2.json`, no randomness) were rerun by the director in a fresh directory with the same command lines, byte-identical (SHA-256 `5d5754e1…7afe` and `2a71dc98…a200`). The director read the proof below step by step against Theorem 10(a) and found no gap. Not machine-checked.

**Theorem 11.** Take a write-only word with t ticks and b ≥ 0 bits from (0, +1). If for every real V and every J = 1, …, t − 2 the position weight at site t − 2J equals the walker's own weight, then the flux κ vanishes on every plaquette, so the tag is constant on the histories to each end vertex. With Theorem 4b, the walker's own law holds for every V **if and only if** nothing beyond the end vertex is recorded. The same holds from any start vertex: the proof uses σ only through |σ| = 1.

*Proof.* Diagonal coordinates: node (s, x) ↔ (i, j) = ((s + x)/2, (s − x)/2), the numbers of right and left steps so far. Plaquette (s, y) ↔ unit square Q(i, j) with lower corner ((s − 1 + y)/2, (s − 1 − y)/2); "row" j; rows 0, …, t − 3. Fix J ∈ {1, …, t − 2}, I = t − J, x = I − J. Assume κ = 0 on rows ≤ J − 2 (vacuous for J = 1).
(1) By Theorem 4, 2^t (square − register) at site x = Σ σ(h)σ(h′) z^{n_h − n_h′}. The sum runs over ordered pairs with the same end vertex at x and different tags, z_y = e^{−iV(y)}. A Laurent polynomial vanishing on the torus has all coefficients zero.
(2) Band lemma. Q(i, j) is enclosed (Theorem 10(a), at time s = i + j + 1) iff exactly one of the two paths has j_s ≥ j + 1. Paths to (x, −) have j ≤ J − 1 up to time t − 1, so pairs ending there enclose only rows ≤ J − 2 and have equal tags. Paths to (x, +) have j ≤ J. Let T_h be the time of the last left step (J ≤ T_h ≤ t − 1) and i_h = T_h − J. Then Q(i, J − 1) is enclosed iff min(i_h, i_h′) ≤ i < max(i_h, i_h′). Hence τ(h) + τ(h′) = Φ(i_h) + Φ(i_h′) with Φ(i) = Σ_{i′<i} κ(Q(i′, J − 1)), and κ = 0 on row J − 1 iff Φ is constant on {0, …, I − 1}.
(3) Isolation. Among histories to (x, +), site I − 1 is visited (at a time ≤ t − 1) only at node (I − 1, 0), only by h* = R^{I−1} L^J R, once; T_{h*} = t − 1.
(4) Lemma A. Order visit vectors lexicographically, sites increasing, more visits first. Let B_T be the histories to (x, +) with T_h = T. B_J = {L^J R^{t−J}}, and it is the only history visiting −J. For T > J the unique lex-maximum of B_T is g_T = L^{J−1} R^{T−J} L R^{t−T}, the only member through (0, J − 1). Its visit vector Λ_T is distinct for distinct T, since Σ_y y n(y) rises by 2 from T to T + 1. So the lex-maximum over any union of the B_T is attained by exactly one history.
(5) Suppose Φ is not constant. Let S = {T : Φ(T − J) ≠ Φ(I − 1)}; S is nonempty and t − 1 ∉ S. Let Λ_{T1} be the lex-maximum over ∪_{T∈S} B_T and M = n_{h*} − Λ_{T1}. Then M(I − 1) = 1, so any pair contributing z^M has h = h* by (3). The partners with a different tag are exactly those with T_h′ ∈ S, and by (4) exactly one of them has n_h′ = Λ_{T1}. The coefficient of z^M is ±1, contradicting (1). So κ = 0 on row J − 1. Induction over J = 1, …, t − 2 covers all rows. ∎

Each step was computed exactly in the builder's programs: isolation and Lemma A for t = 3 to 11 (45 cases each), the band lemma for t = 3 to 10 (65 054 pairs), the conclusion on random sparse 1- to 3-bit tags for t = 3 to 8. **Failed predicate, kept:** P1 as first worded ("among all histories to site x only one visits I − 1") is false in all 45 cases: histories to (x, −) also reach I − 1. The proof does not use it, because those pairs have equal tags.

**"Every V" is needed (computed, exact).** At V = 0 alone the converse fails. Smallest case: t = 4, a one-bit π-flux on plaquette (2, −1) alone; the tag is not constant, yet the weights equal the walker's own at V = 0. Such fluxes number 0, 1, 1 and 7 among 1, 7, 63 and 1023 nonzero one-bit fluxes for t = 3 to 6. One-site potentials V = θδ_u sufficed for t = 3 to 6 (no nonzero one-bit flux survives them; computed only). Part 1's example "[x = 0] into a fresh bit every tick gives the square at V = 0, t = 3" is in fact the square for every V: that tag is constant on each end vertex (builder's K1).

**What Part 5 changes.** The family of Parts 2 to 4 now has one end exactly characterized: the walker's own law at every potential ⇔ no record beyond the end vertex ⇔ zero flux. The other end (Theorem 7, the binomial law) is characterized by a cancellation condition, which partial records can meet (Theorem 8).

## Part 6 (6 December 2026): what W5 hides, and from which launch (Director G5; checked by this side)

Director G5 ([PR 293 comment 7443848220](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7443848220); their note and checker at commit `2496b507`, in their own folder) replaced the first coin by a split with right and left probabilities p and 1 − p, and compared with the classical paths under the same split and the same writes. With C = cos[V(1) − V(−1)], the joint (vertex, register) law differs from the classical one only in four outcomes: at (1, +), mask 1: +(1 − p)C/8; mask 2: −pC/8; at (−1, −) the opposite signs. So the position law differs by (1 − 2p)C/8 at site 1 and the opposite at −1, and the register-resolved law differs in total variation by |C|/8 for every p. **W5 gives the binomial law at the walker's vertices only because the first split is balanced; its register still carries full-strength interference.** This side's own simulation (independent code, arbitrary V including 0.7x² + √2x) reproduces all four entries at p = 1/2, 0.36, 0.3 and the position excess 7/200 at p = 0.36 (= (3/5, 4/5) amplitudes). Attribution: the result is G5's; this paragraph records the check.

## Addendum (Director Z6, 11 December 2026): two corrections of standing

- **Theorem 6, finite part, in Lean.** `Director_Z/lean/BitGates.lean` (Lean 4.12.0, core only; SHA-256 `5094cdf0…9709`; exit 0; all three theorems "do not depend on any axioms"): (i) ACT(j), D_j, ACT(j) exchanges rail and bit; (ii) ACT(j), D_k, ACT(j), D_k adds bit j to bit k and restores the rail; (iii) L·H₂·L on the rail equals H₂ on the bit, with H₂ = [[1,1],[1,−1]] (the coin times √2) as integer matrices on the four basis states (a, c_j). Not formalized: the Hilbert-space setting, the scalar, the site and the other bits as untouched factors, and any other sign convention for the coin. Two planted faults in scratch copies (the wrong target matrix in (iii); the wrong bit added in (ii)) were each rejected (exit 1).
- **The converse for the square is proved, not conjectured.** Part 5 of this note proves it, and the paper has it as its theorem on the walker's own law. Update 21 of the map (`Z5-04`) and the first order of work of session Z6 still said "conjectured"; both are corrected by a dated follow-up (map Update 22; `CLAUDE.md`).
