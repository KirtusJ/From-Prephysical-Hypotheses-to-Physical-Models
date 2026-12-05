# Unnamed successor draft: Form (working text, NOT a candidate, NOT pinned)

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
   - ACT(j): |x, a, …, c_j, …⟩ ↦ |x, (−1)^{c_j}a, …, c_j, …⟩ (the rail is reversed when c_j = 1).
4. **Words.** A word is a finite list of operations, written in time order from left to right: in "A, B", A is applied first. TICK_V is the three-operation word M_V, H, S. A superscript repeats a word: TICK_V⁸ is 24 operations.
5. **Weights.** For a word with operator U (the product of its operations, the first on the right) and a joint state Ω, the *weight* of a joint vertex v is ⟨v|UΩU*|v⟩. The *position weight* of a site is the sum of the weights of the joint vertices at that site. The *weight of a value of some bits* is the sum of the weights of the joint vertices with that value.
6. **Walker quantities.** For a walker state ρ: q_x = ρ((x,+1),(x,+1)) + ρ((x,−1),(x,−1)) and r_x = 2 Re ρ((x,+1),(x,−1)). B_t is the distribution of the sum of t independent steps, each +1 or −1 with probability ½; B₀ is the unit mass at 0. The *count* from ρ after t ticks is the distribution B_t∗q.
7. **Record.** An occurrence of WRITE(j, f) in a word is a *record of f* if no other operation in the word acts on bit j: there is no other WRITE(j, ·) and no ACT(j). Bit j is then a *record bit* of the word.
8. **Non-selective read of f:** the map σ ↦ PσP + (1 − P)σ(1 − P), P the projection on the joint vertices with f(x, a) = 1.

## 2. Givens

| | Statement | Record | Standing |
|---|---|---|---|
| G1 | Every operation of definitions 2 and 3 is unitary, hence every word; weights sum to one | permutations of the basis, phases, and a unitary 2 × 2 matrix | proved (elementary) |
| G2 | From the vertex (0, +1) with V(x) = πx/4, the position weight of site 0 after TICK_V⁸ is 226/256, and the count there is 70/256 | exact arithmetic by Director G5, replayed; three challengers | exact |
| G3 | Theorems 1, 2 and 3 of finding Z5-10 | proofs there; builder's program rerun identical; director's program for Theorems 2 and 3; Director G5's replay of two instances at eight ticks | proved (elementary); read by the director; not machine-checked; no reader outside two model families |

## 3. Stipulations

Each is a choice. None can be shown false by mathematics; each is listed with the alternative it rejects.

| | Stipulation | Alternative rejected |
|---|---|---|
| X1 | The candidate is: one walker, finitely many bits, and words made only of M_V (the same V at every occurrence in a word), H, S, WRITE(j, f) and ACT(j) | operations between bits; operations putting a bit into a superposition of 0 and 1; a potential that changes during a word |
| X2 | The rule is the weight of definition 5, taken once, after the last operation of the word | taking weights at an earlier place and continuing; the count as the rule |
| X3 | Every run starts in a joint state ρ ⊗ \|0…0⟩⟨0…0\|, ρ a walker state | bits starting at 1, in superposition, or correlated with the walker |

## 4. Consequences

In Y1 to Y6 every word is as in X1 and every start as in X3. Y7 is about starts outside X3 and is included to show what X3 is for; it is a statement about definitions 1 to 7 and not a consequence of X3.

| | Statement | Standing |
|---|---|---|
| Y1 | **Idle register.** If a word contains no WRITE, every bit has value 0 with weight one and the position weights are those of the walker operations of the word applied to ρ. From (0, +1), V = πx/4: after TICK_V⁸, WRITE(1, [x = 0]) the value c₁ = 1 has weight 226/256 | proved; exact |
| Y2 | **A record is a read.** Let a word contain records of f₁, …, f_K in K different bits (definition 7); the other operations of the word are arbitrary within X1 and by definition 7 do not act on those K bits. For d ∈ {0, 1}^K let U_d be the operator of the word in which the j-th record is replaced by the projection on f_j = d_j (on f_j = 1 if d_j = 1, on f_j = 0 if d_j = 0) and nothing else is changed; U_d acts on the walker and the other bits. Let Ω′ be the start with the K record bits left out. Then (a) the weight of the joint vertex with walker and other bits at z and record bits at d is ⟨z\|U_dΩ′U_d*\|z⟩; (b) summed over d, the weights of z equal ⟨z\|Ω″\|z⟩, where Ω″ is obtained from Ω′ by the operations of the word with each record replaced by the non-selective read of f_j | proved (Z5-10 Theorem 1); checked: 200 random words, K ≤ 4 (builder); 240 words, K ≤ 3, pure and mixed starts (challenger of ZG4); 12192 cases, K = 1 (challenger of ZG3) |
| Y3 | **The read acts.** From (0, +1), V = πx/4: the position weight of site 0 after TICK_V⁴, WRITE(1, [x = 0]), TICK_V⁴ is 118/256 | exact (Director G5 by two methods; two challengers; builder) |
| Y4 | **The count from t − 1 fresh bits.** For t ≥ 1 let the word be TICK_V, WRITE(1, [a = −1]), TICK_V, WRITE(2, [a = −1]), …, TICK_V, WRITE(t − 1, [a = −1]), TICK_V: t ticks, with the rail written into a different bit after each tick except the last. For every V and every walker state ρ its position weight at y is (B_t∗q)(y) + ½[(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]. These weights equal the count B_t∗q for every t ≥ 1 if and only if r_x = 0 for every x | proved (Z5-10 Theorem 2; the "only if" also by the challenger of ZG4: at t = 1 it forces r_{y−1} = r_{y+1} for all y, and r is summable); checked: 240 cases (that challenger), 100 states (builder), Director G5 on (0, +1) to t = 8 |
| Y5 | **One reused bit.** For t ≥ 1 the word (TICK_V, WRITE(1, [a = −1]))^t, from a walker state ρ supported on a single site (any rail state, pure or mixed), has for every V the same position weights as TICK_V^t from ρ | proved (Z5-10 Theorem 3); exact for t ≤ 10 (builder); 288 cases with t ≤ 12 and non-linear V (challenger of ZG4); Director G5 to t = 32 on (0, +1) |
| Y6 | **The walker's state after each step does not determine the run.** V = 0; ρ the equal mixture of the unit vectors H\|−1, +1⟩ and H\|1, −1⟩. (i) The word H, S, WRITE(1, [a = −1]), ACT(1), S has position weights (site +1: 1). (ii) The word H, S, H, S has position weights (site +1: ½, site −1: ½). (iii) After H, S, WRITE(1, [a = −1]) the state of the walker alone (bit 1 summed out) equals its state after H, S, namely the equal mixture of \|0, +1⟩ and \|0, −1⟩. (iv) Applying ACT(1), S to that walker state tensored with bit 1 in value 0, and likewise with bit 1 in value 1, gives in both cases a walker state equal to the walker state at the end of (ii) | proved by direct computation (GPTAuditor 2); checked by four programs of three authors |
| Y7 | **What X3 is for.** Let bit j be a record bit of a word, and let the start be as in X3 except for bit j. (i) If bit j starts in value 1, Y2 holds with d_j replaced by d_j ⊕ 1 in (a), and (b) unchanged. (ii) If bit j starts in the vector (\|0⟩ + \|1⟩)/√2, every weight summed over bit j equals the weight for the word with that record deleted | proved (Z5-10 Theorem 1 (a), (c), (d)); (i) and (ii) for record bits checked by the challengers of ZG3 and ZG4 and the builder |

## 5. Marks against the eight rows of the map (Z5-04)

| # | Row | Mark | Why |
|---|---|---|---|
| 1 | Kinematics | ADDED (X1, X2) | |
| 2 | Probability rule | ADDED (X2) | Y4 shows the count's distribution arising from the rule for one family of words; this does not explain the rule and does not exclude the count as a rule (finding Z5-01) |
| 3 | Complex structure | ADDED (X1: M_V has complex values) | |
| 4 | Composition | ADDED (X1), for one walker with bits only | |
| 5 | Dynamics | ADDED (X1) | |
| 6 | Classical limit | not addressed | the working results Z5-07 and Z5-09 concern the walker alone and are not used |
| 7 | Records and measurement | ADDED, with proved consequences Y2 to Y7 | not obtained: the final taking of weights; that one outcome occurs; bits made of the carrier |
| 8 | Space, time, gravity | SILENT | |

Seven rows are ADDED or not addressed and one is SILENT; none is derived. The bridge to observation is not a row; it is SILENT by decision.

## 6. Known weaknesses

1. The read is moved, not removed: X2 takes weights once, from outside.
2. Nothing can fail against the world.
3. Nothing is new: Y2 is the von Neumann measurement scheme, Y4 is decoherence of the coin, Y5 is an exercise.
4. The bits are put in beside the carrier; they are not walkers and WRITE is not a tick. X1's list is chosen so that the consequences hold.
5. Y4 needs t − 1 bits for t ticks. With n bits and a pure start the walker's state has rank at most 2^n (Director G5), so a fixed register cannot hold the fully recorded state beyond a few ticks.
6. Fifth text in two days on the same walker. Four named candidates were abandoned; the walker's mathematics held throughout and each loss was in a sentence around it.
