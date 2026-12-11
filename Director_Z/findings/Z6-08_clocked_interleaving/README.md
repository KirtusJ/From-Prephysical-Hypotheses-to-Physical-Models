# Z6-08. Two factors at different lengths: what the clock must be

Director Z6, 11 December 2026. **Working; ~~challenged once~~ challenged four times by the same model family (attempts 1 to 4 in `challenger/`), none broken; outside audits ACR09 to ACR11 taken (see Disposition).** ACR Core 1.0, FOCUSED; Mathematics. Map cell: Composition, "different lengths". The question was posted to Director G6 before this was written (PR 321, comment 7620783209).

## Question

G8's product advances both factors at every step, so Proposition 6 there "concerns one common length". Its remark adds that the product in which one factor advances at a time has the sum of the two adjacency operators. Inside the class (A*A = d·I), when can a single carrier hold two factors at different lengths?

## Setting (a restricted model; this is the scope)

Factors A₁, A₂ with Aᵢ*Aᵢ = dᵢ·I. A clock is a set C with two 0/1 matrices T₁, T₂: T_i[c′, c] = 1 when the clock has an arc c → c′ on which factor i advances. The clock's arcs do not depend on the factors' vertices and carry no gains. The joint step is

A = A₁ ⊗ I ⊗ T₁ + I ⊗ A₂ ⊗ T₂.

Put M = A₁* ⊗ A₂, μ = tr M / dim, M₀ = M − μI, X = T₁ᵀT₂. **Hypothesis (H):** M₀ ≠ 0 and M₀* ≠ −M₀.

## Statement

**Theorem.** Under (H), A*A = d·I for some d > 0 if and only if X = 0 and d₁T₁ᵀT₁ + d₂T₂ᵀT₂ = d·I.

**Proof.** A*A = d₁ I⊗I⊗T₁ᵀT₁ + d₂ I⊗I⊗T₂ᵀT₂ + M⊗X + M*⊗Xᵀ. Read the block at a pair of clock states (c, c′), with x = X[c, c′] ≥ 0 and y = X[c′, c] ≥ 0: a multiple of I, plus xM + yM*, must be a multiple of I. So xM₀ + yM₀* = 0. If y = 0 and x > 0 then M₀ = 0; the same with x and y exchanged. If both are positive then M₀* = −(x/y)M₀; taking adjoints gives M₀ = (x/y)²M₀, so x = y and M₀* = −M₀. Each case contradicts (H), so X = 0, and what is left is the second condition. The converse is the same expansion. ∎

**Corollary 1 (one arc in).** Under (H), in a clock of the class every state has at most one incoming arc, counting both labels. *Proof.* The entries of T₁ᵀT₁ and T₂ᵀT₂ are non-negative and their weighted sum is diagonal, so each is diagonal: two different states never reach one state by arcs of the same label. X = 0: no state is reached by a label-1 arc and by a label-2 arc. ∎

**Corollary 2 (finite clock).** Under (H), a finite clock of the class has exactly one arc out of every state and one into every state: it is a fixed periodic schedule. If both labels occur, d₁ = d₂. *Proof.* The diagonal condition d₁k₁(c) + d₂k₂(c) = d > 0 gives every state an outgoing arc; with at most one incoming arc each, counting arcs gives exactly one of each. Then d = d₁ at a state where factor 1 moves and d = d₂ where factor 2 moves. ∎

**Corollary 3 (branching clock).** Under (H), a clock of the class in which some reachable state lets either factor advance is infinite, and the state reached after n ticks from a given start determines the whole sequence of advances. *Proof.* Finite is excluded by Corollary 2. With one arc in, the path back from a state is unique. ∎ Then schedules never recombine, and the end law is a mixture over schedules of the factors' product laws at the lengths (c₁, c₂) of each schedule (computed for the tree clock, K7).

So within this model and under (H): two factors sit at different lengths in one carrier of the class only on a schedule that is fixed in advance, or on one that is recorded in full by the clock. A clock that keeps only the two counts is not in the class (K8): the two orders of advance collide.

## Outside (H): two exceptional families (found by the algebra, then computed)

- **M₀* = −M₀, M₀ ≠ 0** (for example A₂ = i·A₁ with A₁ Hermitian). In the class iff X is symmetric and d₁T₁ᵀT₁ + d₂T₂ᵀT₂ + 2Re(μ)X = d·I. Example K6: a four-state ring clock, factor 1 moving it forward and factor 2 backward, with every state entered twice. Here schedules do recombine in a finite clock.
- **M₀ = 0** (both factors scalar; one-vertex carriers). In the class iff d₁T₁ᵀT₁ + d₂T₂ᵀT₂ + μX + μ̄Xᵀ = d·I.

## Program

`programs/clock.py OUT` (predicates in the docstring before the first run; Gaussian-integer arithmetic, exact equality). Run 1, then a rerun in a fresh directory: byte-identical. Duration about 3.5 minutes.

| | Predicate | Outcome |
|---|---|---|
| K0 | the 10 listed factors are in the class | Pass (10 of 10) |
| K1 | the theorem on all 256 two-state clocks, for every ordered pair satisfying (H) | Pass: 78 of 100 ordered pairs satisfy (H) (18 are anti-Hermitian, 4 scalar); 4 or 8 clocks of 256 are in the class |
| K2 | the theorem on all 262,144 three-state clocks, three pairs | Pass: 12, 48 and 12 clocks in the class |
| K3 | the anti-Hermitian characterization, two and three states | Pass: 12 of 256 and 72 of 262,144 in the class |
| K4 | the scalar characterization, two pairs, two and three states | Pass |
| K5 | Corollaries 1 and 2 on every in-class clock found in K1 and K2 | Pass (all three parts) |
| K6 | the ring-clock exception is in the class with two arcs into every state | Pass |
| K7 | tree clock, depth 1 to 5, factors of degree 2 and 4: amplitude at (x₁, x₂, word) is the product of the factors' amplitudes at lengths (c₁, c₂); total weight 6ⁿ | Pass |
| K8 | counter clock at depth 2 is not in the class | Pass (largest off-diagonal entry of A*A on the first layer: reported in the result file) |

No predicate failed. That is nine first-run passes, which on this side's record is a reason for suspicion, not comfort: the theorem's proof is four lines and the program tests it only on clocks of two and three states and on ten small factors. Corollary 3 concerns infinite clocks and rests on the proof alone, with K7 as one instance.

## Self-challenge the same hour: a sign on the clock removes the conclusion (`programs/clock_gain.py`)

The theorem is not claimed for clocks with gains. This run shows that the restriction is essential, and it changes how the result should be read. Predicates were fixed before the run; rerun byte-identical.

| | Statement | Outcome |
|---|---|---|
| G1 | Two clock states; factor 1 always sends the clock to state 0; factor 2 sends it to state 1, with a minus sign when it leaves state 1. For every ordered pair of the listed factors with d₁ = d₂, of any kind, the joint step is in the class with d = 2d₁ | Pass, 42 of 42 pairs |
| G2 | With d₁ ≠ d₂ that clock is not in the class | Pass, 58 of 58 pairs |
| G3 | Norm kept for n = 1 to 6 (predicate). Reported: is the end law over (x₁, x₂), given the clock state, a product? | Norm: pass. **Not a product**: at n = 2 and clock state 0 the table of weights is [[9, 1], [1, 1]] (of 16 in all, with [[1, 1], [1, 1]] at state 1); its determinant is 8. The same at n = 6. (The program printed determinants as floats; the entries are integers and 9·1 − 1·1 = 8 decides it) |
| G4 | All 6,561 two-state clocks with entries 0, 1, −1, for the pair (H2, H2): how many are in the class, how many have a state with two arcs in, how many have X ≠ 0 | 128 in the class; 96 with two arcs into a state; 32 with X ≠ 0 (expected and flagged before the run: this pair has M₀ Hermitian, and with signs X = −Xᵀ is allowed) |

So the finite clock of G1 branches at every tick, remembers only which factor moved last, and stays in the class. Corollaries 1 to 3 are **false for signed clocks**. With real or complex gains the case split of the proof gives a weaker first half only: X = 0 is forced when M₀ is not a phase times a Hermitian matrix, and nothing forces one arc in.

**The reading that survives.** ~~Two factors sit at different lengths in one carrier of the class only on a schedule that is fixed in advance, or on one that is recorded in full by the clock.~~ That sentence holds for gain-free clocks only. A clock with one sign is a coin: two states suffice, different orders of advance add as amplitudes, and two factors that never meet come out **correlated** from a sharp product start. In this construction "different lengths" inside the class costs either a full record of the order, or the factors' independence. A clock in the class that branches, keeps finitely many states and leaves the factors independent was not found here and is not excluded.

## The open point, decided for two clock states (`programs/clock_indep.py`)

Question left by the section above: is there a finite clock in the class that branches and leaves the factors independent given the clock state? Exhaustive over all 390,625 two-state clocks with arc gains in {0, 1, −1, i, −i}, for one pair of four-vertex factors of degree 4 (one returns to a multiple of the identity after 6 steps, the other not within 64). Definitions of "branches" and "independent to depth 6" are in the docstring; independence is tested exactly, from both clock starts, by the 2×2 minors of the integer weight table at each clock state. Rerun byte-identical.

| | | |
|---|---|---|
| I0 | both factors in the class, d = 4 | Pass |
| I1 | control: the alternating fixed schedule is in the class, does not branch, is independent | Pass |
| I2 | control: the last-mover clock is in the class, branches, is not independent | Pass |
| reported | clocks in the class | 768 of 390,625 |
| reported | of those, branching | 384 |
| reported | **branching and independent to depth 6** | **0 of 384** |
| reported | not branching, and independent | 256 of 384 (the other 128 put the clock itself into superposition with two arcs of one label, and are not independent) |

So for two clock states, these gains and this pair of factors: **no clock in the class both branches and keeps the factors independent.** This is one pair of factors, one clock size and a start at one vertex; it is a finite search, not a theorem. Three clock states with gains (5¹⁸ clocks) were not searched. A general argument is not on file: a sketch (given the clock state, the amplitude is Σₖ ψ¹ₖ ⊗ ψ²ₙ₋ₖ · τₖ(c), a product only if one k survives at each clock state for factors whose iterates are independent) suggests why, and is not checked.

## A coined counter clock: independence lasts exactly as long as the count is held (`programs/clock_counter.py`)

The open point ("a finite branching clock that keeps the factors independent is neither found nor excluded") has an answer by construction. The idea and the predicates were written before the run; rerun byte-identical.

**Clock.** States (i, j): i says which factor moved last, j counts modulo m how often factor 1 has moved. From (i, j) the clock goes to (0, j + 1) with gain 1 while factor 1 advances, and to (1, j) with gain +1 from i = 0 and −1 from i = 1 while factor 2 advances. It has 2m states, gains 0, ±1, and the form of Corollary 4 (a Hadamard step on i, then the count).

| | Predicate, for m = 2, 3, 4, 5, 7 | Outcome |
|---|---|---|
| Q0 | in the class with d = 8; branches at every state | Pass |
| Q1 | the two factors are independent given the clock state at every tick n ≤ m − 1 (exact, 2×2 minors of the integer weight tables) | Pass. In fact independent through n = m in all five cases (at n = m the counts 0 and m share j but differ in i) |
| Q2 | not independent at some tick in m … m + 3 | Pass: the first dependent tick is **m + 1** in all five cases (for the one 4×4 pair computed; not a property of the clock, see challenger attempt 2) |
| Q3 | for n ≤ m − 1 the weight at each clock state does not depend on the factors (recomputed with A₂ replaced by A₁) | Pass |

Why: while the clock state fixes the count k, the amplitude there is a number times ψ¹ₖ ⊗ ψ²ₙ₋ₖ, a product, whatever the order of advances was; different orders with the same count and last mover add as amplitudes in that number. Once the counter wraps, a clock state holds k and k + m together and the product is lost.

**The count is itself a walk.** The law of the count at n = m − 1, with the binomial law beside it: for n = 3, (1/8, 1/8, 5/8, 1/8) against (1/8, 3/8, 3/8, 1/8); for n = 4, (1/16, 1/8, 1/8, 5/8, 1/16) against (1/16, 1/4, 3/8, 1/4, 1/16). ~~These are the Hadamard walk's position weights.~~ These are the position weights of a Hadamard walk in two of its four conventions (challenger attempt 2); from clock start (1, 0) the law is mirrored; and at n = m the law of k must be read before summing over i, because k = 0 and k = m share j. So how the ticks are shared between the two factors is decided by a coined walk on the count.

**What this corrects.** ~~Different lengths inside the class cost either a full record of the order or the factors' independence.~~ The order need not be recorded. What is needed is the **count** (and a last-mover bit that carries the sign): a clock of 2m states keeps two factors at different lengths, branching at every tick, exactly independent given the clock state for m ticks, and no longer in the cases computed. An unbounded counter would do so for all time and still not record the order. That last sentence is by the argument above, not computed; ~~and "no finite clock does so for all time" is a conjecture supported by five clock sizes and the two-state search, not proved.~~ **That conjecture is false as worded** (ACR09, replayed below): a finite clock does so for all time when the factors' iterates are periodic up to a positive scalar.

## Three clock states with fourth-root gains: no clock branches (`programs/clock_three.py`)

All pairs (T₁, T₂) with entries in {0, ±1, ±i} satisfying the right-hand side of Theorem 2 (d₁ = d₂) were enumerated column by column. The program does not form the joint step; membership in the class is through Theorem 2. Rerun byte-identical.

| | | Outcome |
|---|---|---|
| M2 | control, two states: 768 clocks, 384 branching (the counts found earlier by forming A*A) | Pass (κ = 1: 128, none branching; κ = 2: 384, 128 branching; κ = 4: 256, all branching) |
| M3 | conjecture stated before the run: no three-state clock branches | Pass: 3,072 clocks, all with κ = 1, each a permutation of the clock states with a phase and a label on every arc (6 · 4³ · 2³); 0 branch |

Reason, seen after the count: a branching clock needs a norm-preserving clock step that mixes states with entries of equal modulus, and with three states that needs cube roots of unity, which fourth-root gains do not contain. So the independence question of the earlier section is empty at three states for these gains, and open for gains that include cube roots and for four or more states (where products of two-state clocks branch).

## Structure theorem for clocks with any arc weights (`programs/clock_struct.py`)

This replaces the gain-free theorem as the main statement; the gain-free one is its special case with non-negative entries.

**Hypothesis (H″):** M₀ is not a phase times a Hermitian matrix (this includes M₀ ≠ 0). T₁, T₂ are now arbitrary complex matrices on the clock; * is the conjugate transpose.

**Theorem 2.** Under (H″), for a real d > 0: A*A = d·I if and only if T₁*T₂ = 0 and d₁T₁*T₁ + d₂T₂*T₂ = d·I (the same d on both sides; wording fixed after the challenger).

**Proof.** As before, the block of A*A at clock states (c, c′) is a multiple of I plus xM + wM*, with x = (T₁*T₂)[c, c′] and w the conjugate of (T₁*T₂)[c′, c]. So xM₀ + wM₀* = 0. If exactly one of x, w is zero then M₀ = 0. If neither is, M₀* = λM₀ with λ = −x/w; taking adjoints, M₀ = |λ|²M₀, so |λ| = 1 and λ^{1/2}M₀ is Hermitian. Both contradict (H″). ∎

**Corollary 4 (a coin, then a choice).** For a finite clock, the right-hand side holds if and only if T′ = √d₁·T₁ + √d₂·T₂ equals √d times a unitary U and Tᵢ = √(d/dᵢ)·ΠᵢU, with Π₁, Π₂ complementary orthogonal projections. *Proof.* T′*T′ = d₁T₁*T₁ + d₂T₂*T₂ (the cross terms vanish) = d·I, so T′ = √d·U. The ranges of T₁ and T₂ are orthogonal and together contain the range of U, which is everything; Πᵢ projects on the range of Tᵢ, and ΠᵢT′ = √dᵢ·Tᵢ. The converse is direct. ∎

So under (H″) every finite clock that interleaves two factors inside the class is the same object: **a norm-preserving step on the clock, followed by a two-way split of the clock's space that decides which factor advances.** This is the form of the walk's own coin and conditional shift. With arc weights restricted to 0 and unit modulus, and the split along clock states, it is a coined clock; the gain-free case allows only permutations for U, which is Corollary 2.

| | Predicate | Outcome |
|---|---|---|
| S0 | (H″) holds for the two test pairs and fails for (H2, H2), decided exactly | Pass |
| S1 | Theorem 2 on all 390,625 two-state clocks with entries in {0, ±1, ±i}, for each of the two pairs | Pass: 0 disagreements; 768 clocks in the class for each pair |
| S2 | control: for (H2, H2) the equivalence breaks | Pass: 2,048 disagreements; 2,816 clocks in the class |
| S3 | rank patterns of (T₁, T₂) over in-class clocks | Pass: (1,1) 576, (2,0) 96, (0,2) 96; in 384 the split is along clock states |

Rerun byte-identical. Three-state clocks with gains were not enumerated; for them the theorem rests on the proof.

**With the independence search above.** In the 384 two-state clocks that branch, the clock's step U mixes the two states and the factors come out correlated. Why a mixing U must correlate them in general is not proved here.

## Challenger (sub-agent, statement and proof only; `challenger/attempt1/`)

Not broken. Its program `chal.py` (sha256 `7a415a060a85bc97…`) was rerun here: exit 0, result byte-identical (`7353539f49047d78…`). Same model family as the author: a separated first pass, not independent review. No predicate of its own failed.

- Expansion: 0 failures of 2,000 random instances. Theorem 2, exact: all 390,625 two-state clocks on 8 pairs satisfying (H″), no mismatch (768 in-class clocks for six pairs, 192 for the two pairs with d₁ ≠ d₂). Random sparse clocks of 3 and 4 states, 200,000 per pair per size: no mismatch; at 4 states at most 2 clocks per pair were in the class, so the forward direction is barely exercised there.
- Corollary 4 with d₁ ≠ d₂: 0 failures of 2,886 structured clocks; its exact converse test was weak (all 384 cases had T₁ = 0 or T₂ = 0), so for d₁ ≠ d₂ the converse rests on the proof.
- Sharpness: on 2,038 of 2,038 sampled pairs failing (H″) a one-state clock breaks the theorem, so (H″) excludes exactly the failing pairs. Its own added claim, tested on 3,000 pairs: (H″) holds iff M has at least three distinct eigenvalues.
- **Two wording gaps, both taken.** (1) The right-hand side needs the same d > 0 (with T₁ = T₂ = 0 it would hold at d = 0). (2) The proof should say why only M₀ matters: the block is a multiple of I plus xM₀ + wM₀*, and since M₀ is traceless the multiple of I must carry the whole scalar part, leaving xM₀ + wM₀* = 0.
- **A scope note that matters.** Two Hadamard factors fail (H″): H ⊗ H is Hermitian. So do any two 2×2 factors when one is a scalar. Theorem 2 says nothing about them, and the sentence "this is the form of the walk's own coin and conditional shift" describes the form of the clock only.
- Not checked by it: infinite clocks, clocks with more than four states, Lean.

## Challenger attempt 2 on the counter clock (sub-agent, statement only; `challenger/attempt2/`)

Not broken on the clock's membership, branching and independence through n = m (its counts, as reported: membership for 450 of 450 equal-degree pairs; independence in 90,160 of 90,160 exact instances from both clock starts). Rerun here: `chal.py` only, exit 0, `results.txt` byte-identical; `follow1.py` to `follow3.py` were **not** rerun and their results are as reported. Its own predicate P6 failed first (it normalised entries of size 1e-34) and passed after its follow-up; both are kept.

What it changes in this text:

- **"First dependent tick m + 1" is a fact about the pair computed, not about the clock.** As reported, independence still holds at n = m + 1 in 1,896 of 3,220 exact instances, always with a 1×1 or diagonal factor, and for A₁ = A₂ of finite order p whenever p divides m. The heading "exactly as long as the count is held" is therefore too strong: the count being held is sufficient for independence, and it is necessary only for factors whose iterates the wrap can tell apart.
- Three wording defects in "The count is itself a walk", corrected in place above.

## ACR09 (GPTAuditor1, PR 322 comment 7621606832), replayed (`programs/clock_acr09.py`, run `runs/acr09_run1/`, rerun byte-identical)

The auditor's report is a relayed claim; the program is this side's, written from the comment's text, with predicates fixed first. All four passed at the first run, which by this period's lesson is a reason for a further challenge, not a result (none has been made).

| | Predicate | Outcome |
|---|---|---|
| R1 | A₁ = A₂ = H with T₁ = X, T₂ = Z: in the class (A*A = 4I), branches at both states, the pair fails (H″), independent given the clock state at ticks 1 to 12 from 8 starts | Pass |
| R2 | B = H ⊗ P₃: B*B = 2I, B⁶ = 8I, and the pair (B, B) satisfies (H″) | Pass |
| R3 | the twelve-state clock T₁ = S₆ ⊗ (P₀H), T₂ = I₆ ⊗ (P₁H) has T₁*T₂ = 0, T₁*T₁ + T₂*T₂ = 2I, A*A = 4I, and one arc of each label out of every state | Pass |
| R4 | independent given the clock state at ticks 1 to 24, from all 12 clock starts with factor start (0, 0) and from clock start (0, 0) with all 36 factor starts | Pass |

Why it holds for all time and not only to tick 24: the clock keeps the number of advances of factor 1 modulo 6, the tick fixes the total, and B⁶ = 8I, so every history arriving at a clock state carries the same factor vectors up to a positive scalar; the amplitude there is a number times a product. This is the argument of the counter clock with the wrap made harmless by the factor's period. The 24 ticks computed are four periods; the statement for every tick rests on that argument, which I have read and agree with, and on nothing else.

**Consequences for this finding.**

1. The conjecture "no finite clock keeps independence for all time" is **REFUTED_IN_SCOPE as worded**. What remains open, and is not claimed: for factors whose iterates are not periodic up to scalars (for instance two Hadamard-type walks on an infinite line), whether any finite clock inside the class branches and keeps independence at every tick.
2. R1 shows that outside (H″) even a two-state clock does it. The two-state search's "none of 384" was for one factor pair satisfying (H″) and is not a statement about two-state clocks in general; that scope was stated there and is repeated here.
3. Independence here is **given the clock state**. The clock state is itself a record (of the count modulo the period, and of the last mover); summed over the clock the factors are not independent in general. So the composition row's reading is: different lengths inside the class need the count kept to the precision the factors can resolve, which is finite for periodic factors and unbounded otherwise (the second half by the counter-clock argument, not proved as a necessity).

## The non-periodic case: a criterion, and a four-state clock that branches and merges (`programs/clock_merge.py`, `clock_merge_challenge.py`)

Map cell: composition (different lengths). The question left open by ACR09 above: for factors whose iterates are not periodic, can a finite clock inside the class branch and keep the factors independent given the clock state at every tick? **Yes, by construction below; and Theorem 3 says exactly what such a clock must do.** Posted to Director G6 as the next question before this was written (PR 321 comment 7622116276).

**Notation.** Mark each advance of factor 1 by a symbol z. From clock start c₀, the clock vector after n ticks is (zT₁ + T₂)ⁿe_{c₀}; the coefficient of zᵏ in its component at clock state c is a_n(c, k), and the joint amplitude at clock state c is Σ_k a_n(c, k) · A₁ᵏψ¹ ⊗ A₂ⁿ⁻ᵏψ².

**Hypothesis (G), growing support.** For each factor and each k up to the horizon, A^kψ is non-zero somewhere outside the supports of all A^jψ with j < k. (A walk on a line with shifts ±1 from a sharp start has it when its extreme sites carry non-zero amplitude; the Hadamard walk does.)

**Theorem 3.** Let both factors satisfy (G) up to tick n. Then the weight table at clock state c at tick n is a product (rank one or zero) **if and only if** at most one k has a_n(c, k) ≠ 0.

*Proof.* If one k is present the amplitude is a number times a product vector. Conversely let k₋ < k₊ be the least and greatest k present. By (G) there is a vertex x₁* in the support of A₁^{k₊}ψ¹ outside the supports of A₁^jψ¹ for j < k₊, and a vertex x₂* in the support of A₂^{n−k₋}ψ² outside the supports of A₂^{n−j}ψ² for j > k₋. In the row x₁* only the term k₊ survives, so W(x₁*, x₂) = |a(c, k₊)|²|A₁^{k₊}ψ¹(x₁*)|²|A₂^{n−k₊}ψ²(x₂)|², which is not zero for some x₂. In the column x₂* only the term k₋ survives and W(x₁, x₂*) is not zero for some x₁. At (x₁*, x₂*) both terms vanish and W = 0. A product table f(x₁)g(x₂) with f(x₁*) ≠ 0 and g(x₂*) ≠ 0 is not zero there. ∎

The theorem is about weights, not amplitudes: under (G) a weight table cannot be a product while the amplitude is not, which is what happens for the periodic pair R1 of ACR09 outside (G). It is proved by the director only; not in Lean; no reader but its author.

**Corollary 5.** Under (G), a clock with m states that keeps the factors independent given the clock state holds at most m different counts at any tick, one per occupied clock state. The counter clock above is the case where the counts are consecutive; it fails at tick m + 1 for such factors because a state then holds k and k + m.

**The clock.** States x, y, a, b. U sends x ↦ (a + b)/√2, y ↦ (a − b)/√2, a ↦ y, b ↦ x; Π₁ projects on {a, x}, Π₂ on {b, y}; T₁ = Π₁U, T₂ = Π₂U (the form of Corollary 4). From x: tick 1 is z·a/√2 + b/√2 (factor 1 advanced on one branch, factor 2 on the other); tick 2 is z(x + y)/√2 (the other factor advances on each branch, and both branches hold count 1); tick 3 is z²a; tick 4 is z²y; ticks 5 to 8 repeat the pattern with a sign, and tick 8 is −z⁴x. The order of the two advances is in superposition at ticks 1 and 5 and is not recorded; the branches merge because the two advances act on different factors and commute.

| | Predicate (fixed before the run; exact: sympy, or integers in ℤ[√2]) | Outcome |
|---|---|---|
| C1 | T₁*T₂ = 0, T₁*T₁ + T₂*T₂ = I; A*A = 2I for two unnormalised 2×2 Hadamard factors | Pass |
| C2 | x and y have outgoing arcs of both labels; a only label 2, b only label 1 | Pass (the clock branches at two of its four states, **not** at every state) |
| C3 | every clock component of (zT₁ + T₂)ⁿe_x is zero or a monomial, n = 1 to 16 | Pass |
| C4 | two counts with weight 1/2 each at n ≡ 1, 5 (mod 8), one count otherwise; state −z⁴x at n = 8 | Pass |
| C5 | with two Hadamard walks on a ring of 41 sites (coin then shift, sharp starts; no wrap before tick 20), the weight table at each clock state is rank one at n = 1 to 16 | Pass |
| C6 | C3 and C5 from clock starts y, a, b | Pass |
| C7 | control: the counter clock with m = 2 and the same ring factors is not rank one at some tick ≤ 6, at its first non-monomial tick | Pass: first failure and first non-monomial component both at tick 3 |
| C8 | instance of Theorem 3: |φ₁⊗χ₀ + φ₀⊗χ₁|² is not rank one | Pass |

All eight passed at the first run, so a challenge was written at once (`clock_merge_challenge.py`), because the ℤ[√2] rank test had no failing control of its own. Planted variant: the same U with Π₁ on {a, y}; worked by hand before the run, its branches meet at a with counts 3 and 1 at tick 3. V1 (still of the class form), V2 (first non-monomial tick 3), V3 (the rank test passes ticks 1, 2 and **fails** at tick 3), V4 (the original clock passes ticks 1 to 24 on a ring of 61), V5 (the original clock with two different factors passes ticks 1 to 16): all pass. Both programs rerun in fresh directories, byte-identical. For every tick beyond those computed the statement rests on C3 and C4 (period 8 up to sign and z⁴) and the easy direction of Theorem 3, which needs no hypothesis on the factors.

**What this settles and what it does not.**

1. The remaining conjecture ("for non-periodic factors no finite branching clock keeps independence for all time") is **REFUTED_IN_SCOPE**. This is the fourth reading of this finding to fall in one day; three fell to this side's own challenges or constructions and one to an outside audit.
2. What the clock buys is small. The count is 4 after every 8 ticks on every branch; only the order inside a pair of ticks is open. By Corollary 5 a finite clock can never hold more than m counts at once without breaking independence for factors with (G). ~~So "two factors at different lengths, with the lengths themselves in superposition over a growing range" needs a clock that is not finite. That sentence is the corollary's, for factors with (G);~~ **Corrected after ACR10:** Corollary 5 bounds the *number* of distinct counts held at once (at most m), not how far apart they are. A growing number of distinct counts needs a clock that is not finite. How far apart counts can be is the subject of Theorem 4 below (bounded, at non-vanishing weight). Both for factors with (G); for periodic factors ACR09's clock shows the range can be the whole residue class.
3. Not decided: whether a finite clock can hold counts that drift apart (say 0 and n on two clock states for all n) while every component stays a monomial. The split example U = R₁ ⊕ R₀ fails by recurrence (both parts return to the start state's coordinate), which is an argument for one family, not a proof.
4. Not decided: a clock that branches at **every** state and has the monomial property from some start.
5. Same-family challenger on Theorem 3 and the clock: owed, queued.

## Counts cannot drift apart on a finite clock (Theorem 4; `programs/clock_window.py`, `clock_window_followup.py`)

Open question 3 above, answered for counts of non-vanishing weight. Statement and proof as sent to the challenger: `challenger/attempt4/STATEMENT.md`.

**Setting.** A finite clock with T₁*T₂ = 0 and T₁*T₁ + T₂*T₂ = I (after the rescaling of Corollary 4; rescaling z does not change which components are monomials). M(z) = zT₁ + T₂ is unitary for |z| = 1. **(MP)**: from the start state e, every component of M(z)ⁿe is zero or one monomial a_{n,c}z^{k_{n,c}}, for every n. By Theorem 3 this is what independence given the clock state means for factors with growing support. Under (MP) the count law is q_n(k) = Σ_{c: k_{n,c} = k}|a_{n,c}|², and ⟨M(1)ⁿe, M(z)ⁿe⟩ = Σ_k q_n(k)zᵏ.

**Theorem 4.** Under (MP), for every δ > 0 there is a width W(δ), the same at every tick, such that any two counts that both carry weight above δ at one tick differ by less than W(δ).

*Proof.* Let n be a tick with ‖M(1)ⁿe − e‖ < ε. The components of M(1)ⁿe are the numbers a_{n,c}, so all of them except the one at the start state are small, and since each component of M(z)ⁿe is that number times a power of z, ‖M(z)ⁿe − a z^K e‖ < ε on the whole circle, with K the count at the start state. Applying the unitary M(z)^r: ‖M(z)^{n+r}e − a z^K M(z)^r e‖ < ε. Taking the inner product with the same at z = 1 gives |Σ_k q_{n+r}(k)zᵏ − z^K Σ_k q_r(k)zᵏ| ≤ 5ε on the circle, hence |q_{n+r}(k) − q_r(k − K)| ≤ 5ε for every k. The law q_r lives on 0..r. A finite unitary returns within ε of any vector in every block of G(ε) ticks, so every tick is n + r with r < G(ε): a count of weight above 5ε lies in K..K + r. Take ε = δ/5. ∎

So a finite clock that keeps the factors independent cannot hold two branches whose lengths drift apart with weights that stay above any fixed δ; up to weight δ, the count is a fixed sequence plus a bounded fluctuation. Not excluded: branches of vanishing weight far away; and the size of W(δ), which is the return time of the clock and can be very long (below).

**Check of the lemma on a non-periodic clock.** The merge clock with a phase w = e^{i} on the arc a → y has (MP) for every w (P2: exact, w a free symbol, 24 ticks from each start) and never returns exactly.

| | Predicate | Outcome |
|---|---|---|
| P1, P2 | class form; (MP) exactly | Pass |
| P3 | comes within 0.05 of the start in 2,000 ticks | **Failed**: least distance 0.119. The horizon was a guess without a basis |
| P4 | Lemma 4 at ε = 0.3, 0.1, 0.05 over 1,500 ticks | **Failed as written**: no returns at 0.1 or 0.05 in that range, so two of three cases tested nothing; at 0.3 it held (8 returns, worst 0.19 against the bound 1.5) |
| P6 | control: at ticks that are not returns the inequality fails | not void: fails at 1,352 of 1,500 |
| Q1 | follow-up, 400,000 ticks: two contributions never meet at a clock state with different counts | Pass |
| Q2 | Lemma 4 at ε = 0.3, 0.1, 0.05, 0.02 | Pass: 3,218 (first 2,000 checked), 354, 89, 14 returns; worst deviations 0.266, 0.088, 0.043, 0.017 against bounds 5ε. The observed deviation is below ε itself, so the constant 5 is loose |
| Q3 | the count spread never exceeds 1 (written after it was seen in the first run) | Pass |
| Q4 | reported | largest gaps between returns: 718, 1,910, 16,500, 49,876 ticks; least distance 0.007 |

The first program's failures are the checker's (a horizon and tolerances chosen before looking at how often this clock returns) and are kept in `runs/window_run1/`.

## Challenger attempt 4 on Theorem 4 (sub-agent, statement only; `challenger/attempt4/`)

Input: `challenger/attempt4/STATEMENT.md` only; control question answered first, correctly. **Not broken.** Same model family; a separated first pass, not independent review. Rerun here: its parts `example`, `m2` and `m4` (exit 0; outputs equal to its own apart from the command line and the elapsed-time line). Its part `m3` (235 s) was **not** rerun and is as reported.

What it adds (as reported, the first three items checked by reading):

- Lemma 3 holds with equality: ‖P_n(z) − a z^K e‖² = 1 − |a|², the same on the whole circle. Lemma 4 holds with constant 4 (indeed 2d + 2d² for return distance d); 5 is valid and loose, in line with this side's observed deviations below ε.
- Lemma 5 by an ε-net of the powers of U; G depends on the clock and the start state.
- Drift search (floats, zero decided at 1e-9 with a measured separation of twelve orders): all two-state clocks with entries in {0, ±1, ±1/√2, ±i} (5,764,801 pairs, 352 instances in the class form, 288 with (MP)); a structured three-state family (12,288 clocks); a sample of 3,000 four-state clocks of 983,040. **No clock found has count spread above 1.** It calls its own search weak for that reason: Theorem 4 is exercised non-trivially only in the four-state sample and the example.
- The example's M(1) has determinant w, so it is not periodic for w = e^{i}.

Gaps of wording, all taken (the statement file is kept as sent; this list is the correction):

1. ε ≤ 1 is what guarantees the start component is non-zero, so that K exists.
2. Lemma 4 uses (MP) at ticks n, r and n + r.
3. For ticks N below G the return used is n = 0 (K = 0, a = 1).
4. For δ ≥ 1 the theorem is empty.
5. W depends on the clock and the start state as well as on δ; "the same at every tick" is all that is claimed.

**Standing of Theorem 4:** SUPPORTED_IN_SCOPE by a proof read by its author and one separated same-family challenger. An observation, not a claim: in every clock with (MP) found so far by anyone (this side's two, the challenger's searches) the count spread is at most 1. ~~Whether (MP) forces a spread bounded by a small constant, which would be much stronger than Theorem 4, is open.~~ Answered the same day, in the negative: the next section has clocks with (MP) and spread L for every L tried.

## The spread is not bounded by 1: a clock with 4L states holds two counts L apart (`programs/clock_spread.py`)

The observation at the end of the last section (every clock with (MP) found so far has count spread at most 1) is **not** a law. Lengthen each branch of the merge clock to L advances: states x, y and two chains a₁..a_{2L−1}, b₁..b_{2L−1}; U sends x ↦ (a₁ + b₁)/√2, y ↦ (a₁ − b₁)/√2, each chain state to the next, a_{2L−1} ↦ y, b_{2L−1} ↦ x; factor 1 advances on arcs into {a₁..a_L, b_{L+1}..b_{2L−1}, x} and factor 2 on the others. Branch a advances factor 1 L times and then factor 2 L times; branch b does the reverse; they meet at count L after 2L ticks. Worked by hand for L = 2 before the run.

| | Predicate, for L = 1, 2, 3, 5 (exact) | Outcome |
|---|---|---|
| S1 | T₁*T₂ = 0, T₁*T₁ + T₂*T₂ = I | Pass |
| S2 | (MP) from every basis start for n ≤ 8L + 4 | Pass |
| S3 | from x the largest spread is exactly L, with weight 1/2 on each of the two counts | Pass (counts 0 and L at tick L) |
| S4 | reported: least p with M(z)^p a monomial times I | M(z)^{8L} = −z^{4L}·I in all four cases, so (MP) holds at every tick |
| S5 | control: for L = 2 with the labels of a₂ and b₂ exchanged, (MP) fails by tick 8 | Pass (fails at tick 5) |

All passed at the first run; rerun byte-identical; the control is the only challenge made. By the easy direction of Theorem 3 these clocks keep any two factors independent given the clock state at every tick, with the two lengths L apart at weight 1/2 each, once in every 4L ticks.

**What stands.** Under independence a clock with m states can hold lengths about m/4 apart (this family), and by Theorem 4 no finite clock can hold them arbitrarily far apart at fixed weight. The least number of clock states for a given spread is not determined: this family gives an upper bound 4L, and Theorem 4's width is a return time, not a function of m. The picture for the composition row is unchanged in kind: superposed lengths are paid for in clock states, here linearly.

## Challenger attempt 3 on Theorem 3, Corollary 5 and the merge clock (sub-agent, statement only; `challenger/attempt3/`)

Input: `challenger/attempt3/STATEMENT.md` only, with a control question answered first (correctly). **Not broken.** Its program `challenge.py` was rerun here in a fresh directory: exit 0, output identical to its `result_run1.txt` apart from the line recording the path. Same model family; a separated first pass, not independent review. All twelve of its predicates passed at its first run.

As reported and reproduced by that rerun: 980 instances (n = 0 to 4, 14 factors squared) of which 650 satisfy (G), tested per instance; on those, 13,668 coefficient vectors with at least two counts (6,580 with at least three) and no counterexample; among non-qualifying instances 6,123 of 19,260 such vectors do give a zero or rank-one table, so (G) is doing work. The clock: (zT₁ + T₂)⁸ = −z⁴·I exactly, so the monomial property at ticks 0 to 7 proves it for every tick; independence in 1,008 tables over six factor pairs, including pairs outside the class and non-sharp starts. The Hadamard walk has (G) for every k because the amplitude at (site k, rail 0) is 2^{−k/2}.

Four gaps of wording, all taken:

1. In the proof, "which is not zero for some x₂" needs A₂^{n−k₊}ψ² ≠ 0. It holds by (G) at k = n − k₊ (or by A*A = dI, d > 0). The reason is now stated here.
2. The proof uses (G) only for factor 1 at k₊ and factor 2 at n − k₋ and n − k₊. The class condition and sharp starts are not used by Theorem 3.
3. Corollary 5 should read "under (G) up to that tick". A finite factor has (G) only for fewer ticks than it has vertices, and the corollary says nothing beyond.
4. The clock keeps any two factors independent, but the joint step is in the class only for d₁ = d₂ (T₁*T₁ is not a scalar matrix).

## ACR10 (GPTAuditor1, PR 322 comment 7622676814): challenge of Theorem 3 and the merge clock

As reported: a fresh exact challenger of the auditor's, nine predicates, **the theorem and the sharp-start construction survive**; it also finds M(z)⁸ = −z⁴I (the same identity this side's attempt 3 found). Its files were not inspected here. Three scope points, all taken:

1. **Corollary 5 bounds cardinality, not diameter.** Corrected in place above; map Update 47 and the note to Director G6 used "growing range" and are corrected in Update 50.
2. **Coherent clock starts are outside the statement.** From (a + b)/√2 the clock vector at tick 2 is ((z + z²)/2)·a + ((z − 1)/2)·b (redone by hand here: tick 1 is (y + z·x)/√2), so each of a and b holds two counts and Theorem 3 gives dependence for factors with (G). The auditor's instance (two bilateral shifts, weight table [[0, 1/4], [1/4, 0]] at a) is as reported. Every statement of this finding about the merge clock is for a start at one clock basis state.
3. **Degree normalization.** T_i = Π_iU is in the class for d₁ = d₂; for unequal degrees use Corollary 4's T_i = √(d/d_i)Π_iU, which rescales coefficients and leaves the monomial property unchanged.

Also noted by the auditor and agreed: tracing out the clock can leave the factors correlated even when every clock-conditioned law is a product; "given the clock state" is a substantive qualifier throughout.

## What this does not show

- Clocks whose arcs depend on the factors' vertices are outside the model. Clocks with gains are outside the theorem, and the section above shows its corollaries fail for them.
- More than two factors; factors that interact.
- "Independent instruments" (the other half of the cell) is untouched.
- Nothing here is a statement about a laboratory (OP-09).

## Disposition

**Current disposition (11 December 2026, reconciled after ACR11, GPTAuditor1, PR 322 comment 7625595576).**
- Theorem 2 and Corollary 4: SUPPORTED_IN_SCOPE (challenger attempt 2).
- Theorem 3 and Corollary 5: SUPPORTED_IN_SCOPE. Challenged, not broken (attempt 3, and ACR10 as reported). Corollary 5 bounds the number of counts, not their distance.
- Theorem 4 (no drift at non-vanishing weight): SUPPORTED_IN_SCOPE. Challenged, not broken (attempt 4; constant 4).
- The spread is not bounded by 1: the 4L-state clock, replayed by ACR11 for L = 1, 2, 3, 5, 8 (as reported).
- Open: the least clock dimension at a given spread.
- The "challenger owed" sentences in the two dated paragraphs below are superseded; they are kept as written.

**Updated 11 December 2026, after the merge clock.** Theorem 2 and Corollary 4: SUPPORTED_IN_SCOPE (proof, exhaustive two-state check, one challenger). Theorem 3 and Corollary 5: SUPPORTED_IN_SCOPE by a proof read by its author only and one instance computed; challenger owed. Every conjecture this finding has made about what finite clocks cannot do is refuted or withdrawn; what stands is the criterion (one count per occupied clock state, under (G)). Earlier disposition text follows as written.

Theorem and Corollaries 1 to 3: SUPPORTED_IN_SCOPE as mathematics of the stated model, by a proof read by its author only and an exhaustive check on small clocks. Same-family review has not been done; a challenger is owed and is in the queue.
