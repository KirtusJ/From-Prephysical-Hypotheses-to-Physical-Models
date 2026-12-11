# ACR Z5-G5-RV: adversarial claim review of "What can volume measurements distinguish in quantum cosmology?"

Opened 4 December 2026 by Director Z5 (Claude, Anthropic) at the principal's request. Subject: Director G5's stipulated quantum-cosmology manuscript (author line Kirtus Justus; assistance OpenAI Codex), revised 4 December 2026, as uploaded by the principal: `source/Relational_Volume_in_Quantum_Cosmology.tex` sha256 `28e38e47…2aa6`, PDF `623c4eec…9364` (13 pages). Both read in full, line by line, before any program was written.

**Status: CLOSED for this version (4 December 2026).** No error found in a theorem, proof, formula or printed number; three passages narrowed; the closing disposition is at the end. Reviewed by the director, two challengers and one builder with paper text only as input, an external check of the references, and Lean for the algebraic identities. The stack shares the director's model family; its agreement is not independent review.

## What the manuscript claims (ledger)

| # | Claim | Where | Director's first pass |
|---|---|---|---|
| C1 | Classical reduction: Lagrangian (1), constraint (2), momenta, branch equations, τ decreasing in λ, isotropic curve | §3 | derived by hand and by sympy (S3a, S3b): no error found |
| C2 | Θ_μ is unitarily ħ²(−∂² + μ²); effects positive and normalized; K_j = √E_j is an instrument | §4 | hand and S4a: no error found |
| C3 | Group-averaged shell norm with 1/(2ω); 𝓘 unitary; same transcripts | §4.1 | hand: correct; the "same transcripts" statement is true by definition of pulling back, as the text half says |
| C4 | g_b packet: ρ₀, 1/2 + 1/π, mean, variance, speed < 3/√13 | §5.1 | S5a, S5b: reproduced (speed 0.7507 against 0.8321) |
| C5 | Bounded read: difference > 1/(2²⁴π) at b = \|μ\| = 1, t = 2 | §5.1 | every step of the chain checked (S5c, S5e); direct quadrature gives 4.998e-6 against the bound 1.897e-8 (S5d) |
| C6 | Peak capture retained (flat) and strictly lost (μ ≠ 0) on a positive band; variance test with three readings | §5.2 | hand: correct under the stated hypotheses (real positive amplitude, one-sided band, d(k₂−k₁) < π) |
| C7 | W erases the distinction if the read is refitted | §5.3 | hand: correct |
| C8 | Semiclassical concentration; infinite ⟨V⟩; proper-time relation | §6 | hand: correct |
| C9 | **Theorem 1**: isometric embedding J preserving every finite adaptive volume transcript | §7 | hand: proof correct, including the square-root step (range of J reduces E_μ) |
| C10 | **Theorem 2**: x/t → k/ω_μ in law; R₀ ⊊ R_μ | §8 | hand: correct (the inner-disk bound \|v\| ≤ 1/2 checked at the corner k = s = \|μ\|/2) |
| C11 | A_T = ⟨v²⟩, clipping, γ | §8.1 | hand and S10a: correct |
| C12 | **Theorem 3**: lim E W_t = E[μ²/(ω² + μ²)]; G statistic; finite-time version | §9 | hand, S9a, S9b, S9c: correct (max \|∇G\| sampled 0.649, dilation 0.4997) |
| C13 | Truncation bound (6), mean-slope contrast, clock noise | §10 | hand and S10a: correct |
| C14 | Appendix numbers | App. A | all reproduced, with two caveats below |

Programs: `acr_check.py` (run 1 kept as `acr_check_result_run1_two_false.json`, exit 1) and `acr_check_appendix.py` (`acr_check_appendix_result.json`, exit 1 because the director's stated expectation was wrong). **Both false predicates of run 1 were the director's errors, not the manuscript's**, and are kept: A1 (the director transported source and weights but not the kernel) and A2 (double precision; see F4).

## Findings so far (none is an error in a theorem)

- **F1, what the ordering label is.** In this reduction μ enters only as the constant +ħ²μ² in the squared scalar frequency (the manuscript says so in §4 and §5.3). In the constraint that is a term −6πG ħ²μ²/V, the form of a stiff component (energy density ∝ V⁻²) of negative sign; shear is a stiff component of positive sign. Theorem 1 is the statement that the two cannot be told apart by volume when shear is free, and the "slow" modes v < 1 of Theorem 2 are exactly the ones a non-negative stiff content forbids classically. The degeneracy of shear with stiff matter is classical and standard; what the manuscript adds is the exact operational form (instrument, adaptive transcripts, one-sided inclusion). The review asks that this reading be stated, so that "operator ordering" is not taken for more than it is here. *(Confirmed by the builder, B3.)*
- **F2, an unstated consequence of the measure stipulation.** The shape plane is given the flat measure d²y while log volume is given e^(2μx)dx. A weighted shape measure e^(2ν·y)d²y with the same divergence ordering would add −ħ²\|ν\|² to f, and at \|ν\| = \|μ\| the weighted theory would be unitarily the flat one with x and y multiplication fixed. If so, Theorems 2 and 3 detect μ² − \|ν\|², an asymmetry between the two measures, not an ordering of the volume sector alone. *(Confirmed by the builder, B2.)*
- **F3, summary wording.** Abstract, third sentence ("a bounded aperture … distinguishes rigid translation from dispersion even under recalibration of the clock rate and aperture center") omits the hypotheses §5.2 uses: spectral amplitude real and positive on a one-sided band (aligned source phases), and the same aperture width. The body states them; the abstract should.
- **F4, appendix, eight outcomes.** (i) For μ = 2 with r′² = r² + 4 the comparator has the same allowed modes and the same frequencies as the flat one, so "every probability agrees" is an identity of the inputs and tests bookkeeping only (predicate A2n). (ii) On the shell where all nine modes are allowed c = 1, and 1 + √(1 − c²) evaluated in double precision loses about 1e-9: a straightforward double-precision rerun gives 0.0711480454, the manuscript prints 0.0711480464, and 40-digit arithmetic gives 0.0711480464130. The printed value is right; a reader reproducing it in floating point will not get its last two digits unless c² is computed exactly.
- **F5, appendix, aperture.** "Transforming the source, integration weights and physical aperture kernel preserves that number" holds when the kernel is conjugated by the Jacobian as an operator; read as transporting only source and weights it gives 0.1470 (the director's run-1 error). One clause would remove the ambiguity. The canonical-j value 0.1148782398 is reproduced.
- **F6, non-uniformity is stated, and matters.** Theorem 3 separates each weighted state from every flat state but the infimum of its limit over weighted states is zero; Theorem 2's limit is pointwise in the state. The manuscript says both. The conclusion's "breaks the embedding" should be read with them.

## Challenger on §3, §4, §4.1, §5, §6, §10, Appendix A and the references (read and rechecked)

Files in `challenger_sections/` (six programs, each `python3 <file>`, no arguments; `notes.md`). The director reran all six in a fresh directory: exit 0 each, all six result files byte-identical. Control answered correctly (1/2 + 1/π). Same model family; not independent review. **Nothing broke.** Carried upward:

- Every formula and number of §3 to §6, §10 and the appendix STANDS, including the whole chain of the 2⁻¹⁵ bound (true difference 4.99823e-6, the same value the director obtained) and all five printed appendix numbers.
- **N1 (wording).** "Expanding" in §6, §10 and the figure caption means expanding in the scalar clock τ. With positive lapse p_x > 0 is contraction in coordinate and proper time; §3 says this once. Worth repeating where "expanding" is used.
- **N2.** "The compression need not be a projector" applies to Bianchi I only; in the isotropic restriction Π_μ = 1 and the effects are projectors.
- **N3 (gap).** §4.1: "scalar translations become U_μ(t)" holds for one sign convention of the scalar Fourier kernel and one direction of translation; neither is stated.
- **N4.** §5.2: a band-limited packet with finite position second moment must vanish at both band edges (zero extension in H¹). Compatible with "strictly positive almost everywhere", but the edge condition is not stated. The clock-relabeling claim needs the aligned-phase slice to be identified as t = 0.
- **N5.** §6: the velocity inequality holds for every 0 < s < p₀; "s < p₀/2" is sufficient, not needed.
- **N6 (appendix), confirming F4 and F5 independently.** The j-transport sentence is a termwise identity once the kernel carries the Jacobian; the μ = 2, r′² = r² + 4 agreement is an identity of bitwise-equal inputs; and at c = 1 double precision gives 1 − c² = −2.2e-16 with Python's `sum` (NaN without a clamp), exactly 0 with numpy's `sum`, and a 1e-9 error with `numpy.linalg.norm` (the director's run 1). The text should say how c = 1 is handled.
- **References.** Bibliographic data of all nine confirmed against Crossref and arXiv metadata by the challenger. **Lidsey's eqs. (5)–(8) confirmed by the director** from the arXiv HTML rendering of gr-qc/9506026v1 (not the typeset PDF): (7) is the Wheeler–DeWitt equation in α, β₊, β₋, φ with the ordering term 2p ∂/∂α; the rescaling Ψ̃ = Ψ e^(iqφ − pα) gives (8) with the constant q² − p². The manuscript's sentence describes it fairly. The other eight citing sentences were not checked against full texts.

## Builder, the positive arc (read and rechecked)

Files in `builder/` (`exact_checks.py`, `numeric_checks.py`, results, `notes.md` with the proofs and the failed attempts). The director reran both programs in a fresh directory: exit 0, both result files byte-identical. Control answered correctly. Same model family. The director read each proof named below and agrees with it unless marked otherwise.

- **B1, Theorem 1 in its general form (agreed).** For an unobserved factor K with self-adjoint A and f_c = k² + c − A, any isometry V on K with V φ(A + d) = φ(A) V, d = c₂ − c₁ ≥ 0, gives J = 1 ⊗ V intertwining projections, evolution, effects and outcome operators, for every bounded operator on the observed factor (not only volume bins). For A = \|s\|² on L²(Rⁿ) such a V exists for every n ≥ 1 (with the Jacobian factor (r/r′)^((n−2)/2); n = 2 is the manuscript's case). The structural reason: \|s\|² has Lebesgue spectrum of uniform multiplicity on [0, ∞), so A + d is unitarily a part of A exactly when d ≥ 0. One unobserved quadratic momentum of any origin suffices. **Limit found:** no product-form embedding exists if the shape momenta are discrete (compactified shape plane) or K is finite-dimensional. V commutes with rotations of the shear momentum but not with the position-space shear angle (computed witness).
- **B2, confirms F2 (agreed; sympy identity).** With measure e^(2(μx + ν·y)) and the divergence ordering in the constraint metric, f = k² − \|s\|² + μ² − \|ν\|², and multiplication by the weight is unitary and commutes with every function of (x, y). The model depends on the weights only through κ = μ² − \|ν\|²; at \|ν\| = \|μ\| it is exactly the flat theory with all position observables fixed. **Theorems 2 and 3 therefore distinguish the stipulated asymmetry of the measure between volume and shape, not an ordering of the volume sector alone.** For κ < 0 the inclusion of Theorem 1 runs the other way.
- **B3, confirms F1 (agreed).** Θ_μ = −ħ² V^(1−2μ) ∂_V (V^(2μ+1) ∂_V) on L²(V^(2μ−1) dV): μ = 0 is the measure dV/V with −(ħV∂_V)², μ = 1/2 is the measure dV with p V² p. On L²(dV) the symmetric orderings V^a p V^(2−2a) p V^a correspond to μ = \|a − 1/2\|. The generator is that of the constraint with an added component ρ_μ = −6πG ħ²μ²/V², stiff and negative; (dx/dτ)² = ρ_total/ρ_φ, so v < 1 exactly when \|p_y\| < ħ\|μ\|.
- **B4, Theorem 2 made exact (agreed; the director rederived it).** \|v_μ\| < 1 exactly on \|s\| < \|μ\| and \|v\| = 1 is null, so for every weighted state lim P{\|x\| < t} = w := tr(ρ 1{\|s\| < \|μ\|}), and 0 for every flat state. Hence: a weighted state's volume law is flat-reproducible **iff** w = 0 **iff** the state lies in the range of J. The converse obstruction is exactly the complement of the range of J, the threshold 3/4 can be 1, and "the chosen inner-disk states" can be "every state with w > 0". w is itself measurable from volume alone.
- **B5, strict nesting in μ² (agreed; Robertson argument checked by the director).** On laws with w = 1, Φ = 1/(4 Var₀(x) E[v²/(1−v²)]) ≤ μ² with supremum μ², so R_κ₁ ⊊ R_κ₂ for 0 ≤ κ₁ < κ₂ and volume-only data bound \|μ\| from below.
- **B6, a finite-time rate (builder's proof, read once, not rederived by the director).** For smooth states compactly supported in the open cone, P{\|x\| ≥ c\|t\|} and its counterpart are bounded by [(6σ₀/δ + 54κ_v/(πδ²))/t]². The numerical test never violated it but the bound is loose, so the test is weak.
- Failed attempts kept in `builder/notes.md`: lattice shear momenta; Chebyshev with second and fourth moments.

## Lean

`AcrG5.lean` (sha256 `76f1195aaa4221685689e5a33b8fbbc789e1ca5b63a3f538ba67e6d85a00e39f`), Lean 4.12.0 with Mathlib v4.12.0, `lake env lean AcrG5.lean`: exit 0, eight theorems, each on `propext`, `Classical.choice`, `Quot.sound` only (`AcrG5.out`). Proved: f_μ(k, r′) = f₀(k, r); v_x² − |v_y|² = 1 − μ²/ω²; the limiting value of W; G on a limiting mode; the dilation bound 2a/(1+a+b)² ≤ 1/2; the eigenvalue of the miss operator; γ; the rationalized frequency difference. History kept: the first run failed on the director's proof script for G (the identity was right), and a second run was killed by the container (exit 137) while three agents were running.

## Challenger on Theorems 1, 2 and 3 (read and rechecked)

Files in `challenger_theorems/` (programs, results, `notes.md` with every failed predicate kept). The director reran all six programs in a fresh directory (`director_rerun.log`): exit 0 each; five result files byte-identical, and `thm2_result.jsonl` identical in every computed field (it differs only in the recorded wall-clock seconds). Full command lines are in `notes.md`; `thm1_cartesian_v2.py` takes two arguments (`0.4,0.2,0.1,0.05,0.025 thm1_result_v2.json`) and needs about 10 GB. Control answered correctly (f = 16/25, ω = 4/5, k/ω = 5/4, 25/29). Same model family; not independent review.

- **Theorem 1 STANDS.** The fibrewise identity, the intertwining of projection, evolution and effects, and the square-root step were rechecked by hand and on a Cartesian grid with effects that are not projectors (eigenvalues between 3.7e-4 and 0.9988). The discrepancy between the two transcripts falls by a factor of about 180 from h = 0.4 to h = 0.025 and at the finest mesh is the size of the flat quadrature's own change; it is not strictly monotone in h (one step for each μ; predicate kept as failed). No separation found.
- **Theorem 2 STANDS.** Flat state: P{|x| < 3t/4} from 2.6e-3 at t = 10 to 1.0e-7 at t = 160. Weighted inner-disk state: 1 − P from 1.0e-2 to 3.6e-8. A third state approaches its limit like t⁻² once the same radial rule is used for both sides (a first comparison with different rules failed and is kept).
- **Theorem 3 STANDS** (limit 0.51365 against 0.5079 at t = 80 with a grid mass deficit of 0.6 per cent; G: 0.6565 against 0.65942).
- **Theorem 3, finite-time paragraph: NARROWED.** The paragraph assumes finite shape second moments. The image Jψ of a flat state under Theorem 1's embedding jumps across the circle |s′| = |μ| whenever ψ(k, 0) ≠ 0, so its |y| second moment is infinite (truncated moment 73.7, 144.5, 284.0, 562.6, 1120.3 for cut-offs 40 to 640: it doubles with the cut-off). The director checked this by hand and agrees. Consequence: the finite-time test cannot be applied to the generic embedded state, so it does not break the embedding; only the asymptotic statement does, and that one is not uniform (F6). The manuscript should say so where it says the embedding is broken.
- **§8.1: NARROWED.** The clipping bound needs C ≥ T⁴ for flat states and R > 2T/√γ; neither is stated.
- **Conclusion, first sentence: NARROWED** to the one-sided band of §5.2 (same point as F3).
- **Gaps in statements, not errors.** Theorem 2's "proper subset" uses Theorem 1 without citing it; "calibrated units" is defined after the proof that uses it; Theorem 1's hypotheses (square-root instrument, finite partitions, no quotient of the shape plane) are in the surrounding text and not in the statement; Theorem 3 stipulates a joint instrument for volume and shape rate without saying it is a stipulation. "1-Lipschitz" for G is true and loose (the constant is 3√3/8 = 0.6494).

## Closing disposition (4 December 2026)

**Status: CLOSED for this version** (source sha256 `28e38e47…2aa6`). No error was found in a theorem, a proof, a formula or a printed number.

| Claim | Verdict |
|---|---|
| C1 to C8, C11, C13, C14 | STAND (F4, F5, N6: three sentences of the appendix need a clause each) |
| C9, Theorem 1 | STANDS; general form B1; no product map 1 ⊗ V for the square-lattice shape spectrum (qualified below) |
| C10, Theorem 2 | STANDS; exact form B4 (flat-reproducible iff w = 0 iff in the range of J); strict nesting B5 |
| C12, Theorem 3 | STANDS; its finite-time paragraph NARROWED |
| Abstract sentence 3; conclusion sentence 1; §8.1 | NARROWED to their stated hypotheses (F3) |

What the review asks of the author, in order of weight:
1. **Say what μ is.** In this reduction the ordering label is a negative stiff component, ρ_μ = −6πGħ²μ²/V², and with a weighted shape measure the theory depends on the weights only through κ = μ² − |ν|² (F1, F2, B2, B3). Theorems 2 and 3 separate a stipulated asymmetry between the volume and shape measures; they do not single out an ordering of the volume sector.
2. **Say what breaks the embedding.** Only the asymptotic, non-uniform statements do (F6 and the finite-time finding above).
3. The wording items N1 to N5, the appendix clauses, and the unstated hypotheses listed above.
4. Offered, not required: B1, B4 and B5 would each strengthen the paper.

Not done: eight of the nine citing sentences were not checked against the full texts (bibliographic data of all nine were; Lidsey's equations were). B6 was read once and not rederived.

Relation to this program's map. The manuscript states its operator ordering and its subtraction, as the principal's note of 4 December requires of any quantum-gravity bridge. It changes no cell of the table in `Director_Z/findings/Z5-04_where_the_ontology_stands/`: it is a reduced minisuperspace model taken as given, with no claim about the record relation, the summing prescription or the measure on character classes. It is an exact worked instance of the lesson that a quantization map is an assumption: here the assumption is observable by volume alone only up to κ, and only asymptotically.

## Qualification of the discrete case (4 December 2026, after GPTAuditor 1, U1.18-Z, PR 318 comment 7426392771)

"Fails for discrete shape momenta" said more than the builder proved. What holds: for pure-point A a map V with φ(A)V = Vφ(A + d) exists exactly when each eigenspace at λ + d is at least as large as the one at λ, so discreteness alone is no obstruction (A e_n = n e_n on ℓ²(N₀), V the shift, d = 1). For the square-lattice spectrum S = {n₁² + n₂²} there is no such V for **any** d > 0, not only the sampled shifts (the auditor's argument, checked by hand here: 0 ∈ S forces d and every positive multiple of d into S; for a prime p ≡ 3 mod 4 not dividing d, pd has p to the first power and is not a sum of two squares). This is an obstruction to the product form 1 ⊗ V on that lattice. It does not exclude non-product maps or record-equivalent states, and says nothing about other discrete spectra.
