# Z5 "Gram Records": Specification (STIPULATED CANDIDATE IN PREPARATION, DRAFT 0, NOT AN ONTOLOGY)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic), assistance, 11 December 2026.

## 1. Definitions

- **D1, Carrier.** A finite set V and a step A ∈ ℂ^{V×V}. Every non-zero entry of A is a root of unity of order dividing a fixed M. Every row and every column has exactly d non-zero entries, and A*A = dI. The normalised step is U = A/√d.
- **D2, Run.** A sharp start v ∈ V; the state after t ticks is U^t|v⟩. A **setting** is part of the start vertex. Different settings are different runs of the same U.
- **D3, Register and instrument.** A register is a factor R of the vertex set, V = W × R. An instrument at a tick is the joint class step Σ_x |x⟩⟨x| ⊗ C_x, where the C_x are class steps on R of **one** degree d_C. In a homogeneous carrier, an instrument and the walk are blocks of one step, with a clock factor (Z6-08 Theorem 2; G4 `clocked_network.py`; PR 324).
- **D4, Weight (S3).** ~~For an end vertex y = (w, r), the weight of a set S of histories is ‖Σ_{h∈S, w(h)=w} amp(h) e_{r(h)}‖². With the normalisation d^{−t}, the weights over all end vertices sum to 1.~~ (Whole-case challenger W1: as written, the formula never uses r, and the total over joint vertices is \|R\|; for example 2 at t = 3 with a flip register.) **Joint form (S3 as stipulated):** for a joint end vertex y = (w, r), weight(S, y) = \|Σ_{h∈S, h→y} amp(h)\|². All histories ending at y leave the same r, so this is the square on the joint carrier. ~~With the normalisation d^{−t}, the weights over all joint end vertices sum to 1.~~ (Director Codex, `ad4bac4`: false for an arbitrary S. After two Hadamard ticks, keeping the three positive histories gives (1, 1/4), total 5/4; checked here by hand.) **For the complete launch** (S = all histories) the weights over joint end vertices sum to 1. A restricted set S has weight given by its restricted amplitude sum, and no bound of one holds in general. **Gram form (walker marginal):** summing over r gives, at a walker vertex w, ‖Σ_{h∈S, w(h)=w} amp(h) e_{r(h)}‖². Grouping histories by walker path p, this equals ‖Σ_p amp_walk(p) c(p)‖², where c(p) is the register vector the path leaves, **restricted to the register continuations of p that lie in S** (Director Codex: substituting the whole vector for a restricted S is wrong; one site, one Hadamard on the register, S = register end 0: true weight 1/2, unrestricted substitution 1) (for one instrument and **S complete**, C_x\|r₀⟩; micro-review). This is the Gram form that BRAND, F1 and F5 use.
- **D5, Read (S5).** The read at tick t is the distribution of the end vertex. Coarse-graining over factors of V (padding qubits, clock, settings) is stated with each use.
- **D6, Recurrence tolerance.** A record (R, r) is **retained to tolerance ε up to tick t** if the reduced register state stays within trace distance ε of its state at writing. The lifetime depends on R, ε and U (G4 O7).
- **D8, An intervention inside one homogeneous step** (whole-case challenger W3). S1 has one step at every tick, so "an instrument at tick k, then U alone" (F2, F3) is read inside the world as follows:
  - a clock factor of length L;
  - a start-vertex flag f selecting whether the block at clock state k applies the instrument Σ_x \|x⟩⟨x\| ⊗ C_x (f = 1) or a constant register step C (f = 0). The f = 0 run is invisible to the walker by F1, so it serves as the unmarked reference;
  - every other block is the walk A on the walker together with a degree-d_C step on a private padding register, so every block has the joint degree;
  - **L ≥ k + N(N − 1) + 2**, so that the instrument block does not recur inside F3's window. Within the window, the walker's reduced state then evolves by U alone.

  F2's "step chosen after the instrument" is a setting-controlled block in the same way. This is an argument written after the challenge and not yet computed.

  **Odd joint degree (challenger 2, W8).** When the walk's degree and a setting block's degree differ (e.g. a degree-3 walk and the degree-2 step of F2), "in the same way" fails as written. Answer: pad each block with a private factor of the other's degree, so every block has degree 6 = 3·2. This is an argument and was not computed; D8′ (ii) is the same device.
  *Follow-ups, same day.*
  - **Computed** (`G4/d8_clocked_intervention/`) in one sampled family.
  - **Strengthened by the builder** (`builder_whole/attempt1/FINDINGS.md`, proof read here, both programs rerun byte-identical). This is **D8′**.
    - It holds for general N, walk degree d, instrument degree d_C, register size and root-of-unity gains.
    - The instrument block has two completions of degree d·d_C: (i) instrument then walk in one tick; (ii) instrument alone, with a padding copy of the walker carrying the walk's degree.
    - The clocked step is in the class, of degree d·d_C.
    - For k+1 ≤ t ≤ k+L the walker's state is U^{t−k} Φ_f(σ_k) U^{−(t−k)} under (i), and the same with one tick fewer under (ii).
    - So **L ≥ max(k+1, N(N−1)+2) suffices** for F3's window. The bound L ≥ k + N(N−1) + 2 above is sufficient but not needed.
    - Necessity of L ≥ k+1 is conjectured, with witnesses only.
- **D7, Source cut.** In a network, a tick t_s at which the joint state factors as a product of source states and local auxiliaries, independently of the settings once the setting registers are factored out. It is printed for E5 (PR 324) and is by construction for E3. Product sources are a property of the run, not a stipulation.

## 2. Statements

Each statement is given with its hypotheses in the form its proof uses. Proofs are by reference; each reference was read by this side.

1. **Closure** (S2). If A is a class step of degree d_A and every C_x has degree d_C, then (A ⊗ I)·Σ_x |x⟩⟨x| ⊗ C_x is a class step of degree d_A·d_C. *Proof:* each entry is a single product; then X*X = d_A·d_C·I (G4 O5).
   *Strengthened by builder 2 (`builder_whole/attempt2/`; proof read here; both programs rerun, identical apart from their path line):* **if and only if.**
   - For d_A ≥ 1 (equivalently A ≠ 0): (A ⊗ I)G, and likewise G(A ⊗ I), with G the controlled step of S2 (renamed from W, which names the walker factor in D3; challenger 3, wound 5), is a class step with gains in μ_M exactly when every C_x is a class step with gains in μ_M and all the C_x have one degree.
   - For d_A = 0 only the "if" direction holds. A*A = 0 gives A = 0, so the product is 0, a class step of degree 0, for every family C_x. Witness: two walker vertices, one register vertex, C₀ = [1], C₁ = [0] (Lean, `sub_directors/lean/DegreeCheck.lean`).
   - So, for d_A ≥ 1, S2's "one degree" clause is necessary, not only sufficient.
   - Lean (sub-director lean, PR 328; `sub_directors/lean/Closure.lean`): the Lemma below and both orders of the "if and only if", with the degree d_A·d_C. Lean's statement assumes d_A ≥ 1, M ≥ 1 and non-empty W and R. The two corollaries are not formalised.
   - Lemma: a square matrix with entries 0 or of modulus 1 and Y*Y = DI already has D non-zero entries in every row and column. So D1's count clause follows from its other two clauses.
   - Corollary: a walker-controlled register permutation is always in the class.
   - (A ⊗ B)G needs every B·C_x to be in the class with one degree. Common-degree C_x are not enough: A = I, B = C₀ = C₁ = H gives I ⊗ 2I.
   - Computed only at N = 2, |R| ≤ 3, M ∈ {2, 4}. The proof is general.
2. **F1.** Z6-10 Theorem B.
3. **F2.** Z6-10 Theorem C, on an even vertex set. Lean C1, C2, O1.
4. **F3.** ACR14's theorem (G4; Z6-12, section ACR14). Hypotheses: finite N, a start reached from a sharp vertex by the same U, one intervention, then U alone, and the launch-vertex read. A sufficient window is N(N − 1) + 1 consecutive ticks (G6, as reported); N² − 1 is also sufficient. The original unrestricted statement is REFUTED_IN_SCOPE (G4 O6).
5. **F4.** Z6-05 item 1, within C(k, E).
6. **F5.** Z6-09, with G6's and ACR11's correction. Lean L1 to L4.
7. **F6.** Z6-11, corrected equality classification. G6's calibration point is a hypothesis of any use against a rival.
8. **F7.** Recurrence: for every ε > 0 there are infinitely many t with ‖U^t − e^{iθ}I‖ < ε. That is the standard finite-dimensional unitary recurrence, not re-proved here. Exact projective periods exist on some carriers and not on others (G4 O7).
9. **F8.** G6's imports, with their hypotheses (CASE_G2 §2a).
10. **F9.** E3 together with E4, and E5 together with Renou et al.'s Proposition 1. The rival class is (E1): real local states and effects, sources that are products given shared classical randomness independent of the settings, tensor composition, local reads. Outside it: a real joint source; non-product but operationally independent sources (Hoffreumon and Woods, as reported via PR 324; not read here); changed composition.
11. **P4.** A quadratic form in the history vector has I₃ = 0 identically. E8 checks the implementation.

## 3. Status table

| Item | Self-check | Challenger (same family) | Lean | Other family | Read by this side |
|---|---|---|---|---|---|
| S2 closure | yes | no | yes, for d_A ≥ 1 (PR 328) | no | proof |
| F1 | yes | once | algebra | G6 corrected wording | yes |
| F2 | yes | once | yes | no | yes |
| F3 | yes | once (tick-1 reduction) | no (G6 reports Lean for its backward step) | G6 separately, as reported | ACR14 proof read |
| F4 | yes | once | no | no | yes |
| F5 | yes | once | yes | G6 corrected | yes |
| F6 | yes | once | inequality only, by an algebraic route, not Z6-11's integral (PR 328) | G6 separately | yes |
| F7 | yes | no | no | GPTAuditor1 | O7 check here |
| F8 | — | — | — | G6's own | cross-reviewed |
| F9 (E3, E4) | yes | once (24th-root value) | no | G6's certificate (GPT family) | certificate re-implemented |
| F9 (E5) | replay only | PR 324's own | two lemmas (PR 324) | GPTAuditor1 | replay read back |
| P4 | yes | no | no | no | yes |

## 4. Limits

- Finite carriers only. Fourth-, eighth- and 24th-root gains are computed.
- One read. No single outcome. No dynamics beyond the fixed step.
- A setting is a start vertex, so a change of setting is a different run, not a choice inside a run.
- No correspondence with any laboratory (OP-09).
