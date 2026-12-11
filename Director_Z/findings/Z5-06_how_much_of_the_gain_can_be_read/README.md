# Z5-06: How much of the gain can be read

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. **Status: working finding, not issued. Challenged and extended after this opening was written: see the challenger section and the auditor additions below, which narrow R1's statement on weights and add W1–W5; read those before using R1–R4.** Bears on row 2 of [the map](../Z5-04_where_the_ontology_stands/README.md). No gate is passed.

## Question

Row 2 of the map holds two unexplained choices: count or square, and which character class. With the square held fixed, how much of a walk's gain can be made a record before the step stops preserving the norm, and what is left of the class choice afterwards?

## What was already known (overlap stated first)

G10's signed-lift corollary (`cor:lift`, body.tex lines 145–169) proves, for cyclic gains of even order at degree two, that with the sheets as records the rule is unique and nothing is left to select. What follows adds: any subgroup H of any finite abelian gain group, any degree (at the level of the step matrix), and a negative result at degree three. It is a generalization of that corollary and a limit on it, not a new mechanism.

## Statements

Setting: a carrier D with gains g in a finite abelian group G, in-degree d at every vertex; A_χ the matrix with entries χ(g(y,x)) on arcs; U(D) the set of characters χ with A_χ*A_χ = dI. "Reading the gain modulo H" means carrying the class of the accumulated gain in G/H as a record register and using ψ on the gain.

**R1 (reading modulo H).** The step on C^(V × G/H) built from ψ preserves the norm if and only if ψ·H^⊥ ⊂ U(D). When it does, event weights depend on ψ only through its restriction to H.
*Proof.* Fourier transform over G/H. The characters of G/H are H^⊥, and the step is block diagonal with blocks A_(ψχ), χ ∈ H^⊥. A block-diagonal map is a multiple of an isometry exactly when every block is, with the same constant. Two characters with the same restriction to H differ by an element of H^⊥, which permutes the blocks; the record register is summed over in a weight. ∎

**R2 (reading everything).** H = {0} is never norm-preserving for d ≥ 2: H^⊥ contains the trivial character, whose block is the count's matrix (this is Lemma C of Z5-01, `LemmaC.lean` there).

**R3 (degree two).** At d = 2 every orthogonality condition has two terms, χ(a) + χ(b) = 0, so U(D) = {χ : χ(δ_i) = −1 for all i} for the differences δ_i. If non-empty this is one coset ψ·L^⊥ of the annihilator of L = ⟨δ_i⟩. By R1 the gain can be read modulo H exactly when H^⊥ ⊂ L^⊥, that is H ⊃ L; the largest record is the gain modulo L. After reading it every admissible class gives the same weights, and what remains of ψ is its restriction to L, fixed by χ(δ_i) = −1: a sign on each generator. This is the signed lift, for any abelian G.

**R4 (degree three, negative).** If some pair of columns shares exactly three rows (a three-term condition) and U(D) is non-empty, then U(D) is not a coset of any subgroup.
*Proof.* Complex conjugation preserves A*A = dI, so U = U^(−1). A three-term sum of roots of unity vanishes only when the terms are a rotated triple 1, ω, ω², so for χ ∈ U some difference δ has χ(δ) = ω, hence χ³(δ) = 1 and the cube χ³ fails that condition: χ³ ∉ U. If U = χL with L a subgroup, χ^(−1) ∈ U gives χ^(−2) ∈ L, hence χ² ∈ L and χ³ ∈ U. Contradiction. ∎
So at degree three reading cannot absorb the class choice the way it does at degree two: the admissible classes are a union of cosets (at least χ and its conjugate), and R1 applies only to the largest H^⊥ that fits inside. A conjugate pair gives equal position weights (the amplitudes are complex conjugates), so on the three-vertex carriers tested the residue that matters is whatever lies beyond conjugation; that was not measured here.

## Evidence

| Program (no arguments, exit 0) | Result file | What it checks |
|---|---|---|
| `z5_06_check.py` sha256 `3ca285bc…7429` | `z5_06_result.json` `e23b8341…ef1c` | R1, R2 on all two-vertex d = 2 carriers, Z_K, K = 2, 3, 4, 6, 8 (qualifying 8/16, 0/81, 192/256, 648/1296, 3584/4096); the auditor's carrier g = [[0,0],[1,5]] in Z_8: readable modulo 4, all four odd classes then give weight 2 |
| `z5_06_coset.py` `e4f1cfbb…c732` | `z5_06_coset_result.json` `094739c5…7d27` | R3: 200000 sampled n = 4 carriers in Z_8, 9023 qualify, 0 non-cosets. Its Q2 (d = 3, 4552 and 4610 qualifying, 0 non-cosets) **met almost only two-term conditions and says nothing about R4**; kept as run |
| `z5_06_three_term.py` `21f0581b30cc97ae748d2b63be9cb85f5dc8c39f233a6fd0403276b473141afa` | `z5_06_three_term_result.json` `085b21d7a6f505e374f6e4c28bf0ecdcd60e0be1c7802402402f2dfb652caa09` | R4: exhaustive n = 3, d = 3, normalized gains in Z_3, Z_6, Z_9, Z_12: 2, 32, 164, 512 qualify; none is a coset; all satisfy U = −U |

Q2 of the second program is a failed design, not a failed predicate: the sample did not contain the case in question. It is kept, and the third program was written after reading it.

## Limits

- R1 is proved at the level of the step matrix. That the read carrier satisfies G10's remaining consistency hypotheses was not rechecked.
- Event weights were compared for events of length 2 to 3 on two-vertex carriers only.
- Not sent to a challenger or to Lean yet. Sub-agents share this director's model family.

## What it changes on the map

Row 2, second choice (character class): at degree two it is not an independent choice once the gain is read as far as the square allows; that was G10's signed lift and now holds for any abelian gain group. At degree three it is an independent residue at least up to conjugation, and reading cannot remove it. The first choice (count or square) is untouched: R2 says only that the square cannot survive a full record of the gain, which is Lemma C again.

## After the challenger (4 December 2026)

A challenger (same model family; not independent review) attacked R1–R4 from the statements alone with its own programs, in `challenger/`. The director reran both programs in a fresh directory: exit 0, result files byte-identical (`result_run1.json` sha256 `66f47864…b8e6`, `result_b_run1.json` `fd98e308…a022`; commands `python3 chal06.py 20261204 result_run1.json`, `python3 chal06b.py result_b_run1.json`). Its control was answered correctly ({1, 2}). Carried upward:

- **R1, the equivalence: stands** (21060 carrier–subgroup–character triples over ten groups including non-cyclic ones and subgroups that are not summands; 999 norm-preserving; no failure either way).
- **R1, the weights: NARROWED, and the proof given above is not the right one.** The claim holds for a start that is a basis state of the record register and for events that are diagonal in the vertex-and-register basis (whether or not they condition on the register). It fails for a start superposed over the register (witness: Z_2, gains [[0,0],[0,1]], H = {0}, ψ = 0 against 1, one step: 2.050 against 3.157). The working reason is S_(ψλ) = Λ S_ψ Λ⁻¹ with Λ = diag λ(c) for λ ∈ H^⊥, which needs neither norm-preservation nor a sum over the register. "When it does" in R1 is superfluous; "the record register is summed over" is withdrawn as the reason.
- **R2: stands**, with wording: it is ψ·H^⊥, here all characters, that contains the trivial character. Finite vertex set assumed.
- **R3: stands with two gaps now stated.** (1) "Readable modulo H exactly when H ⊃ L" needs U(D) non-empty in the same sentence. (2) Scope: in the samples every qualifying degree-two carrier was a union of 2 × 2 blocks (n even; no qualifier at n = 3 or 5), so R3 is a statement about those. "A sign on each generator" should read: the value −1 on each column difference is forced; no choice remains.
- **R4: stands**; the proof does not use d = 3, only a three-term condition. Converse on what qualified: degree-three carriers whose columns share two rows only (all at n = 4) gave cosets in all 1647 cases. **New, degree four:** U(D) need not be a coset even without three-term conditions (witness over Z_2 × Z_4 in `result_b_run1.json`, U of size 3).
- **Conjugate pair: NARROWED.** Equal weights need a real initial state (witness in the result file for a complex superposed start).
- Failed predicates kept in the challenger's files: P1b_iii, P6_iii, P5. Not checked: Lean; G10's consistency hypotheses; connected carriers mixing two- and three-term conditions (none qualified in 60000 samples).

## After GPTAuditor 2 (2-U01-V, comment 7424792845 on PR 318, 4 December 2026)

All eight checkable claims of the auditor's review were rechecked with the director's own program `z5_06_auditor2_check.py` (`python3 z5_06_auditor2_check.py`, exit 0, eight predicates True, `z5_06_auditor2_result.json`). The auditor's scripts are not in the repository and were not run. Accepted and carried upward:

- **Degree ≤ 3, sharpened (auditor's statement; proof read and agreed).** If U(D) is non-empty, every column-pair overlap has two or three terms and no proper vanishing sub-sum, so the whole overlap must lie in one coset of H. Hence for every ψ ∈ U(D) the readable subgroups are exactly H ⊃ L, with L generated by the differences within overlaps; G/L is the unique maximal record at degree two **and three**, and U(D) is a union of cosets of L^⊥. This replaces R3's degree-two-only statement and closes the gap left by the degree-three sampling. Checked on 1298 carriers (34 qualify, 74 carrier–character pairs, no exception).
- **A connected carrier mixing two- and three-term overlaps exists** (Z_6, seven vertices; U = {1, 5}; no proper record readable). The challenger's sample of 60000 had found none.
- **Degree four: the maximal record is not unique, and admissible records need not combine.** On the challenger's Z_2 × Z_4 witness, for ψ = (0,2) the minimal readable subgroups are H₁ = ⟨(0,1)⟩ and H₂ = ⟨(1,1)⟩, incomparable; their intersection is not readable (an event of weight 2 extends to weight 10, not 8); and one event has weight 0 under the first record and 2 under the second. Reproduced exactly.
- **Degree three: the residual class choice can be more than conjugation and can show in weights.** Bipartite carrier over Z_3 × Z_3: U has four characters, no proper record is readable, and one three-mask event from a sharp start has weight 1 for ψ = (1,1) and 4 for ψ = (1,2). This is the measurement the R4 paragraph said had not been made.

Consequence for the map: optimizing the record does not remove the other two choices of row 2. At degree two and three the record is forced (G/L) once the square and a class are given; at degree four even the record is a choice; and at degree three the class is a choice with observable consequences. Recorded as Update 8 of Z5-04.

## After GPTAuditor 2's second review (2-U01-W, comment 7424938727, 4 December 2026)

The auditor extends sharp quotient records to coherent tags that carry the gain through a unitary representation. Rechecked exactly by the director on the degree-four carrier (`z5_06_auditor2_W_check.py`, exit 0, six predicates True, `z5_06_auditor2_W_result.json`; the auditor's scripts are not in the repository and were not run). The general statements W1, W2 and W5 were read and their proofs agreed with (block decomposition over the tag's characters; the group-covariant measurement bound, which is Eldar and Forney's known result; convolution of tag measures); only their instances on this carrier were computed here.

- **W1.** A coherent tag with character weights p gives a norm-preserving step iff supp(p) ⊂ U(D) (in total-character labels). For position-only events from a sharp start the law is the mixture Σ p_χ (square law of χ); a coherent tag and a classical lottery over classes with the same weights cannot be told apart by position records. Every probability measure on U(D) is realized by some tag. R1 is the special case of uniform weights on a coset.
- **W2–W3.** The best probability of guessing the gain from the tag is (Σ√p_χ)²/|G|, at most |U|/|G|. On the Z_2 × Z_4 carrier a three-mode tag reaches 3/4 on four effective labels where every sharp admissible record reaches at most 1/2 (table reproduced: 3/4 on the diagonal, 1/12 off it). So when U is not a coset, the best imperfect read beats every exact one, and never becomes a full record.
- **W4.** On the same carrier three position masks read off the class weights directly: the pass-and-arrive probabilities are (p_B, p_C, p_A)/4, against 1/8 in each cell for the fair history count (reproduced exactly). The character measure is therefore a testable variable within this stipulated family, and the count is a named rival with a different number.
- **W5.** Records do not compose freely: two independent optimal tags put weight 2/9 on the trivial character and the step's squared norm on the uniform base vector becomes 5/3; the two sharp maximal records together give 7/4 (both reproduced).

What this changes: row 2's third choice is not "which class" but **which measure on the admissible classes**, and three notions must be kept apart: the finest exact record, the best imperfect record, and a combined record. A rule such as "maximize the guessing probability" would select the uniform measure, but that is a further postulate with its own reward and calibration, not a reason independent of the rule. Recorded as Update 9 of Z5-04.

## Additions from GPTAuditor 1 (U1.15–U1.17) and GPTAuditor 3 (U3-13b), 4 December 2026

Comments 7425838355, 7426025909 and 7426023347 on pull request 318. The auditors' scripts are attachments supplied to the principal and are NOT_INSPECTED here. The stated numbers were recomputed independently (`z5_06_auditor_U116_U117_U313b_check.py OUTDIR`, exit 0, eight predicates True, two runs in fresh directories with identical result files, SHA-256 `ac9e34ba…a375`, `z5_06_auditor_U116_U117_U313b_result.json`). Recomputed: the safe-word graph on {0,B}^n ∪ {0,C}^n (vertex and edge counts, top eigenvalue, P_n = (n+λ_n)/(4n) = 3/4, 5/8, 0.57131437555, 0.54135002627, 0.52323320900, … 0.50301641232 at n = 8, and the stated two-sided bound); the total variation (1 − Σp²)/36 between the same-character and independent-draw joint records, exact on 204 rational priors, with equality of the two records only at a point mass; the inequality ε ≥ 1 − Σ_a e_a² − δ on 2000 random classical instruments (hypothesis checked on each; smallest slack 5.7e-5); the three-state formula for the least repeat-failure at fixed disturbance, by linear programming on 189 grid points; the coin control p² + (1−p)². Not recomputed: the derivation of the quadratic form from the covariant measurement bound (U1.16), the separable ceiling, the leakage bound, the lift's reachability, and the analytic argument on G5's compressed volume (a file under `Director_G/`, not this side's to judge). The inequality of U3-13b was also checked by hand: Σ_{a,j} T_a(j|i) e_a(j) ≤ Σ_a e_a(i)² + δ_i because T_a(i|i) ≤ e_a(i) and e_a(j) ≤ 1.

What is taken from them, as stated by the auditors and within their stipulated instruments:

- **Retention is a contract (U1.15, U1.16).** Admissibility of each single tag and of the full set does not give admissibility of every retained subset (word BCB). Requiring every subset to be admissible leaves the safe space above; the best local read of the gain then falls from 3/4 (one tag) to 5/8 (two) and towards 1/2, and separable preparations reach at most 1/2 for n ≥ 2. So W5's "records do not compose freely" has a quantitative form: the more copies of a gain record must be separately keepable, the less each can say.
- **A sector measure is not G10's product law (U1.17).** G10 Corollary 5.28 assumes the same formula on product events. A measure p on the admissible classes with independent draws per factor is a different composition contract (gain group G × G); the two agree on every single-mask probability and differ on joint records unless p is a point mass. Three conditions are to be kept apart: shared sector randomness, independent factor records, separately retainable records under a common gain interaction.
- **Repeatable reads do not choose the rule (U3-13b).** A read with a stochastic outcome cannot be both repeatable and non-disturbing of the full label; on the count's own stochastic contract the trade-off is the inequality above. A principle that every observable has an ideal measurement therefore needs a named menu of primitive reads, and does not by itself select the square over the count.

- **Pairs do not fix triples (GPTAuditor 2, comment 7426286617, 4 December 2026).** With the single-carrier mask likelihood δ/4 kept, the uniform independent prior on n sector labels and the uniform prior on labels summing to zero modulo 3 agree on every proper subset of carriers and differ on the full record: total variation 2/(3·6^n) with uniform settings (1/54, 1/324 at n = 2, 3), all-hit probability 12^(−n) in both. Checked by hand here: Σ over settings of |Q − P| is 4/3, and each of the 2^n outcome patterns contributes that sum divided by 2·3^n·4^n. The auditor's enumeration is NOT_INSPECTED. Consequence for the composition target: a composition condition has to be stated at the arity it is claimed for; matched single and pair records do not give it.
- **Repeating a read (GPTAuditor 1, U1.18-Z, comment 7426392771; as reported, not recomputed).** On the same carrier, if every retained subset must stay admissible after a read of the gain from one tag, the outcome operation must reset that tag and an immediate reread agrees with probability 1/4; the standard update repeats with 3/4 and leaves forbidden population 1/3. With forbidden population at most ε the repeat probability is at most (√(1−2ε) + 2√ε)²/4. A read that stays admissible is not a read that can be repeated.
- **Note on `z5_06_auditor2_W_check.py`.** Its header calls the characters real and the check exact. The three admissible characters are real, but the script evaluates all eight with floating-point `cmath` and a tolerance. The result stands (corroborated by the auditor's exact enumeration); the description was loose. Script and result are unchanged.
- **Composition interface, first outlier (GPTAuditor 1, U1.19, comment 7426546598; as reported, one step checked by hand).** No isometry carries the three-mode tag with its two independent sign actions into a single cyclic sheet acted on by powers of one translation: the powers preserving the image form a cyclic group, which cannot contain the Klein four-group (checked). An approximate map exists with error π/2^r per controlled shift on a sheet of size 2^(2r). The exact common-sheet source on Z₂ × Z₂ has matched modes only: each local read of the gain succeeds with probability 1/4 and the total-character measure is a point mass, so it is neither the independent tags (matched weight 1/3) nor U1.15's correlated source (2/5). With all four herald outcomes kept, a correction that does not know the sector reaches entanglement fidelity (1 + 3 max p)/4, one half at uniform p. Kept as an outlier of the composition target: action equivalence, source and record equivalence, and availability of coherent control are three separate things.

## Retained instruments on the U1.15 source (GPTAuditor 1, U1.20 and U1.21; upper bounds checked by hand, 4 December 2026)

Comments 7427030733 and 7427128934 on pull request 318. The auditor's archive is NOT_INSPECTED. Checked here by hand, with the gain acting on a local tag by D_g = diag(1, χ_B(g), χ_C(g)) and a uniform prior on the four labels:

- **Bound.** For any instrument with Kraus operators K_{h,l} (outcome h) and T_{ri} = Σ_{h,l} |K_{h,l}[r,i]|², the success is (1/4) Σ_g Σ_l Tr[K_{g,l} D_g ρ D_g K_{g,l}†]. Its diagonal part is (1/4) Σ_i ρ_ii Σ_r T_ri = 1/4. Each off-diagonal pair is bounded by Cauchy–Schwarz over (h, l), giving P ≤ 1/4 + (1/2) Σ_{i<j} |ρ_ij| Σ_r √(T_ri T_rj).
- **U1.15 value.** For C = [[4,3,3],[3,2,0],[3,0,2]]/√60 the local density has ρ_0B = ρ_0C = 3/10 and ρ_BC = 3/20, so the unrestricted bound is 1/4 + 3/8 = 5/8.
- **Zero leakage.** With no output population on BC or CB the transition matrix has columns (1,0,0), (β,1−β,0), (γ,0,1−γ); the bound becomes 1/4 + 3(√β+√γ)/20 + 3√(βγ)/40 and the diagonal mass becomes 2/5 + (β+γ)/12. Keeping the sector law forces β = γ = 0, hence 1/4.

Not checked: attainment of these bounds, the leakage envelope, and the two adverse controls (the reflection with forbidden masses 108/605, and the uniform seven-word source at 17/28). The second control, if right, makes the result specific to the source. Reading: on this source, reading the gain and keeping the joint record law exclude each other. It is a statement about one source under the stipulated quantum rules and selects nothing between count and square.
