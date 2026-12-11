# Z5 "Gram Records": Form (STIPULATED CANDIDATE IN PREPARATION, DRAFT 0, NOT AN ONTOLOGY)

**Kirtus Justus**, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Director Z6 (Claude, Anthropic), assistance, 11 December 2026.

Every stipulation below is numbered and can be broken on its own. "Proved" means proved in this program's working findings, under their stated hypotheses. Each finding was challenged once by the same model family unless marked otherwise. None is issued, and none is independent review.

## Stipulations

| ID | Stipulation | Kind |
|---|---|---|
| **S1** Carrier | The configuration space is the vertex set V of one finite gain digraph of the G10 class: one step A, the same at every tick, with every non-zero entry a root of unity, exactly d non-zero entries in each row and column, and A*A = dI. A run starts at one vertex (a sharp start). Settings of an experiment are vertices, chosen by the start. | ADDED |
| **S2** Records are carrier | A record is a register made of vertices of the same carrier. It is written by a vertex-controlled step G = Σ_x \|x⟩⟨x\| ⊗ C_x, where all the C_x are class steps of **one** degree. W, and the walk step composed with it, are then class steps of the joint carrier (G4 O5, proved). | ADDED (form); closure FOLLOWS |
| **S3** Add before weighing | For an end vertex y of the joint carrier, the weight of an event S is ‖Σ_{h∈S, h→y} amp(h) r(h)‖², where r(h) is the register vertex left by the history h. (Whole-case challenger W2: records here are **vertices**. The "record vectors" of F1, F5 and BRAND are the walker-path grouping of D4: c(p) = Σ over register paths. Both readings give identical weights at walker vertices; SPECIFICATION D4.) | **ADDED: the rule row's open choice, taken, not explained** |
| ~~**S4** No hidden assignment~~ | ~~An unread record carries no definite value beyond its vector r(h). Pair contrasts are not assumed to come from one joint distribution of ±1 values.~~ **Withdrawn (challenger 3, wound 2).** As written S4 asserts nothing that can fail. It is the absence of an assumption, so it was not a stipulation; on a standing candidate an empty stipulation is a kill. Its content is now the derived statement **F10**. | ~~ADDED~~ withdrawn |
| **S5** One read | The only read is the end-vertex read of the joint carrier at a chosen tick. "Measurement" means class steps, then that read. | ADDED |

## Consequences (statements as their sources word them; scope included)

| ID | Statement | Source and standing |
|---|---|---|
| F1 | An instrument leaves the walker's state unchanged if and only if its register vector C_x\|r₀⟩ is one vector for every pair x, y with P_x ρ P_y ≠ 0 | Z6-10 Theorem B; challenged once; Lean (algebra) |
| F2 | Every change of the walker's state is seen by some degree-2 class step chosen after the instrument, followed by the end read, on an even vertex set. No degree-2 step exists on an odd vertex set. **Scope (challenger 2, W7): needs M even.** For odd M the class has no degree-2 step on any vertex set: two columns of a degree-2 step that share support need two roots of unity summing to 0, i.e. a ratio −1. F2 then holds only on a carrier whose M may be enlarged to an even multiple | Z6-10 Theorem C; Lean C1, C2, O1 |
| F3 | On a finite homogeneous carrier, from a start reached from a sharp vertex by the same U, with one intervention and then the same U: every changed reduced walker state is seen by the **read of the launch vertex** within N(N − 1) + 1 consecutive ticks (N² − 1 also suffices). "Seen" is exact; there is no margin from the dimension alone. **The original unrestricted claim is REFUTED_IN_SCOPE** (Neon 4; G4 O6) | ACR14 proof read; G6 separately, as reported; Z6-12 challenged once |
| F4 | Under the square, a record in k copies is made readable again (in the joint parity, read with every copy) only by acting on all k, within the family C(k, E), where the only action on a copy is a Hadamard | Z6-05; challenged once |
| F5 | A controlled coin of the class writes weak records: one bit per copy, a product over copies, overlap (1 + w)/2. The two reads (count, square) agree exactly when Re ovⁿ = 0 | Z6-09; Lean L1 to L4 |
| F6 | For n arms compared in balanced pairs, Σ_{i<j} K_ij ≥ −n/2, where K_ij = (W₊ − W₋)/(W₊ + W₋) = 2 Re⟨v_i, v_j⟩/(\|v_i\|² + \|v_j\|²) is the balanced contrast of arms i and j (W± the weights of the sum and difference ports; Z6-11; challengers 2 and 3: K was not defined here), with equality iff the unit vectors sum to 0 within every class of equal norms. Separating S3 from G6's v0.1 by this test needs per-preparation strength calibration | Z6-11; challenged once; G6 separately |
| F10 | No joint ±1 assignment reproduces S3's balanced pair contrasts for an odd number of arms. For ±1 values, Σ_{i<j} E[s_i s_j] ≥ −(n − 1)/2. S3 reaches −n/2: for n = 3, the arm amplitudes w^j of the cube-root Fourier step give −3/2 < −1. Even n: no separation (both reach −n/2). Use against a rival needs F6's calibration (equal, fixed strengths) | G4/f10_hidden_assignment (H1, H3 exhaustive to n = 7; H2 failed and kept; H2a, H2b) |
| F7 | ~~A finite carrier returns **arbitrarily close** to any state.~~ (W5: false as worded. The orbit of \|0⟩ under a Hadamard step never comes near \|1⟩.) A finite carrier's step returns arbitrarily close to the identity up to phase: for every ε there are infinitely many t with ‖U^t − e^{iθ}I‖ < ε. So every state returns close to **itself**. An exact return holds on some carriers (U³² = I on Z6-04's) and not on others: H·diag(1, e^{iπ/4}) has no exact projective period | ACR08; G4 O7 (checked here) |
| F8 | ~~Restrictions on the read exponent, given S3~~ (W4: S3 already fixes the exponent at 2, so that reading is empty.) Restrictions on the read exponent, given **addition before weighing**, which is S3 with its exponent left open, and each import's own hypotheses (CASE_G2 §2a; listed in ANSWERS, "Why the Born rule?": a complete preparation menu and absolute port-local reads for `ad73da1`; conservation of the raw sum from both sharp starts for `6ecc52a`). **This is a different claim from the original "given S3"** (ACR Core: report the original's disposition beside the substitute's). The original was empty, so it is withdrawn, not answered. Support for exponent 2 is independent of S3's square, not of S3's addition. Not a derivation of S3 | G6 `ad73da1`, `6ecc52a`, cross-reviewed |
| F9 | The class contains networks whose read statistics no real model of Renou et al.'s form (E1) gives. That form is: real states and effects, sources that are products given shared randomness, tensor composition, local reads. Witnesses: (a) one homogeneous degree-4 step with 24th-root gains, T = √(30 + 12√6) ≈ 7.706742 > 1540327335869/200000000000 = 7.701636679345, G6's exact integer bound ~~> 7.701636679~~ (W9: a truncation below the bound); (b) one homogeneous degree-16 step with eighth-root gains giving the whole ideal distribution (Renou et al., Proposition 1) | G4: self-checked and challenged once (a); PR 324 replayed (b); G6's certificate reproduced |

## What is not in the form

- A reason for S3. The rule row's first face is taken as a choice (G3 O2, O8).
- A single outcome. S5 gives weights (G3 O11).
- Why vertices are what is read, why roots of unity, and why norm preservation.
- Space, time, gravity, matter.

Z5 makes no claim on any of these.
