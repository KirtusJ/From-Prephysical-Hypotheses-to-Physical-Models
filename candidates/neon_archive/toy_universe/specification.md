# Formal Specification, Dependency Map, and Exact Theorems: TLRU

**Subject:** **TLRU** (*Timeless Locally-Reversible Relational Universe*) — a **stipulated total-ontology candidate toy universe**, together with its symmetric two-rim specialization (**TLRU-Janus**) and two explicit rivals (**TLRU-PH** and **DCA**).<br>
**Ontological Disclaimer:** TLRU is strictly a **stipulated total-ontology candidate toy universe**. No result here establishes an ontology of our physical world. Every totality gap and external dependency is made explicit below.<br>
**ACR Gates Covered:** G1 (Grounding), G2 (Faithful Case), G3 (Challenge Map & Theoretical Bounds).

---

## 1. Stipulated Primitives and Local Axioms (TLRU)

### 1.1 Ontological Carrier
An admissible universe instance is a finite **unlabeled** relational structure (considered up to graph isomorphism)
$$U = (V, E_S, E_T, \sigma),$$
where:
- $V$ is a finite nonempty set of *events* (carrying **no** external coordinate labels $(t, x)$ and **no** primitive partition into "clock", "system", "record", or "observer");
- $E_S \subseteq \binom{V}{2}$ is a symmetric, irreflexive binary relation (*spatial adjacency*, undirected);
- $E_T \subseteq \binom{V}{2}$ is a symmetric, irreflexive binary relation (*temporal adjacency*, undirected), disjoint from $E_S$ ($E_S \cap E_T = \emptyset$);
- $\sigma: V \to \Sigma = \{0, 1\}$ is a binary local state assignment.

Define for each $v \in V$:
$$N_S(v) = \{w \in V : \{v, w\} \in E_S\}, \qquad N_T(v) = \{u \in V : \{v, u\} \in E_T\}.$$
The **rim** (temporal boundary) is defined purely structurally as
$$V_{\mathrm{rim}}(U) = \{v \in V : |N_T(v)| = 1\},$$
and the **rim-adjacent layer** as
$$V_{\mathrm{adj}}(U) = \{u \in V \setminus V_{\mathrm{rim}}(U) : \exists v \in V_{\mathrm{rim}}(U),\, \{u, v\} \in E_T\}.$$

### 1.2 Purely Local Geometric Axioms (Radius $\le 2$)
Every vertex $v \in V$ must satisfy:
- **(A1 — Spatial Ring Regularity):** $|N_S(v)| = 2$ (every event has two undirected spatial neighbors, and no 3-cycles collapse plaquettes: girth of $(V, E_S)$ is $\ge 3$).
- **(A2 — Temporal Degree):** $|N_T(v)| \in \{1, 2\}$ (interior events have temporal degree 2; rim events have temporal degree 1).
- **(A3 — Local Plaquette Commutation):** For every temporal edge $\{u, v\} \in E_T$, there is a bijection $\pi_{u,v}: N_S(u) \to N_S(v)$ such that for every $w \in N_S(u)$, $\{w, \pi_{u,v}(w)\} \in E_T$, and no $w \in N_S(u)$ is adjacent in $E_T$ to both elements of $N_S(v)$ (equivalently, every $(E_S, E_T)$ corner closes a unique simple 4-cycle plaquette).

Notice that (A1)–(A3) are **radius-2 first-order local** conditions with **no** orientation, **no** global coordinate system, and **no** global connectivity or boundary-existence quantifier.

### 1.3 Purely Local, Time- and Space-Symmetric Reversible Bulk Law (Radius 1)
Fix a symmetric Boolean interaction function $F: \{0, 1\} \times \{0, 1, 2\} \to \{0, 1\}$ with vacuum preservation $F(0, 0) = 0$.
- **(A4 — Reversible Bulk Constraint):** For every **interior** event $v \in V \setminus V_{\mathrm{rim}}(U)$ with $N_T(v) = \{u_1, u_2\}$ and $N_S(v) = \{w_1, w_2\}$,
  $$\sigma(u_1) \oplus \sigma(u_2) = F\big(\sigma(v),\, \sigma(w_1) + \sigma(w_2)\big).$$

Because addition $\oplus$ on $\mathbb{Z}_2$ and integer sum $\sigma(w_1) + \sigma(w_2)$ are both commutative:
1. **(A4) is strictly invariant under temporal reflection** (swapping $u_1 \leftrightarrow u_2$);
2. **(A4) is strictly invariant under spatial reflection** (swapping $w_1 \leftrightarrow w_2$);
3. **(A4) is strictly spatially homogeneous** (identical at every interior vertex);
4. **(A4) is locally bijective in both directions** along any $E_T$-chain: on a spatial ring $C_L$, any two adjacent slices $(S_t, S_{t+1}) \in \{0,1\}^L \times \{0,1\}^L$ uniquely determine $S_{t+2}$ via $S_{t+2, i} = S_{t, i} \oplus F(S_{t+1, i}, S_{t+1, i-1} + S_{t+1, i+1})$ and uniquely determine $S_{t-1}$ via the identical formula $S_{t-1, i} = S_{t+1, i} \oplus F(S_{t, i}, S_{t, i-1} + S_{t, i+1})$.

### 1.4 Complete 32-Rule Taxonomy and Selected Rules
There are exactly $2^5 = 32$ vacuum-preserving, space- and time-symmetric binary rules $F$, indexed by 5 bits $r \in \{0, \dots, 31\}$ mapping the 5 non-vacuum inputs $(b, s) \in \{(0,1), (0,2), (1,0), (1,1), (1,2)\}$. Exactly 4 are $\mathrm{GF}(2)$-linear ($r \in \{0, 9, 21, 28\}$, corresponding to Wolfram rules `0R`, `90R`, `150R`, `204R`); 28 are nonlinear.

From our exhaustive 32-rule exploration (`explore_rules.py`), we fix three explicit rules for the ACR (avoiding cherry-picking by pairing our canonical nonlinear rule with an independent totalistic nonlinear control and an exact linear control):

| Role | Rule ID | Wolfram # | Explicit Formula $F(b, s)$ | Dynamical Character |
| --- | --- | --- | --- | --- |
| **Canonical Nonlinear** | `r = 7` | **54R** | $b \oplus \mathbf{1}[s \ge 1]$ | Nonlinear, propagating, glider/collision-rich, interacts at $t = 2$ |
| **Nonlinear Robustness Control** | `r = 5` | **22R** | $\mathbf{1}[b + s = 1]$ | Totalistic nonlinear, spreading, interacts at $t = 3$ |
| **Linear Non-Interacting Control** | `r = 9` | **90R** | $s \bmod 2$ | $\mathrm{GF}(2)$-linear XOR wave, zero interaction, periodic integrable orbits |

### 1.5 Symmetric Rim Regimes (`TLRU-Janus`) and Explicit Rivals
On a finite connected cylinder $C_L \times P_T$ (width $L \ge 3$, height $T \ge 4$ slices indexed intrinsically by $E_T$-graph distance from a rim once a rim is chosen, with phase-space size $|\mathcal{X}| = 2^{2L}$, $h_{\max} = 2$ bits/site):

Let $\mathcal{G}_L = \{x \in \{0,1\}^L : \forall i,\, x_i x_{i+1 \bmod L} = 0\}$ denote the strictly local golden-mean independent-set subshift (forbidding adjacent `11` on a ring; $|\mathcal{G}_L| = \mathrm{Lucas}(L) = \varphi^L + (-\varphi)^{-L}$ for $L \ge 3$, topological entropy density $\log_2 \varphi \approx 0.69424$ bits/site).

We define **three strictly local, coordinate-free, time-symmetric rim constraints** for **TLRU-Janus** (applied identically to every rim component of $V_{\mathrm{rim}}(U)$), spanning the subcritical, critical, and supercritical entropy regimes:

1. **`TLRU-Janus-sub` (Subcritical, $h_{\mathcal{B}} = \log_2 \varphi \approx 0.694 < 1$):**
   $\sigma(v) = 0$ for all $v \in V_{\mathrm{rim}}$, AND $\sigma(u)\sigma(u') = 0$ for every $\{u, u'\} \in E_S$ with $u, u' \in V_{\mathrm{adj}}$.
   (On $C_L \times P_T$: $S_0 = \mathbf{0}, S_1 \in \mathcal{G}_L$ AND $S_{T-1} = \mathbf{0}, S_{T-2} \in \mathcal{G}_L$.)
2. **`TLRU-Janus-0` (Critical, $h_{\mathcal{B}} = 1.000 = \tfrac{1}{2} h_{\max}$):**
   $\sigma(v) = 0$ for all $v \in V_{\mathrm{rim}}$.
   (On $C_L \times P_T$: $S_0 = \mathbf{0}$ AND $S_{T-1} = \mathbf{0}$.)
3. **`TLRU-Janus-S` (Supercritical, $h_{\mathcal{B}} = 1 + \log_2 \varphi \approx 1.694 > 1$):**
   $\sigma(v)\sigma(v') = 0$ for every $\{v, v'\} \in E_S$ with $v, v' \in V_{\mathrm{rim}}$.
   (On $C_L \times P_T$: $S_0 \in \mathcal{G}_L$ AND $S_{T-1} \in \mathcal{G}_L$.)

And we compare against **unconstrained bulk** and **two serious rivals**:
- **`TLRU-bulk` (Unconstrained Cylinder):** (A1)–(A4) on $C_L \times P_T$, no rim constraint ($|\Omega| = 2^{2L}$).
- **`TLRU-torus` (Closed Timelike Loop):** (A1)–(A4) on untwisted torus $C_L \times C_T$ ($V_{\mathrm{rim}} = \emptyset$; periodic trajectories $S_T = S_0, S_{T+1} = S_1$).
- **Rival R1 — `TLRU-PH` (Asymmetric Past-Hypothesis Single-Rim):** Same reversible bulk (A1)–(A4) on $C_L \times P_T$, but explicitly breaks time-reversal symmetry by imposing the rim constraint ONLY on one distinguished rim ($S_0$, or $(S_0, S_1)$) while leaving the opposite rim unconstrained. Tested in all three matching strengths: `PH-sub` ($|\Omega| = |\mathcal{G}_L|$), `PH-0` ($|\Omega| = 2^L$), and `PH-S` ($|\Omega| = |\mathcal{G}_L|\cdot 2^L$).
- **Rival R2 — `DCA` (Locally Irreversible Dissipative Automaton):** Replaces undirected $E_T$ with a primitive directed arrow $t \to t+1$ and replaces (A4) with the first-order many-to-one overwrite law $S_{t+1, i} = F(S_{t, i}, S_{t, i-1} + S_{t, i+1})$ using the **exact same spatial interaction function $F$** (`DCA-54`, `DCA-22`, `DCA-90`) with **no** rim constraint ($|\Omega| = 2^L$).

---

## 2. Primitive and Dependency Map (Totality Audit)

Every dependency is classified by its ontological standing: **INTERNAL** (arises solely from $U$ and its axioms), **STIPULATED** (explicitly posited as part of the model definition), or **EXTERNAL / TOTALITY FAILURE** (cannot be derived from the local ontology and must be imported from outside).

| Foundational Dimension | Status in `TLRU-bulk` | Status in `TLRU-Janus` | Status in Rival `TLRU-PH` | Status in Rival `DCA` |
| --- | --- | --- | --- | --- |
| **External Clock / Coordinate $t$** | Eliminated (undirected $E_T$); intrinsic foliation only up to $E_T$-reversal | Eliminated; intrinsic rim-distance foliation $d_{E_T}(v, V_{\mathrm{rim}})$ on non-equatorial wings | Partially broken: one rim is externally tagged as "past" | **SMUGGLED** (primitive directed edges $t \to t+1$) |
| **Spatial Orientation** | Eliminated (undirected $E_S$, symmetric $F$) | Eliminated | Eliminated | Eliminated |
| **Topology & Connectivity** | **TOTALITY FAILURE** (Theorem 1: disconnected unions, tori, twisted tori, Klein bottles all satisfy A1–A3) | **TOTALITY FAILURE** (requires non-local axioms: connected AND $V_{\mathrm{rim}} \neq \emptyset$) | **TOTALITY FAILURE** (requires non-local connectedness + two rims + asymmetric tagging) | **TOTALITY FAILURE** (requires non-local connectedness + acyclic finite cylinder) |
| **Universe Size $(L, T)$** | **EXTERNAL** (unfixed by local axioms) | **EXTERNAL** (and in subcritical/critical regimes, $T$ is severely fine-tuned to avoid empty sets!) | **EXTERNAL** (any $L \ge 3, T \ge 2$ admits exact $|\mathcal{B}|$ histories) | **EXTERNAL** (and requires external runtime $t \gg 0$ to escape Garden-of-Eden states) |
| **Preparation / Boundary** | None (unconstrained) | Stipulated **symmetric** local rim constraint | **SMUGGLED ASYMMETRY** (privileged low-entropy past rim, free future rim) | None on $S_0$, creating Garden-of-Eden past-failure |
| **Law $\mathcal{L}$** | **EXTERNAL META-LAW** (rules A1–A4 sit outside $U$) | **EXTERNAL META-LAW** | **EXTERNAL META-LAW** | **EXTERNAL META-LAW** (time-asymmetric) |
| **Observer / Record Partition** | No primitive observer; records defined purely on local 3-site motifs $R_{t,i}$ | No primitive observer; definite arrow requires conditioning on non-equatorial wing | No primitive observer; local 3-site motifs $R_{t,i}$ | No primitive observer; local 3-site motifs $R_{t,i}$ |
| **Probabilities / Counting Measure** | **EXTERNAL** (uniform counting measure over $\Omega(L, T)$) | **EXTERNAL** (uniform counting measure over $\Omega_{\mathrm{Janus}}(L, T)$) | **EXTERNAL** (uniform counting measure over $\Omega_{\mathrm{PH}}(L, T)$) | **EXTERNAL** (uniform counting measure over $S_0 \in \{0,1\}^L$) |

**Explicit Totality Verdict Preview:** Every model in this comparison — including `TLRU` and `TLRU-Janus` — **fails strict ontological totality** along at least five independent seams: (1) Gaifman-type locality allows disconnected multiverses, (2) local plaquette geometry allows closed timelike loops (tori/Klein bottles), (3) size parameters $(L, T)$ are unfixed by local rules, (4) the constraint law $\mathcal{L}$ is external to $U$, and (5) ensemble statistics/record-reliability metrics require an external counting measure over admissible blocks.

---

## 3. Intrinsic Record Observables (Unbiased Instrument Design)

To avoid smuggling temporal bias into the measurement instrument, we define our observables on a connected cylinder $C_L \times P_T$ using strictly single-slice, spatially and temporally reflection-symmetric local motifs:

- **Internal Record Patch $R_{t, i} \in \{0, 1\}^3$:** The radius-1 spatial window $(\sigma(t, i-1), \sigma(t, i), \sigma(t, i+1))$ around site $i$ on slice $t$.
- **Target Event $E_{t-\Delta, i} = \sigma(t - \Delta, i)$** (rim-0-ward) and **Mirror Event $E_{t+\Delta, i} = \sigma(t + \Delta, i)$** (rim-$(T-1)$-ward), at identical spatial site $i$ and identical lag $\Delta \ge 1$.

For any finite ensemble $\Omega$ of valid cylinders (under uniform counting measure over $\Omega \times \{0, \dots, L-1\}$):
1. **Slice Entropy:** $H(S_t) = -\sum_s p(S_t = s) \log_2 p(S_t = s)$.
2. **Same-Slice Spatial Redundancy:** $I_{\mathrm{spatial}}(t; d) = I(\sigma(t, i); \sigma(t, i+d))$ (bit-level) and $I_{\mathrm{blk2}}(t) = I((\sigma(t, i), \sigma(t, i+1)); (\sigma(t, i+L/2), \sigma(t, i+L/2+1)))$ (disjoint 2-bit blocks).
3. **Conditional Record Uncertainty:** $H(E_{t\pm\Delta} \mid R_t)$ (lower = higher record fidelity).
4. **Theil Uncertainty Coefficient (Normalized Record Fidelity):**
   $$U_{\pm}(t, \Delta) = \frac{I(R_t; E_{t\pm\Delta})}{H(E_{t\pm\Delta})} \in [0, 1]$$
   (with $U = 0$ if $H(E) = 0$). **Directional Record Asymmetry:** $\Delta U(t, \Delta) = U_-(t, \Delta) - U_+(t, \Delta)$ (positive $\iff$ $R_t$ captures a larger fraction of the rim-0-ward event's entropy than the rim-$(T-1)$-ward event's entropy).
5. **Exact Bayes Recovery Accuracy & Lift:**
   $$A_{\pm}(t, \Delta) = \frac{1}{|\Omega| L} \sum_{r \in \{0,1\}^3} \max_{e \in \{0,1\}} N(R_t = r, E_{t\pm\Delta} = e), \qquad \mathrm{Lift}_{\pm} = A_{\pm} - \max_{e} P(E_{t\pm\Delta} = e).$$
6. **Retrocausal Conspiracy Diagnostics (`Janus` vs matching `PH`):**
   - Total variation distance on slice $t = 1$: $D_{\mathrm{TV}}(P_{\mathrm{Janus}}(S_1), P_{\mathrm{PH}}(S_1)) = \tfrac{1}{2} \sum_s |P_{\mathrm{Janus}}(S_1=s) - P_{\mathrm{PH}}(S_1=s)|$;
   - Induced initial spatial pre-correlation: $I_{\mathrm{Janus}}(\sigma(1, i); \sigma(1, i+d))$ at $d = 1$ and $d = L/2$ (compared against exact $0$ in `PH-0` and `PH-S`).

---

## 4. Exact Theorems (Derived from First Principles)

All five theorems below are proved directly from the stipulated axioms without relying on uninspected external proofs.

### Theorem 1 (Topological Classification and Locality Obstructions — FT-1)
Let $\mathcal{L}_{\mathrm{geom}}$ be the radius-2 local axioms (A1)–(A3) and $\mathcal{L}_{\mathrm{full}}$ be (A1)–(A4) plus any radius-$r$ local rim constraint $\mathcal{B}$ on $V_{\mathrm{rim}}, V_{\mathrm{adj}}$.
1. **(Disconnected Multiverse Closure):** If $U_1$ and $U_2$ satisfy $\mathcal{L}_{\mathrm{full}}$, then their disjoint union $U_1 \sqcup U_2$ satisfies $\mathcal{L}_{\mathrm{full}}$. More generally, no finite-radius local constraint can forbid multiple disconnected universes (consistent with Gaifman 1982 locality).
2. **(Closed Surface & Loop Admissibility):** Every finite connected graph satisfying (A1)–(A3) is isomorphic to one of:
   - a finite **cylinder** $C_L \times P_T$ ($L \ge 3, T \ge 2$, two rims of size $L$),
   - a **twisted or untwisted torus** $(C_L \times \mathbb{Z}) / \langle (s, T) \rangle$ ($V_{\mathrm{rim}} = \emptyset$), or
   - a **Klein bottle** $(C_L \times \mathbb{Z}) / \langle (\rho, T) \rangle$ where $\rho$ is a reflection of $C_L$ ($V_{\mathrm{rim}} = \emptyset$).
   In particular, because tori, twisted tori, and Klein bottles have $V_{\mathrm{rim}} = \emptyset$, they vacuously satisfy **every** rim constraint $\mathcal{B}$ and admit the all-zero state $\sigma \equiv 0$ (as well as all matching periodic orbits of (A4)).

*Proof.* (1) Every radius-$k$ ball in $U_1 \sqcup U_2$ is isomorphic to a radius-$k$ ball in $U_1$ or $U_2$, so every local predicate holds on $U_1 \sqcup U_2$. (2) By (A1), every connected component of $(V, E_S)$ is a simple cycle $C_L$ ($L \ge 3$). By (A3), an $E_T$-edge connecting two $E_S$-cycles extends uniquely around the entire cycle to a cycle isomorphism $\pi: C_L \to C_L'$ preserving $E_S$-adjacency (so all $E_S$-cycles in a connected component have identical length $L$). Contracting each $E_S$-cycle to a single node yields a finite connected graph of maximum degree $\le 2$ (by A2), hence either a path $P_T$ (giving cylinder $C_L \times P_T$) or a cycle $C_T$ with holonomy $\pi \in \mathrm{Aut}(C_L) = D_L$. Orientation-preserving holonomies (rotations by $s$) yield untwisted ($s=0$) or twisted ($s \neq 0$) tori; orientation-reversing holonomies (reflections $\rho$) yield Klein bottles. $\square$

### Theorem 2 (Unconstrained Bulk Record Collapse — FT-2)
Fix any $L \ge 3$, $T \ge 4$, and any symmetric 2nd-order RCA rule $F$.
1. **Free Cylinder (`TLRU-bulk`):** Under uniform counting measure on $\Omega_{\mathrm{bulk}}(L, T)$ ($|\Omega| = 2^{2L}$):
   - For every slice $t \in \{0, \dots, T-1\}$, $S_t$ is strictly uniform on $\{0, 1\}^L$ ($H(S_t) = L$);
   - For every slice $t$ and every pair of disjoint spatial subsets $A, B \subset \{0, \dots, L-1\}$, $I(S_t^A; S_t^B) = 0$ identically;
   - For every interior slice $t$ and lag $\Delta$ with $0 \le t - \Delta$ and $t + \Delta \le T-1$, $\Delta U(t, \Delta) = 0$, $H(E_{t-\Delta} \mid R_t) = H(E_{t+\Delta} \mid R_t)$, and $A_-(t, \Delta) = A_+(t, \Delta)$ identically.
2. **Closed Torus (`TLRU-torus`):** Under uniform counting measure on $\Omega_{\mathrm{torus}}(L, T)$ (all trajectories satisfying $S_T = S_0, S_{T+1} = S_1$):
   - $H(S_t)$ is independent of $t$;
   - Temporal record asymmetry vanishes identically: $\Delta U(t, \Delta) = 0$, $H(E_{t-\Delta} \mid R_t) = H(E_{t+\Delta} \mid R_t)$, and $A_-(t, \Delta) = A_+(t, \Delta)$ for all $t, \Delta$ (even though same-slice spatial mutual information $I(S_t^A; S_t^B)$ may be strictly positive!).

*Proof.* Let $\Phi: \{0,1\}^{2L} \to \{0,1\}^{2L}$ be the transition map $\Phi(S_t, S_{t+1}) = (S_{t+1}, S_{t+2})$. By (A4), $\Phi$ is a bijection with inverse $\Phi^{-1} = \tau \circ \Phi \circ \tau$, where $\tau(x, y) = (y, x)$.
(1) Since $\Phi^t$ is a bijection on $\{0,1\}^{2L}$, the uniform distribution on $(S_0, S_1)$ maps to the uniform distribution on $(S_t, S_{t+1})$ for all $t$. The marginal on $S_t$ is therefore uniform over $\{0,1\}^L$ (i.i.d. Bernoulli($1/2$) bits), proving $H(S_t) = L$ and $I(S_t^A; S_t^B) = 0$ for disjoint $A, B$. Moreover, full trajectory reversal $\mathcal{R}(S_0, \dots, S_{T-1}) = (S_{T-1}, \dots, S_0)$ is a bijection on $\Omega_{\mathrm{bulk}}(L, T)$ that preserves the uniform measure and maps $(R_{t,i}, E_{t-\Delta, i}, E_{t+\Delta, i})$ to $(R_{T-1-t, i}, E_{T-1-t+\Delta, i}, E_{T-1-t-\Delta, i})$; combined with bijective shift invariance of $(S_{t-\Delta}, \dots, S_{t+\Delta})$ in $\Omega_{\mathrm{bulk}}$, all past/future joint marginals at $(t, \Delta)$ are identical.
(2) On $\Omega_{\mathrm{torus}}(L, T)$, both cyclic time-shift $(S_0, \dots, S_{T-1}) \mapsto (S_1, \dots, S_{T-1}, S_0)$ and time-reversal $(S_0, \dots, S_{T-1}) \mapsto (S_{T-1}, \dots, S_0)$ preserve periodicity ($P \mid T$) and therefore are bijections on $\Omega_{\mathrm{torus}}(L, T)$. Shift invariance makes $H(S_t)$ and all local marginals $t$-independent; reversal invariance equates the joint distribution of $(R_t, E_{t-\Delta})$ with $(R_t, E_{t+\Delta})$. $\square$

### Theorem 3 (Lag-1 Conditional Symmetry for All Second-Order RCAs)
For **any** binary 2nd-order RCA $\sigma(t+1, i) = \sigma(t-1, i) \oplus F(R_{t, i})$ and **any** probability distribution $P$ over valid trajectories (including asymmetric `TLRU-PH`!), at every interior slice $t \in \{1, \dots, T-2\}$ and lag $\Delta = 1$:
$$H(E_{t-1, i} \mid R_{t, i}) = H(E_{t+1, i} \mid R_{t, i}) \qquad \text{and} \qquad A_-(t, 1) = A_+(t, 1).$$

*Proof.* Conditioned on $R_{t, i} = r$, the bit $c_r = F(r) \in \{0, 1\}$ is deterministic, so $E_{t+1, i} = E_{t-1, i} \oplus c_r$ is a bijection of $E_{t-1, i}$. Bijections preserve conditional Shannon entropy and maximum conditional probability $\max_e P(E = e \mid R = r)$ term-by-term for every $r \in \{0, 1\}^3$. Averaging over $R_{t, i}$ gives exact equality. $\square$

*Significance:* Conditional-entropy and Bayes-accuracy record asymmetry in any binary 2nd-order RCA is **algebraically forbidden at lag $\Delta = 1$** and can only emerge at $\Delta \ge 2$!

### Theorem 4 (Exact Orbit-Averaging Identity & Two-Rim Half-Entropy Pinch — FT-3)
Let $\Phi$ be any bijection on a finite phase space $\mathcal{X}$ of size $N = |\mathcal{X}|$, decomposed into disjoint orbits $O_1, \dots, O_k$ of lengths $n_j = |O_j|$ with global period $P = \mathrm{lcm}(n_1, \dots, n_k)$. For any two boundary subsets $\mathcal{B}_0, \mathcal{B}_1 \subseteq \mathcal{X}$, let $m_{0,j} = |\mathcal{B}_0 \cap O_j|$ and $m_{1,j} = |\mathcal{B}_1 \cap O_j|$. Then:
1. **(Exact Deterministic Orbit-Averaging Identity):**
   $$\frac{1}{P} \sum_{t=0}^{P-1} \big|\mathcal{B}_0 \cap \Phi^{-t}(\mathcal{B}_1)\big| = \sum_{j=1}^{k} \frac{m_{0,j} \, m_{1,j}}{n_j}.$$
2. **(Single-Rim Contrast):** In `TLRU-PH`, $|\Omega_{\mathrm{PH}}(T)| = |\mathcal{B}_0| = M$ identically for **every** $T \ge 2$ and every bijection $\Phi$.
3. **(Two-Rim Half-Entropy Pinch Corollary):** Suppose $|\mathcal{B}_0| = |\mathcal{B}_1| = M = 2^{h_{\mathcal{B}} L}$ in a space of size $N = 2^{h_{\max} L}$. If $\Phi$ mixes across $\mathcal{X}$ in the sense that boundary occupancy is bounded on every orbit by $\max_j (m_{1,j} / n_j) \le c (M / N)$ for a constant $c \ge 1$, then:
   $$\frac{1}{P} \sum_{t=0}^{P-1} \big|\Omega_{\mathrm{Janus}}(t+2)\big| \le c \frac{M^2}{N} = c \, 2^{(2 h_{\mathcal{B}} - h_{\max}) L}.$$
   Consequently:
   - **Subcritical regime ($h_{\mathcal{B}} < \tfrac{1}{2} h_{\max}$):** Under mixing, the time-averaged number of Janus solutions vanishes exponentially in $L$ (meaning almost all universe durations $T$ admit **zero** non-trivial solutions); the only escape is non-ergodic orbit trapping ($m_{1,j}/n_j \gg M/N$, i.e. concentration on tiny periodic/degenerate orbits).
   - **Critical regime ($h_{\mathcal{B}} = \tfrac{1}{2} h_{\max}$):** Mixing baseline is $O(1)$ independent of $L$ (knife-edge survival dominated by rare resonances and palindromes).
   - **Supercritical regime ($h_{\mathcal{B}} > \tfrac{1}{2} h_{\max}$):** Mixing baseline grows exponentially as $2^{(2 h_{\mathcal{B}} - h_{\max}) L}$, **at the mandatory cost of capping the rim entropy deficit below $50\%$ of equilibrium** ($h_{\max} - h_{\mathcal{B}} < \tfrac{1}{2} h_{\max}$).

*Proof.* (1) For each orbit $O_j$, as $t$ runs over $0, \dots, P-1$, every pair $(x, y) \in (\mathcal{B}_0 \cap O_j) \times (\mathcal{B}_1 \cap O_j)$ satisfies $\Phi^t(x) = y$ for exactly $P / n_j$ values of $t$ (one per sub-period of length $n_j$). Summing over $x, y$ and all orbits $j = 1, \dots, k$ gives $\sum_{t=0}^{P-1} |\mathcal{B}_0 \cap \Phi^{-t}(\mathcal{B}_1)| = \sum_{j=1}^k m_{0,j} m_{1,j} (P / n_j)$. Dividing by $P$ yields the identity. (2) Immediate from bijectivity of $\Phi^{T-2}$. (3) Substituting $m_{1,j}/n_j \le c M/N$ and $\sum_j m_{0,j} = M$ directly gives $\sum_j m_{0,j} (m_{1,j}/n_j) \le c M^2 / N$. $\square$

### Theorem 5 (Global Symmetry, Wing Duality, and Palindrome Reflection in `TLRU-Janus`)
1. **(Global Ambiguity & Wing Duality):** Because $\Omega_{\mathrm{Janus}}(L, T)$ is invariant under full trajectory reversal $\mathcal{R}$, the observable pair $(R_{t,i}, E_{t-\Delta,i})$ at slice $t$ has the **exact same joint distribution** as $(R_{T-1-t, i}, E_{T-1-t+\Delta, i})$ at mirror slice $T-1-t$. Hence:
   - $\Delta U(T-1-t, \Delta) = -\Delta U(t, \Delta)$ (opposite record arrows in Wing 0 vs Wing 1);
   - Averaged uniformly over all slices $t$ (without conditioning on rim proximity), the global mean record asymmetry is **identically zero**;
   - At any exact center slice $t = (T-1)/2$ (for odd $T$), $\Delta U = 0$ identically.
2. **(Palindrome Reflection Lemma):** For any symmetric 2nd-order RCA trajectory starting with $S_0 = \mathbf{0}$:
   - If $S_{k-1} = S_{k+1}$ for some $k \ge 1$, then $S_{k+m} = S_{k-m}$ for all $m \le k$; in particular $S_{2k} = \mathbf{0}$ (an exact palindrome of odd length $T = 2k+1$ in `TLRU-Janus-0`).
   - If $S_k = S_{k+1}$ for some $k \ge 0$, then $S_{k+1+m} = S_{k-m}$ for all $m \le k$; in particular $S_{2k+1} = \mathbf{0}$ (an exact palindrome of even length $T = 2k+2$ in `TLRU-Janus-0`).

*Proof.* (1) Immediate from $\mathcal{R}(\Omega_{\mathrm{Janus}}) = \Omega_{\mathrm{Janus}}$ and symmetry of $R_{t,i}$. (2) If $S_{k-1} = S_{k+1}$, induction on $m$ using $S_{k+m+1} = S_{k+m-1} \oplus F(S_{k+m})$ and $S_{k-m-1} = S_{k-m+1} \oplus F(S_{k-m})$ yields $S_{k+m} = S_{k-m}$. The bond-reflection case $S_k = S_{k+1}$ follows identically by induction on $m$. $\square$

---

## 5. Primary Literature Grounding Register

Per ACR Core 15.8 & 4.3, grounding status is stated exactly: all external bibliographic records below were checked via `search_web` bibliographic/abstract summaries (`EXTERNAL_INSPECTED (web bibliographic/abstract summary; full PDF not opened)`). No formal proof in Section 4 relies on an uninspected external proof.

| Ref | Primary Source | Grounding Status | Exact Role in This Review |
| --- | --- | --- | --- |
| **[L1]** | H. Gaifman (1982), *"On local and non-local properties"*, Proc. Herbrand Symposium (Logic Colloquium '81), Studies in Logic Vol. 107, Elsevier, pp. 105–135 (and W. Hanf 1965). | `EXTERNAL_INSPECTED` (web summary) | Contextualizes Theorem 1: first-order local constraints cannot express global connectivity or exclude disjoint unions / long cycles. |
| **[L2]** | D. N. Page & W. K. Wootters (1983), *"Evolution without evolution: Dynamics described by stationary observables"*, *Phys. Rev. D* 27, 2885–2892, doi:10.1103/PhysRevD.27.2885. | `EXTERNAL_INSPECTED` (web summary) | Motivates timeless constraint-based relational evolution without an external clock parameter. |
| **[L3]** | J. Barbour, T. Koslowski & F. Mercati (2014), *"Identification of a Gravitational Arrow of Time"*, *Phys. Rev. Lett.* 113, 181101 (arXiv:1409.0917). | `EXTERNAL_INSPECTED` (web summary) | Motivates dual opposite arrows emerging from time-symmetric laws (`TLRU-Janus` wings vs. their unbounded Newtonian $N$-body phase space — note our finite-phase-space Pinch Theorem 4 reveals a sharp obstruction absent in unbounded non-compact phase spaces!). |
| **[L4]** | L. S. Schulman (1999), *"Opposite Thermodynamic Arrows of Time"*, *Phys. Rev. Lett.* 83, 5419–5422; and *Time's Arrows and Quantum Measurement* (CUP, 1997). | `EXTERNAL_INSPECTED` (web summary) | Direct precedent for two-time boundary conditions in reversible dynamics and subtle far-boundary constraints. |
| **[L5]** | S. Takesue (1987), *"Reversible Cellular Automata and Statistical Mechanics"*, *Phys. Rev. Lett.* 59, 2499–2502, doi:10.1103/PhysRevLett.59.2499. | `EXTERNAL_INSPECTED` (web summary) | Precedent for 2nd-order elementary reversible cellular automata (including `54R`, `22R`, `90R`) in statistical mechanics. |
| **[L6]** | D. H. Wolpert (2008), *"Physical limits of inference"*, *Physica D* 237(9), 1257–1281 (arXiv:0708.1362). | `EXTERNAL_INSPECTED` (web summary) | Grounds fundamental limits on self-contained internal observers/inference devices embedded in a closed universe. |
| **[L7]** | C. Rovelli (2022), *"Memory and Entropy"*, *Entropy* 24(8), 1022. | `EXTERNAL_INSPECTED` (web summary) | Connects reliable physical traces/memories to low-entropy Past Hypothesis gradients and metastable subsystems, directly illuminating why our Half-Entropy Pinch caps `Janus-S` record fidelity. |

*Note on Barbour–Koslowski–Mercati [L3] vs. TLRU:* A crucial distinction surfaced by Theorem 4 is that Barbour–Koslowski–Mercati (2014) work in an **unbounded, non-compact** Newtonian gravitational phase space (where complexity can grow without bound in both directions from a central Janus point without hitting a finite ceiling), whereas **TLRU** is a **finite-state, finite-block** ontology with bounded phase space $|\mathcal{X}| = 2^{2L}$! In a finite phase space, placing low-entropy constraints on *both* ends of a finite reversible block triggers Theorem 4's **Half-Entropy Phase-Space Pinch**!
