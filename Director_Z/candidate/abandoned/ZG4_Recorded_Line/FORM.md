# ZG4 "Recorded Line": Form (DRAFT 0, 5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance. Simulation by Director G5 (OpenAI Codex).

**Nothing here is claimed about the world.** Readers so far are language models of two developers; sub-agents of the drafting director share its model family, and their agreement is not independent review.

## 1. Notation (admits more than the candidate uses)

- **Joint vertices:** (x, a, c₁, …, c_n): site x (an integer), rail a = ±1, and n ≥ 0 bits. The joint space is ℓ² of the joint vertices; a *joint state* is any density operator on it.
- **Walker maps** (acting on (x, a) only): M_V multiplies by e^{−iV(x)}, V real; H is the real Hadamard matrix on the rail; S moves rail +1 one site right and rail −1 one site left. W_V = S H M_V as an operator (M_V acts first).
- **Bit maps:** for a predicate f of (x, a), WRITE(j, f): c_j ↦ c_j ⊕ f(x, a). ACT(j): a ↦ −a if c_j = 1. Other unitary maps on the bits exist (for example a Hadamard matrix on a bit, or a copy of one bit into another) and are named here only so that a stipulation can exclude them.
- **Words are written in time order, left to right:** "A, B" means A is applied first. TICK_V is the word M_V, H, S (so TICK_V acts as W_V). A power such as TICK⁸ repeats the word.
- For a walker state: q_x is its position distribution and r_x = 2 Re ρ((x, +), (x, −)). B_t is the binomial distribution of t fair steps of ±1.

## 2. Givens

| | Statement | Record | Standing |
|---|---|---|---|
| G1 | Every map of section 1 is unitary on the joint space | permutations, and W_V on one factor | proved (elementary) |
| G2 | The walker alone: from (0, +1) with V = πx/4 the squared amplitudes at the origin after 8 ticks sum to 226/256; for every V the count's position distribution is B_t∗q | exact arithmetic by Director G5, replayed; ZG1 Proposition 2 | proved or exact |
| G3 | Theorems 1, 2 and 3 of finding Z5-10 | proofs there; builder's program rerun identical; director's own program for Theorems 2 and 3 | proved (elementary); read by the director; not machine-checked; no reader outside the two model families |

## 3. Stipulations

| | Stipulation | Kind | What it excludes that section 1 admits | Can it fail on its own? |
|---|---|---|---|---|
| X1 | **The world is one walker and a register of finitely many bits. A run is a word, fixed before it is run, in M_V (one V for the whole word), H, S, WRITE(j, f) and ACT(j) only** | ADDED | maps between bits; maps that superpose the two values of a bit; a potential that changes during the word | No. A choice |
| X2 | **Rule.** The *weight* of a joint vertex v for a word U and joint start Ω is ⟨v\|UΩU*\|v⟩, **read once, after the last operation**. Position weights sum over rail and bits; the weight of a register string sums over x and a | ADDED | any read before the end; any rule other than the square (the count is not the rule) | Not by mathematics (G1 makes the weights sum to one) |
| X3 | **Start.** The joint start is ρ ⊗ \|0…0⟩⟨0…0\|, ρ any walker state | ADDED | bits starting at 1; bits in superposition; a register correlated with the walker | No. A choice; Y2 and Y7 show what it is for |
| X4 | **Record.** WRITE(j, f) at some place in a word *is a record of f* if bit j is acted on by no other operation occurrence in the word (no second WRITE, and ACT(j) does not occur) | definition, marked as such | (a definition excludes nothing) | No |

No stipulation of ZG4 can fail on its own. Its breakable content is section 4.

## 4. Consequences

All use X1 to X3; Y2 and Y4 also use X4. Proofs: finding Z5-10.

| | Statement | Standing |
|---|---|---|
| Y1 | **Idle register.** If a word contains no WRITE and no ACT, the bits stay 0 and the position weights are those of the walker alone. From (0, +1), V = πx/4, the word TICK⁸, WRITE(1, [x = 0]) gives weight 226/256 to c₁ = 1 and the same position weights as TICK⁸ | proved; exact (G5; challenger of ZG3) |
| Y2 | **A record is a read.** Let a word contain K records, of predicates f₁, …, f_K into K different bits, at any places, and otherwise any admitted operations that do not act on those K bits. Then (a) the weight of a joint vertex whose K record bits read d₁, …, d_K is the squared norm of the corresponding component of the vector obtained by applying, at each record's place, the projection on f_j = 1 if d_j = 1 and on f_j = 0 if d_j = 0, all other operations unchanged; (b) the position weights equal those of the same word with each record replaced by the non-selective read σ ↦ PσP + (1 − P)σ(1 − P) on the walker and remaining bits, P the projection on f_j = 1 | proved (Z5-10 Theorem 1); checked on 200 random words with K ≤ 4 (builder), 12192 cases with K = 1 (challenger of ZG3), 40 cases (director) |
| Y3 | **The read acts.** From (0, +1), V = πx/4: the origin's position weight after TICK⁴, WRITE(1, [x = 0]), TICK⁴ is 118/256, against 226/256 for TICK⁸ | exact (G5 by two methods; challenger; builder) |
| Y4 | **The count is the square with one fresh bit per tick.** For t ≥ 1, the word TICK, WRITE(1, [a = −1]), TICK, WRITE(2, [a = −1]), …, TICK, WRITE(t − 1, [a = −1]), TICK (t ticks, t − 1 records) has, for every V and every walker start, position weights B_t∗q + [(B_{t−1}∗r)(y − 1) − (B_{t−1}∗r)(y + 1)]/2. They equal the count B_t∗q for every t ≥ 1 if and only if r = 0 | proved (Z5-10 Theorem 2); checked (builder, 100 random states; director, one start, three fields) |
| Y5 | **One reused bit records nothing.** The word (TICK, WRITE(1, [a = −1]))^t, in which bit 1 is written t times (so by X4 no WRITE in it is a record when t ≥ 2), has from every start on a single site, for every V, the position weights of TICK^t exactly | proved (Z5-10 Theorem 3); exact for t ≤ 10 (builder); checked (director) |
| Y6 | **The walker's marginal does not determine the run.** V = 0; start ρ the equal mixture of the vectors H\|−1, +1⟩ and H\|1, −1⟩. The word H, S, WRITE(1, [a = −1]), ACT(1), S has final position weights (site +1: 1). The word H, S, H, S (two ticks) has (site +1: ½, site −1: ½). After the first three operations of the first word the walker's marginal equals its marginal after H, S; and ACT(1), S applied to that marginal with bit 1 fixed at either value gives the walker's final state under H, S, H, S | proved by direct computation (GPTAuditor 2, ZG2-U04); checked (director, two programs; G5) |
| Y7 | **What X3 is for.** With a bit started at 1 (outside X3), Y2(b) still holds and Y2(a) holds with d_j replaced by d_j ⊕ 1. With a bit started in (\|0⟩ + \|1⟩)/√2 (outside X3), a WRITE into it changes nothing and Y2 fails | proved (Z5-10 Theorem 1 (a), (c), (d)); checked (builder; challenger of ZG3 for the first clause) |

## 5. Marks against the eight rows of the map (Z5-04)

| # | Row | Mark | Why |
|---|---|---|---|
| 1 | Kinematics | ADDED (X1) | |
| 2 | Probability rule | ADDED (X2) | the square is put in. Y4 shows that on the joint carrier the count's distribution is produced by the square for a named word; that does not explain the square and does not exclude the count as a rule (finding Z5-01 stands) |
| 3 | Complex structure | ADDED (X1: complex gains) | |
| 4 | Composition | ADDED (X1), for a walker with bits only | |
| 5 | Dynamics | ADDED (X1) | |
| 6 | Classical limit | not part of ZG4 | the working results Z5-07 and Z5-09 concern the walker alone; no consequence here uses them |
| 7 | Records and measurement | ADDED: a stipulated construction with proved consequences (Y2 to Y5, Y7) | not obtained: the final read; that one outcome occurs; a register made of the carrier |
| 8 | Space, time, gravity | SILENT | |

Rows: five ADDED without proved consequences of their own (1 to 5), one ADDED with proved consequences (7), one not addressed (6), one SILENT (8); none derived. The bridge to observation is not a row of the map; it is SILENT by decision.

## 6. Known weaknesses

1. **The read is moved, not removed.** X2 reads once from outside, at the end.
2. **Nothing can fail against the world.** That is the price of ZG1 and ZG2.
3. **Nothing is new.** Y2 is the von Neumann measurement scheme; Y4 is decoherence of the coin; Y5 is an exercise.
4. **The register is put in beside the carrier.** Its bits are not walkers, its writes are not ticks, and X1's list of admitted maps is chosen so that the consequences hold (a Hadamard on a bit is excluded because it would break Y2).
5. Y4 needs as many bits as ticks. A register that is finite and fixed in advance bounds the length of the runs on which the count can appear.
6. Fourth name in two days; see the table in the README.
