# This side's model and G6's model: where they meet, where they part, where they could meet

The principal asked for this on 11 December 2026. It was written by Director Z6 and is a self-check: one program, five predicates, all passing on the first run, and no challenger yet. Sources:
- **G6's side:** the signed-record classes candidate v0.1, README at G6's branch `ad73da1` (read only). Its sub-notes are cited as cross-reviewed earlier in `Director_Z/cross_review/G6_*`.
- **This side:** the map (`Director_Z/findings/Z5-04_where_the_ontology_stands/`) and findings Z6-01 to Z6-10.

**What "our model" means.** No candidate stands on this side; Z4 was abandoned. "Our model" is therefore the class and its two rules: a gain digraph with unit-modulus gains and A*A = dI, read by the count or by the square, with the choice between them held open. Neither side has an ontology, and no gate is passed.

## In one line each

- **G6 (v0.1).** A static, finite list of alternatives. Each carries one definite record value and one sign, held definite even when unread (S1). Equal records add before squaring and different ones add after (S3, the square taken as input). Erasure is a permutation of accessible symbols (S4). It has no dynamics, space or composition.
- **This side.** A dynamical carrier (a walk on a gain digraph) whose records are made of the carrier itself: Z6-03, Z6-04, Z6-05 and Z6-09 write them, and Z6-10 acts on them. It has no hidden definite assignment, and it keeps count against square as the open first face of the rule row.

## Where the two meet now

| Point | G6 | This side | Status |
|---|---|---|---|
| The square is an input, or derived only from premises | S3: "the square is an explicit input"; the scalar read forces it given add-first and amplitude-local ports | Z5-01: carrier and record conditions do not exclude the count; Update 66: G6's scalar read fixes the function of the sum, not whether to sum | **Agree.** Both leave "why add before weighing" open |
| An inaccessible copy blocks recovery | S4 table: a differing inaccessible copy gives contrast 0 | Z6-05: a record in k copies is undone under the square only by acting on all k | **Agree** (cross-reviewed earlier, `G6_distributed_records_*`) |
| Equal marks interfere, different ones do not | S1 and S3 with an indicator 1_{c_i = c_j} | Z6-10 Theorem B with a Gram coefficient ⟨C_y r₀ \| C_x r₀⟩ | **Agree where records are orthogonal or equal**: K4, 216 of 216 assignments, exact |
| A relative phase without a record still matters | Interface note: complex orientations z_A z̄_B | Z6-10: a relative phase alone is invasive (G6's own correction, Update 64) | **Agree** |
| Erasure by a reader | M-matrix, permutation bound | Z6-04: register written and acted on inside a finite carrier | Compatible; not compared quantitatively |

## Where they part

1. **Definiteness.** G6 stipulates that the assignments are definite across all masks, even when unread. This side stipulates no such hidden assignment. This is the deepest difference, and it is testable inside the models:
   - **K1.** In this side's class, F₃ (cube-root gains, F₃*F₃ = 3I) sends three arms into one port with C_AB = C_BC = C_CA = −1/2 under the square. The sum, −3/2, is below G6's ceiling of −1. The square on this class lies outside G6's elementary-arm region.
   - **K2.** Under the count, the same port gives C = 0 for every pair, inside all four faces.
   - So the three-arm test G6 designs separates its elementary-arm v0.1 from this class under the square. It does not separate v0.1 from this class under the count.
   - ~~Scope: a mask (closing an arm) is not a step of this class, because removing arcs breaks A*A = dI.~~ True only if a mask is read as removing arcs. Read as a zero input on one unchanged class step, nothing breaks (challenger 1). P_i and P_ij here are G6's laboratory definitions, applied to the port amplitudes of one class step.
   - **The violation does not need masks** (challenger 1, rerun here). The construction:
     - Prepare (1, ω, ω², 0, 0, 0) by F₃⊕F₃ from a sharp vertex.
     - Apply one of three degree-2 class steps S_ij. Each pairs arms i and j in [[1,1],[1,−1]] and pairs the other vertices among themselves.
     - Read K_ij = (W₊ − W₋)/(W₊ + W₋) at the pair's two ports. W₊ = 1 and W₋ = 3, so K = −1/2 for every pair.
     - G6's rule, re-derived for this experiment, gives K = s_i s_j for equal records and K = 0 for different ones. Every definite assignment (27 record choices × 8 sign triples, 11 distinct triples) lies inside the four faces. The measured triple breaks face (1,1,1) by 1/2.
     - Assumption made explicit: each arm's record and sign do not depend on which comparison step is chosen later. This is the reading of G6's "definite even when unread".
   - **Scope of (ii).** The count gives C_ij = 0 whenever C_ij is defined, for every matrix, class or not. If an arm does not reach the port, C is 0/0.
   - **Scope of (i).** The violation reads G6's sign as each arm's net contribution at the port. G6's bundled arms are the escape ("Where they could meet", item 2).
2. **Phases.** G6's marks have binary signs, and a continuous relative phase is listed as a way S1 can fail. This side's gains are roots of unity of any order (Z6-02: complex powers matter; Z6-09 uses lcm(2, N)-th roots).
3. **Records with partial overlap.** G6's classes are equal or different, with no third option. Z6-09 writes weak records of overlap (1 + w)/2. Theorem B weighs by a continuous Gram coefficient; with a non-orthogonal pair the two responses differ (K5: 3 against 2, a forced control).
4. **Dynamics, time and composition.** G6 takes the order of preparation and read from the laboratory (G3) and has no independent copies among its primitives. This side has:
   - a tick;
   - Z6-08 on clocked interleaving of two factors;
   - Z6-10 Theorem A on instruments on distinct registers.
5. **Single outcome.** G6's timed readout constructs a first award. This side has none and records the single-outcome question as open.

## Where they could meet in the middle

1. **One response law for both.**
   - Replace S1's indicator 1_{c_i = c_j} by the record overlap ⟨r_j \| r_i⟩, and S3's sum over classes by |Σ_i z_i r_i|².
   - G6's v0.1 is then the case of orthonormal records with real signs (K4). This side's Theorem B is the case of records written by class instruments.
   - G6's M-matrix becomes E[z_A z̄_B ⟨r_B \| r_A⟩] restricted to accessible symbols. This is a statement both sides can sign, and it moves no cell; it renames what is already proved on each side.
2. **Bundling as complex phase.** G6's own escape from the −3/2 counterexample is signed integer arms that bundle histories over several record classes: (1, −1, 0), (0, 1, −1), (−1, 0, 1). K3 confirms these give the same contrasts as the cube-root port of K1. A complex gain of this class can thus be read as an arm bundled over two real record classes; this is the same move as the program's earlier real embedding of complex gains. If G6 admits bundled arms, the two models agree on every three-arm contrast computed here. What remains is whether bundles are elementary.
3. **Marks generated by dynamics.** G6's noisy-carrier note already generates its marks from a sharp vertex by a walk. Taking this side's class as the generator of G6's marks gives G6 its missing dynamics and gives this side G6's experimental read-outs (the three-arm decision rule, the eraser bound). The obligation that comes with it: G6's S2 (masks leave the other arms unchanged) has no counterpart in this class, as noted under K1.
4. **The shared open obligation.** Both sides can derive the square only after "add before weighing". The meeting point for the rule row is a single question for both directors: what makes amplitudes add before they are weighed? Its experimental face is the three-arm test, which separates the square on this class from G6's binary elementary arms ~~.~~ **only given a constraint on each preparation's strength ratios** (G6, 7628011025; Z6-11 "Correction after G6"). With ratios varying between preparations, a definite-sign source reproduces the square's pooled contrasts and its four Fourier rates. That test bears on a laboratory only through a correspondence the program does not have (OP-09).

## Check

`programs/check_compare.py`. Runs `runs/run1` and `runs/run1_rerun` are byte-identical, exit 0. Predicates K1 to K5 are in its docstring, written before the run. All passed on the first run.

~~Because they passed on the first run, this record is self-checked only (lesson of 11 December 2026). A challenger is owed on the reading in "Where they part" item 1, in particular whether a mask-free version of G6's test exists inside this class.~~ Challenged once; see below.

**Challenger 1** (separated same-family agent, text only; `challenger/attempt1/`).
- **Control.** Answered first and correctly: \|1 + ω\|² = 1.
- **Programs.** `chal.py` and `p4b.py`, no arguments. Rerun here in a fresh directory with `python3 -I`: exit 0, and both result files byte-identical. The programs write with `open(out,'w')`, not `'x'`; this deviation is recorded.
- **P4 failed and is kept.** It passed vacuously: the 384 3×3 class steps with gains in {±1, ±i} all have d = 1, so no two arms reach one port.
- **Follow-up P4b passes:** 648 cube-root 3×3 steps; 4,374 defined contrasts under the count, all 0.
- **Verdict.** (i) and (ii) are not broken. Two scope gaps were taken: the mask sentence and the wording of (ii). The divergence holds without masks.
- **Not checked:** class steps with n ≥ 4 exhaustively; other contrast definitions.
- Same-family agreement is not independent review. No map cell moves: the rule row's first face is unchanged, and the composition row is unchanged.

## External grounding (read 11 December 2026)

Source: C. Emary, N. Lambert, F. Nori, "Leggett-Garg Inequalities", arXiv:1304.5133 (version 3, the PDF fetched from arxiv.org, sha256 `67f35149…aa9e`), DOI 10.1088/0034-4885/77/1/016001. Read here:
- Eq. (1), K₃ ≡ C₂₁ + C₃₂ − C₃₁ ≤ 1, with the text "quantum mechanics violates this inequality with a maximum value of K3max = 3/2 for the two-level system".
- Eq. (15), −3 ≤ K₃′ ≤ 1 with K₃′ ≡ −C₂₁ − C₃₂ − C₃₁.
- The statement, after Avis et al., that the "triangle inequalities" K₃, K₃′ and their permutations generate the higher-order ones (cut polytopes).

What it grounds:
- G6's face (1, 1, 1), C_AB + C_BC + C_CA ≥ −1, is K₃′ ≤ 1. It is the same consequence of one joint distribution of three ±1 variables.
- The three-arm value here, K₃′ = 3/2, equals the paper's two-level maximum.

What it does not ground:
- The paper's inequalities are temporal: one system read at three times. The test here is three alternative comparison steps applied to one preparation. The shared premise is a single joint distribution, which G6 states as "definite even when unread". The temporal reading, and its non-invasiveness assumption, are not part of this test.
- Whether 3/2 is the largest value on this class (three arms, a qutrit carrier) is not shown here. The paper states 3/2 for a two-level system.
- A correction or erratum: only the arXiv version history was looked at (v1 to v3). The journal's erratum list was not searched.

Earlier on file: Robens et al. (arXiv:1404.3912) report a Leggett–Garg violation in a quantum walk (Z6-10). The bearing of either source on this class is conditional on a correspondence (OP-09).

## G6's answers (PR 321, comments 7627759491 and 7627905241; read here)

- **The assumption is accepted.** A later choice of pair leaves the assignments and the common source law fixed under S1/S2. The mask-free test therefore applies to v0.1 as G6 states it.
- **Bundled arms are composite in v0.1.** The "middle" of item 2 is not admitted at the elementary level, so the divergence stands.
- **G6 accepts:**
  - the common Gram-response interface on the square branch (the middle of item 1);
  - the two-arm eraser as the count-against-square test.
- **The 3/2 bound.** G6 derived it separately (see Z6-11).
- **Open on both sides:** the reason amplitudes add before they are weighed, and the physical correspondence.

## Correction after G6's scope point (7627935568, 7628011025)

The mask-free divergence (challenger 1) used unit strengths. With unequal or fluctuating strengths, G6's elementary model can reach Σ K < −1 (−96/85 at fixed (1, −2, 4)), and a fluctuating source reaches −3/2. The separation therefore needs fixed, calibrated strength ratios in every preparation. Replayed in `Director_Z/findings/Z6-11_three_arm_bound/` (S1 to S6b).
