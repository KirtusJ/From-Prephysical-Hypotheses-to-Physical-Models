# Unnamed successor draft: Form, draft 2 (working text, NOT a candidate, NOT pinned)

Draft 2 (6 December 2026) answers the first internal challenge of draft 1 (two kills under literal readings, five wounds; challenger files in `checks/draft1_challenge/`): a write-only word is now built from ticks; the walker amplitude is defined; Y10 names its start; Y12 no longer says a record can be undone; X3's third rejected alternative is marked a choice; mark row 7 separates consequences from statements about the definitions.

Draft 1 (6 December 2026) restricts the words to write-only words, because with ACT the alphabet compiles a rail–bit swap, a bit CNOT and a bit Hadamard (Z5-10 Theorem 6), so draft 0's X1 rejected alternatives that its own alphabet contains. Draft 0 is kept in the git history.

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Working text of Director Z5 (Claude, Anthropic) as assistance. It becomes a candidate only when a challenger of this side has returned no kill on it; until then it has no name and no standing.

**Nothing here is claimed about the world.**

## 1. Definitions

1. **Joint vertices.** (x, a, c₁, …, c_n): a site x (an integer), a rail a ∈ {+1, −1}, and n ≥ 0 bits, each 0 or 1. The joint space is ℓ² of the joint vertices, with the vertices as an orthonormal basis. A *joint state* is a density operator on it. The *walker* is the pair (x, a).
2. **Walker operations.** Each acts on (x, a) and leaves every bit unchanged.
   - M_V: |x, a⟩ ↦ e^{−iV(x)}|x, a⟩, V a real function on the integers.
   - H: |x, +1⟩ ↦ (|x, +1⟩ + |x, −1⟩)/√2, |x, −1⟩ ↦ (|x, +1⟩ − |x, −1⟩)/√2.
   - S: |x, +1⟩ ↦ |x + 1, +1⟩, |x, −1⟩ ↦ |x − 1, −1⟩.
3. **Bit operations.** For a function f of (x, a) with values 0 or 1 (a *predicate*):
   - WRITE(j, f): |x, a, …, c_j, …⟩ ↦ |x, a, …, c_j ⊕ f(x, a), …⟩.
   - ACT(j): |x, a, …, c_j, …⟩ ↦ |x, (−1)^{c_j}a, …, c_j, …⟩ (the rail is reversed when c_j = 1). ACT is defined only to state what X1 excludes (Y6, Y12); it is not an operation of the candidate.
4. **Words.** A word is a finite list of operations, written in time order from left to right: in "A, B", A is applied first. TICK_V is the three-operation word M_V, H, S. A superscript repeats a word: TICK_V⁸ is 24 operations.
5. **Weights.** For a word with operator U (the product of its operations, the first on the right) and a joint state Ω, the *weight* of a joint vertex v is ⟨v|UΩU*|v⟩. The *position weight* of a site is the sum of the weights of the joint vertices at that site. The *weight of a value of some bits* is the sum of the weights of the joint vertices with that value.
6. **Walker quantities.** For a walker state ρ: q_x = ρ((x,+1),(x,+1)) + ρ((x,−1),(x,−1)) and r_x = 2 Re ρ((x,+1),(x,−1)). B_t is the distribution of the sum of t independent steps, each +1 or −1 with probability ½; B₀ is the unit mass at 0. The *count* from ρ after t ticks is the distribution B_t∗q.
7. **Write-only word.** A word W₀, TICK_V, W₁, TICK_V, W₂, …, TICK_V, W_t, with t ≥ 0 ticks and each W_s a (possibly empty) list of WRITEs. The number t is its number of ticks.
8. **Record.** An occurrence of WRITE(j, f) in a word is a *record of f* if no other operation in the word acts on bit j: there is no other WRITE(j, ·) and no ACT(j). Bit j is then a *record bit* of the word.
9. **Tag and amplitude.** For a write-only word with t ticks from the vertex (0, +1), a *history* is a list of rails a₁, …, a_t; put a₀ = +1, x₀ = 0, x_s = x_{s−1} + a_s; its end vertex is (x_t, a_t). Its *tag* is the bit string obtained from all zeros by adding, for each WRITE(j, f) in W_s, the value f(x_s, a_s) to bit j. Its *walker amplitude* is amp(h) = 2^{−t/2} σ(h) exp(−i Σ_{s=0}^{t−1} V(x_s)), σ(h) = (−1) to the number of s ≥ 1 with a_{s−1} = a_s = −1 (the product of the entries of H along h and of the phases of M_V). The *class* of a history is the set of histories with the same end vertex and the same tag.
10. **Non-selective read of f:** the map σ ↦ PσP + (1 − P)σ(1 − P), P the projection on the joint vertices with f(x, a) = 1.

## 2. Givens

| | Statement | Record | Standing |
|---|---|---|---|
| G1 | Every operation of definitions 2 and 3 is unitary, hence every word; weights sum to one | permutations of the basis, phases, and a unitary 2 × 2 matrix | proved (elementary) |
| G2 | From the vertex (0, +1) with V(x) = πx/4, the position weight of site 0 after TICK_V⁸ is 226/256, and the count there is 70/256 | exact arithmetic by Director G5, replayed; three challengers | exact |
| G3 | Theorems 1 to 9 of finding Z5-10 (Theorem 5 from GPTAuditor 2, Theorem 6 from GPTAuditor 1, Theorems 7 to 9 from a builder of this side) | proofs there; every program rerun byte-identical by the director; Director G5's replay of two instances at eight ticks; one challenger on Theorems 1 to 6 (no proof broken, seven sentences corrected) | proved (elementary); not machine-checked except one lemma (G5's Lean file); no reader outside two model families; no challenger yet on Theorems 7 to 9 |

## 3. Stipulations

Each is a choice. None can be shown false by mathematics; each is listed with the alternative it rejects.

| | Stipulation | Alternative rejected |
|---|---|---|
| X1 | The candidate is: one walker, finitely many bits, and write-only words (definition 7) in which every M_V has the same V | words with ACT, which compile operations between bits and operations putting a bit into a superposition (Z5-10 Theorem 6); a potential that changes during a word |
| X2 | The rule is the weight of definition 5, taken once, after the last operation of the word | taking weights at an earlier place and continuing; the count as the rule |
| X3 | Every run starts in a joint state ρ ⊗ \|0…0⟩⟨0…0\|, ρ a walker state | bits starting at 1 or in superposition (Y7 shows what changes); bits correlated with the walker (a choice: for mixtures over basis strings of the register Y2(b) still holds, Z5-10 Theorem 1(c)) |

## 4. Consequences

In Y1 to Y5 and Y8 to Y11 every word is as in X1 and every start as in X3. Y6 and Y12 are about words outside X1 and Y7 about starts outside X3; they are included to show what X1 and X3 are for, and are statements about the definitions, not consequences of the stipulations.

| | Statement | Standing |
|---|---|---|
| Y1 | **Idle register.** If a word contains no WRITE, every bit has value 0 with weight one and the position weights are those of the walker operations of the word applied to ρ. Example (it has a WRITE, so it illustrates Y2(a), not Y1): from (0, +1), V = πx/4, after TICK_V⁸, WRITE(1, [x = 0]) the value c₁ = 1 has weight 226/256 | proved; exact |
| Y2 | **A record is a read.** Let a write-only word contain records of f₁, …, f_K in K different bits (definition 8); the other operations of the word are arbitrary within X1 and by definition 8 do not act on those K bits. For d ∈ {0, 1}^K let U_d be the operator of the word in which the j-th record is replaced by the projection on f_j = d_j (on f_j = 1 if d_j = 1, on f_j = 0 if d_j = 0) and nothing else is changed; U_d acts on the walker and the other bits. Let Ω′ be the start with the K record bits left out. Then (a) the weight of the joint vertex with walker and other bits at z and record bits at d is ⟨z\|U_dΩ′U_d*\|z⟩; (b) summed over d, the weights of z equal ⟨z\|Ω″\|z⟩, where Ω″ is obtained from Ω′ by the operations of the word with each record replaced by the non-selective read of f_j | proved (Z5-10 Theorem 1); checked: 200 random words, K ≤ 4 (builder); 240 words, K ≤ 3, pure and mixed starts (challenger of ZG4); 12192 cases, K = 1 (challenger of ZG3) |
| Y3 | **The read acts.** From (0, +1), V = πx/4: the position weight of site 0 after TICK_V⁴, WRITE(1, [x = 0]), TICK_V⁴ is 118/256 | exact (Director G5 by two methods; two challengers; builder) |
| Y4 | **The count from t − 1 fresh bits.** For t ≥ 1 let the word be TICK_V, WRITE(1, [a = −1]), TICK_V, WRITE(2, [a = −1]), …, TICK_V, WRITE(t − 1, [a = −1]), TICK_V: t ticks, with the rail written into a different bit after each tick except the last. For every V and every walker state ρ its position weight at y is (B_t∗q)(y) + ½[(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]. These weights equal the count B_t∗q for every t ≥ 1 if and only if r_x = 0 for every x | proved (Z5-10 Theorem 2; the "only if" also by the challenger of ZG4: at t = 1 it forces r_{y−1} = r_{y+1} for all y, and r is summable); checked: 240 cases (that challenger), 100 states (builder), Director G5 on (0, +1) to t = 8 |
| Y5 | **One reused bit.** For t ≥ 1 the word (TICK_V, WRITE(1, [a = −1]))^t, from a walker state ρ supported on a single site (any rail state, pure or mixed), has for every V the same position weights as TICK_V^t from ρ | proved (Z5-10 Theorem 3); exact for t ≤ 10 (builder); 288 cases with t ≤ 12 and non-linear V (challenger of ZG4); Director G5 to t = 32 on (0, +1) |
| Y6 | **What X1 is for (1): the walker's state after each step does not determine the run.** V = 0; ρ the equal mixture of the unit vectors H\|−1, +1⟩ and H\|1, −1⟩. (i) The word H, S, WRITE(1, [a = −1]), ACT(1), S has position weights (site +1: 1). (ii) The word H, S, H, S has position weights (site +1: ½, site −1: ½). (iii) After H, S, WRITE(1, [a = −1]) the state of the walker alone (bit 1 summed out) equals its state after H, S, namely the equal mixture of \|0, +1⟩ and \|0, −1⟩. (iv) Applying ACT(1), S to that walker state tensored with bit 1 in value 0, and likewise with bit 1 in value 1, gives in both cases a walker state equal to the walker state at the end of (ii) | proved by direct computation (GPTAuditor 2); checked by four programs of three authors |
| Y7 | **What X3 is for.** Let bit j be a record bit of a word, and let the start be as in X3 except for bit j. (i) If bit j starts in value 1, Y2 holds with d_j replaced by d_j ⊕ 1 in (a), and (b) unchanged. (ii) If bit j starts in the vector (\|0⟩ + \|1⟩)/√2, every weight summed over bit j equals the weight for the word with that record deleted | proved (Z5-10 Theorem 1 (a), (c), (d)); (i) and (ii) for record bits checked by the challengers of ZG3 and ZG4 and the builder |
| Y8 | **Tag formula.** For a write-only word from (0, +1) the weight of the joint vertex (x, a, c) is \|Σ amp(h)\|², the sum over histories h ending at (x, a) with tag c, amp(h) the walker amplitude of h. Hence: if the tag separates the histories to each end vertex, the position weights are the count; if the tag is constant on the histories to each end vertex, they are the walker's own weights (the square) | proved (Z5-10 Theorem 4, 4a, 4b); 80 words, exact (director); challenger |
| Y9 | **When the count holds.** For a write-only word from (0, +1) the position weights equal the count for every V if and only if, for every end site and every class {d, −d} of visit-count differences, the sum of σ(h)σ(h′) over the pairs {h, h′} of distinct histories in one class that end at that site and have n_h − n_h′ ∈ {d, −d} is zero (σ, n_h as in Z5-10 Part 3) | proved (Z5-10 Theorem 7) |
| Y10 | **The count without a full record.** The write-only word of three bits, t = 5, of Z5-10 Theorem 8, from (0, +1), gives the count for every V with 28 classes for 32 histories. (From the walker state (\|0, +1⟩ + \|0, −1⟩)/√2, which has r₀ = 1, it misses the count by 3/32 at V = 0.) | proved by hand; exact and at random V by operator simulation (two programs) |
| Y11 | **Which registers exist, and how many bits the count needs.** One-bit tags are exactly the sums over the steps of a history of a predicate of the time, site and rail; there are 2^((t²+t+2)/2) of them (Z5-10 Theorem 9). At V = 0, from (0, +1), position weights equal to the count after t ≥ 2 ticks need at least ⌈log₂(t − 1)⌉ bits (Z5-10 Theorem 5) | proved; rank computed for t ≤ 8 |
| Y12 | **What X1 is for (2).** With ACT, a bit written once can later be put into a superposition, and is then no longer a record bit (definition 8): from (0, +1), V = πx/4, writing [x = 0] into bit 1 after tick 4 and applying the compiled bit Hadamard (Z5-10 Theorem 6) after tick 8 gives bit value 1 with weight 5/256 at site 0, the weight of c₁ = 1 changes from 3/8 to 1/2, and the position weights, 118/256 at site 0, do not change | exact (GPTAuditor 1; recomputed by the director) |

## 5. Marks against the eight rows of the map (Z5-04)

| # | Row | Mark | Why |
|---|---|---|---|
| 1 | Kinematics | ADDED (X1, X2) | |
| 2 | Probability rule | ADDED (X2) | Y4, Y8 to Y10 show the count and the square as two members of one family of weights indexed by tag partitions, not ends of a scale (the distance to either is not monotone in the amount written; Z5-10 Part 3). This does not explain the rule and does not exclude the count as a rule (finding Z5-01) |
| 3 | Complex structure | ADDED (X1: M_V has complex values) | |
| 4 | Composition | ADDED (X1), for one walker with bits only | |
| 5 | Dynamics | ADDED (X1) | |
| 6 | Classical limit | not addressed | the working results Z5-07 and Z5-09 concern the walker alone and are not used |
| 7 | Records and measurement | ADDED, with proved consequences Y2 to Y5 and Y8 to Y11 (Y6, Y7 and Y12 show what X1 and X3 exclude) | not obtained: the final taking of weights; that one outcome occurs; bits made of the carrier |
| 8 | Space, time, gravity | SILENT | |

Seven rows are ADDED or not addressed and one is SILENT; none is derived. The bridge to observation is not a row; it is SILENT by decision.

## 6. Known weaknesses

1. The read is moved, not removed: X2 takes weights once, from outside.
2. Nothing can fail against the world.
3. Nothing is new: Y2 is the von Neumann measurement scheme, Y4 is decoherence of the coin, Y5 is an exercise.
4. The bits are put in beside the carrier; they are not walkers and WRITE is not a tick. X1's list is chosen so that the consequences hold; it excludes ACT because ACT would let a written bit be put into a superposition afterwards (Y12), which is a choice about what counts as a record, not a fact.
5. Y4 needs t − 1 bits for t ticks. With n bits and a pure start the walker's state has rank at most 2^n (Director G5), so a fixed register cannot hold the fully recorded state beyond a few ticks.
6. The square is conjectured (not proved) to hold exactly when nothing beyond the end vertex is recorded; Y8 proves one direction only.
7. Fifth text in two days on the same walker. Four named candidates were abandoned; the walker's mathematics held throughout and each loss was in a sentence around it.
