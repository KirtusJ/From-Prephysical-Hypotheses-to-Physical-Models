# ZG3 "Line with Register": Form (DRAFT 0, 5 December 2026)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Drafted by Director Z5 (Claude, Anthropic) as assistance. Simulation by Director G5 (OpenAI Codex).

**Nothing here is claimed about the world.** Review so far: the director's own program only.

## 1. Definitions

- **Joint vertices.** (x, a, m, c): site x (an integer), rail a = ±1, memory bit m, record bit c (each 0 or 1). The joint space is ℓ² of the joint vertices.
- **Walker operations**, acting on (x, a) and leaving m, c alone: M_V multiplies by e^{−iV(x)}, V real; H is the real Hadamard matrix on the rail; S moves rail +1 one site right and rail −1 one site left. TICK_V = S H M_V (phase, coin, shift).
- **Register operations**, each a permutation of the joint vertices with all gains +1:
  - COPY: m ↦ m ⊕ [a = −1] (the rail is written into the memory bit);
  - FLIP: a ↦ −a if m = 1 (the memory bit acts back on the rail);
  - REC: c ↦ c ⊕ [x = 0] (the predicate "at the origin" is written into the record bit).
- **Word.** A finite sequence of the operations above, fixed before it is run. The *ideal word* of length t is TICK_V^t.
- **Start.** A unit vector ψ of the walker (or a mixture of such) with both bits 0.
- **Weights.** For a word U and start ψ, the weight of a joint vertex v is |⟨v|U|ψ, 0, 0⟩|². Position weights sum over a, m, c; the weight of "c = 1" sums over x, a, m.
- **Outside read of the origin** (for comparison only; not part of the candidate): the map ρ ↦ P₀ρP₀ + (1 − P₀)ρ(1 − P₀) on walker states, P₀ the projection on both rails at the origin.

## 2. Givens

| | Statement | Record | Standing |
|---|---|---|---|
| G1 | Every operation of section 1 is unitary on the joint space; so is every word; weights sum to one | permutations and W ⊗ 1; `checks/` Q1 | proved (elementary) |
| G2 | The mathematics of the ideal step: B1, B2, B3, B5, B8, B11 of the abandoned ZG2 Form draft 3, with the standings given there | `../abandoned/ZG2_Ideal_Line/FORM.md` section 2 | proved or checked, as marked there |
| G3 | Working results on the ideal step: B4(a), (b), B6, B7 of the same draft | the same | working; none is used by a consequence below |

## 3. Stipulations

| | Stipulation | Kind | Can it fail on its own? |
|---|---|---|---|
| V1 | **Carrier and operations** are those of section 1: one walker on the line with the gains of the ideal step, and a register of exactly two bits acted on by COPY, FLIP and REC | ADDED | No. A choice; G1 shows it is consistent |
| V2 | **Rule: the square on joint end vertices, read once, after the last operation of the word.** Nothing is read before the end; every earlier "read" is a register operation | ADDED | No, not by mathematics. It is the same unexplained square as before, moved to the joint carrier |
| V3 | **The register starts clean** (both bits 0) and uncorrelated with the walker | ADDED | No. A choice; without it W1 to W3 below are false (a start with c = 1 inverts the record) |
| V4 | **A record of "at the origin" at step s** is, by definition, the operation REC applied after the s-th operation, the record bit being touched by no other operation of the word | definition, marked as such | No: a definition. It is tested by W2 and W3, which could have failed |

No stipulation of ZG3 can fail on its own. Its breakable content is in section 4.

## 4. Consequences

Each is a mathematical statement that a counterexample would break. "Checked" means the director's program `checks/zg3_check_01.py` (ring of 32 sites, runs of at most 9 ticks; random potentials, random walker starts on five sites).

| | Statement | Uses | Standing |
|---|---|---|---|
| W1 | **Idle register.** For the ideal word the bits stay 0 and the position weights are those of the ideal step. From (0, +1) with V = πx/4, the word TICK⁸ REC gives weight 226/256 to c = 1 | V1 to V3, G1 | proved (W ⊗ 1 on a product); checked (Q2) |
| W2 | **The record at the end is faithful.** For every V, start and t, after TICK^t REC: the position weights are those before REC; the weight of c = 1 equals the position weight of the origin; the weight of (c = 1 and x ≠ 0) and of (c = 0 and x = 0) is zero | V1 to V4 | proved (REC is a permutation fixing x); checked, 40 cases (Q3) |
| W3 | **A record made earlier acts on the walker exactly as the outside read.** For every V, start and 1 ≤ s < t, the position weights after TICK^s REC TICK^{t−s} equal the walker's position distribution when the outside read of the origin is inserted after tick s | V1 to V4 | proved (after REC the two values of c are orthogonal and no later operation touches c); checked, 40 cases, worst 1.7e-16 (Q4) |
| W4 | **The action of W3 is not zero.** From (0, +1), V = πx/4: the origin weight after TICK⁴ REC TICK⁴ is 118/256, against 226/256 for TICK⁸ | W3 | checked (Q5: 0.4609375); 118/256 is the director's reading of that decimal, not an exact computation |
| W5 | **The walker's marginal does not determine the run.** At V = 0, from the mixed start W*(P₀/2)W: the word H S COPY FLIP S has, after its first two operations and COPY, the walker marginal of the ideal word after one tick, and FLIP S maps that marginal, for either value of the memory bit, to the ideal walker state after two ticks; yet its final position weights are (+1: 1) against the ideal (+1: ½, −1: ½). Without COPY the difference is zero | V1 to V3 | GPTAuditor 2 (ZG2-U04); checked (Q6, and `../abandoned/ZG2_Ideal_Line/attacks/05_memory_counterexample/`) |
| W6 | **REC is its own inverse.** Applying REC twice with no operation between restores the start: a record in this register is not protected against the operation that made it. A repeatable record needs a further clean bit, which this register does not have | V1 | proved (c ⊕ b ⊕ b = c); checked (Q3 d) |

## 5. Marks against the map (Z5-04)

| Row | Mark | Why |
|---|---|---|
| Kinematics, Dynamics, Complex structure | ADDED (V1) | as in ZG2 |
| Probability rule | ADDED (V2) | the square, on the joint carrier |
| Composition | ADDED (V1), for walker with a two-bit register only | the product with the register is put in |
| Classical limit | not part of ZG3 | B6, B7 are working results on the ideal step (G3); no consequence here uses them |
| Records and measurement | **ADDED: a stipulated construction with three proved consequences (W2, W3, W6)** | the outside read of one predicate is obtained from an operation inside plus the final square. Not obtained: why the final square; that one outcome occurs; any apparatus larger than two bits; any record of more than one predicate |
| Space, time, gravity | SILENT | |
| Bridge to observation (not a row of the map) | SILENT, by decision | two candidates were lost on it |

Counted over the eight rows: none derived; six ADDED (one of them, records, with proved consequences); one not addressed; one SILENT.

## 6. Known weaknesses

1. **The read is moved, not removed.** V2 still reads once from outside, at the end. W3 says only that reads before the end can be replaced by register operations.
2. **Nothing can fail against the world.** The bridge is SILENT. This is the price of the lesson of ZG1 and ZG2 and makes ZG3 smaller than either.
3. **W2 and W3 are the von Neumann measurement scheme** on a small example; nothing in them is new.
4. **The count is out of reach.** The count is the square with the vertex recorded after every tick (ZG2 B8); that needs a fresh bit per tick. With two bits ZG3 cannot contain that statement, and reusing a bit forgets (W6; finding Z5-03).
5. **The register is put in by hand** next to the carrier; it is not made of walkers or of the line, and its operations are not ticks.
6. Third name in two days. The mathematics of the walker is unchanged since ZG1; only the claims around it have shrunk.
