# ZG1 "Stepped Line": specification

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Written by Director Z5 (Claude, Anthropic) as assistance; simulation by Director G4 (OpenAI Codex). A stipulated candidate, temporary, not an ontology; no gate is passed. This file gives definitions, statements with proofs or references, programs, limits and a status table. The stipulations and their break conditions are in [FORM.md](FORM.md) (draft 3) and are not repeated.

## 1. Definitions

**1.1 Carrier.** V = Z × {+1, −1}. From v = (x, a) two arcs leave, to (x + 1, +1) and to (x − 1, −1). Write an arc as (x, a) → (x + b, b).

**1.2 Gain.** For a real θ, g_θ((x, a) → (x + b, b)) = h(b, a) e^{−iθx}, where h(b, a) = −1 if a = b = −1 and +1 otherwise.

**1.3 Step.** On ℓ²(V), (Wψ)(x + b, b) = 2^{−1/2} Σ_a h(b, a) e^{−iθx} ψ(x, a). With (Mψ)(x, a) = e^{−iθx}ψ(x, a), (Hψ)(x, b) = 2^{−1/2} Σ_a h(b, a) ψ(x, a) and (Sψ)(x + b, b) = ψ(x, b): W = S H M.

**1.4 Histories and rules.** A history of length t from v₀ is a sequence of t consecutive arcs; its gain is the product of the gains of its arcs. For an end vertex v let N_t(v) be the number of histories of length t from v₀ to v and A_t(v) the sum of their gains.
- Square: w_t(v) = 2^{−t}|A_t(v)|².
- Count: c_t(v) = 2^{−t}N_t(v).
- Position weight at site x: the sum of the weights of (x, +1) and (x, −1).

**1.5 Read rate.** For p in [0, 1], a state is a positive trace-one operator ρ on ℓ²(V); one tick with read rate p is ρ ↦ (1 − p) WρW* + p·diag(WρW*), diag taken in the vertex basis; the weight of v is ρ(v, v).

## 2. Statements

**Proposition 1 (C1).** W is unitary. For every t and v, A_t(v) = 2^{t/2}⟨v|W^t|v₀⟩, and Σ_v w_t(v) = 1.

*Proof.* M is multiplication by a function of modulus one; H acts on the rail index by the real orthogonal matrix 2^{−1/2}[[1, 1], [1, −1]] (rows b = +1, −1; columns a = +1, −1); S is a bijection of V, namely (x, b) ↦ (x + b, b). All three are unitary. The matrix element ⟨(x + b, b)|W|(x, a)⟩ is 2^{−1/2} times the gain of the arc, and is zero between vertices not joined by an arc; expanding ⟨v|W^t|v₀⟩ as a sum over intermediate vertices gives the sum over histories of 2^{−t/2} times the product of gains. The last claim is ‖W^t δ_{v₀}‖² = 1. ∎

**Proposition 2 (C4).** N_t(x, b) = C(t − 1, (t − 1 + x − b − x₀)/2) for t ≥ 1 (zero when the lower index is not an integer in range), so the count's position weight from (x₀, a₀) is C(t, (t + x − x₀)/2)/2^t, for every θ and both a₀. From a general initial distribution it is the convolution of the initial position distribution with this binomial.

*Proof.* A history is determined by its sequence of moves b₁, …, b_t in {+1, −1}, any sequence is allowed, and the end vertex is (x₀ + Σb_i, b_t). The number of sequences with given sum and given last move is the number with the remaining t − 1 moves summing to x − x₀ − b. Summing over b gives Pascal's rule. The count does not involve the gains. ∎

**Proposition 3 (C6, p = 1).** With read rate p = 1 the weights from v₀ under the square equal c_t.

*Proof.* After a read the state is diagonal. If it is δ_v, one tick gives the vector Wδ_v, which has modulus-squared 1/2 on each of the two vertices reached from v by Proposition 1's matrix elements, and diag makes it the mixture of those two with weights 1/2 each. So the diagonal evolves by the Markov chain that follows each of the two arcs with probability 1/2, whose t-step distribution from v₀ is c_t. ∎

*Computed, not proved:* monotone interpolation in p at θ = 2π/8, t = 8; the same result when only the site is read (attacks/04).

**Proposition 4 (gauge and classes; S3).** (i) Let φ assign to each arc a phase of the form χ(h) e^{−iθ′x} with χ(h) = ±1 depending only on h. The resulting step is unitary if and only if χ(−1) = −1 (given χ(+1) = +1); it is then W with field θ′. (ii) With G multiplication by (−1)^x: W_{θ+π} = W_θ G and G W_θ = −W_θ G; hence position weights from any start and at any length are the same for θ and θ + π. (iii) Let K be complex conjugation in the vertex basis; K W_θ K = W_{−θ}; hence for a start vector with real components in the vertex basis position weights are the same for θ and −θ.

*Proof.* (i) The rail matrix becomes 2^{−1/2}[[1, 1], [1, χ(−1)]], orthogonal exactly when χ(−1) = −1. (ii) e^{−i(θ+π)x} = (−1)^x e^{−iθx}, so M_{θ+π} = M_θ G and W_{θ+π} = W_θ G. G commutes with H and M, and (G S ψ)(x + b, b) = (−1)^{x+b}ψ(x, b) = −(S G ψ)(x + b, b), so G S = −S G and G W_θ = −W_θ G. Moving every G to the left, W_{θ+π}^t = (W_θ G)^t = ±G^t W_θ^t, and G^t is a multiplication by ±1 at each site, which does not change the modulus at any vertex. (iii) S and H are real in the vertex basis and K M_θ K = M_{−θ}. ∎

**Given statements used** (not proved here): A4 (Z5-08), A5 (Cedzich et al., Theorem 1 and eq. (7); Z5-07 revival check), A6 (Z5-07), A9 (auditor's relation, recomputed). Their scopes are in FORM.md section 2.

**Consequences C2, C3, C5** are implications from these givens and are argued in FORM.md section 4.

## 3. Programs and records

| What | Where | Result |
|---|---|---|
| Enumeration of all histories to length 12; classes; instance at 8 ticks | `attacks/01_director/` | P1 to P6 hold; P7 FAILED and kept (badly chosen field); 01b: Q1 to Q3 hold |
| Auditor's two-time relation; typing of the rule | `attacks/02_auditor_U1_24/` | U1 to U4 hold |
| Challenger's program (own code) | `attacks/03_challenger/` | rerun by the director, identical bytes; failed predicates P1L, P3b, P6, P7 and the golden-ratio part of P8 kept |
| Read rate | `attacks/04_director_reads/` | R1 to R4 hold |
| Flagship simulation | `Director_G/ZG1_flagship/` at `3ee02518` (Director G4) | replayed, `function_replay/README.md`: exact section identical; floats to 3.3e-12 |
| Linear-gain ray bound | `Director_Z/findings/Z5-07_ray_bound_linear_gain/` | theorem, checks, Lean file for the telescoping step |
| Laboratory correspondence | `Director_Z/findings/Z5-08_electric_walk_correspondence/` | operator identity; ring check; speeds |

Every program fixes its predicates in its docstring before the first run and refuses to overwrite its result file.

## 4. Limits

One walker; one dimension; equal-length composition only; constant force for anything proved; no apparatus; no decoherence mechanism; no claim that the list {count, square} is exhaustive on this carrier; no measured data used; no human reader other than the principal.

## 5. Status

| Item | Status |
|---|---|
| Propositions 1, 2, 3 | proved here (elementary), checked by enumeration |
| Proposition 4 | proved here; (i) checked for powers −6 to 7 and one non-power assignment; (ii) checked by the challenger on 3600 instances to 80 ticks; (ii) and (iii) hold only for starts as stated ((iii) needs real components) |
| C2, C3, C5 | follow from givens whose own review is recorded in their folders |
| S5 for varying force | numerical evidence from one simulation |
| Candidate | DRAFT 3; not declared standing; not an ontology |
