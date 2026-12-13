# Specification: Reversible Gem-Dynamics Universe (RGD, Rule $\mathcal{R}_{\ge 8}$)

**Status:** Stipulated, non-field, background-independent toy universe (post-TLRU constructive ACR pass). **Not** a total ontology and **not** a claim about our physical world. Every stipulated primitive, initial restriction, external parameter, and failure of totality is named explicitly below.

---

## 1. Motivation After Retiring TLRU (`54R`)

TLRU (`54R`) was retired as a total-ontology candidate on three coupled structural failures:
1. **Incomplete local topological closure:** TLRU's local plaquette axioms admitted disconnected multiverses, tori/Klein bottles, and single-rim Möbius bands (Codex's P50 witness).
2. **Permanent causal walls (`11`-walls):** Two adjacent permanently occupied sites blocked all transverse causal influence forever, causing both ROM immutability (no writeable/erasable localized memory) and mutually singular infinite-line bulk measures indistinguishable on all finite-site all-times films (Codex's P63 construction).
3. **External size, law, and sampling measure.**

**RGD ($\mathcal{R}_{\ge 8}$)** drops fields, static spatial lattices, background coordinates, and static walls altogether. Space at a slice is purely an unlabeled 3-edge-colored cubic graph (combinatorial 2D surface / gem), and the dynamical law rewires the graph topology reversibly by strictly radius-3 local combinatorial Dehn twists.

---

## 2. Explicit Givens, Primitives, and Stipulations

### 2.1 Stipulated State Space
- **Vertices (flags/triangles):** A finite set $V$ of even cardinality $|V| = 2N$ ($N \ge 1$).
- **Relations (3-edge-coloring):** Three fixed-point-free involutions $\tau_0, \tau_1, \tau_2 : V \to V$ ($\tau_c^2 = \mathrm{id}$, $\tau_c(v) \neq v$ for all $v \in V$; parallel edges $\tau_a(v) = \tau_b(v)$ are permitted).
- **Relational equivalence (background independence):** Unlabeled states are $S_{2N}$-conjugacy classes $[G] = [(\tau_0, \tau_1, \tau_2)]$ under simultaneous vertex relabeling $\tau_c \mapsto \pi \tau_c \pi^{-1}$.
- **Combinatorial 2D surface interpretation (standard gem / graph-encoded manifold encoding):**
  - Connected components $C \subseteq V$ are orbits of $\langle \tau_0, \tau_1, \tau_2 \rangle$.
  - Faces of $C$ are the bicolored alternating even cycles of $(\tau_0, \tau_1)$, $(\tau_1, \tau_2)$, and $(\tau_2, \tau_0)$, with counts $F_{01}(C), F_{12}(C), F_{20}(C)$ and total $F(C) = F_{01}(C)+F_{12}(C)+F_{20}(C)$.
  - Euler characteristic:
    $$\chi(C) = F(C) - \frac{|C|}{2} = \sum_{k \ge 1}\left(1 - \frac{k}{3}\right) f_{2k}(C) = \frac{2}{3}f_2 + \frac{1}{3}f_4 + 0\cdot f_6 - \frac{1}{3}f_8 - \frac{2}{3}f_{10} - \dots$$
  - Orientability: $C$ encodes a closed orientable 2D surface iff $C$ is bipartite ($V_C = A_C \sqcup B_C$, every $\tau_c$ swaps $A_C \leftrightarrow B_C$); its genus is $g(C) = 1 - \chi(C)/2$.

### 2.2 Stipulated Dynamical Law ($\mathcal{R}_{\ge 8}$) and Rivals
Given an active cycle-length predicate $P : 2\mathbb{Z}_{>0} \to \{0, 1\}$, define for any ordered triple of distinct colors $(a, b, c)$ the elementary substep $R_{a,b\to c}^{(P)}$:
1. For each $v \in V$, let $L_{a,b}(v)$ be the length of the $(a,b)$-alternating cycle containing $v$.
2. Define the permutation $\rho_{a,b} : V \to V$ by:
   $$\rho_{a,b}(v) = \begin{cases} \tau_a(\tau_b(v)) & \text{if } P(L_{a,b}(v)) = 1, \\ v & \text{if } P(L_{a,b}(v)) = 0. \end{cases}$$
3. Update color $c$ by conjugation while keeping $\tau_a, \tau_b$ fixed:
   $$R_{a,b\to c}^{(P)}(\tau_a, \tau_b, \tau_c) := \bigl(\tau_a,\; \tau_b,\; \rho_{a,b} \circ \tau_c \circ \rho_{a,b}^{-1}\bigr).$$
4. The full discrete time step is the cyclic composition:
   $$\mathcal{R}^{(P)} := R_{2,0\to 1}^{(P)} \circ R_{1,2\to 0}^{(P)} \circ R_{0,1\to 2}^{(P)}.$$

- **Primary candidate ($\mathcal{R}_{\ge 8}$):** $P_{\ge 8}(L) \iff L \ge 8$ (negatively curved faces twist; digons, squares, and flat hexagons stay idle). Checking $L_{a,b}(v) \ge 8$ is **strictly radius-3 local**: $(\tau_a \tau_b)^k(v) \neq v$ for $k = 1, 2, 3$.
- **Rival 1 ($\mathcal{R}_{=8}$):** $P_{=8}(L) \iff L = 8$ (strictly-octagon twist; radius-4 local).
- **Rival 2 ($\mathcal{R}_{=6}$):** $P_{=6}(L) \iff L = 6$ (hexagon twist; radius-3 local, no flat hexagonal vacuum).

### 2.3 Explicit Failures of Strict Totality (Stipulated Boundaries)
RGD does **not** achieve ontological totality. The following remain external stipulations:
1. Finite vertex count $2N$ and discrete time-step ordering $(0,1\to 2)$, $(1,2\to 0)$, $(2,0\to 1)$.
2. Restriction to the dynamically invariant connected orientable sector $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$ (the law itself also acts on disconnected and non-bipartite gems).
3. Choice of active predicate $P_{\ge 8}$ (rather than $P_{=8}$, $P_{=6}$, or another threshold) and edge-color distinction $\{0,1,2\}$.
4. Absence of an internally derived probability/sampling measure over $\mathcal{G}^{\mathrm{conn,bip}}_{2N}$.

---

## 3. Exact Theorems and Proofs

### Theorem RGD-1 (Well-Posedness, Label-Equivariance, Connectedness, and Orientability Conservation)
For **any** predicate $P$, every substep $R_{a,b\to c}^{(P)}$ is a well-defined $S_{2N}$-equivariant bijection on $\mathcal{I}_{2N}^3$ (with inverse $R_{b,a\to c}^{(P)}$) that strictly conserves:
1. Every connected component $C \subseteq V$ as an exact vertex set;
2. Bipartiteness (2D orientability) of every component $C$.

**Proof:**
- *Bijection & equivariance:* Since $\rho_{a,b}$ is a bijection depending only on $(\tau_a, \tau_b)$, conjugating a fixed-point-free involution $\tau_c$ by $\rho_{a,b}$ yields a fixed-point-free involution $\tau_c'$. Because $\tau_a, \tau_b$ are unchanged, $\rho_{a,b}$ is identical before and after the substep, so conjugating by $\rho_{a,b}^{-1} = \rho_{b,a}$ is the exact inverse. Since cycle lengths and composition commute with $S_{2N}$ relabeling, $R_{a,b\to c}^{(P)}$ is label-equivariant.
- *Connected components:* Any connected component $C$ of $(\tau_a, \tau_b, \tau_c)$ is a union of complete $(a,b)$-cycles, so $\rho_{a,b}(C) = C = \rho_{a,b}^{-1}(C)$. Since $\tau_c(C) = C$, $\tau_c'(C) = \rho_{a,b}(\tau_c(\rho_{a,b}^{-1}(C))) = C$. By symmetry of the inverse, $(\tau_a, \tau_b, \tau_c')$ has the exact same connected-component vertex sets.
- *Bipartiteness:* If $C = A_C \sqcup B_C$ with $\tau_a, \tau_b, \tau_c$ swapping $A_C \leftrightarrow B_C$, then $\tau_a \tau_b$ preserves $A_C$ and $B_C$, so $\rho_{a,b}(A_C) = A_C$ and $\rho_{a,b}(B_C) = B_C$. Hence $\tau_c' = \rho_{a,b} \tau_c \rho_{a,b}^{-1}$ still swaps $A_C \leftrightarrow B_C$. $\square$

*(Note on gauge triviality of $L \le 4$: If $P$ were supported only on $L \in \{2, 4\}$, then $\rho_{a,b}$ would equal $\mathrm{id}$ on 2-cycles and the central antipodal map on 4-cycles, commuting with both $\tau_a$ and $\tau_b$ globally, so $\pi = \rho_{a,b}$ would make $(\tau_a, \tau_b, \tau_c') \cong (\tau_a, \tau_b, \tau_c)$ a trivial relabeling. Genuine topology change requires $L \ge 6$.)*

### Theorem RGD-2 (Exact Algebraic Time-Reversibility)
Let $A = R_{0,1\to 2}^{(P)}$, $B = R_{1,2\to 0}^{(P)}$, $C = R_{2,0\to 1}^{(P)}$, $\mathcal{R} = C B A$, and let $\Pi_{(02)}(\tau_0, \tau_1, \tau_2) = (\tau_2, \tau_1, \tau_0)$ be the color-swap involution. Define $\Theta := C \circ \Pi_{(02)}$. Then:
$$\Theta^2 = \mathrm{id}, \qquad \Theta \circ \mathcal{R} \circ \Theta = \mathcal{R}^{-1}.$$

**Proof:**
Conjugating by $\Pi_{(02)}$ swaps colors $0 \leftrightarrow 2$ and fixes $1$:
- $\Pi_{(02)} A \Pi_{(02)} = R_{2,1\to 0}^{(P)} = (R_{1,2\to 0}^{(P)})^{-1} = B^{-1}$,
- $\Pi_{(02)} B \Pi_{(02)} = A^{-1}$,
- $\Pi_{(02)} C \Pi_{(02)} = R_{0,2\to 1}^{(P)} = C^{-1}$.
Therefore $\Theta^2 = C (\Pi_{(02)} C \Pi_{(02)}) = C C^{-1} = \mathrm{id}$, and
$$\Theta \mathcal{R} \Theta = C (\Pi_{(02)} C B A C \Pi_{(02)}) = C (C^{-1} A^{-1} B^{-1} C^{-1}) = A^{-1} B^{-1} C^{-1} = (CBA)^{-1} = \mathcal{R}^{-1}. \quad \square$$

### Theorem RGD-3 (Exact $\mathbb{Z}_2^2$ Topological Face-Parity Conservation)
For **any** predicate $P$ and any bipartite component $C = A_C \sqcup B_C$ ($|A_C| = |B_C| = N_C$), every substep $R_{a,b\to c}^{(P)}$ strictly conserves all three face-count parities:
$$(F_{01}(C) \bmod 2,\; F_{12}(C) \bmod 2,\; F_{20}(C) \bmod 2),$$
which carry 2 independent conserved bits (since $F_{01}+F_{12}+F_{20} - N_C = \chi(C) \equiv 0 \pmod 2$ for every orientable surface).

**Proof:**
Identify $A_C \cong B_C \cong \{1, \dots, N_C\}$ so each involution $\tau_k$ restricts to a bijection $M_k : A_C \to B_C$ ($M_k \in S_{N_C}$). On each active $(a,b)$-cycle of length $2k$, $\rho_{a,b}|_{A_C}$ is a $k$-cycle and $\rho_{a,b}|_{B_C} = M_a (\rho_{a,b}|_{A_C})^{-1} M_a^{-1}$ is also a $k$-cycle, so $\mathrm{sgn}(\rho_{a,b}|_{A_C}) = \mathrm{sgn}(\rho_{a,b}|_{B_C})$. Under $\tau_c' = \rho_{a,b} \tau_c \rho_{a,b}^{-1}$, we have $M_c' = (\rho_{a,b}|_{B_C}) M_c (\rho_{a,b}|_{A_C})^{-1}$, whence $\mathrm{sgn}(M_c') = \mathrm{sgn}(M_c)$. Since $\tau_i \tau_j|_{A_C} = M_i^{-1} M_j$ has $F_{ij}(C)$ cycles, $(-1)^{N_C - F_{ij}(C)} = \mathrm{sgn}(M_i)\mathrm{sgn}(M_j)$ is strictly invariant at every substep. $\square$

### Theorem RGD-4 (Universal 1-Step Breaching / Absence of Permanent Firewalls in $\mathcal{R}_{\ge 8}$)
Let $W$ be **any** finite 3-edge-colored bipartite open gadget (a finite bipartite graph with each vertex having degree $\le 1$ in each color $0,1,2$) that has at least one dangling boundary half-edge of any color. Then there exists a finite connected bipartite exterior completion $E$ (yielding a valid connected bipartite gem $G = W \cup E$) such that Substep 1 ($R_{0,1\to 2}$) strictly alters at least one $\tau_2$-edge incident to $W$. Because Substeps 2 and 3 leave $\tau_2$ untouched, the very first full step $\mathcal{R}_{\ge 8}$ strictly alters $W$.

**Proof:**
- **Case 1 ($W$ has a dangling color-2 half-edge at $w \in W$):**
  - *Subcase 1a:* $w$'s $(0,1)$-cycle $C_{0,1}(w)$ closes inside $W$ with length $\le 6$ (inactive: $\rho_{0,1}^{-1}(w) = w$). Attach $\tau_2(w) = x \in E$ to a vertex $x$ on a private $(0,1)$-8-cycle in $E$ (active: $\rho_{0,1}(x) \neq x$). Then $\tau_2'(w) = \rho_{0,1}(\tau_2(w)) = \rho_{0,1}(x) \neq x$.
  - *Subcase 1b:* $C_{0,1}(w)$ closes inside $W$ with length $\ge 8$ (active: $\rho_{0,1}^{-1}(w) = w' \neq w$). Attach $\tau_2(w) = x \in E$ where $\{x, y\}$ is a private $(0,1)$-digon in $E$ (inactive: $\rho_{0,1}(x) = x$). Since $w' \neq w$, $\tau_2(w') \neq x$, and since $\rho_{0,1}$ is a bijection fixing $x$, $\tau_2'(w) = \rho_{0,1}(\tau_2(w')) \neq x$.
  - *Subcase 1c:* $C_{0,1}(w)$ exits $W$ into $E$. Route the exiting $(0,1)$-strand in $E$ through a detour of length $\ge 8$ so $C_{0,1}(w)$ is active ($\rho_{0,1}^{-1}(w) = w' \neq w$), while attaching $\tau_2(w) = x$ to a separate private $(0,1)$-digon $\{x, y\}$ in $E$ ($\rho_{0,1}(x) = x$). Again $\tau_2'(w) = \rho_{0,1}(\tau_2(w')) \neq x$.
- **Case 2 ($W$ has no dangling color-2 half-edges, so $\tau_2(W) = W$):**
  - *Subcase 2a ($W$ has a dangling color-0 half-edge at $w$):* Route $w$'s exiting $(0,1)$-strand through a detour of length $\ge 8$ in $E$ so $C_{0,1}(w)$ is active, giving $z := \rho_{0,1}^{-1}(w) = \tau_1(\tau_0(w)) \in E$. Attach $\tau_2(z) = q \in E$ where $\{q, q'\}$ is a private $(0,1)$-digon in $E$ ($\rho_{0,1}(q) = q$). Then $\tau_2'(w) = \rho_{0,1}(\tau_2(z)) = q \in E \neq \tau_2(w) \in W$.
  - *Subcase 2b ($W$ has no dangling color-2 or color-0 half-edges, and has a dangling color-1 half-edge at $w$):* Then $u_1 := \tau_0(w) \in W$ is internal to $W$, and routing $w$'s exiting color-1 edge $x = \tau_1(w) \in E$ into a $(0,1)$-cycle of length $\ge 8$ makes $u_1$ active with $\rho_{0,1}^{-1}(u_1) = \tau_1(\tau_0(u_1)) = \tau_1(w) = x \in E$. Attaching $\tau_2(x) = q$ on a private $(0,1)$-digon in $E$ gives $\tau_2'(u_1) = \rho_{0,1}(q) = q \in E \neq \tau_2(u_1) \in W$.
- In every case, balancing $|A|-|B|$ with neutral exterior vertices and wiring remaining dangling half-edges across colors yields a finite connected bipartite completion $G = W \cup E$, and Substeps 2–3 never modify $\tau_2$. $\square$

### Theorem RGD-5 (All-Times Covering-Tower Local-Film Non-Identifiability Without Walls)
Let $G_{16}$ be the explicit 16-vertex connected bipartite gem with unit 3-edge $\mathbb{Z}$-voltage $\alpha_0((0,6))=\alpha_0((1,6))=\alpha_0((2,4))=1$ (0 elsewhere) recorded in `rgd_verify.py`. Under $\mathcal{R}_{\ge 8}$:
1. The infinite $\mathbb{Z}$-cover $(G_{16}^{(\infty)}, \alpha_t)$ has zero holonomy on every $\le 6$-cycle across all 48 substeps, closes identically at period $P_{\mathbb{Z}} = 16$ ($\alpha_{16} = \alpha_0$), and maintains bounded voltage $|\alpha_t(e)| \le 3$ across all 48 substeps.
2. Consequently, for every integer $m \ge 1$, the finite connected bipartite $\mathbb{Z}_m$-quotient $G_{16}^{(m)}$ ($16m$ vertices) commutes identically with $\mathcal{R}_{\ge 8}$ at every substep ($\pi_m \circ \mathcal{R}_{\ge 8} = \mathcal{R}_{\ge 8} \circ \pi_m$), with Euler characteristic oscillating as $\chi(t) = 0$ ($g=1$) for even $t$ and $\chi(t) = -2m$ ($g=m+1$) for odd $t$, and $\mathbb{Z}_2^2$ parity sector `(0,1,1)` for odd $m$ vs `(0,0,0)` for even $m$.
3. For **every** finite observer radius $r \ge 1$, choosing any $m_1, m_2 > 6r + 2$ guarantees that the single static sheet-identifying map $(u, j \bmod m_1) \mapsto (u, j \bmod m_2)$ is a **strict all-times ($t \in \mathbb{Z}$) radius-$r$ tracked spacetime-film isomorphism** around every vertex, despite $G_{16}^{(m_1)}$ and $G_{16}^{(m_2)}$ having distinct finite sizes, distinct odd-step genera, and (for opposite-parity $m_1, m_2$) opposite $\mathbb{Z}_2^2$ topological parity sectors.

**Proof sketch (checked directly for $(m_1, m_2) = (9, 10)$):** Since $|\alpha_t(e)| \le 3$ at every substep, any path of length $\le r$ from $(u, 0)$ changes sheet index by at most $3r$, so the entire radius-$r$ ball (plus 1-hop incidence edges) lies strictly inside sheets $[-3r, +3r]$, containing no wraparound collisions when $m > 6r + 2$; thus the static identification $(u, j) \mapsto (u, j)$ commutes identically with all three colors at all 48 substeps (and by period-16 closure, all $t \in \mathbb{Z}$). *(Empirically, the sharper bound holds down to $m_1=9, m_2=10$ for tracked spacetime films up to $r = 4$ and anonymous rooted balls up to $r = 5$.)* $\square$

---

## 4. Falsification Criteria (What Would Disprove Each Claim)
- **RGD-C1 (Dynamic topological closure & reversibility):** Any valid bipartite gem violating $\mathcal{R}^{-1}\mathcal{R} = \mathrm{id}$, $\Theta^2 = \mathrm{id}$, $\Theta \mathcal{R} \Theta = \mathcal{R}^{-1}$, component-set invariance, or bipartiteness invariance.
- **RGD-C2 (No permanent causal firewalls):** Any finite bipartite open gadget $W$ with $\ge 1$ dangling half-edge that remains unchanged after 1 step of $\mathcal{R}_{\ge 8}$ across *every* finite connected bipartite exterior completion $E$.
- **RGD-C3a (Global single-sector mixing — tested for refutation):** Any single-substep transition changing $(F_{01}\bmod 2, F_{12}\bmod 2, F_{20}\bmod 2)$ on a bipartite component would refute Theorem RGD-3 (and restore single-sector mixing).
- **RGD-C3b (Localized single-swap vacuum storage — tested for refutation):** Any local 2-edge swap within distance 6 on the $5\times 5$ flat hexagonal torus whose perturbation remains bounded (fails to reach all 450 vertices) under $\mathcal{R}_{\ge 8}$.
- **RGD-C4 (Wall-free all-times local-film identification of global topology):** Any radius-$r$ local-film invariant computed on $G_{16}^{(9)}$ vs $G_{16}^{(10)}$ (for $r \le 4$ tracked, or $r \le 5$ anonymous) that differs at any substep $s \in \{0, \dots, 47\}$.
