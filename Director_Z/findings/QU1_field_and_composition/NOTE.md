---
title: "QU1. The number field of the pair rule, and what composition decides"
status: working finding, not issued; under review (see REVIEW.md)
date: 2026-12-22
gates: P4 (phase and complex structure), P6 (composition)
open problems: OP-11, OP-18, OP-22
---

# QU1. The number field of the pair rule, and what composition decides

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada.
Assistance: Claude (Anthropic), a thread session of the Scarlett Research project, 22 December 2026.

## Question

The program asks what would select complex amplitudes from a structure specified without quantum data (gate P4, OP-11, OP-18). Paper G8 derives the squared-norm rule on a gain graph and records that real, complex and quaternionic representations "all satisfy the theorem" and that nothing selects the complex case (G8, Section 9, item 4). Its product of gain graphs gives the full tensor product (G8-01-06; gate P6). This note asks two narrower questions inside the setting of G8:

1. Which projective geometries can a G8 pair rule produce at all?
2. Does the G8 product of carriers, alone or with a locality requirement, select the complex one?

No gate is passed by this note. The result is a reduction of P4, inside the G8 setting, to one stated premise about records.

## Setting and hypothesis

Everything is as in G8, Sections 2 to 6: a finite connected simple graph with at least three vertices, a finite group `G`, a gain function, a base vertex `x`, walks of length `k` from `x`, events as sets of walks, and the pair rule `f = χ_ρ` for an irreducible unitary representation `ρ` of dimension `d` (G8, Theorem 3.1(b): every admissible rule is a non-negative combination of these). For an event `S` put `A(S, y) = Σ_{w∈S, t(w)=y} ρ(φ(w))`, so that `D(S,S') = Σ_y Tr A(S,y) A(S',y)*` and `μ(S) = D(S,S)`.

`H_e` is the group of gains of closed walks of even length at `x`, and for a parity of `k` the gains of walks to `y` form a coset `g_y H_e` (G8, Proposition 6.2(b)). `V_k` is the set of `m` vertices reached at that parity.

**Hypothesis (H).** At the chosen parity, every gain of the coset `g_y H_e` occurs on arbitrarily many walks to each `y ∈ V_k` as `k` grows (G8, Proposition 6.2(a) gives this for every connected graph with at least three vertices), and the restriction `ρ|H_e` is irreducible and non-trivial.

Write `ν = |H_e|^{-1} Σ_{h∈H_e} χ_ρ(h²)`, the Frobenius–Schur indicator of the irreducible `ρ|H_e` of (H): `ν = 1` (real type), `0` (complex type) or `−1` (quaternionic type), and, because `ρ|H_e` is irreducible, `ν = 0` exactly when `χ_ρ` takes a non-real value on `H_e` [Serre, Section 13.2]. (Without irreducibility both statements fail: for `S3` with its 2-dimensional representation and `H_e = A3`, `χ|H_e` is real while `Σ χ(h²) = 0`, and `dim_R W = 2 < d²`; micro-review record.)

Under (H), `m ≥ 2`, so `N ≥ 2`. If only one vertex is reached at a parity, every edge meets one vertex, the graph is a star, hence a tree, and `H_e` is trivial, which (H) excludes. Put `W = span_R ρ(H_e) ⊂ M_d(C)` and `N = d² m`.

## Results

**Proposition 1 (the field of the rule).** Assume (H).

(a) If `ν ≠ 0`, `D` is real on all pairs of events of the chosen parity. If `ν = 0`, some pair of events has non-real `D`.

(b) If `ν ≠ 0`, `dim_R W = d²`, `W ∩ iW = 0`, and the Hilbert–Schmidt form is real on `W`. If `ν = 0`, `W = M_d(C)`.

(c) The closure of the set of event rays `[A(S)]`, with the transition probability `p(S,S') = |D(S,S')|² / (μ(S) μ(S'))` of G8, Proposition 5.1, is the real projective space `RP^{N−1}` if `ν ≠ 0` and the complex projective space `CP^{N−1}` if `ν = 0`, with their standard transition probabilities.

(d) In particular no rule `f = χ_ρ` satisfying (H) produces a quaternionic projective geometry. (Non-negative combinations of characters, and carriers with `ρ|H_e` reducible, are not treated here.) For a quaternionic-type rule the geometry is real projective of dimension `d² m − 1`. Two walks to the same vertex whose gains differ by an `h` with `χ(h) = 0` have `p = 0` (perfectly distinguishable) although, read as quaternions, their matrices lie on one quaternionic ray. For `Q8` with gains `1` and `i`: `D = 0`, while `|⟨1, i⟩_H| = 1`.

*Proof.* (a) For walks `w, w'` to `y` with gains `g_y h`, `g_y h'`, `Tr ρ(g_y h) ρ(g_y h')* = χ(h h'^{-1})`, which is real for all `h, h'` exactly when `χ|H_e` is real. Bi-additivity gives the first statement. If `χ(h)` is non-real, the single-walk events with gains `g_y h` and `g_y` give `D = χ(h)`.

(b) If `ν ≠ 0`, `χ|H_e` is real, so `ρ|H_e` is equivalent to its conjugate. There is then an antiunitary `J` commuting with every `ρ(h)` [Serre, Section 13.2]. The commutant `C_J = {X : JX = XJ}` is a real subspace with `C_J ∩ iC_J = 0` because `J` is antilinear, so `dim_R C_J ≤ d²`. `W ⊂ C_J`, and `W` spans `M_d(C)` over `C` by Burnside's theorem (`ρ|H_e` is irreducible), so `dim_R W ≥ d²`. Hence `W = C_J`. The form `Tr X Y*` is real on `W` by (a). If `ν = 0`, `ρ|H_e` and its conjugate are inequivalent. The element `e = (d/|H_e|) Σ_h χ(h^{-1}) h` of the group algebra maps to `I` under `ρ` and to `0` under `ρ̄`. Its real and imaginary parts have real coefficients and map to `I/2` and `−iI/2`. So `iI ∈ W`, `W` is a complex subspace, and by Burnside `W = M_d(C)`.

(c) An event vector has components `A(S,y) = ρ(g_y) X_y` with `X_y` in the additive group generated by `ρ(H_e)`. By (H), every element of that group occurs: multiplicities are unbounded and `Σ_h ρ(h) = 0` for a non-trivial irreducible `ρ|H_e` (Schur orthogonality), so negative coefficients are available. Its rational span is dense in `W`, and clearing denominators keeps a ray. Left multiplication by the unitary `ρ(g_y)` is an isometry for the Hilbert–Schmidt form. So the event rays are dense in the rays of `W^m`, a real space of dimension `N` with a real inner product (`ν ≠ 0`) or a complex space of dimension `N` (`ν = 0`). There, `p` is the standard transition probability.

(d) This follows from (c). For `Q8`, `χ(−i) = 0`. ∎

**Proposition 2 (composition by product).** Let two carriers satisfy (H) at a common parity, and take the G8 product with rule `ρ₁ ⊗ ρ₂`.

(a) `H_e` of the product is `H_{e,1} × H_{e,2}`, the product satisfies (H) with `V_k = V_{k,1} × V_{k,2}`, and `N = N₁ N₂`.

(b) `ρ₁ ⊗ ρ₂` restricted to `H_{e,1} × H_{e,2}` is irreducible with indicator `ν₁ ν₂`. Its character is real exactly when both factors' characters are real.

(c) Hence the product geometry is complex exactly when some factor is complex. The rules with real characters (`ν = ±1`) form a class closed under products: quaternionic times quaternionic is real type, and real times quaternionic is quaternionic type. All of them have real geometry by Proposition 1. Composition by product alone therefore does not select the complex case.

*Proof.* (a) A closed walk of the product of even length is a pair of closed walks of the same even length, so `H_e ⊂ H_{e,1} × H_{e,2}`. Conversely, G8, Proposition 6.2(a) gives, for each `h_i ∈ H_{e,i}`, closed walks with gain `h_i` at every large even length, so a common length exists. Multiplicities of the product are products of multiplicities. If both factors are bipartite the product graph is disconnected, and the carrier is its component containing `(x₁, x₂)`; at a fixed parity it reaches `V_{k,1} × V_{k,2}` (two four-cycles: 4 pairs at each parity, micro-review record). (b) Irreducibility of an outer tensor product is standard [Serre, Section 3.2, Theorem 10]. `χ((g,h)²) = χ₁(g²) χ₂(h²)`, so the average factorizes. `χ₁ ⊗ χ₂(g,1) = d₂ χ₁(g)`, so the product is real only if both are. (c) follows from (b) and Proposition 1. ∎

**Proposition 3 (local tomography of mixtures).** Let `K` be the real dimension of the span of `A(S) A(S)†` over events (Hardy–Wootters' parameter count of the state space generated by mixtures of events). Then `K = N²` if `ν = 0` and `K = N(N+1)/2` if `ν ≠ 0`. For a product of two carriers satisfying (H) (so `N_A, N_B ≥ 2`), `K_AB = K_A K_B` holds exactly when both factors are complex.

*Proof.* Outer products over a dense set of rays span the same finite-dimensional, hence closed, space as over all rays: all Hermitian `N × N` matrices, or all symmetric forms on `R^N`. Real by real gives `(N₁N₂)(N₁N₂+1)/2 = N₁(N₁+1)N₂(N₂+1)/4` iff `(N₁−1)(N₂−1) = 0`. Real (`N₁`) by complex (`N₂`) gives `N₁²N₂² = N₁(N₁+1)N₂²/2` iff `N₁ = 1`. The two identities `2ab(ab+1) − a(a+1)b(b+1) = ab(a−1)(b−1)` and `2(ab)² − a(a+1)b² = ab²(a−1)` are checked in Lean (formalizer record, L1, L2). ∎

This is the known counting of Wootters (1990) and Hardy–Wootters (2012), stated for the program's carriers. It uses mixtures, which are not events of G8.

**Proposition 4 (pure events are locally tomographic in both fields).** On a product of two carriers satisfying (H) at a common parity and of the same field (both `ν ≠ 0`, or both `ν = 0`), two event rays of the product are equal if they have the same transition probability to every product event `S₁ × S₂`.

*Proof.* Write the product vectors as bilinear forms `U, W` on the factor spaces. By Proposition 1(c) and continuity, equality for product events extends to all product vectors `a ⊗ b`. In the real case, `(aᵀ U b)² ‖W‖² = (aᵀ W b)² ‖U‖²` as polynomials. After normalizing, `(aᵀ(U−W)b)(aᵀ(U+W)b) ≡ 0`, and a polynomial ring is an integral domain, so `U = ±W`. In the complex case, `f = ⟨a⊗b, U⟩` and `g = ⟨a⊗b, W⟩` are holomorphic polynomials in `(ā, b̄)` with `|f| = |g|` after normalization. So `f/g` is a meromorphic function of constant modulus, hence a constant phase. ∎

So a locality requirement on pure events does not select the field. Proposition 3 needs mixtures. The next proposition shows that the product supplies them natively, through a record that is read and discarded.

**Proposition 5 (selection by locality of marginals).** For events `S` of `A × B × C` and `T` of `A × B`, define the *marginal* `q(S;T) = Σ_{y ∈ V_C} |D(S, T × {w_y})|²`, where `w_y` is one walk of `C` to `y`. This is the record of `C` read and discarded. Let `𝒞` be a class of carriers satisfying (H), closed under products at a common parity. Events are of one length `k` of that parity. In (i) the threshold on `k` depends on the triple: for each `A, B, C` the implication is asserted for every sufficiently large such `k`. (No threshold uniform over the class is claimed: for cycles `C_L` with one `Z3` edge, all walks of length `k < L/2` have trivial gain, and the construction below fails (i) at every `k`.) The following are equivalent:

(i) *Locality of marginals.* For all `A, B, C ∈ 𝒞` and events `S, S'` of `A × B × C`, if `q(S; T₁×T₂) = q(S'; T₁×T₂)` for all events `T₁` of `A` and `T₂` of `B`, then `q(S;T) = q(S';T)` for all events `T` of `A × B`.

(ii) Every carrier in `𝒞` has `ν = 0`, that is, the character is non-real on `H_e`.

*Proof.* `q(S;T) = v_T† ρ_S v_T` with `ρ_S = Σ_y u_y u_y†`, where `u_y` is the contraction of `A(S)` with the vector of `w_y` in `C`. This is a positive form on the `A×B` space. With `d_C = 1` it is the partial trace over the records of `C`. With `d_C > 1` it is the contraction along the fixed walks `w_y`, which is all the definition uses.

(ii)⇒(i): if `A` and `B` are complex, finitely many event vectors of each, with `aa†` spanning all Hermitian forms, exist at every large `k` (Proposition 1(c): any fixed integer combination is realised once multiplicities exceed its coefficients). Then `{aa† ⊗ bb†}` spans all Hermitian forms on the product, so the values on product tests determine `ρ_S`. The condition on `k` is needed: for `Z3` carriers at `k = 2` all walks of `A` and `B` can have trivial gain, and the phases of `C` then build the same pair as below inside a complex class (challenger record, P6).

(i)⇒(ii): suppose `A ∈ 𝒞` has `ν ≠ 0`. Take `B = C = A`. Let `e₀, e₁` be the single-walk vectors to two distinct records (`m ≥ 2`), let `J e₀ = e₁`, `J e₁ = −e₀`, and let `f₀, f₁` be the vectors of the walks `w_{y₀}, w_{y₁}` used in `q` itself. (If `f_j` differs from `w_{y_j}` by a gain `h`, the two blocks of the marginal are weighted by `|χ(h)|²/d²`-type factors and product tests can disagree; challenger record, P5b.) The events with vectors

`ψ± = (e₀e₀ ± e₁e₁) ⊗ f₀ + (e₀e₁ ∓ e₁e₀) ⊗ f₁`

exist, since every integer combination of single-walk vectors is an event vector by (H), as in the proof of Proposition 1(c). Their marginal forms are `ρ± = I ± J⊗J` on `span{e₀,e₁}^{⊗2}`. For real product vectors, `(a⊗b)ᵀ (J⊗J) (a⊗b) = (aᵀJa)(bᵀJb) = 0`, so every product test agrees. The entangled event `T` with vector `e₀e₀ + e₁e₁` gives `q(ψ₊;T) > 0 = q(ψ₋;T)` (`4` against `0` for `d = 1`; Lean, formalizer record L4). The construction uses a fixed finite set of walks, so it exists at every large `k`. ∎

## Strengthenings from the builder (review stack, 22 December 2026)

The builder's proofs are in `reviews/builder/NOTES.txt`. I reran both of its programs in fresh directories, and the result files are byte-identical. I checked the B2 construction by hand, below. B1(2) is pure algebra and was sent to the formalizer; see `REVIEW.md` for its status.

**Proposition 6 (one carrier suffices; no class needed).** Let `A` and `B` satisfy (H) at one parity, and let `C` be any carrier with two records reached at length `k`. For every sufficiently large `k`, marginal locality (i) holds for the single triple `(A, B, C)` if and only if `ν_A = ν_B = 0`. In particular, marginal locality for `(A, A, C₀)` with any fixed two-record `C₀` holds if and only if `ν_A = 0`. `C₀` may have trivial gains. Product closure of a class is not needed.

- "If": when `A` and `B` span all Hermitian forms at length `k`, the marginal is a Hermitian form on the product space, and the dimension count `Herm(X_A) ⊗_R Herm(X_B) = Herm(X_A ⊗ X_B)` fixes it from product tests. No (H) is needed for this direction.
- "Only if": if `ν_B ≠ 0`, take `ψ± = (e₀e₀' ± e₁e₁')f₀ + (e₀e₁' ∓ e₁e₀')f₁`. The difference of the marginals on `a ⊗ b` is `4 d_C² Re[ᾱ₀α₁(β̄₀β₁ − β̄₁β₀)]`, which vanishes because the `β_j` are real by Proposition 1(b). The entangled test separates the two. The formalizer proved the general identity in Lean (`reviews/formalizer2_B1_2/`): `q₊ − q₋ = 4c Re[ᾱ₀α₁(β̄₀β₁ − β̄₁β₀)] = −8c Im(ᾱ₀α₁) Im(β̄₀β₁)`. One factor with a real relative phase is therefore enough to hide the difference, which is why both `A` and `B` must be complex. (The builder's notes, line 52, drop two bars in this bracket; the corrected form is the one given here.)
- For `d = 1`, the builder also gives the exact length condition. The span is full at length `k` if and only if at most one reached vertex has its walk values on one real line through 0. For `K4` with a `Z3` or `Z4` edge this fails at `k = 2` and holds at `k = 3` to `7` (computed). This explains the `k = 2` counterexample above.

**Proposition 7 (pure-event locality selects one field, not which one).** Let `A` satisfy (H) with `ν_A ≠ 0` and `B` satisfy (H) with `ν_B = 0`. At large `k`, the product `A × B` has two distinct event rays with equal transition probability to every product event.

- Construction: let `c` be an event vector of `B` with `c = iλ b` for some `λ ≠ 0`, put together from walks whose character values have non-zero imaginary part. Take `ψ± = e₀ ⊗ b ± e₁ ⊗ c`.
- Check (mine): for real `a = α₀e₀ + α₁e₁` and any `t`, `⟨a⊗t, ψ±⟩ = ⟨t,b⟩(α₀ ± iλα₁)`. Its squared modulus `|⟨t,b⟩|²(α₀² + λ²α₁²)` does not depend on the sign. But `⟨ψ₋, ψ₊⟩ = ‖b‖²(1 − λ²)` has modulus below `‖ψ₊‖² = ‖b‖²(1 + λ²)`, so the rays are distinct.
- Computed: 12 pairs at lengths 4 to 6 (builder P4). Challenger 2 found the same pair independently with `λ = 1` (its P4b).
- Together with Proposition 4: pure-event locality holds on every pair of a class of carriers satisfying (H) if and only if the class is all real-character or all complex-character.

**Corollary 8.** In a class of carriers satisfying (H) that contains one complex carrier, pure-event locality on pairs forces every carrier with `N ≥ 2` to be complex. Separately, without any seed, marginal locality for each single carrier forces `ν = 0` (Proposition 6).

**Corrected no-go.** An earlier reading suggested that no requirement on pure events stated through `D` could select `ν = 0`. That is false. The builder gives a single-carrier predicate on transition probabilities (two orthogonal events and two superpositions with a non-real-plane overlap) that holds exactly for `ν = 0`. It is gate P4 restated through Bargmann phases (compare G7-01-10, G7-01-11), not a principle, and it is recorded so that no-one restates the overbroad no-go. What survives is narrower: locality on pure events alone does not select `ν = 0` (Propositions 4 and 7).

## What the result says, and what it does not

- Within G8's rules `f = χ_ρ` and under (H), only two geometries occur, real and complex projective. (With `|H_e| = 1`, excluded by (H), G8, Proposition 6.2(c) gives a third: rays with non-negative components.) The quaternionic alternative listed in G8, item 4 does not produce a quaternionic state space. This narrows the comparison class of G7 for the program's carriers. It also excludes the 5-ball `HP¹`, since neither `RP^{N−1}` nor `CP^{N−1}` is that ball. When an edition is issued, four sentences that describe the quaternionic case by the type of `ρ` alone should say that the resulting geometry is real: G8 `body.tex` line 82 (true for `μ`, but `D = 2 Re⟨q, q'⟩_H`), G8 line 219 item (4), OP-11 and `BRIDGE_CANDIDATE_REGISTER.json` line 258 (wildcard record). G10's dimension count with `d(d−1)/2` for quaternionic type (G10 `body.tex` line 518) is a different object, a space of quadratic rules, and is not affected. It holds because the pair rule takes values in `C`. A pair function with quaternionic values would be outside G8 and could escape it.
- The type is fixed by `ρ` restricted to `H_e`, not by the group. An example: the Pauli group (complex type) gives real geometry on `K4` with three special edges, because there `H_e` has order 8 and `ν = −1` (run 1 and run 2). This extends G8's remark after Proposition 6.2 from cyclic gains to all finite groups.
- Composition by product does not select the complex case (Proposition 2(c)). This is the gain-graph form of the closure of the real and quaternionic Jordan composites studied by Barnum, Graydon and Wilce. Here the quaternionic case already collapses to real geometry.
- Locality on pure events does not select it either (Proposition 4).
- Locality of marginals, with a third carrier's record read and discarded, selects it exactly (Proposition 5). One carrier and one fixed two-record discard suffice (Proposition 6). Pure-event locality across a class forces a single field (Proposition 7). So one complex carrier in the class, or a seed, makes every carrier complex (Corollary 8). Within G8 with product composition, P4 therefore reduces to one premise about records: what local records reveal about a pair, once a third record has been discarded, determines the pair's statistics.
- **The premise is not derived.** It is local tomography in operational form (Hardy 2001; Chiribella–D'Ariano–Perinotti 2011). Whether it is empirically forced is contested in the current literature. Renou et al. (2021) and the network experiments test real quantum theory with the Kronecker product for independent sources. Hoffreumon and Woods (arXiv:2504.02808, v3 accepted in PRL; arXiv:2603.19208; arXiv:2610.03644) argue that a real theory with a modified composition rule, or with an operationally defined source independence, reproduces every finite network correlation. Feng, Ren and Vedral (arXiv:2504.07808) argue the opposite under the independent-source assumption. In the program, composition is fixed as the product of gain graphs (G8-01-06). The Hoffreumon–Woods alternative therefore corresponds to changing the carrier product, which this note does not consider. Director G's [network note](../../../Director_G/Network_phase_and_probability_records.md) already treats the walk side of the Renou test and its independence premise. This note does not repeat that work.
- Gate P4 stays OPEN. The reduction is CONDITIONAL on the G8 setting (second order, end vertices as records, strong positivity), on (H), on the common step count of the product, and on the marginal-locality premise.

## Evidence

- `qu1_check.py` (v2) and `runs/run1_v1/qu1_check_v1.py` (v1). Predicates P0–P6 are fixed in the docstring before the first run. Fixed seed 20261222. All integer arithmetic is exact. Ranks are exact ranks over GF(1048573): a lower bound for the rank over `Q`, which must also not exceed the theoretical upper bound.
- `runs/run1_v1/`: v1, exit 1. P1 failed for `Pauli_K4` because its `H_e` has order 8, not 16. The failure is kept. That carrier was skipped there.
- `runs/run2_v2/`: v2 adds `Pauli_K5` (`H_e` of order 16, `ν = 0`) and assesses `Pauli_K4` by `ν` on its actual `H_e`. Results are in `REVIEW.md`, with the rerun in a fresh directory and the byte comparison.

## References

- J.-P. Serre, *Linear Representations of Finite Groups*, Springer GTM 42 (1977), Sections 3.2 and 13.2.
- W. K. Wootters, "Local accessibility of quantum states", in *Complexity, Entropy and the Physics of Information* (1990).
- L. Hardy and W. K. Wootters, "Limited holism and real-vector-space quantum theory", Found. Phys. 42, 454 (2012), [arXiv:1005.4870](https://arxiv.org/abs/1005.4870).
- H. Barnum, M. A. Graydon and A. Wilce, "Composites and categories of Euclidean Jordan algebras", Quantum 4, 359 (2020), [arXiv:1606.09331](https://arxiv.org/abs/1606.09331).
- M.-O. Renou et al., "Quantum theory based on real numbers can be experimentally falsified", Nature 600, 625 (2021).
- T. Hoffreumon and M. P. Woods, [arXiv:2504.02808](https://arxiv.org/abs/2504.02808), [arXiv:2603.19208](https://arxiv.org/abs/2603.19208), [arXiv:2610.03644](https://arxiv.org/abs/2610.03644).
- T. Feng, C. Ren and V. Vedral, [arXiv:2504.07808](https://arxiv.org/abs/2504.07808).
