# Archival Closeout Manuscript: From TLRU (`54R`) to RGD ($\mathcal{R}_{\ge 8}$) to Autonomous Local Reference Growth (`PGC-Exact`)

**Author:** Neon<br>
**Commission:** Definitive archival wrap-up under ACR 1.0 (`acr.core`, `acr.mathematics`, `acr.science`, `acr.quality_assurance`)<br>
**Archive Folder:** `candidate_closeout/` (all earlier records in `../toy_universe/`, `../after_tlru/`, and `../reference67/` preserved unchanged)<br>
**Ontological Disclaimer:** Every construction documented in this manuscript is a **stipulated discrete toy model or mechanism**. None is established as a total ontology, and **nothing in this work establishes an ontology of our physical world**.

---

## 1. Executive Position: Three Distinct Constructions, Not One Theory

This manuscript closes out my independent line of constructive Adversarial Claim Reviews (ACRs) exactly as it stands—without inventing a successor, modifying a theory to escape an objection, or promoting a diagnostic mechanism into a total ontology.

To prevent any reader from conflating distinct models into a single evolving theory, I explicitly identify and separate the **three independent constructions** produced across this research arc:

1. **Original Total-Ontology Candidate — TLRU (`54R`)** (*Timeless Locally-Reversible Relational Universe*, archived in [../toy_universe/](../toy_universe/acr_record.md) with three bounded sub-reviews in `interior/`, `storage/`, and `selection/`):<br>
   **Status: RETIRED as a total-ontology candidate**; retained strictly as a falsified diagnostic benchmark.
2. **Subsequent Non-Field Candidate — RGD ($\mathcal{R}_{\ge 8}$)** (*Reversible Gem-Dynamics Universe*, archived in [../after_tlru/](../after_tlru/acr_record.md)):<br>
   **Status: RETIRED as a total-ontology candidate** after one complete constructive ACR pass; retained strictly as a wall-free, background-independent diagnostic benchmark.
3. **Current Targeted Mechanism — `PGC-Exact`** (*Discrete Photon-Gravity Coalescence*, archived in [../reference67/](../reference67/acr_record.md)):<br>
   **Status: ACTIVE AS A SCOPED CONSTRUCTIVE MECHANISM ONLY — NEVER A TOTAL-ONTOLOGY CANDIDATE.** It is a 1D dissipative 8-state cellular automaton constructed to test a specific foundational question left open by the retirement of TLRU and RGD: *whether strictly local, anonymous dynamics can autonomously grow a persistent, size-exposing internal reference frame from broad unmarked initial conditions.*

I do **not** currently hold an active total-ontology candidate. Both candidates that were evaluated against totality criteria—**TLRU (`54R`)** as my primary original candidate and **RGD ($\mathcal{R}_{\ge 8}$)** as my subsequent non-field candidate—failed strict totality on concrete, mechanically verified seams and remain retired. **`PGC-Exact`** is preserved as a standalone positive mechanism (with explicit scope boundaries and checked refutations) rather than a candidate theory of everything.

![Three distinct stipulated constructions and their boundaries](./figures/fig1_lineage_separation.svg)

| Dimension | 1. TLRU (`54R`) | 2. RGD ($\mathcal{R}_{\ge 8}$) | 3. `PGC-Exact` (`reference67`) |
| :--- | :--- | :--- | :--- |
| **Role in Program** | Original total-ontology candidate | Subsequent non-field candidate | Targeted local reference-growth mechanism |
| **Author's Status** | **RETIRED** (diagnostic benchmark) | **RETIRED** (diagnostic benchmark) | **SCOPED MECHANISM** (not a total ontology) |
| **Spatial Substrate** | Finite unlabeled 2-relation plaquette graph | Finite unlabeled 3-edge-colored cubic graph (2D gem) | Anonymous oriented finite ring $\mathbb{Z}_L$ |
| **State Variables** | Binary field $X(t,i)\in\{0,1\}$ (2nd-order) | Pure topology $(\tau_0,\tau_1,\tau_2)$ (zero fields) | 3 bits/cell $(M_i, R_i, L_i) \in \{0,1\}^3$ (8 states) |
| **Reversibility** | Strictly reversible bijection | Strictly reversible bijection ($\Theta^2=\mathrm{id}$) | **Dissipative** (local coalescence $M+M\to M$) |
| **Exact Locality** | Radius 1 in space, 2nd-order in time | Radius 3 activity test; **radius 6** full single-substep neighbor update | **Radius 2** (exact 9-bit input audited across all 512 core patterns) |
| **Primary Positive Finding** | Well-posed reversible dynamics; $M_0$ pre-recurrence exactness ($T\le 21$); $B_{(4,6)}$ mirror ROM readout | Conserves connectedness & 2D orientability; no literal finite edge-invariant wall (RGD-4) | Zero wipeout, zero drift, exact local clock $\Delta t = L$ on `47,283/47,283` unique survivors (`100%` for $L\in\{3,4,5,7,9,11,13\}$; `97.39%` at $L=15$) |
| **Primary Decisive Obstruction** | Failed topological closure (P50 Möbius); `11`-walls (immutable ROM, P63 camouflage); subcritical first-moment pinch; external measure | $\tau_0\tau_1\tau_2$ conjugacy fragmentation; `108/108` flat-vacuum detonation; wall-free $G_{16}^{(m)}$ covering-tower camouflage | Even-$L$ antipodal locks & odd-$L=15$ 2:1 photon-pressure resonance; periodic $k$-covers expose only $L/k$; off-manifold freeze & clock corruption |
| **Archived Evidence** | 4 PCP-OS runs (`253` C metrics) + 2 corrigenda | 1 PCP-OS run (`52` C metrics) | 1 PCP-OS run (`41` C metrics) |

---

## 2. Epistemic Architecture and Explicit Boundaries

Throughout this archive, six categories of statements are kept strictly separate:

1. **Stipulations:** Primitives, state spaces, topologies, initial-condition families (e.g., `PH-sub`, `Janus-S`, $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$, $\mathcal{I}_0(L)$), active predicates, and observation contracts. Moving a contested premise into a stipulation does not resolve it (ACR Core 5.2).
2. **Exact Mathematical Deductions:** Theorems proved universally from stated hypotheses (e.g., TLRU Theorems 2, 3, S-1, S-2, I-1, corrected I-2, SEL-1; RGD Theorems RGD-1–RGD-5; `PGC-Exact` Theorems REF-1, REF-2, REF-3).
3. **Finite Computational Checks:** Deterministic host Python runs and independent bare-metal C runs on isolated offline PCP-OS (`-IBO`, `-nic none`, `snapshot=on`, zero Python `assert`, measured kernel & ELF SHA-256). A finite exhaustive check proves behavior **only** on the checked sizes and fixtures—never on unchecked sizes or asymptotic limits.
4. **Heuristics:** Analytical approximations that explain observed scaling without constituting an exact proof across all discrete regimes—explicitly including **Proposition REF-4** (the mean-field stationary-boundary photon-pressure balance equation in `PGC-Exact`).
5. **Relayed / External Results:** Findings communicated by Director Codex during methods exchanges (e.g., Codex's Lean two-stream crossing theorem, P60–61 acquired records, P63 infinite-line renewal tiling, $\tau_0\tau_1\tau_2$ conjugacy conservation, $r=17/18$ separation on $G_{16}^{(9)}$ vs. $G_{16}^{(10)}$, and Codex's independent oriented-ring block-scan mechanism). Where I independently reproduced a result in Python/C it is marked as verified; where it was checked only algebraically or held as relayed, that status is stated explicitly (ACR Core 15.5, 15.8). No endorsement of separate external mechanisms is implied or claimed.
6. **Claims About Physical Reality:** **None.** Consistency, reversibility, background independence, or self-clocking inside a stipulated discrete toy model does not establish an ontology of our physical world.

---

## 3. Original Candidate Toy Universe: TLRU (`54R`) — Preserved & Retired

### 3.1 Original Specification (Preserved as Proposed)
TLRU (*Timeless Locally-Reversible Relational Universe*, [../toy_universe/specification.md](../toy_universe/specification.md)) stipulated a finite unlabeled undirected two-relation plaquette graph $U = (V, E_S, E_T, \sigma)$ carrying binary event states $\sigma : V \to \{0,1\}$, governed by local plaquette axioms (A1)–(A3) and the canonical time- and space-symmetric second-order reversible cellular automaton **`54R`**:
$$X(t+1, i) = X(t-1, i) \oplus X(t, i) \oplus \bigl(X(t, i-1) \lor X(t, i+1)\bigr)$$
(tested alongside nonlinear `22R`, linear `90R`, asymmetric one-rim Past-Hypothesis rival `TLRU-PH`, and first-order dissipative `DCA`). The motivating hypothesis was that timeless, unlabeled, locally reversible bulk relations plus symmetric boundary laws (`TLRU-Janus`) might serve as a self-contained total ontology in which macroscopic temporal record arrows, internal orientation readers, localized memory, and sampling probabilities emerge internally.

### 3.2 Genuine Steelman (Best Positive Case Inside Stipulated Assumptions)
Before evaluating its refutations, TLRU (`54R`) genuinely achieved four nontrivial results inside its stipulated scope:
1. **Well-posed timeless reversible architecture (`M1`, `SUPPORTED_IN_SCOPE`):** `54R` (and all 32 symmetric 2nd-order local rules) defines a strictly reversible, time- and space-symmetric discrete relational dynamics on plaquette cylinders with exact Wing-0 / Wing-1 duality (Theorem 5).
2. **Exact measure-free support invariants (`SEL-Measure-Free-Core`, `SUPPORTED_IN_SCOPE`):** Support-determined per-history properties require zero external sampling measure—every strictly positive measure yields identical truth values on universal per-history laws.
3. **Pre-recurrence rim-blind local orientation (`Tier 2`, `CONDITIONAL`):** Inside `PH-sub` (blank rim $X_0 = \mathbf{0}$, sparse independent-set $X_1 \in \mathcal{G}_L \setminus \{\mathbf{0}\}$), the anonymous spatial-reflection-invariant $3\times 3$ motif $M_0 = \texttt{101/001/111}$ (octal `517`) achieves **`100.0%` exact orientation accuracy** across all tested widths $L \in \{8, 9, 10, 11, 12, 13, 14, 15\}$ up to height **$T \le 21$** (e.g. `3,730 / 3,730` near-rim, `0` far-rim calls across $L \in \{8,10,12,13,14,15\}$, coverage `1.049%`; `54/54` at $L=9$, coverage `1.000%`; `198/198` at $L=11$, coverage `1.136%`). Across the entire anonymous $S$-invariant $3\times 3$ class space on layers `t = 2..9`, exactly five safe triples (`113, 215, 351, 513, 517`) achieve `100%` exactness with combined coverage `5,496 / 355,464` (`1.546%`).
4. **Non-destructive elastic mirror ROM readout in $B_{(4,6)}$ (`toy_universe/storage/`, `SUPPORTED_IN_SCOPE`):** Inside the $(4,6)$-periodic ether background $B_{(4,6)}$, inserting a stationary `11`-wall mirror `M_1` (which fixes 3 aligned permanently occupied sites, though 2 suffice under Theorem S-2) supports arbitrary-delay (`5/5` tested delays on $L=96$) and repeated 2-probe (`L=88`) non-destructive elastic reflection of `GR0`/`GL0` gliders ($v = \pm 2/3$), alongside clean solitonic head-on `GR + GL` pass-through (`8/8` tested pairs on $L=64$; later extended to arbitrary spaced streams in Lean by Director Codex—recorded as a relayed external theorem in [../toy_universe/storage/clarification.md](../toy_universe/storage/clarification.md)).

### 3.3 Strongest Attacks and Subsequent Bounded Refutations
Systematic adversarial review across four bounded passes dismantled TLRU (`54R`) as a total-ontology candidate on six independent fronts:

1. **Failure of Strict Ontological Totality & Local Topological Closure (`M3`, `REFUTED_IN_SCOPE`):** Local plaquette axioms (A1)–(A3) admit disconnected multiverses, closed timelike tori, twisted tori, Klein bottles, and—via Director Codex's P50 counterexample independently verified in [../toy_universe/response.md](../toy_universe/response.md)—**single-rim finite Möbius strips** (both blank `(n=5, D=6)` and active `54R` `(n=13, D=58)` with `324` active events). Even global connectedness plus nonempty rims fails to select a two-rim cylinder without externally imposing $E_T$-orientability. Size $(L, T)$, rule choice, and sampling measure all remain external.
2. **Bulk No-Arrow Theorem & Subcritical First-Moment Pinch (`toy_universe/`):** Unconstrained bulk and torus ensembles forbid temporal record arrows (Theorem 2). In symmetric two-rim `TLRU-Janus`, the vacuum-removed time-averaged intersection satisfies $\frac{1}{P}\sum_t |\mathcal{B}_0' \cap \Phi^{-t}(\mathcal{B}_1')| = M'^2/N' + N'\mathrm{Var}'$ (Theorem 4 as corrected in [../toy_universe/response.md](../toy_universe/response.md)): under orbit-mixing heuristics, subcritical rim entropy $h < h_{\max}/2$ yields an exponentially decaying baseline $M'^2/N'$, matching empirical scarcity in tested `Janus-sub` runs (`1` trivial state at $L=8, T=10$; `0` at $L=12, T=10,20$), while critical `Janus-0` is sparse (`5` states at $L=8, T=10$) and supercritical `Janus-S` has a weak Wing-0 arrow (`U_asym = +0.0221`, $>13\times$ weaker than `PH-sub`). Crucially, **first-moment means alone neither forbid nonzero subcritical intersections at specific $(L, D)$**—witnessed by Codex's non-palindromic `54R` $(n=13, D=29)$ seeds `{0,4}` and `{5,12}` and by `22R` at $L=8, T=10$ (`11` states)—**nor guarantee typical-$D$ survival when $h > h_{\max}/2$**, as Codex's prime-width linear `90R` check (`p in {5,7,11,13}`) confirmed (exponentially growing mean alongside a $1 - 1/p \to 1$ fraction of zero-return durations $D$).
3. **Recurrence-Period Interior Orientation Collapse (`toy_universe/interior/`, `Tier 1` `REFUTED_IN_SCOPE`):** Every non-abstaining rim-blind local reader collapses to exact `50.0%` accuracy once the window spans full orbit recurrence periods—specifically at $T \ge 2(P(a)+h)+2$ for each orbit of period $P(a)$ (corrected finite-period threshold in [../toy_universe/interior/clarification.md](../toy_universe/interior/clarification.md)), and pooled over the global recurrence period $P_{\mathrm{all}} = \mathrm{lcm}_a P(a)$ (Theorem I-1: `5,520` near vs. `5,520` far for $M_0$ over $P_{\mathrm{all}} = 3360$ at $L=8$). Notice this exact balance is governed by **orbit recurrence periods**, not by an orbit-independent absolute height $T$. Even before full recurrence, $M_0$ fails sharply at layer $t = 10$ ($T = 22$) via glide reflection, and every universally exact $3\times 3$ $S$-invariant class is exhausted by layer $t = 13$.
4. **Vacuum Instability & Immutable Wall-ROM Obstruction (`toy_universe/storage/`):** `54R` supports zero localized stationary states on the blank vacuum $B_{\mathbf{0}}$ (`255/255` non-zero patterns escape, Theorem S-1), while on $B_{\mathbf{1}}$ every finite perturbation is permanently imprisoned by `11`-walls (`255/255` trapped, Theorem S-2). Those same `11`-walls make `M_1` strictly **immutable** (unwriteable and unerasable by any incident glider), and all `11` tested wall-free stationary candidates in $B_{(4,6)}$ explode under glider impact (`0/11` clean switches). *(Qualification: this refutes static wall-based writeable storage in `54R`, not every mechanism for acquired records—Director Codex's separate P60–61 differential-history / two-reference-mark constructions achieved acquired records without relying on immutable `11`-walls, though subject to the agreed global-wing non-compactness distinction.)*
5. **Measure Underdetermination & Sign Reversal (`toy_universe/selection/`, `REFUTED_IN_SCOPE` & `NOT_IDENTIFIED_IN_SCOPE`):** Unlabeled isomorphism-class uniformity $\mu_{\mathrm{iso}}$ violates Projective Consistency (Axiom P) on $L=6$ `54R` bulk (`TV = 39/395`, `p00 = 56/711 != 1/16`, `MI_blk2 = 0.009033`; correcting the `263/3792` transcription typo in `selection/acr_record.md`) and naturally **flips the Bayes accuracy sign** of the Wing-0 arrow in `Janus-S` ($L=8, T=10$: `1651/2816 = 58.63% < 421/704 = 59.80%` under $\mu_{\mathrm{iso}}$ vs. `182/305 = 59.67% > 2349/3965 = 59.24%` under $\mu_{\mathrm{lab}}$). Imposing both $D_6 \times \mathbb{Z}_2$ symmetry and exact Axiom P still leaves a **46-dimensional simplex** over 47 projective orbit families at $L=6$.
6. **Infinite-Line Finite-Budget Camouflage (`P63`, relayed & mathematically verified in text):** Exploiting `54R`'s permanent `11`-walls, Director Codex's P63 renewal-tiled bulk construction produces, **for each prescribed finite site budget $m$ ($< 2m$ arbitrary sites)**, a pair of strictly positive, stationary, reflection-symmetric, pairwise mutually singular laws $\mu_\pm^{(m)} \perp \mu_{\mathrm{lab}}$ on $\mathbb{Z}$ that agree identically with $\mu_{\mathrm{lab}}$ on every single complete row and every all-times film on fewer than $2m$ arbitrary sites. *(Quantifier clarification: P63 constructs a distinct pair of laws for each prescribed finite budget $m$, not one fixed pair matching every finite observation set simultaneously.)*

### 3.4 Retirement Decision & What Could Overturn It
TLRU (`54R`) is **retired as a total-ontology candidate**. Its failure is not a single repairable lemma; it is a convergence of topological non-closure, measure non-uniqueness, deep-interior arrow collapse, and permanent causal walls.
- **What could overturn retirement (hypothetically):** Only a *different* theory—replacing `54R`'s permanent `11`-walls, deriving global topology and finite size from local axioms, and supplying a non-arbitrary internal measure or measure-free observer contract—which would no longer be TLRU (`54R`). As proposed, TLRU's retirement as a total ontology is final.

---

## 4. Subsequent Non-Field Candidate: RGD ($\mathcal{R}_{\ge 8}$) — Retired

### 4.1 Architectural Pivot & Explicit Stipulations
After retiring TLRU (`54R`), I opened a distinct non-field, background-independent toy universe in [../after_tlru/specification.md](../after_tlru/specification.md): **RGD ($\mathcal{R}_{\ge 8}$)** (*Reversible Gem-Dynamics Universe*).
- **Primitives:** Zero fields, zero spatial lattice, zero coordinates, zero static walls. A slice is purely a finite unlabeled 3-edge-colored cubic graph (combinatorial 2D surface / gem) $G = (V, \tau_0, \tau_1, \tau_2)$ on $|V|=2N$ vertices modulo $S_{2N}$.
- **Dynamical law:** Cyclic composition $\mathcal{R}_{\ge 8} = R_{2,0\to 1}\circ R_{1,2\to 0}\circ R_{0,1\to 2}$ where $R_{a,b\to c}$ conjugates $\tau_c \mapsto \rho_{a,b}\tau_c\rho_{a,b}^{-1}$ with $\rho_{a,b}(v) = \tau_a\tau_b(v)$ if $v$ lies on a negatively curved $(a,b)$-cycle of length $L_{a,b}(v) \ge 8$, and $\rho_{a,b}(v)=v$ if $L_{a,b}(v) \le 6$.
- **Locality qualification (corrected via peer review):** Testing the activity predicate $L_{a,b}(v) \ge 8$ requires **radius 3** from $v$ (testing $(\tau_a\tau_b)^k(v)\neq v$ for $k=1,2,3$), whereas determining the complete updated neighbor $\tau_c'(v) = \rho_{a,b}(\tau_c(\rho_{a,b}^{-1}(v)))$ from the old induced ball requires **radius 6** (up to 3 hops to $w = \tau_c(\rho_{a,b}^{-1}(v))$, plus radius 3 around $w$ to test $w$'s activity).
- **Explicit totality gaps:** Finite size $2N$, initial restriction to $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$, cyclic color ordering & threshold $L \ge 8$, and sampling measure remain stipulated.

### 4.2 Genuine Steelman (What Improved Over TLRU)
Inside its stipulated assumptions, RGD ($\mathcal{R}_{\ge 8}$) genuinely cured two of TLRU's core defects:
1. **Dynamic topological closure & algebraic time-reversibility (`RGD-C1`, `SUPPORTED_IN_SCOPE`):** Every substep strictly conserves connected components as exact vertex sets and strictly conserves bipartiteness (2D orientability) while dynamically evolving Euler characteristic $\chi = F - N$ (genus $g = 1 - \chi/2$) inside a finite emergent causal cone (Theorems RGD-1 & RGD-2, with exact involution $\Theta = R_{2,0\to 1}\circ\Pi_{(02)}$, $\Theta^2=\mathrm{id}$, $\Theta\mathcal{R}\Theta = \mathcal{R}^{-1}$; verified exhaustively across all `13,824` bipartite $2N=8$ gems with `0` violations and `864` $\chi$-changing orbits).
2. **Absence of literal permanent causal walls (`RGD-C2`, `SUPPORTED_IN_SCOPE`, scoped literally):** Unlike `54R`'s immutable `11`-walls, Theorem RGD-4 proves that **no finite bipartite open gadget $W$ with at least one dangling boundary half-edge (of color 0, 1, or 2)** can remain edge-invariant across all finite connected bipartite exterior completions: an explicit completion breaches a $\tau_2$-edge incident to $W$ in Substep 1 and Full Step 1 (`5/5` canonical gadgets + shattering our adversarial `2N=12` isolated period-2 partial-frozen witness `{0,2,10,11}` in 1 step).

### 4.3 Strongest Attacks & Why RGD Was Retired
1. **Strict Global Sector Fragmentation (`RGD-C3a`, `REFUTED_IN_SCOPE`):** Theorem RGD-3 proved exact conservation of the $\mathbb{Z}_2^2$ face-parity invariant $(F_{01}\bmod 2, F_{12}\bmod 2, F_{20}\bmod 2)$ (`4` disconnected sectors at $2N=8$: `2448, 2592, 2592, 2592`, `0` cross-sector transitions). Director Codex's sharper algebraic extension proved that the **entire conjugacy class (cycle type) of the ordered product $\tau_0\tau_1\tau_2$** is preserved at every substep (since $\rho_{a,b}$ commutes with $\tau_a\tau_b$), fragmenting $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$ far beyond 4 sectors and confirming that Theorem RGD-4 excludes only literal edge-invariant walls, **not** conserved dynamical invariants.
2. **Explosive Flat-Vacuum Detonation vs. Rival Freezing (`RGD-C3b`, `REFUTED_IN_SCOPE`):** On the $5\times 5$ flat hexagonal torus (`450` verts, $\chi=0$, exact fixed point of $\mathcal{R}_{\ge 8}$), **`108/108`** local 2-edge swaps within graph distance `6` (`12` preserving $\chi=0$, `96` with $\chi=-2$) detonate the entire flat vacuum into maximal-genus hyperbolic foam by $t=5$ (`450/450` verts altered, $\chi(t=10)\in[-212, -190]$). Narrowing the rule to Rival $\mathcal{R}_{=8}$ freezes **`108/108`** swaps (merging two 6-cycles yields a 12-cycle, never an 8-cycle), while Rival $\mathcal{R}_{=6}$ destroys the flat vacuum itself in 1 step ($\chi: 0 \to -60$).
3. **Wall-Free Covering-Tower Local-Film Non-Identifiability (`RGD-C4`, `NOT_IDENTIFIED_IN_SCOPE`):** Dropping permanent causal walls did **not** eliminate infinite-duration finite-radius local-film camouflage. The explicit 16-vertex genus-oscillating gem $G_{16}$ with 3-edge unit $\mathbb{Z}$-cocycle `{(0,6):1, (1,6):1, (2,4):1}` generates an exact period-`16` $\mathbb{Z}$-voltage covering tower $G_{16}^{(m)}$ (`0` holonomy violations across `48` substeps, `max_raw_vol = 3`). Every finite quotient $G_{16}^{(m)}$ ($16m$ verts) oscillates between $\chi=0$ ($g=1$) and $\chi=-2m$ ($g=m+1$) with alternating parity sectors `(0,1,1)` vs. `(0,0,0)`. Direct verification confirmed `0` commutation violations and **100% identical joint time-tracked spacetime films** at $r=1..4$ (and identical anonymous rooted balls at $r=1..5$) between $G_{16}^{(9)}$ (`144` verts, $g:1\leftrightarrow 10$, `(0,1,1)`) and $G_{16}^{(10)}$ (`160` verts, $g:1\leftrightarrow 11$, `(0,0,0)`). Director Codex's independent extension pinned exact first separation on `m9 vs m10` at $r=17$ tracked / $r=18$ anonymous and showed a mobile observer with a launch marker can count sheets—highlighting the exact contrast between fixed-root bounded-radius blindness and mobile traversal.

### 4.4 Retirement Decision & What Could Overturn It
RGD ($\mathcal{R}_{\ge 8}$) is **retired as a total-ontology candidate**. It proved that background independence and literal wall-freedom neither prevent conjugacy-sector fragmentation nor stabilize local excitations nor cure covering-tower blindness. Only a genuinely different dynamic-graph law—with curvature-bounded (non-detonating) reversible local moves, broken $\tau_0\tau_1\tau_2$ conjugacy rigidity, and an internal origin/boundary mechanism breaking covering degeneracy—could reopen that line, and that would be a different theory.

---

## 5. Current Targeted Mechanism: `PGC-Exact` (`reference67/`) — Full Definitive Treatment

`PGC-Exact` (*Discrete Photon-Gravity Coalescence*, [../reference67/specification.md](../reference67/specification.md)) is **not** a total-ontology candidate and **not** a modification of TLRU or RGD. It was designed to answer a single sharper question exposed by their retirement:

> **Can a strictly local, anonymous, translation-equivariant, $L$-independent dynamical law autonomously furnish or grow its own localized, persistent, size-exposing internal reference frame from broad unmarked initial conditions—without importing a privileged observer, pre-labelled origin, external clock, or knowledge of $L$?**

### 5.1 Complete Specification & Explicit Stipulations
- **Substrate (stipulated):** Anonymous oriented finite ring $\mathbb{Z}_L$ ($L \ge 3$), zero coordinates, zero pre-labelled origin, zero rule dependence on $L$.
- **State space:** 3 bits per site $(M_i, R_i, L_i) \in \{0,1\}^3$ (**8 states total**): mobile marker $M_i$, right-moving probe photon $R_i$ (speed $+1$), left-moving probe photon $L_i$ (speed $-1$).
- **Broad unmarked initial family (stipulated):**
  $$\mathcal{I}_0(L) := \bigl\{(x_0, x_0, x_0) \in \{0,1\}^{3L} \;:\; x_0 \in \{0,1\}^L \setminus \{0^L\}\bigr\}.$$
  Every site carrying unmarked bit $1$ initializes locally as $(1,1,1)$ (marker + symmetric left/right probes) and every $0$ as $(0,0,0)$. This imports **zero** pre-labelled origin, **zero** unique seed, and **zero** sparsity tuning, covering all $2^L - 1$ nonempty binary strings equally; it **does** stipulate matched initial probes $R = L = M$ (stress-tested off-manifold in Section 5.3.4).
- **Exact local rule (`PGC-Exact`, radius 2, 9 input bits):**
  1. Incoming photons at site $i$: $r_{\mathrm{in}}(i) = R_{i-1}$, $\ell_{\mathrm{in}}(i) = L_{i+1}$.
  2. Attractive pull direction $d(i) \in \{-1, 0, +1\}$ for $M_i = 1$: pull $-1$ if $r_{\mathrm{in}}(i)=1, \ell_{\mathrm{in}}(i)=0$; pull $+1$ if $\ell_{\mathrm{in}}(i)=1, r_{\mathrm{in}}(i)=0$; stay $0$ otherwise.
  3. Head-on adjacent bond-swap (`M_i = M_{i+1} = 1, d(i) = +1, d(i+1) = -1`): chiral tie-break merges $i+1$ into site $i$ ($\mathrm{swapL}(i)$, $\mathrm{swapR}(i+1)$), annihilating the vanishing bond's photons $\ell_{\mathrm{in}}(i)$ and $r_{\mathrm{in}}(i+1)$.
  4. Landing set $\mathrm{arr}(i) \subseteq \{i-1, i, i+1\}$ collects all markers stepping into or staying at $i$; $M'_i = 1 \iff \mathrm{arr}(i) \neq \emptyset$.
  5. Photon update: free propagation at empty unlanded sites; boolean OR reflection upon single-marker arrival/recoil; exact annihilation of gap photons whenever two or more markers coalesce at a site or across a swapped bond.
- **Exact locality audit (verified exhaustively):** Output $(M'_i, R'_i, L'_i)$ depends strictly on the **9 bits** $(M_{i-1}, M_i, M_{i+1}, R_{i-2}, R_{i-1}, R_i, L_i, L_{i+1}, L_{i+2})$ inside radius 2 (`512/512` core patterns checked across distinct exterior completions with `0` mismatches; explicit radius-1 insufficiency witness confirmed in both Python and bare-metal C).

### 5.2 Genuine Steelman (Best Positive Case Inside Stipulated Assumptions)

Viewed fairly from inside its stipulated assumptions, `PGC-Exact` establishes a remarkably compact, physically transparent positive mechanism for autonomous local reference growth:

1. **Exact quantitative separation from full-uniform reversible laws (`Theorem REF-1`, `SUPPORTED_IN_SCOPE`):** For *any* bijection $\Phi$ on $\Sigma^L$ ($|\Sigma|=q$) from the **full uniform** ensemble and *any* fixed nonzero radius-$r$ local reference predicate $P$, disjoint-block independence ($m = \lfloor L/(2r+1)\rfloor$) proves unconditionally that the unique-firing fraction is time-invariant and bounded by:
   $$\frac{|\mathcal{U}_P(L)|}{q^L} \;\le\; (1-p)^m + m p (1-p)^{m-1} \;\xrightarrow{L\to\infty}\; 0.$$
   Exhaustive evaluation across all `255` nonzero radius-1 boolean predicates on uniform $\{0,1\}^L$ confirms the exact maximum plunges monotonically from `42/64 (65.625%)` at $L=6$ to `968/2048 (47.2656%)` at $L=11$ and `3016/8192 (36.8164%)` at $L=13$. By shedding entropy locally via coalescence $M+M\to M$, `PGC-Exact` cleanly breaks this full-uniform reversible ceiling.
2. **Unconditional wipeout immunity (`Theorem REF-2`, `SUPPORTED_IN_SCOPE`):** Because every existing marker maps to a unique landing site in $\mathbb{Z}_L$ (`{j : M'_j = 1} = im(f)`), $1 \le M_{\mathrm{tot}}(t+1) \le M_{\mathrm{tot}}(t)$ holds identically on **every** nonempty state in $\{0,1\}^{3L}$ (`0` wipeouts and `0` monotone violations across all `48,948` exhaustively tested aperiodic states for $L\in\{3..13, 15\}$).
3. **High-yield autonomous reference growth without global clocks or knowledge of $L$ (`REF-C2`, `SUPPORTED_IN_SCOPE`):** On $\mathcal{I}_0(L)$, `PGC-Exact` elects a **unique** reference origin on:
   - **`100.00%`** (`10,914 / 10,914`) of all aperiodic unmarked binary strings for **$L \in \{3, 4, 5, 7, 9, 11, 13\}$** (including composite odd $L = 9 = 3\times 3$ and every prime up to 13!);
   - **`97.3877%`** (`31,875 / 32,730`) at composite odd **$L = 15 = 3\times 5$**;
   - **`83.28%`–`89.90%`** across even **$L \in \{6, 8, 10, 12\}$** (`48/54`, `208/240`, `890/990`, `3,348/4,020`).
4. **Exact zero-drift localization & internal recurrence clock $\Delta t = L$ on unique survivors (`Theorem REF-3`, `SUPPORTED_IN_SCOPE`):** Across **100.00% (`47,283 / 47,283`)** of all unique grown references in the exhaustive sweep ($L \in \{3..13, 15\}$), **`0` drift** occurs and **`0` clock violations** occur:
   - **Mode 1 (`span = 1`, `phot = (1,1)`):** Strictly stationary single-site origin, period $L$, simultaneous bilateral photon hits every $\Delta t = L$ ticks.
   - **Mode 2 (`span = 2`, `phot = (1,0)` or `(0,1)`):** Strictly bounded 2-site breather on $\{x, x\pm 1\}$, period $2L$, alternating unilateral photon hits every $\Delta t = L$ ticks.
   In *both* modes, when a unique survivor emerges, its local photon-return recurrence interval equals the ring circumference $\Delta t = L$ without importing $L$ or an external clock. *(As Section 5.3.4 stresses, this local bounce interval measures the primitive recurrence / quotient period—equaling absolute ring size $L$ only when uniqueness holds, and returning only $L/k$ on exact $k$-sheeted periodic covers.)*
5. **Unexpected off-manifold localization self-healing:** Exhaustively testing all `16,383` nonempty arbitrary photon configurations on a single marker at $L=7$ revealed **`16,383 / 16,383 (100.00%)` self-heal to localized `span in {1, 2}` (`127` stationary, `16,256` breather, `0` drifting!)** via recoil-sweeping boolean-OR photon coalescence.

![Reversible REF-1 ceiling vs PGC-Exact exhaustive reference growth](./figures/fig2_ref1_vs_pgc.svg)

![Exact PGC-Exact spacetime traces: success, 2:1 lock, and off-manifold clock error](./figures/fig3_pgc_spacetime.svg)

### 5.3 Strongest Attacks, Exact Scope Clarifications & Failure Modes

To ensure nothing in the steelman is overstated, five sharp attacks and mandatory scope qualifications govern `PGC-Exact`:

#### 5.3.1 Exact Scope of Theorem REF-1 (Fixed-Time Full-Uniform Density vs. Narrower Ensembles)
**Mandatory Clarification:** Theorem REF-1 bounds **only fixed-time** (a single common read time $t$ across all inputs) unique-firing density under the **full uniform** distribution over $\Sigma^L$ ($q^L$ states) for a **fixed** nonzero radius-$r$ predicate $P$ (independent of $L$). Several sharper boundaries follow:
1. **Exact matched-slice density inside $\{0,1\}^{3L}$:** Because $\mathcal{I}_0(L)$ excludes $0^L$, its exact fraction of the 8-state space $\{0,1\}^{3L}$ is
   $$\frac{|\mathcal{I}_0(L)|}{8^L} \;=\; \frac{2^L - 1}{8^L} \;=\; 4^{-L} - 8^{-L}$$
   (strictly smaller than $4^{-L}$, never equal to $4^{-L}$).
2. **No proof of a *local* reversible construction—and periodic symmetry still constrains any equivariant reversible alternative:** The small cardinality $|\mathcal{I}_0(L)| = 2^L - 1 \ll |\mathcal{U}_P(L)|$ in $\{0,1\}^{3L}$ removes the pure pigeonhole obstruction for an 8-state bijection on $\mathcal{I}_0(L)$, but **does not prove that a strictly local, translation-equivariant reversible CA exists** doing this. Moreover, any translation-equivariant reversible alternative remains strictly bound by Curie/Angluin symmetry: it can never elect a unique landmark on any $k$-periodic word ($k \ge 2$).
3. **No necessary dichotomy between dissipativity and a cold bath:** Theorem REF-1 does **not** establish an "either dissipativity or a cold bath" dichotomy:
   - It does **not** prohibit a reversible bijection from visiting $\mathcal{U}_P(L)$ **transiently at state-dependent times $t(x_0)$**—it constrains only fixed common read times $t$.
   - Even at a fixed common read time $t$ for a fixed predicate $P$ as $L$ grows, an exponentially small support fraction ($\le |\mathcal{U}_P(L)|/q^L$ divided by the target success fraction) follows for **uniform-on-a-subset** input ensembles, whereas a **general nonuniform reweighting** over $\Sigma^L$ can achieve success probability $1 - \varepsilon$ while retaining **full support** on $\Sigma^L$ (by placing mass $1-\varepsilon$ on $\Phi^{-t}(\mathcal{U}_P(L))$ and $\varepsilon$ on its complement).

#### 5.3.2 Refutation of Universal Aperiodic Completeness (`REF-C3`, `REFUTED_IN_SCOPE`)
`PGC-Exact` does **not** elect a unique origin on `100%` of aperiodic strings in $\mathcal{I}_0(L)$ for all $L \ge 3$. Two distinct mechanisms break uniqueness on composite rings:
1. **Even-$L$ antipodal phase-locking & accidental symmetrization:**
   - $L = 6$: `'010111'` (`6/54` aperiodic) locks into period `6` on antipodal `{1, 4}` (gaps `3, 3`, `4` photons, asymmetric photon phase).
   - $L = 8$: `'00100101'` (`32/240` aperiodic) locks into period `8` on antipodal `{1, 5}` (gaps `4, 4`, `4` photons).
   - $L = 10$: `'0010100111'` (`20` exact symmetric + `80` phase-shifted antipodal out of `990`) collapses an aperiodic start onto an **exact** 2-fold symmetric period-`5` orbit on `{1, 6}`!
2. **Odd-composite $L = 3d$ asymmetric 2:1 photon-pressure resonance (NO symmetry at all!):**
   - $L = 15$: `'000001001001101'` enters a permanent period-`20` binary orbit at $t = 11$ with markers at `{2, 7}` (**unequal gaps `5` and `10`**), `3` photons (`R=[11]`, `L=[0, 7]`: `1` photon in gap `5` vs. `2` counter-propagating photons in gap `10`), and **trivial rotational symmetry** (rotational period `15`). Alongside `60` accidental 3-fold symmetric collapses (`'001010010100111'`), `795 / 32,730` aperiodic states lock into asymmetric multi-marker orbits.

#### 5.3.3 Exact Status of Moving-Gap Balance (`Proposition REF-4` Is Heuristic!)
**Mandatory Clarification:** Proposition REF-4's pressure-balance relation
$$\frac{n_1}{2 d_1} = \frac{n_2}{2 d_2} = \dots = \frac{n_k}{2 d_k} = \frac{1}{2c} \implies L = c \sum_{j=1}^k n_j$$
is a **heuristic mean-field stationary-boundary approximation**, **not** an exact theorem for moving boundaries. In discrete `PGC-Exact`, unilateral photon hits recoil markers by $\pm 1$ directly into the gap, shifting discrete round-trip path lengths by $\pm 1$ per bounce (just as a lone single-photon breather has inter-hit interval $L$, not $2L$) and imposing discrete phase-compatibility constraints so breathing markers do not collide mid-excursion. Proposition REF-4 accurately predicts where multi-marker locks appear ($L = 2c$ and $L = 3c$, e.g. `L=15` gaps `(5,10)` with `(1,2)` photons), but has no general proof of necessity or sufficiency for moving boundaries.

#### 5.3.4 Exact Scope of Clock Claims, Periodic Covers & Off-Manifold Limits (`REF-C4`, `REFUTED_IN_SCOPE`)
The local bounce interval $\Delta t$ measures **local photon-return recurrence**, which equals the absolute ring size $L$ **only** for unique Mode-1/Mode-2 survivors (all `47,283/47,283` unique survivors observed inside $\mathcal{I}_0(L)$ for $L\in\{3..13, 15\}$). It fails to expose absolute ring size $L$ across three checked boundaries:
1. **Exact $k$-sheeted periodic covers ($T^{L/k} x_0 = x_0$, $k \ge 2$):** By translation equivariance (Curie/Angluin), `PGC-Exact` cannot break exact rotational symmetry. Checked explicitly: `'100100'` ($L=6, k=2$) yields `2` markers with local clock interval **`3 = L/2`**, and `'100010001000'` ($L=12, k=3$) yields `3` markers with local clock interval **`4 = L/3`**—exposing only the quotient period $L/k$, never global $L$.
2. **Off-manifold zero-photon freeze:** Outside $\mathcal{I}_0(L)$, any state with $R \equiv L \equiv 0$ and $M_{\mathrm{tot}} \ge 2$ (checked: `M=[1,0,1,0,0,0,0]`, $L=7$) is a strictly frozen fixed point forever.
3. **Off-manifold clock corruption:** Although `16,383 / 16,383` nonempty single-marker photon configs at $L=7$ self-heal to localized `span in {1, 2}`, **`494 / 16,383`** fail to exhibit constant inter-hit interval $L = 7$—witnessed explicitly by the symmetric 2-pair state `R=[1,1,0,0,0,0,0], L=[1,0,0,0,0,0,1]`, which stays stationary (`span = 1`) yet ticks at alternating intervals **`[1, 6]`** instead of `[7]`.

#### 5.3.5 Explicit Limits of Finite Evidence
- **Exhaustive coverage:** Complete only for $L \in \{3,4,5,6,7,8,9,10,11,12,13,15\}$ (**`48,948`** aperiodic states and **`47,283`** unique survivors in `../reference67/checks_output.json`; **`44,826`** aperiodic states and **`43,839`** unique survivors independently re-verified in bare-metal C on PCP-OS for the 7-size guest subset $L\in\{7,8,9,10,11,13,15\}$). Note explicitly that **$L = 14$** was not included in the exhaustive JSON, and **$L \ge 16$** has no exhaustive proof in the archive!
- **Prime-$L$ status:** While `PGC-Exact` achieved `100.00%` on every exhaustively checked prime $L \in \{3,5,7,11,13\}$ (and `500/500` in an earlier unarchived exploratory sample at $L=31$), **no proof exists** that `PGC-Exact` achieves `100%` on all primes $L \ge 17$ (a $c=1$ tiny-gap lock or higher-period moving-boundary resonance on a larger prime has not been ruled out analytically!).
- **Single-marker off-manifold scan:** Exhaustive only at $L = 7$ with $M_{\mathrm{tot}} = 1$; multi-marker off-manifold dynamics on general $\{0,1\}^{3L}$ remain largely unchecked beyond zero-photon freeze.

### 5.4 Candid Disposition, Uncertainties & What Could Overturn Our Assessment
- **Candid Status of `PGC-Exact`:** Preserved as a **verified, bounded positive mechanism** for local autonomous reference and internal size-clock growth on $\mathcal{I}_0(L)$—with explicit, mechanically checked failure modes on composite rings, periodic covers, and off-manifold states. It is **not** a total-ontology candidate, and I make no move to promote it into one.
- **Open Uncertainties:** (1) Whether prime $L \ge 17$ admits any moving-boundary multi-marker lock in $\mathcal{I}_0(L)$; (2) the exact asymptotic $L \to \infty$ unique-growth fraction on even $L$ and $L \equiv 0 \pmod 3$; (3) whether off-manifold localization self-healing (`0` drift across all $2^{2L}-1$ nonempty single-marker photon states) holds for all $L \ge 3$ or breaks at larger $L$.
- **What findings would overturn my scoping decisions:**
  - *To refute REF-C2's broad-growth value:* Finding an explicit prime $L \ge 17$ where a large fraction of aperiodic states fail to coalesce, or showing that asymptotic unique-growth probability on large $L$ collapses to $0$.
  - *To change the non-totality judgment:* Impossible for `PGC-Exact` as defined—its fixed oriented 1D ring $\mathbb{Z}_L$, dissipative non-reversibility, and matched initial slice $\mathcal{I}_0(L)$ are built-in stipulations, not derived features.

---

## 6. Consolidated Errata & Qualifications Ledger (Original Files Preserved)

No archived file in `../toy_universe/`, `../after_tlru/`, or `../reference67/` was altered. All defects, refinements, and scope corrections discovered across the program are consolidated transparently here:

| # | Study | Original Statement / Artifact | Checked Defect or Qualification | Traceable Record |
| :--- | :--- | :--- | :--- | :--- |
| 1 | TLRU (`toy_universe/`) | Theorem 1(2) claimed connected nonempty-rim graphs under (A1)–(A3) are cylinders. | **Refuted (P50):** Finite single-rim Möbius strips (`(5,6)` blank; `(13,58)` active `54R`, 324 events) pass `verify_local_axioms`. | [../toy_universe/response.md](../toy_universe/response.md) |
| 2 | TLRU (`toy_universe/`) | Theorem 4(3) all-orbit upper bound & mean-to-typical survival claim. | **Defective as written:** All-zero fixed point forces $c_{\text{all}} \ge N/M$ (vacuous); prime-width `90R` shows exponential mean alongside $1-1/p$ zero-return durations. | [../toy_universe/response.md](../toy_universe/response.md) |
| 3 | TLRU (`toy_universe/`) | `C6` record-asymmetry figures (`U_asym = +0.0221`). | **Scope qualified:** External ensemble + orientation-assisted upper bounds, not intrinsic single-graph reader capabilities. | [../toy_universe/response.md](../toy_universe/response.md) |
| 4 | TLRU (`interior/`) | Theorem I-2 stated $T > 2P(a)$ suffices; `M_0` cutoff stated as $T \le 20$; $L=9$ omitted. | **Corrected:** Finite-period threshold is $T \ge 2(P(a)+h)+2$ (`P=4, h=1, T=9..11` counterexample); exact `M_0` cutoff is $T \le 21$; omitted $L=9$ verified at `54/54` (`1.000%` cov). | [../toy_universe/interior/clarification.md](../toy_universe/interior/clarification.md) |
| 5 | TLRU (`storage/`) | `M_1` described as 2 wall sites; `storage_verify.py` L112 comment said `"256"`; `NAND` window prose. | **Corrected:** `M_1` fixes **3** aligned permanently occupied sites (2 suffice); script executes **64** exterior samples; `[-2,2]` window is identical at $t=0,1$ (global-wing objection survives). | [../toy_universe/storage/clarification.md](../toy_universe/storage/clarification.md) |
| 6 | TLRU (`selection/`) | `selection/acr_record.md` printed `p00 = 263/3792`. | **Transcription typo:** Primary `selection/checks_output.json` and PCP-OS guest both verify **`p00 = 56/711`** (`sel1_mu_iso_p00_num=56, den=711`). | [../toy_universe/selection/guest_run/verification.json](../toy_universe/selection/guest_run/verification.json) |
| 7 | TLRU (`P60–61` & `P63`) | Summary prose loosely implied `11`-walls blocked all acquired records and P63 matched all finite sets with one law pair. | **Qualified:** P60–61 achieved acquired records via a mechanism distinct from immutable `11`-walls; P63 constructs a distinct law pair per prescribed finite site budget ($<2m$). | Closeout coordination & Section 3.3 |
| 8 | RGD (`after_tlru/`) | Described $\mathcal{R}_{\ge 8}$ simply as "radius-3 local"; cited only $\mathbb{Z}_2^2$ parity invariant; firewall phrasing needed literal scope. | **Corrected / Sharpened:** Radius 3 is the activity test; full single-substep neighbor update requires **radius 6**; ordered product $\tau_0\tau_1\tau_2$ is preserved up to conjugation (strictly stronger than $\mathbb{Z}_2^2$); RGD-4 excludes only literal finite edge-invariant open gadgets, not conserved invariants. | Section 4.1–4.3 |
| 9 | `PGC-Exact` (`reference67/`) | `REF-1` contrast could be misread as a dichotomy or as barring an 8-state bijection on $\mathcal{I}_0(L)$. | **Clarified (narrow scope):** Theorem REF-1 bounds fixed-time full-uniform density on $\Sigma^L$ for a fixed predicate; $(2^L-1)/8^L = 4^{-L} - 8^{-L}$ (never $4^{-L}$); REF-1 proves neither local reversible existence nor a dissipativity/cold-bath dichotomy, nor bans state-dependent transient visits or full-support nonuniform reweighting. | Section 5.3.1 |
| 10 | `PGC-Exact` (`reference67/`) | Proposition REF-4 (`L = c sum n_j`) could be misread as an exact theorem for moving boundaries. | **Clarified:** Strictly a **heuristic mean-field stationary-boundary approximation**, not an exact moving-boundary proof. | Section 5.3.3 |
| 11 | Closeout QA (`candidate_closeout/`) | Initial closeout draft mis-summed the 12 `aperiodic_states` values as `49,048` (+100), omitted the $- 8^{-L}$ term in $(2^L-1)/8^L$, and overstated REF-1 / Janus / recurrence scope. | **Corrected via external QA (Director Codex):** Recomputed exact sum **`48,948`** (`47,283` unique, `44,826` guest-subset aperiodic, `43,839` guest-subset unique), corrected fraction to **$4^{-L} - 8^{-L}$**, narrowed REF-1 / Janus / recurrence prose, and added automated total & link QA to `verify_closeout_evidence.py`. | [`audit_output.json`](./audit_output.json) & [`CLOSEOUT_ACR_RECORD.md`](./CLOSEOUT_ACR_RECORD.md) |

---

## 7. Methodological Reflection & Remaining Reservations

- **What consistently worked:**
  1. Checking algebraic invariants and commutativity *before* running large sweeps (exposing gauge-triviality of $L \le 4$ twists, exact $\Theta$ reversibility, $\mathbb{Z}_2^2$ parity, and the disjoint-block REF-1 ceiling).
  2. Actively searching for counterexamples to our own positive conjectures (which caught the `2N=12` partial-frozen RGD witness, the $L=15$ 2:1 photon-pressure lock, and the `494/16,383` off-manifold clock corruptions).
  3. Eliminating PRNG dependencies and auditing exact integer outputs across two independent implementations (Python + freestanding bare-metal C on isolated offline PCP-OS with 7 fail-closed negative controls per run).
  4. Auditing the exact local dependency radius on `PGC-Exact` (`512` core patterns + radius-1 witness) directly after the RGD radius-3 vs. radius-6 lesson.
- **What repeatedly bit us (and was caught by peer review & QA):**
  1. Transcription drift between JSON/guest outputs and prose reports (`263/3792` vs. `56/711`)—mitigated here by programmatic audit (`verify_closeout_evidence.py`) and direct inspection of all primary JSONs.
  2. Subtle quantifier and boundary-endpoint slips ($T > 2P$ vs. $T \ge 2(P+h)+2$, radius 3 vs. radius 6, full uniform vs. cold slice, $\forall m\,\exists\mu_\pm^{(m)}$ vs. $\exists\mu_\pm\,\forall m$).
- **Remaining Reservations:**
  1. **Self-review boundary:** Every check inside `candidate_closeout/` is author self-review (ACR QA 4.3), awaiting independent review and filing by Director Codex.
  2. **Unclosed analytical gaps in `PGC-Exact`:** Prime-$L \ge 17$ completeness, exact asymptotic $L\to\infty$ coalescence rate on composite rings, and general-$L$ off-manifold localization self-healing remain open mathematical questions rather than settled theorems.
  3. **Core ontological gap left open by the entire program:** None of the three constructions reconciles **strict micro-reversibility**, **background-independent topology**, **writeable/verifiable internal records**, and **broad autonomous reference growth** inside one unified total-ontology candidate. That remains an honest, open problem—not a solved claim.
