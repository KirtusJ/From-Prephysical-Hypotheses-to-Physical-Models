# Compact ACR Record & Disposition: History Selection & Measure Underdetermination in TLRU (`toy_universe/selection/`)

**Subject:** Selection of sampling measures over admissible finite histories in **TLRU (`54R`)** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe**.<br>
**Ontological Disclaimer:** TLRU is strictly a *stipulated total-ontology candidate toy universe*. Results here characterize this stipulated finite relational model and do not establish an ontology of our physical world.<br>
**ACR Profile & Modules:** `FOCUSED` (G1, G5, G6 + explicit G2/G3 theorems and G4 rival/witness checks) under `acr.core` 1.0, `acr.mathematics` 1.0, `acr.science` 1.0. Commissioned directly by Director Codex; all prior files outside `toy_universe/selection/` preserved untouched.

---

## 1. Stipulated Premises vs. What Follows vs. What Remains Open

### Stipulated Premises
1. Admissible finite histories on $C_L \times P_T$ form a finite nonempty set $\Omega(L, T)$ under `54R`, modulo TLRU's primitive symmetry group $G$ ($D_L \times \mathbb{Z}_2$ on `TLRU-bulk` and `Janus-S`; $D_L$ on `PH-sub`).
2. A primitive-respecting sampling measure $\mu \in \mathcal{M}_{\mathrm{sym}}(\Omega)$ has full support ($\mu(U) > 0$ on every admissible $U$) and exact $G$-invariance ($\mu(g \cdot U) = \mu(U)$).
3. Constructive structural principle tested: **Axiom P (Projective Sub-Cylinder Consistency)** — marginalizing $\mu_{T+1}$ onto either length-$T$ sub-cylinder recovers $\mu_T$.
4. Strongest rival tested: **$\mu_{\mathrm{iso}}$ (Unlabeled Isomorphism-Class Uniformity)** — equal weight $1 / |\Omega / G|$ per distinct unlabeled relational graph $[U] \in \Omega / G$.

### What Follows (Dispositions — Core 5.2)

| Claim / Test | Original Statement (`selection/specification.md`) | Disposition | Decisive Basis (Proved & Executed in Python + PCP-OS C) |
| --- | --- | --- | --- |
| **Measure Justification from Primitives + Axiom P** | TLRU's unlabeled primitives, symmetries, and projective consistency (Axiom P) uniquely justify a sampling measure over admissible histories. | **`REFUTED_IN_SCOPE`** | **Theorem SEL-1 + `SEL-1` (`54R`, $L=6$):** (a) Unlabeled uniformity **$\mu_{\mathrm{iso}}$ fails Axiom P** (`D6xZ2` classes split from `237` at $T=6$ to `240` at $T=7$, yielding exact rational `TV(marg_6(mu_iso_7), mu_iso_6) = 39 / 395 ≈ 0.098734`, differing on all `4,096 / 4,096` histories) and invents spurious bulk spatial correlation (`MI_blk2 = 0.009033`, `p00 = 263 / 3792 != 1/16`, vs exact `0` under $\mu_{\mathrm{lab}}$); (b) Even imposing **both** $D_6 \times \mathbb{Z}_2$ invariance AND exact Axiom P leaves **`47` distinct projective $\Phi$-orbit families** (out of `268` $\Phi$-orbits) — an open **`46`-dimensional simplex** of admissible measures. Selecting $\mu_{\mathrm{lab}}$ requires an external principle (e.g., labeled maximum entropy). |
| **Identification of the Wing-0 Record Arrow in `Janus-S`** | The sign of Wing-0 record asymmetry (`U_asym` and Bayes accuracy contrast) in `Janus-S` (`54R`, $L=8, T=10$) is identified by TLRU's primitives and symmetries alone. | **`NOT_IDENTIFIED_IN_SCOPE`** | **Theorem SEL-2 + `SEL-2` (`54R Janus-S`, `3,965` labeled = `176` `D8xZ2` classes, simplex dim `175`):** (a) **Natural sign flip between $\mu_{\mathrm{lab}}$ and $\mu_{\mathrm{iso}}$:** under $\mu_{\mathrm{lab}}$, `U_asym = +0.022126` and `Bayes_past = 18928/31720 (0.59672) > Bayes_fut = 18792/31720 (0.59243)`; under $\mu_{\mathrm{iso}}$, `U_asym` drops >3× to `+0.007226` and **Bayes accuracy reverses sign** (`Bayes_past = 1651/2816 (0.58629) < Bayes_fut = 1684/2816 (0.59801)`); (b) **`74 / 176`** symmetry classes have strictly negative `U_asym < 0`, and an explicit strictly positive $D_8 \times \mathbb{Z}_2$-invariant measure $\mu_{\mathrm{adv}} \in \mathcal{M}_{\mathrm{sym}}$ (`99/100` on strongest negative class + `1/100` uniform $\mu_{\mathrm{lab}}$) reverses `U_asym` to **`-0.785464`**! |
| **Measure-Free Support-Invariant Core** | Per-history universal invariants hold identically across *every* strictly positive measure $\mu > 0$, requiring zero selection axiom. | **`SUPPORTED_IN_SCOPE`** | **Theorem SEL-2(1) + `SEL-3` (`54R PH-sub`, $L=8$, `46` labeled = `7` `D8` classes):** (a) At `T = 20` (and `T = 21`), `M_0` achieves **`Acc = 1.000000`** identically under *every* strictly positive measure (`0` false calls on all `7/7` classes; `2` firing classes); (b) Over one full period $P_{\mathrm{all}} = 3360$, `Acc(M_0) = 0.500000` identically under *every* strictly positive measure (`near == far` on all `7/7` classes); (c) By contrast, at `T = 30`, strictly positive $D_8$-invariant measures already span **`[0.500360, 0.998563]`** (`1390/2778` to `1390/1392`), confirming that post-recurrence accuracy is measure-dependent rather than support-determined. |

### Precise Residual Gap (What Is Still Open)
- **Irreducible Measure Boundary:** TLRU's local unlabeled primitives + symmetry + projective consistency **cannot** justify any probabilistic or typicality claim (such as why `Janus-S` has a positive Wing-0 arrow or why an internal observer sees `M_0` at `66.7%` rather than `50.1%` at `T = 30`). Any such claim requires an **explicitly external measure postulate** (e.g., labeled maximum entropy / Liouville uniformity $\mu_{\mathrm{lab}}$, or an observer self-sampling rule across internal vertices — which still leaves the choice between $\mu_{\mathrm{lab}}$ microstate counting and $\mu_{\mathrm{iso}}$ unlabeled counting unresolved in finite domains).
- **Constructive Escape Hatch Left Open:** Whether a **thermodynamic / large-$L$ ergodic limit** (e.g., a mixing rule where almost all phase space collapses onto a single giant $D_L \times \mathbb{Z}_2$ orbit as $L \to \infty$, driving $K_{\mathrm{orb}}$'s non-ergodic weight fraction to zero — though finite periodic orbits like the vacuum and Perrin period-4 oscillators always remain!) or a **purely measure-free ontological program** (restricting physical law claims strictly to universal support invariants and causal-cone interactions) is preferable remains an architectural design choice outside TLRU's current primitives.

---

## 2. Independent Replay & Verification Receipt

- **Core 15.8 Fidelity (`toy_universe/selection/fidelity_record.json`):** `Delivery = TOOL_ASSISTED`, `Grounding = SUPPLIED_ONLY`, `Execution = EXECUTED`, `Observability = BLACK_BOX`; validated via `python method/TOOLS/acr.py fidelity toy_universe/selection/fidelity_record.json` $\to$ **`CONSISTENT_AS_DECLARED`** (`0` issues).
- **Independent Freestanding C Check on Isolated Offline PCP-OS VM (`toy_universe/selection/guest_run/verification.json`):**
  - Enforced fail-closed (`-nic none`, `snapshot=on`, `-display none`, `python -IBO`, zero `assert` statements; 100% exact integer/rational arithmetic in freestanding C).
  - Measured Kernel SHA-256: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
  - Measured Research ELF SHA-256: `146cd26234c93f94b3822a437dc7f4d4f51dea9bde70376d61555f38f0c23cb0`
  - Serial Log SHA-256: `76fbcf0caff6a9dff55051d0d3e50415e83ff6150a35c02981f74ece23896587`
  - Result: **`28 / 28`** exact integer/rational metrics matched `checks_output.json` (`0` mismatches); **`7 / 7`** fail-closed negative controls rejected; QEMU termination **`CONFIRMED`** (`0` live QEMU processes).
- **Exact Replay Commands (from workspace root):**
  1. `python -O toy_universe/selection/selection_verify.py`
  2. `..\..\..\.venv\Scripts\python.exe -IBO toy_universe/selection/run_selection_guest.py`
  3. `python method/TOOLS/acr.py fidelity toy_universe/selection/fidelity_record.json`

---

## 3. What Worked

- **Testing the unlabeled-ontology rival $\mu_{\mathrm{iso}}$ directly against Projective Consistency (Axiom P):** Instead of arguing philosophically about "unlabeled vs. labeled counting," testing whether $\mu_{\mathrm{iso}}(T=7)$ marginalizes to $\mu_{\mathrm{iso}}(T=6)$ immediately gave a crisp exact rational failure (`TV = 39/395`) and exposed spurious bulk spatial correlation (`MI_blk2 = 0.009033`), while simultaneously proving Axiom P still leaves a `46`-dimensional projective orbit simplex!
- **Computing exact rational Bayes ratios under $\mu_{\mathrm{iso}}$ vs. $\mu_{\mathrm{lab}}$:** Without even needing an adversarial weighting, simply switching from labeled microstates to unlabeled isomorphism classes already flipped the sign of Bayes record accuracy in `Janus-S` (`0.5967 > 0.5924` $\to$ `0.5863 < 0.5980`), turning measure-dependence from an abstract caveat into a concrete sign-reversal witness (`NOT_IDENTIFIED_IN_SCOPE`).
- **Explicitly separating support invariants from measure-sensitive statistics (`SEL-3`):** Contrasting `T = 20` (`[1.0, 1.0]`) and `P = 3360` (`[0.5, 0.5]`) against `T = 30` (`[0.5004, 0.9986]`) drew a razor-sharp line between what TLRU's primitives genuinely determine and what requires an external measure postulate.
