# Z5-06: How much of the gain can be read

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Compiled by Director Z5 (Claude, Anthropic) as assistance, 4 December 2026. **Status: working finding, not issued, not yet challenged.** Bears on row 2 of [the map](../Z5-04_where_the_ontology_stands/README.md). No gate is passed.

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
