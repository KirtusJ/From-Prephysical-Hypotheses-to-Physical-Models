# Specification & Exact Theorems: Rim-Blind Interior Orientation Reader in TLRU

**Subject:** Intrinsic, rim-blind local orientation readers inside **TLRU** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe** (canonical rule **`54R`**).<br>
**Ontological Disclaimer:** TLRU is strictly a *stipulated total-ontology candidate toy universe*. Results here establish properties of this stipulated discrete model and do not establish an ontology of our physical world.<br>
**Review Question:** Can a local bit pattern inside a TLRU world — **without** any visible rim, without edge-counting to a rim, and without externally supplied temporal labels or coordinates — reliably identify its nearer-rim side across eligible interior sites and admissible starts, or must it abstain?

---

## 1. Formal Setting & Intrinsic Access Contract

Fix a connected finite cylinder $U = C_L \times P_T$ (width $L \ge 8$, $T$ slices indexed $0, \dots, T-1$, depth $D = T-1$ edges) governed by canonical time- and space-symmetric 2nd-order reversible rule **`54R`**:
$$X_{t+1, i} = X_{t-1, i} \oplus X_{t, i} \oplus \mathbf{1}\!\left[X_{t, i-1} + X_{t, i+1} \ge 1\right].$$
Our primary admissible boundary family is the **blank-and-sparse rim** (`PH-sub` without trivial dead vacuum):
$$\mathcal{B}_{\mathrm{sub}}^*(L) = \big\{(X_0, X_1) : X_0 = \mathbf{0},\; X_1 \in \mathcal{G}_L \setminus \{\mathbf{0}\}\big\},$$
where $\mathcal{G}_L$ forbids adjacent `11` on $C_L$ ($|\mathcal{B}_{\mathrm{sub}}^*(L)| = \mathrm{Lucas}(L) - 1$).

### Rim-Blind Interior Eligibility
Fix a local observation half-width $(h, w)$ ($h \ge 1, w \ge 1$), viewing a $(2h+1) \times (2w+1)$ bit patch centered at an event $v = (t, i)$. A site $(t, i)$ is **rim-blind Wing-0 eligible** iff:
$$h + 1 \le t \le \left\lfloor \frac{T - 2}{2} \right\rfloor.$$
Because $t \ge h + 1$ and $t + h \le T - 2$ (for $T \ge 2h + 3$), **every** vertex in the reader's $(2h+1)\times(2w+1)$ ball has temporal degree $\deg_{E_T} = 2$: **neither rim is visible**, and edge-counting to a rim is impossible within the ball. Every eligible site lies strictly closer to rim $0$ than to rim $T-1$.

### Equivariance (No Smuggled Labels or Coordinates)
At an interior vertex $v$, the two incident $E_T$-edges are unordered ports $\{A, B\}$. An **intrinsic rim-blind local orientation reader** is a deterministic map
$$\mathcal{O}: \{0, 1\}^{(2h+1)\times(2w+1)} \to \{\mathrm{SIDE\_A},\, \mathrm{SIDE\_B},\, \mathrm{ABSTAIN}\}$$
obeying:
1. **Temporal-reversal equivariance:** $\mathcal{O}(P^{\mathrm{flip}_T}) = \mathrm{swap}(\mathcal{O}(P))$ (so any $T$-symmetric patch modulo $S$-reflection MUST output `ABSTAIN`).
2. **Spatial-reflection invariance:** $\mathcal{O}(P^{\mathrm{flip}_S}) = \mathcal{O}(P)$.
3. **Size invariance:** $\mathcal{O}$ is fixed once (independent of $L$ and $T$; no per-size refitting).

For an ensemble of cylinders at $(L, T)$ with total eligible Wing-0 sites $S_{\mathrm{elig}}$, let $N_{\mathrm{near}}$ be calls pointing to rim $0$ (correct) and $N_{\mathrm{far}}$ be calls pointing to rim $T-1$ (wrong):
$$\mathrm{Cov}(\mathcal{O}; L, T) = \frac{N_{\mathrm{near}} + N_{\mathrm{far}}}{S_{\mathrm{elig}}}, \qquad \mathrm{Acc}(\mathcal{O}; L, T) = \frac{N_{\mathrm{near}}}{N_{\mathrm{near}} + N_{\mathrm{far}}}.$$

---

## 2. Explicit Two-Tier Success Contract

To prevent a weak statistical tilt from masquerading as certainty and to prevent single-size overfitting, we declare two strict, distinct success criteria before final testing:

- **Tier 1 (Depth-Unbounded Reliability — Universal Contract):** Does there exist a fixed finite-radius equivariant rim-blind reader $\mathcal{O}$ that maintains $\mathrm{Cov} > 0$ and $\mathrm{Acc} \ge 0.90$ (or exact $1.00$) across **all** cylinder depths $T \ge 2h + 3$ at fixed width $L \ge 8$?
- **Tier 2 (Bounded Pre-Recurrence Exactness — Conditional Transient Contract):** Does there exist a fixed finite-radius equivariant rim-blind reader $\mathcal{O}$ (selected from mechanism, not fitted per size) achieving **exact `100.0%` accuracy (`0` errors)** and **$\mathrm{Cov} \ge 0.01$** across **all** eligible rim-blind Wing-0 sites, **all** admissible sparse starts $a \in \mathcal{G}_L \setminus \{\mathbf{0}\}$, and **all six** widths $L \in \{8, 10, 12, 13, 14, 15\}$ (including held-out $L \in \{14, 15\}$) up to a sharp, explicitly characterized pre-recurrence depth $T_{\max}$ — while cleanly inverting or abstaining under reversal/reflection rivals?

---

## 3. Exact Obstruction Theorems (Refuting Tier 1)

### Theorem I-1 (Exact Finite-Width Asymptotic Obstruction)
Let $F$ be **any** vacuum-preserving symmetric 2nd-order RCA on $C_L$ ($L \ge 3$), $\Phi$ its phase-space bijection on $\mathcal{X} = \{0,1\}^{2L}$ with global period $P = \mathrm{lcm}_j n_j$, and $\mu_0$ **any** boundary distribution satisfying $\tau_* \mu_0 = \Phi^{-1}_* \mu_0$ (which holds identically for `PH-sub`, `PH-0`, and non-blank `PH-S`). Let $\mathcal{O}$ be **any** equivariant rim-blind local reader of **any** finite radius $(h, w)$ with positive period-averaged coverage $\bar{c} = \bar{\mu}(\mathcal{O} \neq \mathrm{ABSTAIN}) > 0$. Then:
1. Over any complete period of $P$ consecutive interior layers, $N_{\mathrm{near}} = N_{\mathrm{far}}$ **identically** (exact `50.0%` accuracy).
2. As cylinder depth $T \to \infty$ at fixed $L$:
   $$\left|\mathrm{Acc}(\mathcal{O}; L, T) - \frac{1}{2}\right| = O\!\left(\frac{P}{T}\right) \xrightarrow[T \to \infty]{} 0.$$

*Proof.* Define the period-averaged measure $\bar{\mu} = \frac{1}{P} \sum_{t=0}^{P-1} \Phi^t_* \mu_0$. Clearly $\Phi_* \bar{\mu} = \bar{\mu}$. Using $\tau \circ \Phi^t = \Phi^{-t} \circ \tau$ and $\tau_* \mu_0 = \Phi^{-1}_* \mu_0$:
$$\tau_* \bar{\mu} = \frac{1}{P} \sum_{t=0}^{P-1} \Phi^{-t}_* (\tau_* \mu_0) = \frac{1}{P} \sum_{t=0}^{P-1} \Phi^{-(t+1)}_* \mu_0 = \bar{\mu}.$$
For any $x = (S_0, S_1) \in \mathcal{X}$, the map $\psi_h(x) = \tau(\Phi^{2h-1}(x))$ preserves $\bar{\mu}$ (as a composition of $\bar{\mu}$-preserving bijections) and sends the $(2h+1)$-slice window $(S_0, \dots, S_{2h})$ to its exact vertical reversal $(S_{2h}, \dots, S_0)$. By equivariance of $\mathcal{O}$, $\bar{\mu}(\mathcal{O} = \mathrm{SIDE\_A}) = \bar{\mu}(\mathcal{O} = \mathrm{SIDE\_B})$, giving $N_{\mathrm{near}} = N_{\mathrm{far}}$ over every complete $P$-layer block. Splitting the $W = \lfloor (T-2)/2 \rfloor - h$ eligible Wing-0 layers as $W = qP + r$ ($0 \le r < P$) bounds $|N_{\mathrm{near}} - N_{\mathrm{far}}| \le r \cdot L \cdot |\mathrm{supp}(\mu_0)| = O(P)$ while $N_{\mathrm{near}} + N_{\mathrm{far}} = \Theta(W)$, yielding $|\mathrm{Acc} - \tfrac{1}{2}| = O(P/T) \to 0$. $\square$

### Theorem I-2 (Per-Orbit Blank-Rim Palindrome Obstruction)
For **every** blank-rim seed $a \in \{0,1\}^L$ under any vacuum-preserving symmetric 2nd-order RCA $F$:
1. The bi-infinite trajectory from $(X_0 = \mathbf{0}, X_1 = a)$ has a finite minimal period $P(a)$ and satisfies the exact palindrome identity
   $$X_{P(a) - t} = X_t \qquad \forall t \in \mathbb{Z}.$$
2. Consequently, on any cylinder with $T > 2 P(a)$, every local patch $P_{\mathrm{loc}}$ of radius $(h, w)$ appearing at $t \in (h, P(a)-h)$ inside Wing 0 appears vertically flipped ($P_{\mathrm{loc}}^{\mathrm{flip}_T}$) at $P(a) - t$ in the **exact same Wing 0**. No equivariant rim-blind reader can achieve `100%` accuracy on any non-abstaining orbit once $T > 2 P(a)$. (And if an orbit admits a half-period spatial-shift glide reflection $X_{P/2 - t} = \mathrm{shift}_k(X_t)$, reversal occurs even earlier at $P(a)/2 - t$.)

*Proof.* Extending $(X_0 = \mathbf{0}, X_1 = a)$ backward gives $X_{-1} = X_1 \oplus F(\mathbf{0}) = a = X_1$. By induction using the symmetric bulk rule, $X_{-t} = X_t$ for all $t \in \mathbb{Z}$. Bijectivity on finite $\{0,1\}^{2L}$ forces a minimal period $P(a)$ with $X_{t + P(a)} = X_t$, hence $X_{P(a) - t} = X_{-t} = X_t$. $\square$

### Perrin Period-4 Corollary (Why Codex's `111/010/000` Fails Immediately at `t = 5`)
In `54R`, every maximal independent set $a \in \mathcal{G}_L$ (no `11` and no `000`; count equals the Perrin sequence $\sim 1.3247^L$) produces $X_2 = \mathbf{1}^L$, $X_3 = a$, $X_4 = \mathbf{0}$ — an exact **period-4** orbit ($P(a) = 4$). Hence Codex's rim-oriented motif `(111 / 010 / 000)` at $t = 3$ is immediately reflected upside down (`000 / 010 / 111`) at $t = 5$, capping its rim-blind accuracy at $\approx 65\%\text{–}67\%$ even at $T = 12$.

---

## 4. Positive Pre-Recurrence Construction (`M_0`) & Rivals

### Positive Candidate Reader `M_0` (Radius $h = 1, w = 1$, $3 \times 3$ Bit Patch)
Define $\mathcal{O}_{M_0}$ on a $3 \times 3$ patch $(r_A, r_C, r_B) \in \{0, \dots, 7\}^3$:
- If $(r_A, r_C, r_B) \in \{(\mathtt{101}, \mathtt{001}, \mathtt{111}),\, (\mathtt{101}, \mathtt{100}, \mathtt{111})\}$ $\implies$ **`SIDE_A`**;
- If $(r_A, r_C, r_B) \in \{(\mathtt{111}, \mathtt{001}, \mathtt{101}),\, (\mathtt{111}, \mathtt{100}, \mathtt{101})\}$ $\implies$ **`SIDE_B`**;
- Otherwise $\implies$ **`ABSTAIN`**.

*Mechanism:* `M_0` is strictly equivariant and abstains identically on every period-4 Perrin oscillator (whose rows lie strictly in $\{\mathbf{0}, a, \mathbf{1}^L\}$). Instead, `M_0` detects the causal wave-front edge generated at $t = 4$ (viewing slices $\{3, 4, 5\}$, completely disjoint from both $X_0$ and $X_1$!) adjacent to a `000` gap in a sparse seed $a \in \mathcal{G}_L$.

### Pre-Committed Rivals & Adverse Controls
1. **Rival R1 (Time-Reversed `PH-sub`):** Blank+sparse rim placed on the *far* side ($X_{T-1} = \mathbf{0}, X_{T-2} \in \mathcal{G}_L \setminus \{\mathbf{0}\}$). `M_0` must flip **100%** to the opposite direction.
2. **Rival R2 (Unconstrained Equilibrium `TLRU-bulk`, $L=8, T=20$):** `M_0` must yield exact `50.0%` ($N_{\mathrm{near}} = N_{\mathrm{far}}$).
3. **Adverse Control A1 (Deep Post-Recurrence Full Period, `54R PH-sub` at $L=8$, $P_{\mathrm{all}} = 3360$):** Over one exact global period (`3,360` layers across all `46` seeds), `M_0` (and Codex's motif) MUST hit **exact `50.0000%`** ($N_{\mathrm{near}} = N_{\mathrm{far}}$ identically — direct mechanical verification of Theorem I-1!).
4. **Adverse Control A2 (Sharp Breakdown Boundary at `t = 10`, $T \ge 22$):** Explicit glide-reflection counterexample (`L=8, s=5 = 00000101`, $P=28$ with half-period shift-4 blank at $t = 14$, giving $X_{14-t} = \mathrm{shift}_4(X_t)$ so `t = 4` flips upside down at `t = 10`!).
5. **Adverse Control A3 (Non-Orientable Active `54R` Möbius Strip `n=13, D=58`):** `M_0` fires symmetrically in opposite local $E_T$-directions (`#up == #down`), demonstrating non-orientable global inconsistency.
6. **Adverse Control A4 (Non-Blank Rim `PH-S` / `Janus-S`, $L=8, T=16, 20$):** Tests whether `M_0` survives when the blank-rim assumption is dropped.
