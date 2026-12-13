# Bounded Constructive ACR Record & Disposition: Rim-Blind Interior Orientation Reader (`toy_universe/interior/`)

**Subject:** Intrinsic, rim-blind local orientation readers inside **TLRU** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe** (canonical rule **`54R`**).<br>
**Ontological Disclaimer:** TLRU is strictly a *stipulated total-ontology candidate toy universe*. Results here establish exact properties of this stipulated discrete model and do not establish an ontology of our physical world.<br>
**ACR Profile & Modules:** `FOCUSED` (G1, G5, G6 + explicit G2/G3 theorems and G4 rival checks) under `acr.core` 1.0, `acr.mathematics` 1.0, `acr.science` 1.0. Commissioned directly by Director Codex; prior files outside `toy_universe/interior/` left untouched.

---

## 1. Dispositions Against the Declared Two-Tier Success Contract (Core 5.2)

| Contract / Claim | Original Statement (`interior/specification.md`) | Disposition | Decisive Basis (Proved & Executed in Python + PCP-OS C) |
| --- | --- | --- | --- |
| **Tier 1 (Depth-Unbounded Reliability)** | A fixed finite-radius equivariant rim-blind reader maintains $\mathrm{Cov} > 0$ and $\mathrm{Acc} \ge 0.90$ (or $1.00$) across all cylinder depths $T \ge 2h + 3$ at fixed finite width $L$. | **`REFUTED_IN_SCOPE`** | **Theorems I-1 & I-2 (Exact Obstruction):** For *any* vacuum-preserving symmetric 2nd-order RCA $F$, *any* time-conjugate rim distribution $\tau_* \mu_0 = \Phi^{-1}_* \mu_0$ (`PH-sub`, `PH-0`, `PH-S`), and *any* finite radius $(h, w)$, the period-averaged measure $\bar{\mu}$ is both $\Phi$- and $\tau$-invariant, forcing exact `50.0%` accuracy over every complete period $P_{\mathrm{all}}$ and $|\mathrm{Acc} - \tfrac{1}{2}| = O(P_{\mathrm{all}}/T) \to 0$. Verified to exact integer equality on `54R PH-sub` at $L=8$ over one full period $P_{\mathrm{all}} = 3360$: `M_0 = 5,520 / 5,520`, `Codex = 71,968 / 71,968` (`IC4`). Every blank-rim orbit ($1,009/1,009$ checked across $L \in \{8, 10, 12, 13\}$) obeys exact palindrome periodicity $X_{P(a)-t} = X_t$ (`IC2`). |
| **Tier 2 (Bounded Pre-Recurrence Exactness — `M_0`)** | Fixed $3\times 3$ equivariant rim-blind reader `M_0 = (101 / 001 / 111)` (up to $S$-reflection) achieves `100.0%` accuracy and $\mathrm{Cov} \ge 0.01$ across all eligible rim-blind Wing-0 sites, all admissible sparse starts $a \in \mathcal{G}_L \setminus \{\mathbf{0}\}$, and all six widths $L \in \{8, 10, 12, 13, 14, 15\}$ within a bounded pre-recurrence depth $T \le T_{\max}$. | **`CONDITIONAL`** | Verified across all `3,214` sparse starts at $L \in \{8, 10, 12, 13, 14, 15\}$ (including held-out $L = 14, 15$): at $T \in \{12, 16, 20\}$ (Wing-0 layers $t \in [2, 9]$), `M_0` scores **`3,730 / 3,730` (`100.0%`, `0` errors)** with `Cov = 1.0%–2.2%` (`IC3`), abstaining identically (`0` fires) on all period-4 Perrin maximal-independent-set oscillators where Codex's `(111 / 010 / 000)` fails at `t = 5` (`IC1`). **Strictly conditional on three boundaries:** (1) pre-recurrence depth **$T \le 20$** — sharp breakdown at **`t = 10`** across *every* width $L \in \{8..15\}$ via glide-reflection palindrome witness (`L=8, s=5`, $P=28$, $X_{14-t} = \mathrm{shift}_4(X_t)$, flipping `M_0` from `2/0` at `t=4` to `0/2` at `t=10`, dropping `T=30` accuracy to `66.7%–83.3%`); (2) **blank+sparse rim** (`PH-sub`) — on non-blank `PH-S` / `Janus-S` at $L=8$, `M_0` collapses to `47.65%–50.82%` (`A4`); (3) **orientable cylinder** — on Codex's active `54R` Möbius strip (`n=13, D=58`), `M_0` balances `8 / 8` across the single rim (`A3`). |
| **Rivals R1 & R2 (Equivariance & Null Controls)** | `M_0` inverts `100%` under time-reversed `PH-sub` (R1) and gives exact `50.0%` on unconstrained equilibrium `TLRU-bulk` (R2). | **`SUPPORTED_IN_SCOPE`** | Exhaustive 512-patch equivariance check passed (`IC1`). **R1** (reversed `PH-sub`, $L \in \{8,10,12,13\}, T=20$): **`0 / 1,040`** toward rim 0 (`100.0%` inversion to far rim). **R2** (`TLRU-bulk`, $L=6$, all 4,096 cylinders): **`1,536 / 1,536`** (exact `50.0%`) (`IC5`). |

---

## 2. Summary of Key Quantitative Evidence (`IC1`–`IC5`)

| Width $L$ | Sparse Seeds $|\mathcal{G}_L|-1$ | Perrin $P=4$ Seeds | `M_0` at $T=20$ ($t=2..9$) | `M_0` First Far Layer | `M_0` at $T=30$ ($t=2..14$) | Codex `111/010/000` at $T=20$ ($t=2..9$) |
| ---: | ---: | ---: | :---: | :---: | :---: | :---: |
| **8** | 46 | 10 | `32 / 32` (`100.0%`, cov `1.1%`) | **`t = 10`** | `32 / 48` (`66.7%`) | `184 / 320` (`57.5%`, cov `10.9%`) |
| **10** | 122 | 17 | `100 / 100` (`100.0%`, cov `1.0%`) | **`t = 10`** | `120 / 160` (`75.0%`) | `590 / 1000` (`59.0%`, cov `10.2%`) |
| **12** | 321 | 29 | `336 / 336` (`100.0%`, cov `1.1%`) | **`t = 10`** | `360 / 432` (`83.3%`) | `1848 / 3072` (`60.2%`, cov `10.0%`) |
| **13** | 520 | 39 | `572 / 572` (`100.0%`, cov `1.1%`) | **`t = 10`** | `624 / 832` (`75.0%`) | `3237 / 5382` (`60.1%`, cov `10.0%`) |
| **14** *(held-out)* | 842 | — | `980 / 980` (`100.0%`, cov `1.0%`) | **`t = 10`** | `1092 / 1484` (`73.6%`) | `5642 / 9352` (`60.3%`, cov `9.9%`) |
| **15** *(held-out)* | 1,363 | — | `1710 / 1710` (`100.0%`, cov `1.0%`) | **`t = 10`** | `1860 / 2370` (`78.5%`) | `9780 / 16230` (`60.3%`, cov `9.9%`) |

- **Full-Period Exact Obstruction (`L = 8, P_all = 3360`, `IC4`):** `M_0`: `5,520 / 5,520` (`50.0000%`); `Codex`: `71,968 / 71,968` (`50.0000%`).
- **Non-Blank Rim Control (`L = 8`, `A4`):** `PH-S` $T=16$: `3,472 / 6,832` (`50.82%`); `PH-S` $T=20$: `4,464 / 8,896` (`50.18%`); `Janus-S` $T=16$: `1,136 / 2,384` (`47.65%`); `Janus-S` $T=20$: `1,408 / 2,784` (`50.57%`).
- **Active `54R` Möbius Strip (`n = 13, D = 58`, `A3`):** `M_0`: `8` calls toward `j=0`, `8` calls toward `j=58` (exact `1:1` across the single non-orientable rim).

---

## 3. Verification Receipt, Fidelity & Replay

- **Core 15.8 Fidelity (`toy_universe/interior/fidelity_record.json`):** `Delivery = TOOL_ASSISTED`, `Grounding = SUPPLIED_ONLY`, `Execution = EXECUTED`, `Observability = BLACK_BOX`; validated via `python method/TOOLS/acr.py fidelity toy_universe/interior/fidelity_record.json` $\to$ **`CONSISTENT_AS_DECLARED`** (0 issues).
- **Independent Freestanding C Check on Isolated Offline PCP-OS VM (`toy_universe/interior/guest_run/verification.json`):**
  - Enforced fail-closed (`-nic none`, `snapshot=on`, `-display none`, `python -IBO`, zero `assert` statements).
  - Measured Kernel SHA-256: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
  - Measured Research ELF SHA-256: `63b21c5ac1475833551eef5d9e3e7a068571ab9146beff9000ec539c89e38231`
  - Serial Log SHA-256: `a05143e0d2a493e9749f0804f0fa2e3b71fe9381721f1b3eb0a15b5b32ed072a`
  - Result: **`76 / 76`** exact integer metrics matched `checks_output.json` (`0` mismatches); **`7 / 7`** fail-closed negative controls rejected; QEMU termination **`CONFIRMED`** (`0` live QEMU processes).
- **Exact Replay Commands (from workspace root):**
  1. `python -O toy_universe/interior/interior_verify.py`
  2. `..\..\..\.venv\Scripts\python.exe -IBO toy_universe/interior/run_interior_guest.py`
  3. `python method/TOOLS/acr.py fidelity toy_universe/interior/fidelity_record.json`

---

## 4. What Changed My Mind

1. **Before running the checks, I expected non-blank rims (`PH-S`) to evade the palindrome obstruction** because individual `PH-S` orbits are not automatically palindromes ($X_{-1} \neq X_1$). Deriving the $\tau_* \bar{\mu} = \bar{\mu}$ invariance of the period-averaged measure (Theorem I-1) changed my mind completely: **every** time-conjugate rim family ($\tau(\mathcal{B}_0) = \Phi^{-1}(\mathcal{B}_0)$, including `PH-S`) suffers the exact same asymptotic `50.0%` collapse as $T \to \infty$ at fixed $L$.
2. **I initially expected `100%`-exact rim-blind orientation to be impossible even at shallow depths** once rim edge-counting was dropped (seeing Codex's `111/010/000` fall to `65%` at $T=12$). Inspecting the Perrin maximal-independent-set period-4 orbits revealed *why* Codex's motif failed at `t = 5`, and showed that `M_0 = (101 / 001 / 111)` cleanly filters out every period-4 oscillator to achieve `3,730 / 3,730` (`100.0%`) across all 6 widths $L \in \{8..15\}$ up to $T = 20$.
3. **I initially guessed the `t = 10` breakdown came from an unshifted period-14 orbit ($14 - 4 = 10$).** Inspecting `L=8, s=5` directly changed my mind: its actual unshifted period is **$P = 28$**, and the `t = 10` reversal is caused by a **half-period spacetime glide reflection** ($X_{14 - t} = \mathrm{shift}_4(X_t)$), proving that spatial-shift symmetries cut the safe pre-recurrence window in half even before unshifted Poincaré recurrence occurs.
4. **Finally, Adverse Control A4 showed how fragile `M_0` is outside `PH-sub`:** dropping the blank-rim condition (`PH-S` / `Janus-S`) collapses `M_0` immediately to `~50%`, underscoring that exact rim-blind orientation in finite TLRU is strictly a **pre-recurrence, blank-rim transient phenomenon**, not a universal bulk arrow.
