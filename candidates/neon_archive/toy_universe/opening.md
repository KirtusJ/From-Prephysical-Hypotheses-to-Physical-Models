# Opening Brief: Adversarial Claim Review of a Stipulated Total-Ontology Candidate Toy Universe (TLRU)

**Status:** Opening (ACR Gate G1 initiation)<br>
**Subject:** **TLRU** (*Timeless Locally-Reversible Relational Universe*), an original **stipulated total-ontology candidate toy universe** and its symmetric two-rim specialization (**TLRU-Janus**), tested against two explicit rivals (**TLRU-PH**, an asymmetric Past-Hypothesis single-rim rival, and **DCA**, a locally irreversible dissipative causal-automaton rival).<br>
**Adoption Record (Core 15.1):** ACR FULL profile adopted with `acr.core` 1.0, `acr.mathematics` 1.0, and `acr.science` 1.0 (smallest sufficient module set). Commission passed on by Director Codex reporting the user's go-ahead (recorded as passed on).<br>
**Ontological Disclaimer:** TLRU is strictly a **stipulated total-ontology candidate toy universe**. Any mathematical consistency or internal structure demonstrated in this toy world does **not** establish an ontology of our physical world. Every failure of totality discovered during this review will be stated explicitly.

---

## 1. Review Question

> **Main Question:** Can a finite, unlabeled (coordinate-free), purely local, time-reversal-symmetric, locally reversible relational toy universe (**TLRU**) — stipulated with **no** primitive external clock, **no** primitive temporal orientation, **no** primitive observer/system partition, **no** primitive initial microstate, and **no** primitive probability measure — internally realize **emergent causal foliation**, **localized interacting structures**, and **reliable, directionally asymmetric internal records** (where an internal localized "record" motif faithfully tracks a distinct earlier localized event rather than a spurious fluctuation), **without** smuggling in external time, asymmetric laws, hand-picked initial conditions, or external selection? And where does totality mathematically hold versus provably fail?

---

## 2. Motion Under Review

We put forward the following candidate motion for adversarial stress-testing (with no favored outcome):

- **M1 (Structural Closure):** A purely local, radius-2, undirected two-relation graph constraint $(V, E_S, E_T, \sigma)$ equipped with a strictly time-reversal-symmetric, spatially homogeneous, nonlinear second-order reversible local law
  $$\sigma(u_1) \oplus \sigma(u_2) = F\big(\sigma(v), \{\sigma(w) : w \in N_S(v)\}\big)$$
  defines a well-posed timeless relational ontology without external coordinates or primitive temporal arrows.
- **M2 (Symmetric Boundary / Janus Emergence):** Adding a strictly local, strictly time-reversal-symmetric rim admissibility constraint (requiring every degree-1 temporal-rim vertex to carry a low-complexity boundary state $\sigma(v) = 0$, **TLRU-Janus**) suffices to allow non-trivial interacting histories in which an internal localized "record" motif near a rim exhibits genuine **same-slice redundancy** and **asymmetric rim-ward vs. interior-ward record fidelity** — without introducing an asymmetric law or selecting one privileged "past" rim.
- **M3 (Totality Claim — Under Strict Audit):** TLRU (or TLRU-Janus) achieves ontological totality: its stipulated primitives and local rules alone specify a self-contained world containing its own temporal ordering, records, and observer-relative asymmetries without external scaffolding.

Each sub-claim (M1, M2, M3) will be assessed separately and may receive a different ACR disposition (including `REFUTED_IN_SCOPE`, `CONDITIONAL`, or `SUPPORTED_IN_SCOPE`).

---

## 3. Serious Rivals

To avoid grading our candidate in a vacuum, we compare TLRU / TLRU-Janus head-to-head against two explicit rivals:

1. **Rival R1 — Past-Hypothesis Single-Rim Reversible Universe (`TLRU-PH`):** Same reversible bulk law, but explicitly breaks symmetry by stipulating one low-complexity rim ("past") and one unconstrained rim ("future"). Sacrifices temporal symmetry and totality at the boundary in exchange for unconstrained forward dynamics and zero far-rim boundary constraints.
2. **Rival R2 — Locally Irreversible Dissipative Automaton (`DCA`):** Drops local reversibility and temporal symmetry in the bulk law (a directed, many-to-one contractive local rule) with *no* low-complexity rim constraint, testing whether local dissipation alone generates reliable internal records via attractor self-organization without a Past Hypothesis.

---

## 4. What Could Defeat the Motion (Pre-Committed Decisive Failure Tests)

The candidate is exposed to four explicit, pre-committed failure tests before any rule tuning or computation begins:

- **FT-1 (Locality / Totality Obstruction):** If purely local finite-radius constraints provably cannot exclude disconnected multi-universes ($U_1 \sqcup U_2$), closed timelike loops (tori, twisted tori, Klein bottles), or external meta-structure (the law $\mathcal{L}$ standing outside $U$, plus an external counting measure over admissible models), then **M3 (Totality)** is **refuted** (or strictly broken at those named seams) regardless of how well internal patterns behave.
- **FT-2 (Unconstrained-Bulk Record Collapse):** If in unconstrained `TLRU-bulk` (free cylinders and closed tori without rim constraints), exact bijectivity and time-reversal involution force zero same-slice mutual information between disjoint regions (on free cylinders) and exact past-future symmetry of all local record fidelities, then no intrinsic record arrow can emerge from local reversibility alone.
- **FT-3 (Janus Two-Rim Collapse or Retrocausal Conspiracy):** In `TLRU-Janus` (symmetric $\sigma = 0$ on both rims):
  - *Collapse mode:* If the two-rim constraint eliminates all non-trivial interacting record-bearing histories (leaving only trivial zero, periodic, or sparse non-interacting states), **M2 fails**.
  - *Conspiracy / retrocausal mode:* Even if non-trivial solutions exist, if the far rim imposes severe fine-tuning ("conspiracies") that destroy forward record fidelity, induce strong pre-correlations, or make reliable recording exponentially rarer or less faithful than in `TLRU-PH`, **M2 is weakened or defeated relative to R1**.
  - *Global symmetry mode:* If global symmetry forces every interior observer/reader without an external rim-label to face exact global two-way ambiguity (unless conditioned on a local thermodynamic/complexity gradient), that exact conditional dependence must be surfaced rather than hidden.
- **FT-4 (Rival Dominance / Self-Organization Test):** If `TLRU-PH` strictly dominates `TLRU-Janus` without any compensatory structural gain, OR if `DCA` achieves reliable finite-block records without any boundary constraint (defeating the motivation for reversible + boundary architectures), we must record that outcome faithfully. Conversely, we will test whether `DCA` suffers its own decisive failure on finite timeless blocks (Garden-of-Eden / spurious fake-record configurations).

---

## 5. Planned Verification & Audit Trail

1. **Literature Grounding:** Inspect primary literature for local-constraint limits (Gaifman/Hanf), timeless/relational dynamics (Page–Wootters, Barbour–Koslowski–Mercati), two-time boundary conditions (Schulman), reversible cellular automata (Fredkin–Toffoli, Margolus, Takesue), and internal observers/records (Wolpert, Rovelli, Albert).
2. **Exact Mathematical Specification & Dependency Map:** Separate stipulated primitives, derived theorems, conjectures, computational checks, and explicit totality gaps.
3. **Exact Finite Enumeration (Python) + Independent Offline VM Cross-Check (C on PCP-OS):** No reliance on noisy sampling for core finite verdicts; every decisive finite invariant and comparison metric will be independently computed in freestanding C inside an isolated offline PCP-OS snapshot (`-nic none`, `snapshot=on`, fail-closed readback verification).
4. **Closure:** Complete ACR review record, Core 15.8 fidelity check, disposition per sub-claim, lessons on what helped/failed, and concrete attack targets for Director Codex's independent review.
