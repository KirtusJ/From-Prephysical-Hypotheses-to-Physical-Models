# Adversarial Claim Review Record: Autonomous Local Reference Growth (`reference67/`)

**Profile:** FOCUSED (ACR 1.0: `acr.core`, `acr.mathematics`, `acr.science`; adopted via principal-authorized research mandate relayed by Director Codex).<br>
**Subject:** **`PGC-Exact` (Discrete Photon-Gravity Coalescence)** — a stipulated 8-state (3-bit), exact radius-2 (9-bit input), anonymous, translation-equivariant, $L$-independent dissipative 1D cellular automaton. **Not** a total-ontology candidate and **not** a claim about our physical world.<br>
**Prior Studies:** TLRU (`54R`) and RGD ($\mathcal{R}_{\ge 8}$) remain retired as total-ontology candidates; all prior directories and stacks remain untouched.

---

## 1. Review Question

> **Can a strictly local, anonymous, $L$-independent dynamical law autonomously furnish or grow its own localized, persistent, size-exposing internal reference frame from broad unmarked initial conditions—without importing a privileged observer, pre-labelled origin, external clock, or knowledge of $L$?**

---

## 2. Explicit Stipulations & What Could Fool Us

- **Stipulated substrate & law (see [specification.md](specification.md)):** Finite anonymous oriented ring $\mathbb{Z}_L$ ($L \ge 3$), 3 bits/cell $(M_i, R_i, L_i) \in \{0,1\}^3$, exact radius-2 local update (audited across all `512` 9-bit core patterns: `0` exterior mismatches; radius-1 insufficiency confirmed), with chiral head-on bond-swap tie-breaking (`(i, i+1) -> i`) so single-site origins remain reachable on bond-symmetric palindromes.
- **Stipulated broad unmarked initial family:** $\mathcal{I}_0(L) = \{(x_0, x_0, x_0) : x_0 \in \{0,1\}^L \setminus \{0^L\}\}$ (zero pre-labelled origin, zero unique seed, zero sparsity tuning, zero knowledge of $L$; *does* stipulate matched initial probes $R = L = M$, explicitly stress-tested off-manifold in Claim REF-C4).
- **Explicit non-totality:** Finite ring topology $\mathbb{Z}_L$, size $L$, matched initial slice $\mathcal{I}_0(L)$, chiral bond tie-break, and dissipative coalescence law are all external stipulations.

---

## 3. Summary of Dispositions

| Claim ID | Commissioned Claim (Scoped) | Disposition | Key Checked Evidence |
| :--- | :--- | :--- | :--- |
| **REF-C1** | **Reversible Liouville–Poisson Ceiling:** For *any* bijection $\Phi$ on $\Sigma^L$ from uniform unmarked data and *any* fixed nonzero radius-$r$ local reference predicate $P$, the unique-landmark fraction is strictly time-invariant and bounded by $(1-p)^m + mp(1-p)^{m-1} \to 0$ ($m = \lfloor L/(2r+1)\rfloor$). | **`SUPPORTED_IN_SCOPE`** | Exact disjoint-block proof (Theorem REF-1) + exhaustive check over all `255` nonzero radius-1 predicates on $\{0,1\}^L$ ($L=6..13$): exact max unique fraction falls monotonically from `42/64 (65.625%)` at $L=6$ to `968/2048 (47.2656%)` at $L=11$ and `3016/8192 (36.8164%)` at $L=13$. |
| **REF-C2** | **Positive Mechanism (`PGC-Exact`):** On $\mathcal{I}_0(L)$, the 8-state, exact radius-2 dissipative coalescing law guarantees zero wipeouts ($1 \le M(t+1) \le M(t)$), elects a unique localized reference (`span` $\in \{1,2\}$, zero drift) with **exact local photon inter-arrival clock interval $= L$** on `100.00%` of aperiodic states for $L \in \{3,4,5,7,9,11,13\}$ and `97.3877%` at composite odd $L=15$. | **`SUPPORTED_IN_SCOPE`** | Theorems REF-2 & REF-3 + exhaustive check across `49,048` aperiodic states ($L=3..13, 15$): `10,914/10,914 (100.00%)` on $L \in \{3,4,5,7,9,11,13\}$; `31,875/32,730 (97.3877%)` on $L=15$; `83.28%`–`89.90%` on even $L \in \{6,8,10,12\}$; **`47,283/47,283 (100.00%)`** of unique survivors have `0` wipeouts, `0` monotone violations, `0` drift, and **exact local clock interval $= L$**. |
| **REF-C3** | **Universal Aperiodic Completeness:** `PGC-Exact` elects a unique origin on `100%` of aperiodic states in $\mathcal{I}_0(L)$ for all $L \ge 3$. | **`REFUTED_IN_SCOPE`** | Refuted by two distinct checked mechanisms: (1) even-$L$ antipodal phase-locking / accidental symmetrization (`L=6` `'010111'`, `L=8` `'00100101'`, `L=10` `'0010100111'`); (2) **odd-composite $L=3d$ asymmetric 2:1 photon-pressure equilibrium** (`L=15` `'000001001001101'` $\to$ period `20`, markers `{2,7}`, gaps `(5, 10)`, `1` vs `2` photons balancing at $1/10 = 2/20$, rotational period `15`; `795` asymmetric + `60` 3-fold symmetric out of `32,730`). |
| **REF-C4** | **Covering-Symmetry & Off-Manifold Robustness:** `PGC-Exact` exposes global $L$ on exact $k$-sheeted periodic covers ($k \ge 2$) or preserves clock $= L$ and non-freezing across all off-manifold states in $\{0,1\}^{3L}$. | **`REFUTED_IN_SCOPE`** | Exact periodic covers `L=6` $k=2$ (`'100100'`) and `L=12` $k=3$ (`'100010001000'`) expose only quotient clock intervals `3 = L/2` and `4 = L/3`; zero-photon states freeze forever (`M=[1,0,1,0,0,0,0], R=L=0`); and on $L=7$ single marker, while all `16,383/16,383` nonempty off-manifold photon configs unexpectedly self-heal to `span in {1,2}` (`0` drift!), `494/16,383` corrupt the clock interval (`sym-2` witness gives intervals `[1, 6] != [7]`). |

---

## 4. What Changed on Mathematical Tests & Technique Account

1. **Dissipative coalescence beats the Liouville ceiling—at an exact structural price:** Theorem REF-1 shows *why* strictly reversible laws cannot grow a unique fixed-radius reference from uniform unmarked data (`<= 36.8%` at $L=13$, exponentially $\to 0$). Moving to locally dissipative coalescence (`M + M -> M`, absorbing trapped gap photons) immediately breaks the ceiling (`100.00%` on $L=3,4,5,7,9,11,13$; `97.39%` on $L=15$) while preventing wipeout ($M(t) \ge 1$) by construction.
2. **Wave-desynchronization killed our first design (`AWD_v1`) and led to `PGC-Exact`:** Our first local wave-duel CA wiped out (`0111` at $L=4$) because markers died in isolation without meeting. Enforcing the **local coalescence principle** (a marker only vanishes upon physically colliding with another marker) eliminated wipeouts completely (`0/49,048`), and fixing one photon-annihilation bug on `d[i]=0` multi-merges eliminated all marker drift (`0/47,283`) and locked **100.00%** of unique survivors to exact local clock interval $\Delta t = L$.
3. **Adversarial testing of composite odd $L = 15$ exposed a real non-symmetric physical obstruction:** Instead of only seeing trivial antipodal ties on even $L$, exhaustive checking at $L = 15 = 3 \times 5$ uncovered asymmetric **2:1 photon-pressure equilibria** (`gaps (5, 10)`, `1` vs `2` photons, zero rotational symmetry, period `20`), explained by Proposition REF-4 ($L = c \sum n_j$).
4. **Testing our own off-manifold guess reversed an assumption:** I initially expected unbalanced 3-photon states on $L=7$ to drift around the ring (`span = 7`). Running the exhaustive `16,383`-state off-manifold check proved the exact opposite: **`16,383 / 16,383` (`100.00%`) self-heal to `span in {1, 2}` (`0` drift!)** via recoil-sweeping photon OR—while **`494 / 16,383`** still corrupt the exact clock interval $L$ (plus zero-photon freeze), showing cleanly *which* properties depend on $\mathcal{I}_0(L)$ and which are self-healing!
5. **Exact locality audit (lesson from RGD):** Auditing all `512` 9-bit core patterns confirmed exact locality radius **2** (not 1, not 3), with an explicit radius-1 insufficiency witness.

---

## 5. Independent Verification, Integrity & Access Record

- **Access Settings (ACR Core 15.8):** `delivery=TOOL_ASSISTED`, `grounding=SUPPLIED_ONLY`, `execution=EXECUTED`, `observability=BLACK_BOX`, `reasoning_trace=UNKNOWN`.
- **ACR Fidelity Check:** [fidelity_record.json](fidelity_record.json) validated via `python method/TOOLS/acr.py fidelity` $\to$ `CONSISTENT_AS_DECLARED`.
- **Host Python Reference ([ref_verify.py](ref_verify.py)):** Deterministic, zero PRNG, zero external dependencies; wrote [checks_output.json](checks_output.json) (`sha256=63661fe073334341d78d876e6804a0d03708c29803a61794f5eb9077ff05aa35`).
- **Independent Bare-Metal PCP-OS Guest ([ref_guest.c](ref_guest.c), [run_ref_guest.py](run_ref_guest.py)):**
  - Executed under `-IBO`, `-nic none`, `snapshot=on`, zero Python `assert`, using Floyd tortoise-hare cycle detection on packed `u64` states across `44,826` aperiodic states ($L=7,8,9,10,11,13,15$), all `255` radius-1 predicates ($L=6,9,11,13$), all `512` 9-bit core locality patterns, and all `16,383` off-manifold $L=7$ photon states.
  - **`41/41` exact integer metrics matched** Python reference (`0` mismatches); **`7/7` fail-closed negative-control rejections passed**.
  - Receipts saved in [guest_run/verification.json](guest_run/verification.json) and [guest_run/serial.log](guest_run/serial.log):
    - `guest_uuid`: `9d545cde-2323-4665-9a49-9aa920c41d9f`
    - `elf_sha256`: `3bf7af3ca90a3cd84c3065c35916f4fb00cf94ce24626ceb4a5d1ac60c772532`
    - `kernel_sha256`: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
    - `serial_log_sha256`: `3de3cd6f2e8f5718c47fa7f8eeb121c6907f20bb513ab361916d7da2f63cedfa`
    - `termination`: `CONFIRMED (exit_code=1)`; `0` live `qemu-system-x86_64` processes verified post-run.

---

## 6. Candid Closing Assessment

**Positive answer (within explicit scope):** Yes—local anonymous dynamics *can* autonomously grow a localized, persistent, size-exposing internal reference frame (unique origin pinned to $\le 2$ sites + exact local clock interval $= L$) from broad unmarked binary data (`100%` of aperiodic states on $L \in \{3,4,5,7,9,11,13\}$ and `97.39%` at $L=15$) **without** a pre-labelled origin, external clock, or knowledge of $L$—**provided** the dynamics is locally dissipative (coalescing entropy so as to bypass the reversible Liouville ceiling of Theorem REF-1) and initialized on a non-frozen probe-bearing family such as $\mathcal{I}_0(L)$.<br>
**Honest boundary:** This is a constructive physical mechanism, **not** a total ontology. Exact $k$-sheeted periodic covers remain unbreakable (exposing only $L/k$), composite rings admit asymmetric 2:1 photon-pressure resonances (`L=15` `'000001001001101'`) and antipodal locks, and embedding such dissipative reference-growth inside a *fundamentally reversible* micro-law would require an explicit entropy-dump bath or low-entropy initial sector.
