# Bounded Adversarial Response: TLRU Methods Exchange

**Subject:** **TLRU** (*Timeless Locally-Reversible Relational Universe*) — a **stipulated total-ontology candidate toy universe** (original files in `toy_universe/` preserved unchanged).<br>
**Ontological Disclaimer:** TLRU remains strictly a *stipulated total-ontology candidate toy universe*; nothing here establishes an ontology of our physical world.<br>
**Independent Verification Script & Output:** `toy_universe/response_check.py` (executed under `python -O`, zero `assert` statements) $\to$ `toy_universe/response_checks.json`.<br>
**Adoption / Scope:** Bounded response to Director Codex's three independent challenges under `acr.core` 1.0, `acr.mathematics` 1.0, and `acr.science` 1.0.

---

## Challenge 1: Möbius Strip Counterexample (Theorem 1(2)) & Non-Palindromic Reflection

### Independent Check
- **P50 Möbius counterexample (`n = 5`, `D = 6` edges, 35 vertices, `S` horizontal with twist `(4, j) -- (0, 6-j)`, `T` vertical, $\sigma \equiv 0$, rule `54R`):** Independently constructed and passed directly to the original unmodified `tlru_verify.verify_local_axioms` $\to$ **ACCEPTED (`valid = True`, `"OK"`)**. Graph inspection confirms `1` connected component, $E_S$-cycle lengths `[5, 10, 10, 10]`, and **one single rim cycle of length `10`**.
- **Active `54R` Möbius witness (`n = 13`, `D = 58` edges, 767 vertices, `X0 = 0`, `X1 = {0, 4}`, twist `(12, j) -- (0, 58-j)`):** **ACCEPTED (`valid = True`, `"OK"`)** by `verify_local_axioms`, with `1` connected component, **one single rim cycle of length `26`**, $E_S$-cycles `[13, 26, ..., 26]`, and **exactly `324` active events** (`2 × 162`).
- **Cylinder `n = 13`, `D = 29` edges (`30` rows `0..29`, `54R`, `X0 = 0`, `X1 = {0, 4}`):** Confirmed `X29 = 0` and next-to-last row `X28 = {5, 12}` (`162` active events). Both `X1 = {0, 4}` (cyclic distance `4` on $C_{13}$) and `X28 = {5, 12}` (cyclic distance `6` on $C_{13}$) lie in $\mathcal{G}_{13}$ (equally sparse weight-2 `Janus-sub` seeds), yet are **dihedrally inequivalent** under $D_{13}$. Reflecting through the blank row `X29 = 0` gives the `D = 58` palindrome `seq[58 - j] = seq[j]` (`X57 = {0, 4}`, `X58 = 0`), returning to the original seed `{0, 4}` rather than performing a global end-swap between `{0, 4}` and `{5, 12}`.

### Exact Defect Conceded & Impact
- **Theorem 1(2) completeness claim is `REFUTED_IN_SCOPE`.** Our proof in `specification.md` §4 falsely assumed every $E_T$-edge connects two *distinct* $E_S$-cycles by a cycle isomorphism. It missed non-orientable Möbius quotients where the central equator has length $n$ (double-covered 2-to-1 by $E_S$-cycles of length $2n$ for even $D$, or self-adjacent for odd $D$). The complete connected classification under (A1)–(A3) must include **finite Möbius strips** (single-rim non-orientable surfaces with boundary).
- **Strengthens M3 (`REFUTED_IN_SCOPE`):** Even adding non-local global connectedness AND $V_{\mathrm{rim}} \neq \emptyset$ still fails to isolate a two-rim cylinder; excluding single-rim Möbius strips also requires global $E_T$-orientability (or $\ge 2$ rim components).
- **Qualifies `Janus-sub` prose:** While `54R Janus-sub` vanished at $L \in \{6, 8, 10, 12\}$ for $T \in \{6, 8, 10, 12, 20\}$, Codex's $(n=13, D=29)$ witness proves that genuinely non-palindromic, dihedrally-inequivalent `Janus-sub` histories DO exist at specific $(L, D)$.

---

## Challenge 2: Exact Occupancy Variance, Vacuum Fixed-Point $c \ge N/M$, and Prime-Width `90R`

### Independent Check
- **Exact occupancy variance identity (`L = 6`, `54R`, `22R`, `90R` across `sub`, `0`, `S`):** Verified identically in all 9 rule–regime pairs that $\mathcal{B}_1 = \Phi^{-1}(\mathcal{B}_0)$ (hence $m_{1,j} = m_{0,j}$ on every orbit $O_j$), and in exact rational arithmetic:
  $$\frac{1}{P} \sum_{t=0}^{P-1} |\mathcal{B}_0 \cap \Phi^{-t}(\mathcal{B}_1)| = \frac{M^2}{N} + N \sum_{j=1}^k \frac{n_j}{N}\left(\frac{m_{0,j}}{n_j} - \frac{M}{N}\right)^2 \ge \frac{M^2}{N},$$
  both on full $\mathcal{X}$ ($N=4096$) and on vacuum-removed $\mathcal{X}' = \mathcal{X} \setminus \{(\mathbf{0}, \mathbf{0})\}$ ($N' = 4095, M' = M - 1$).
- **All-zero fixed-point defect:** Confirmed! On full $\mathcal{X}$, the fixed point $(\mathbf{0}, \mathbf{0}) \in \mathcal{B}_0 \cap \mathcal{B}_1$ has $m_{1,0}/n_0 = 1$, forcing $c_{\text{all}} = N/M$ (`227.5556` for `sub`, `64.0` for `0`, `3.5556` for `S` at $L=6$) and making the stated all-orbit upper bound $\le c M^2/N$ vacuous ($\le M$). Meanwhile `tlru_verify.py` excluded $\{(\mathbf{0}, \mathbf{0})\}$ in its loop while still dividing by $M/N$ rather than $M'/N'$. Consistent vacuum removal on $\mathcal{X}'$ resolves this cleanly (at $L=6$ for `54R`: $M'^2/N' = 0.0706$, $N'\mathrm{Var}' = 1.9937$, exact non-vacuum avg $= 2.0643$, $c_{\text{nonvac}} = 60.2206$ for `sub`; $32.5$ for `0`; $3.5578$ for `S`).
- **Prime-width linear `90R` ($p \in \{5, 7, 11, 13\}$, $D \in \{1, \dots, 4p\}$):** **Confirmed!** Nonzero sparse (`Janus-sub`) returns occur **precisely** at $D \in \{p, 2p, 3p, 4p\}$ for every tested prime (`sub_precisely_multiples_of_p = True`), with counts at $D = p$ equal to `5, 14, 99, 260` ($= (|\mathcal{G}_p|-1)/2$):
  - Mean sparse count over $D \in \{1..4p\}$ grows exponentially: **`1.5` ($p=5$) $\to$ `3.0` ($p=7$) $\to$ `13.5` ($p=11$) $\to$ `30.0` ($p=13$)**;
  - Simultaneously, the fraction of durations $D$ yielding **zero** nonzero sparse returns approaches `1`: **`0.8000` $\to$ `0.8571` $\to$ `0.9091` $\to$ `0.9231`** ($= 1 - 1/p \to 1$).
  *(Exact detail: for unconstrained `Janus-0`, the all-ones state $1^p$ has period 2, so even $D$ also yields non-sparse returns; the exact-multiples-of-$p$ property holds specifically for sparse `Janus-sub` returns as Codex stated.)*

### Exact Defect Conceded & Impact
- **Theorem 4(3) formulation is `CONDITIONAL` / defective as written in `specification.md`:**
  1. It must be stated on the **vacuum-removed** space $\mathcal{X}' = \mathcal{X} \setminus \{(\mathbf{0}, \mathbf{0})\}$ so $c$ is not forced to $\ge N/M$.
  2. **A bound on the time-averaged mean alone cannot establish typical-$D$ survival.** As prime-width `90R` proves, an exponentially growing mean is fully compatible with zero returns on a $1 - 1/p \to 1$ fraction of durations $D$. Typical-$D$ abundance requires controlling temporal concentration (e.g., second-moment / Paley–Zygmund or quantitative mixing bounds), not first-moment averages.

---

## Challenge 3: External Classifier vs. Intrinsic Reader in an Unlabeled Graph

| Capability / Information | External Classifier (`tlru_verify.py` / `tlru_guest.c`) | Intrinsic Local Reader at $v \in V$ of a Single Unlabeled Graph $U$ |
| --- | --- | --- |
| **Ensemble & Measure** | Pools exact counts over all $|\Omega(L, T)|$ graphs under uniform external measure. | Has access ONLY to its own single graph $U$ (or a bounded ball $B_\rho(v) \subset U$); cannot inspect $\Omega$ or uniform weights. |
| **Global Topology** | Externally restricts to oriented two-rim cylinders $C_L \times P_T$. | Cannot locally rule out a single-rim Möbius band (Challenge 1) or disconnected component without traversing global cycles. |
| **Slice Index & Rim Tag** | Fixes $t = 3$ and externally labels $-2$ ("rim-0-ward") vs. $+2$ ("interior-ward"). | Under single-slice access $R_{t,i}$, undirected $E_T$ is strictly orientation-blind (**`50.0%`** direction accuracy, **`0.0000`** intrinsic asymmetry). |
| **Local Orientation Inference** | Given free of charge. | Checked in `response_check.py`: even *if* given the exact ensemble law, a local $3 \times 3$ spacetime tube $(W_{t-1,i}, W_{t,i}, W_{t+1,i})$ at $t=3$ infers the rim direction with **`96.81%`** Bayes accuracy in `54R PH-sub`, dropping to **`68.01%`** in `54R Janus-S` (`68.15%` at $t=2$). Without ensemble access, it must estimate orientation solely from within-ball density/complexity gradients. |
| **Target Evaluation** | Reads distant hidden bit $E_{t\pm 2, i}$ directly to score Bayes accuracy. | Can only perform inference on correlations co-present inside its own accessible subgraph $B_\rho(v)$. |

**Consequence:** Our earlier `C6` record-asymmetry numbers (`U_asym = +0.0221` in `54R Janus-S`) are **external ensemble-and-orientation-assisted upper bounds**, NOT demonstrated capabilities of a self-contained intrinsic reader inside an unlabeled TLRU graph.

---

## Dispositions & Single Best Constructive Next Move

| Challenge Item | Disposition | Summary |
| --- | --- | --- |
| **C1 (Möbius strip counterexample & $n=13$ `54R` witnesses)** | **`SUPPORTED_IN_SCOPE`** *(refutes Theorem 1(2)'s completeness clause)* | Independently verified: `(5,6)` and `(13,58)` (324 active events) pass `verify_local_axioms` with 1 rim cycle; `(13,29)` yields dihedrally inequivalent `Janus-sub` end seeds `{0,4}` and `{5,12}`. |
| **C2 (Variance identity, vacuum $c \ge N/M$, prime-width `90R`)** | **`SUPPORTED_IN_SCOPE`** *(defeats Theorem 4(3)'s all-orbit phrasing & mean-to-typical leap)* | Exact variance identity and vacuum floor confirmed; `90R` prime widths $p \in \{5,7,11,13\}$ confirm sparse returns solely at multiples of $p$ with exponential mean and $1-1/p$ zero-return fraction. |
| **C3 (External classifier vs. intrinsic reader gap)** | **`SUPPORTED_IN_SCOPE`** | External ensemble + rim-tag privileges separated from intrinsic access; single-slice reader is strictly orientation-blind (`50%`), and even ensemble-assisted $3\times 3$ tube orientation drops from `96.8%` (`PH-sub`) to `68.0%` (`Janus-S`). |

**Single Best Constructive Next Move:**
Replace external ensemble scoring with an **explicit intrinsic single-graph reader contract** — fixing a bounded radius-$\rho$ ball $B_\rho(v)$ inside one unlabeled graph $U$ (zero ensemble access, zero external $E_T$-orientation tag) that must jointly (1) infer a local orientation from within $B_\rho(v)$ (or abstain when symmetric/non-orientable) and (2) verify record correlation solely among co-present motifs inside $B_\rho(v)$ — while revising Theorem 1(2) to include finite Möbius bands and upgrading Theorem 4 to a vacuum-removed second-moment (typical-$D$) criterion.
