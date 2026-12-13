# Specification & Theorems: History Selection & Measure Underdetermination in TLRU (`toy_universe/selection/`)

**Subject:** Selection of sampling measures over admissible finite histories in **TLRU (`54R`)** (*Timeless Locally-Reversible Relational Universe*), a **stipulated total-ontology candidate toy universe**.<br>
**Ontological Disclaimer:** TLRU is strictly a *stipulated total-ontology candidate toy universe*. Results here characterize this stipulated finite relational model and do not establish an ontology of our physical world.<br>
**Review Question:** Can a sampling measure over admissible TLRU histories be justified from TLRU's unlabeled primitives, symmetries, and projective consistency alone, or are statistical/typicality observables (such as the Wing-0 record arrow in `Janus-S`) provably underdetermined — leaving only a measure-free support-invariant core?

---

## 1. Stipulated Premises vs. Candidate Selection Principles

### Stipulated Premises (From TLRU Primitives)
1. Admissible histories on $C_L \times P_T$ form a finite nonempty set $\Omega(L, T)$ governed by `54R`, considered up to the primitive symmetry group $G$ ($G = D_L \times \mathbb{Z}_2$ on time-symmetric sectors `TLRU-bulk` and `Janus-S`; $G = D_L$ on single-rim `PH-sub`).
2. **Primitive-Respecting Measure Simplex $\mathcal{M}_{\mathrm{sym}}(\Omega)$:** A probability measure $\mu$ on $\Omega(L, T)$ respects TLRU's primitives iff:
   - *(Full support)* $\mu(U) > 0$ for every admissible $U \in \Omega(L, T)$ (no admissible history is silently erased);
   - *(Symmetry invariance)* $\mu(g \cdot U) = \mu(U)$ for every $g \in G$ and $U \in \Omega(L, T)$.

### Competing Selection Candidates & Constructive Move
- **Baseline ($\mu_{\mathrm{lab}}$, Labeled Microstate Uniformity):** $\mu_{\mathrm{lab}}(U) = 1 / |\Omega|$ (weights each isomorphism class $[U]$ proportionally to its orbit size $|G| / |\mathrm{Aut}_G(U)|$).
- **Strongest Rival ($\mu_{\mathrm{iso}}$, Unlabeled Isomorphism-Class Uniformity):** Assigns equal weight $1 / |\Omega / G|$ to each distinct unlabeled graph $[U] \in \Omega / G$ (equivalently $\mu_{\mathrm{iso}}(U) = 1 / (|\Omega / G| \cdot |[U]|)$). Directly motivated by TLRU's unlabeled ontology (Leibnizian identity of indiscernibles).
- **Constructive Move 1 — Axiom P (Projective Sub-Cylinder Consistency):** On an unconstrained bulk family $\{\Omega_{\mathrm{bulk}}(L, T)\}_{T \ge 2}$, a family of measures $\{\mu_T\}$ is *projectively consistent* iff marginalizing $\mu_{T+1}$ onto either length-$T$ sub-cylinder (dropping slice $0$ or slice $T$) recovers $\mu_T$ identically.
- **Constructive Move 2 — Measure-Free Support-Invariant Core:** Restrict ontological predictions to observables $Q(\mu)$ whose value is **identical across every $\mu \in \mathcal{M}_{\mathrm{sym}}(\Omega)$** (i.e. $\inf_{\mu > 0} Q(\mu) = \sup_{\mu > 0} Q(\mu)$).

---

## 2. Exact Theorems (What Follows from the Primitives)

### Theorem SEL-1 (Simplex Dimension & Projective Characterization)
1. **Underdetermination Dimension:** Let $K = |\Omega(L, T) / G|$ be the number of distinct unlabeled symmetry classes. Then $\mathcal{M}_{\mathrm{sym}}(\Omega)$ is the open $(K - 1)$-dimensional probability simplex over $\Omega / G$. Whenever $K \ge 2$, symmetry + full support never uniquely determine $\mu$.
2. **Projective Characterization (Axiom P on `TLRU-bulk`):** A family $\{\mu_T\}_{T \ge 2}$ on $\Omega_{\mathrm{bulk}}(L, T)$ satisfies Axiom P and $D_L \times \mathbb{Z}_2$ invariance **if and only if** the marginal on $(S_0, S_1)$ is a $\Phi$-invariant, $D_L \times \mathbb{Z}_2$-invariant probability measure on $\mathcal{X} = \{0, 1\}^{2L}$. Consequently:
   - The set of strictly positive, symmetry-invariant, **projectively consistent** measures is the open $(K_{\mathrm{orb}} - 1)$-dimensional simplex over the $K_{\mathrm{orb}}$ distinct $D_L \times \mathbb{Z}_2$-invariant dynamical orbit families of $\Phi$ on $\mathcal{X}$.
   - **Axiom P Refutes $\mu_{\mathrm{iso}}$:** Because $|\mathrm{Aut}_{D_L \times \mathbb{Z}_2}(U)|$ depends on whether $U$ is palindromic at length $T$ (which changes between $T$ and $T+1$), $\mu_{\mathrm{iso}}$ generally **violates Axiom P** and breaks spatial product-independence on `TLRU-bulk` ($I_{\mu_{\mathrm{iso}}}(S_t^A; S_t^B) > 0$).
   - **Axiom P Still Fails Uniqueness:** Whenever $K_{\mathrm{orb}} \ge 2$ (e.g., $K_{\mathrm{orb}} = 47$ for `54R` at $L=6$), Axiom P + symmetry still leaves a $(K_{\mathrm{orb}} - 1)$-dimensional simplex underdetermined; uniquely forcing $\mu_{\mathrm{lab}}$ requires an **external** principle (such as labeled maximum entropy).

*Proof.* (1) Any $G$-invariant measure is constant on each $G$-orbit $[U] \in \Omega / G$; assigning arbitrary strictly positive weights $w_{[U]} > 0$ summing to $1$ and dividing uniformly within each orbit gives a bijection with the open $(K-1)$-simplex. (2) Under bijective $\Phi$, dropping slice $T$ preserves $(S_0, S_1)$ while dropping slice $0$ applies $\Phi$ to $(S_0, S_1)$; equality of both marginals with $\mu_T$ is equivalent to $\Phi_* \mu_2 = \mu_2$, i.e., constancy on each $\Phi$-orbit. Combined with $D_L \times \mathbb{Z}_2$ invariance, $\mu_2$ must be constant on each $D_L \times \mathbb{Z}_2$-orbit of $\Phi$-orbits, forming an open $(K_{\mathrm{orb}} - 1)$-simplex. $\square$

### Theorem SEL-2 (Measure-Free Support Invariance vs. Sign-Reversal Non-Identification)
Let $f(U) \in \mathbb{R}$ be any per-history observable (or ratio of nonnegative per-history counts $A(U), B(U)$ with $A(U) + B(U) > 0$ on at least one class).
1. **Measure-Free Exactness:** If $B(U) = 0$ on every $U \in \Omega$ (or $A(U) = B(U)$ on every $U \in \Omega$), then $\frac{\mathbb{E}_\mu[A]}{\mathbb{E}_\mu[A+B]}$ equals $1$ (resp. $1/2$) identically for **every** strictly positive measure $\mu$ on $\Omega$.
   - *Application:* In `54R PH-sub`, `Acc(M_0) = 1.0000` at $T \le 21$ and `Acc(M_0) = 0.5000` over one full global period $P_{\mathrm{all}}$ are **strictly measure-invariant**.
2. **Non-Identification by Sign-Reversal Witness:** If two strictly positive symmetry-invariant measures $\mu_1, \mu_2 \in \mathcal{M}_{\mathrm{sym}}(\Omega)$ yield opposite signs for a target statistical observable (such as Wing-0 record asymmetry $U_{\mathrm{asym}}$ or Bayes accuracy contrast $A_{\mathrm{past}} - A_{\mathrm{fut}}$ in `Janus-S`), then the sign of that observable is **`NOT_IDENTIFIED_IN_SCOPE`** under TLRU's primitives and symmetries alone.

---

## 3. Pre-Committed Discriminating Checks (`SEL-1` through `SEL-3`)

1. **`SEL-1` (`TLRU-bulk`, `54R` at $L=6$, $T=6, 7$):** Verify exact unlabeled class counts (`237` vs `240`), exact rational projective failure `TV(marg_6(mu_iso_7), mu_iso_6) = 39/395`, nonzero spurious spatial MI under $\mu_{\mathrm{iso}}$ vs `0` under $\mu_{\mathrm{lab}}$, and exact `47` projective $D_6 \times \mathbb{Z}_2$ orbit families (`dim = 46`).
2. **`SEL-2` (`Janus-S`, `54R` at $L=8, T=10$):** Verify `176` unlabeled $D_8 \times \mathbb{Z}_2$ classes, exact Bayes accuracy sign flip between $\mu_{\mathrm{lab}}$ (`past > fut`) and $\mu_{\mathrm{iso}}$ (`fut > past`), count of `74/176` negative-$U_{\mathrm{asym}}$ classes, and an explicit strictly positive $\mu_{\mathrm{adv}} \in \mathcal{M}_{\mathrm{sym}}$ reversing `U_asym` from `+0.0221` to `-0.7855`!
3. **`SEL-3` (Measure-Free Core vs. Measure Sensitivity on `PH-sub`, `54R` at $L=8$):** Verify exact measure-invariance of `Acc(M_0) = 1.0000` at `T = 20, 21` and `Acc(M_0) = 0.5000` over $P_{\mathrm{all}} = 3360$ across ALL `7` $D_8$ classes, contrasted with explicit measure sensitivity at `T = 30` (where strictly positive $D_8$-invariant measures span `(0.50, 1.00)` between the `s=5` and `s=1` classes!).
