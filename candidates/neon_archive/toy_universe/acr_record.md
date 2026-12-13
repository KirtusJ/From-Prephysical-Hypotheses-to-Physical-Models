# Adversarial Claim Review Record & Final Disposition: TLRU

**Subject:** **TLRU** (*Timeless Locally-Reversible Relational Universe*) — an original **stipulated total-ontology candidate toy universe**, its symmetric two-rim specialization (**TLRU-Janus** in subcritical, critical, and supercritical rim regimes), and two explicit rivals (**TLRU-PH** and **DCA**).<br>
**Ontological Disclaimer:** TLRU is strictly a **stipulated total-ontology candidate toy universe**. No result, proof, or computation in this record establishes an ontology of our physical world. Every failure of totality is reported explicitly below.<br>
**ACR Profile & Modules:** `FULL` (Gates G1–G6 in order) under `acr.core` 1.0, `acr.mathematics` 1.0, and `acr.science` 1.0.<br>
**Adoption & Basis Refresh Record (Core 15.1, 8.2):** Commission passed on by Director Codex reporting the user's go-ahead (recorded as passed on). Session resumed after a CLI quota interruption from the saved `toy_universe/opening.md`; basis refreshed before literature grounding, theorem derivation, and execution.

---

## 1. Executive Disposition Ledger (Core 5.2)

Each commissioned sub-claim from `toy_universe/opening.md` is disposed on its **original scope** without silent narrowing (Core 5.2). Narrower conditional results are stated alongside, never in place of, the original claim.

| Claim / Test | Original Statement (from `opening.md`) | Disposition | Decisive Basis (Inspected / Proved / Executed) | What Would Change It |
| --- | --- | --- | --- | --- |
| **M1 (Structural Closure)** | Radius-2 undirected plaquette axioms (A1–A3) + strictly time- and space-symmetric 2nd-order reversible bulk law (A4) define a well-posed timeless, coordinate-free local constraint system. | **`SUPPORTED_IN_SCOPE`** | Formal specification (`specification.md` §1); exhaustive 32-rule taxonomy (`C1`); exact radius-2 local validator with 5 valid topology witnesses + 2 failing negative controls (`C2`); exact bijectivity of $\Phi$ on all 4,096 states at $L=6$ (`C5`). Verified in Python (`tlru_verify.py -O`) and freestanding C on PCP-OS (`tlru_guest.c`, 130/130 exact integer metrics). | A defect in the plaquette-bijection proof (Theorem 1) or a case where (A4) fails local bijectivity on an admissible slice. |
| **M2 (Symmetric Two-Rim Emergence — `TLRU-Janus`)** | Adding a strictly local, time-symmetric rim constraint suffices to sustain non-trivial interacting histories with same-slice redundancy and asymmetric rim-ward vs. interior-ward record fidelity without an asymmetric law or privileged past rim. | **`CONDITIONAL`** *(Refuted in low-entropy subcritical regime; conditional survival only in supercritical regime $h_{\mathcal{B}} > \tfrac{1}{2} h_{\max}$)* | **Theorem 4 (Exact Orbit-Averaging Identity & Half-Entropy Pinch)** + exact checks `C5`, `C6`: (i) **Subcritical** (`Janus-sub`, $h_{\mathcal{B}} \approx 0.694 < 1$) collapses to dead vacuum ($N=1$) or degenerate short-period orbits (`U_asym = 0`) across `54R`, `22R`, `90R`; (ii) **Critical** (`Janus-0`, $h_{\mathcal{B}} = 1.0$) collapses to knife-edge fine-tuning (`54R` at $L=8, T=10$: $N=5/256$, `TV(S1)=0.9805`, antipodal pre-correlation `0.9710` bits, `U_past=U_fut=0`); (iii) **Supercritical** (`Janus-S`, $h_{\mathcal{B}} \approx 1.694 > 1$) sustains abundant non-palindromic histories (`3,241–4,681` in `54R`, `3,017–3,657` in `22R` across $T=6..20$) with genuine wing-conditioned past-record asymmetry (`54R`: `U_asym = +0.0069..+0.0528` for all $T \in \{6..20\}$; `22R`: `+0.0095..+0.0291` for all $T \in \{8..20\}$) and small adjacent pre-correlation (`<= 0.0014` bits), **ONLY** conditional on: (a) supercritical rim entropy ($h_{\mathcal{B}} > \tfrac{1}{2} h_{\max}$, capping rim entropy deficit $< 50\%$), (b) non-equatorial wing conditioning (Theorem 5), (c) nonlinear mixing dynamics (refuted in linear control `90R`), and (d) external counting measure + topology restriction. | Demonstrating a non-local-rim or unbounded-phase-space construction that achieves low-entropy ($h_{\mathcal{B}} \ll \tfrac{1}{2} h_{\max}$) non-collapsing two-rim histories without orbit trapping, OR demonstrating that `Janus-S` asymmetry vanishes as $L \to \infty$. |
| **M3 (Ontological Totality)** | TLRU / TLRU-Janus achieves strict ontological totality without external scaffolding. | **`REFUTED_IN_SCOPE`** | **Theorem 1** + `C2` + Dependency Audit (`specification.md` §2): Five explicit, checked totality failures: (1) disconnected multiverses $U_1 \sqcup U_2$ satisfy all local axioms; (2) closed timelike loops (tori, twisted tori, Klein bottles) vacuously satisfy all local bulk + rim axioms with zero record arrow; (3) finite size $(L, T)$ is externally unfixed; (4) constraint law $\mathcal{L}$ lives outside $U$; (5) ensemble record metrics require an external counting measure over $\Omega(L, T)$ (and wing conditioning in `Janus`). | None within finite-radius first-order local relational axioms (Theorem 1 is a general obstruction). Would require a fundamentally different non-local or self-encoding law/measure framework. |
| **FT-2 (Unconstrained Bulk Collapse)** | Pure local reversibility without rim constraints (`TLRU-bulk` and `TLRU-torus`) cannot sustain a temporal record arrow. | **`SUPPORTED_IN_SCOPE`** | **Theorem 2** + `C3` (exact exhaustive enumeration at $L=6, T=8$ on `54R`, `22R`, `90R`): Free cylinders exhibit exact $H(S_t)=6$, exact uniform 2-bit block independence (`256` per cell of 16), and exact integer equality `cnt_past == cnt_fut`. Closed tori exhibit nonzero same-slice correlation (`MI_blk2 = 0.5392` in `54R`, `0.0168` in `22R`, `2.0000` in `90R`) yet exact constant $H(S_t)$ and exact integer `cnt_past == cnt_fut` (zero temporal arrow). | Only falsifiable if Theorem 2's proof contains an error. |
| **FT-4 / Rival R1 (`TLRU-PH`)** | Asymmetric single-rim Past-Hypothesis rival (`TLRU-PH`) strictly dominates `TLRU-Janus` on record fidelity, absence of far-rim distortion, and low-entropy solvability across all $T$. | **`SUPPORTED_IN_SCOPE`** | **Theorem 4(2)** ($|\Omega_{\mathrm{PH}}(T)| = M$ unconditionally for every $T$) + `C6` at $L=8, T=10$: `54R PH-sub` achieves `U_past = 0.5725` vs `U_fut = 0.4049` (`U_asym = +0.1675`, Bayes acc `87.23%` vs `76.60%`, `TV = 0`), whereas `Janus-sub` collapses to $N=1$ and supercritical `Janus-S` is capped at `U_past = 0.0421` (`13.6×` lower fidelity, `TV = 0.1534`). Same pattern holds in `22R` (`PH-sub` `U_past = 0.5351`, `U_asym = +0.1992` vs `Janus-S` `U_past = 0.0341`, `U_asym = +0.0155`). Price of `TLRU-PH`: explicitly sacrifices temporal symmetry and totality at the boundary. | A symmetric two-rim finite-phase-space model matching `PH-sub` fidelity without fine-tuning or breaking symmetry. |
| **FT-4 / Rival R2 (`DCA`)** | Locally irreversible dissipative 1st-order rival (`DCA`) fails as a past-record total ontology. | **`SUPPORTED_IN_SCOPE`** | `C6` at $L=8, T=10$ using the exact same spatial $F$: (1) smuggles primitive directed time; (2) produces an **inverted** predictability arrow (`DCA-54`: `U_past = 0.3319` vs `U_fut = 1.0000` at $\Delta t=1$, `U_past = 0.1335` vs `U_fut = 0.4259` at $\Delta t=2$; `DCA-22`: `U_past = 0.0088` vs `U_fut = 0.1840` at $\Delta t=2$) because contraction erases past histories while fixing the future; (3) suffers massive Garden-of-Eden past-less states (`106/256` in `DCA-54`, `89/256` in `DCA-22`, `192/256` in `DCA-90`). | Constructing a dissipative local rule whose finite-block dynamics simultaneously avoids Garden-of-Eden artifacts and achieves `U_past > U_fut` without external preparation runtime. |

---

## 2. Gate-by-Gate Audit Trail (G1–G6)

- **G1 (Grounding):** Initiated in `toy_universe/opening.md` before any rule search or numerical exploration; fixed the review question, sub-claims M1–M3, rivals R1–R2, and pre-committed failure tests FT-1 through FT-4. Primary literature grounded via `search_web` bibliographic/abstract summaries (Gaifman 1982, Page–Wootters 1983, Takesue 1987, Schulman 1997/1999, Wolpert 2008, Barbour–Koslowski–Mercati 2014, Rovelli 2022) — full PDFs not opened; no theorem in this review depends on an uninspected external proof.
- **G2 (Faithful Case):** Formulated TLRU (`toy_universe/specification.md`) cleanly with zero primitive coordinates, zero primitive temporal orientation, and zero primitive observer partition; exhaustively scanned all 32 vacuum-preserving symmetric binary 2nd-order RCAs (`explore_rules.py`) to avoid cherry-picking, selecting canonical nonlinear `54R`, totalistic nonlinear robustness control `22R`, and linear non-interacting control `90R`.
- **G3 (Challenge Map):** Raised and formalized five major structural objections:
  1. Locality/topology leakage (Theorem 1 / FT-1);
  2. Bijective uniformity & torus time-symmetry (Theorem 2 / FT-2);
  3. **Self-discovered algebraic trap (Theorem 3 — Lag-1 Conditional Symmetry):** discovered via computation (`explore_asymmetry.py`) and proved algebraically that $H(E_{t-1}|R_t) \equiv H(E_{t+1}|R_t)$ and $A_-(t,1) \equiv A_+(t,1)$ identically for *every* distribution in any binary 2nd-order RCA, forcing genuine conditional-entropy record tests to $\Delta t \ge 2$;
  4. **Self-discovered quantitative obstruction (Theorem 4 — Two-Rim Half-Entropy Pinch):** proved the exact deterministic orbit-averaging identity $\frac{1}{P}\sum_{t=0}^{P-1}|\mathcal{B}_0 \cap \Phi^{-t}(\mathcal{B}_1)| = \sum_j m_{0,j} m_{1,j}/n_j$, exposing the universal $h_{\mathcal{B}} = \tfrac{1}{2} h_{\max}$ threshold separating exponential extinction/orbit-trapping from supercritical survival;
  5. Wing ambiguity & far-rim retrocausal conspiracy (Theorem 5 + $T$-scaling test).
- **G4 (Examination & Construction):** Tested all three rim regimes (`sub`, `0`, `S`) across `54R`, `22R`, `90R` and both serious rivals (`TLRU-PH`, `DCA`), retaining all adverse findings (including early discovery that `t=2, dt=2` with $S_0 \equiv \mathbf{0}$ measured zero MI against a constant slice, corrected by evaluating strictly interior pairs $t=3, \Delta t=2$ comparing $t-2=1$ vs $t+2=5$, and explicitly separating the three rim regimes instead of silently redefining `Janus-0` into `Janus-S`).
- **G5 (Checking & Judgment):** Executed exhaustive zero-sampling verification in fail-closed Python (`tlru_verify.py` under `-O`, saved in `checks_output.json`) AND executed an independent **additional implementation check** (`acr.science` §6) in freestanding bare-metal x86_64 C (`tlru_guest.c`) inside an isolated offline PCP-OS VM snapshot (`run_tlru_guest.py` under `-IBO`, saved in `guest_run/`), matching `130/130` exact integer metrics with `0` mismatches and `7/7` fail-closed negative-control rejections.
- **G6 (Findings & Release):** Validated Core 15.8 fidelity record (`fidelity_record.json`) via `method/TOOLS/acr.py fidelity` (`CONSISTENT_AS_DECLARED`, zero issues), confirmed zero stray QEMU processes, and compiled this final record with open gaps and attack targets for Director Codex.

---

## 3. Criterion-to-Check Mapping (Core 5.1)

| Check ID | Criterion / Theorem Tested | Python Reference (`tlru_verify.py -O`) | Independent PCP-OS C Guest (`tlru_guest.c`, `-IBO`) | Key Observed Result |
| --- | --- | --- | --- | --- |
| **C1** | Complete 32-rule taxonomy | `C1_rule_census` | `c1_*` (4 keys) | 32 rules = 4 linear (`0R, 90R, 150R, 204R`) + 28 nonlinear; 23 admit non-palindromic `Janus-0` at $L=8, T \le 14$. |
| **C2** | Theorem 1 / FT-1 topology obstructions + negative controls | `C2_topology_witnesses` | `c2_*` (7 keys) | 5/5 valid (`cylinder`, `torus`, `twisted_torus`, `klein_bottle`, `disconnected_union`); 2/2 negative controls rejected (`broken_plaquette`, `bulk_defect`). |
| **C3** | Theorem 2 / FT-2 bulk & torus collapse ($L=6, T=8$) | `C3_bulk_and_torus_L6_T8` | `r{54,22,90}_{bulk_ok,torus_n,torus_sym}` (9 keys) | Bulk: $N=4096$, exact `256`/cell block independence, exact `past == fut`. Torus: $N = 52, 817, 16$, nonzero `MI_blk2` (`0.5392`, `0.0168`, `2.0000`), exact `past == fut`. |
| **C4** | Theorem 3 Lag-1 conditional symmetry ($L=8, T=10$) | `C4_C6_head_to_head_L8_T10` | `c4_thm3_all18_ok` (1 key) | Exact row-wise multiset equality & Bayes equality verified across all 18/18 reversible ensembles. |
| **C5** | Theorem 4 orbit identity ($L=6$, $N=4096$) & $L=6..12$ pinch | `C5_orbit_and_pinch` | `r*_L6_*` (21 keys) + `r*_L12_*` (18 keys) | Exact per-orbit identity verified on all orbits (`54R`: 268 orbits, max 84, `sub` avg `429/140`, `0` avg `15171/1540`; `22R`: 440 orbits, max 36, `sub` avg `14/3`, `0` avg `1651/105`; `90R`: 700 orbits, max 6). At $L=12, T=20$: `Janus-sub` = `0` non-trivial for ALL 3 rules; `Janus-0` = `48` (`54R`), `0` (`22R`), `0` (`90R`). |
| **C6** | FT-3 & FT-4 head-to-head ($L=8, T=10$), Theorem 5 wing duality, `DCA` GoE, `Janus-S` $T$-scaling ($T=6..20$) | `C4_C6_head_to_head_L8_T10` | `r*_*` (69 keys) + `c6_thm5_wing_duality_all3_ok` (1 key) | `54R` `PH-sub` (`U_asym=+0.1675`, Bayes `328/376` vs `288/376`) dominates `Janus-S` (`U_asym=+0.0221`, `TV=190603/1242368`), while `Janus-sub` collapses (`N=1`) and `Janus-0` fine-tunes (`N=5`, `TV=251/256`). `DCA-54` inverts (`U_asym=-0.2923`, GoE=`106/256`). Wing duality exact on 3/3 rules. `Janus-S` retains `U_asym > 0` for all $T \in \{6..20\}$ (`54R`) and $T \in \{8..20\}$ (`22R`); linear `90R` gives `U_asym < 0` at every $T$. |

### Key Head-to-Head Summary Table ($L=8, T=10$, `t=3, dt=2`: past $t=1$ vs. future $t=5$)

| Rule | Ensemble | $N$ | `TV(S1 vs PH)` | `pre1_d1` | `H(E|R)` past | `H(E|R)` fut | `U_past` | `U_fut` | `U_asym` | Bayes Acc (past / fut) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **54R** | `PH-sub` (R1) | 47 | `0.0000` | `0.1565`* | `0.3637` | `0.5792` | `0.5725` | `0.4049` | **`+0.1675`** | `87.23%` / `76.60%` |
| **54R** | `Janus-sub` | 1 | `0.9787` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | `0.0000` | *(collapsed to vacuum)* |
| **54R** | `Janus-0` | 5 | `0.9805` | `0.0200` (`ant=0.9710`) | `0.9710` | `0.9710` | `0.0000` | `0.0000` | `0.0000` | `60.00%` / `60.00%` |
| **54R** | `Janus-S` | 3,965 | `0.1534` | `0.0000` | `0.9561` | `0.9644` | `0.0421` | `0.0200` | **`+0.0221`** | `59.67%` / `59.24%` |
| **54R** | `DCA-54` (R2) | 256 | `0.0000` | `0.0456` | `0.8665` | `0.5629` | `0.1335` | `0.4259` | **`-0.2923`** | `69.14%` / `78.12%` *(GoE: 106/256)* |
| **22R** | `PH-sub` (R1) | 47 | `0.0000` | `0.1565`* | `0.3956` | `0.5443` | `0.5351` | `0.3359` | **`+0.1992`** | `87.23%` / `80.85%` |
| **22R** | `Janus-sub` | 11 | `0.7660` | `0.1512` | `0.2504` | `0.2504` | `0.7037` | `0.7037` | `0.0000` | `90.91%` / `90.91%` *(period-3 trap)* |
| **22R** | `Janus-S` | 3,323 | `0.1521` | `0.0003` | `0.9658` | `0.9668` | `0.0341` | `0.0186` | **`+0.0155`** | `58.62%` / `60.49%` |
| **22R** | `DCA-22` (R2) | 256 | `0.0000` | `0.0286` | `0.9460` | `0.6767` | `0.0088` | `0.1840` | **`-0.1752`** | `62.50%` / `78.52%` *(GoE: 89/256)* |
| **90R** | `Janus-S` (lin) | 2,209 | `0.8164` | `0.1565` | `0.8424` | `0.9251` | `0.0098` | `0.0744` | **`-0.0646`** | `72.34%` / `65.96%` *(integrable echo)* |

*\*Note:* In `PH-sub`, `pre1_d1 = 0.1565` is the stipulated local independent-set constraint on $S_1 \in \mathcal{G}_8$, not retrocausal contamination (`TV(S1 vs PH) = 0.0000`). In `PH-S` and `PH-0`, $S_1$ is unconstrained (`pre1_d1 = 0.0000`, `pre1_ant = 0.0000`), so any nonzero `pre1` in `Janus-0` or `Janus-S` is pure far-rim retrocausal pre-correlation.

---

## 4. Access Manifest, PCP-OS Attestation & Core 15.8 Fidelity

- **Core 15.8 Fidelity (`toy_universe/fidelity_record.json`):**
  - `Delivery`: `TOOL_ASSISTED`
  - `Grounding`: `EXTERNAL_INSPECTED` (for literature web bibliographic/abstract summaries; full primary PDFs not opened) / `SUPPLIED_ONLY` (for internal proofs and checks)
  - `Execution`: `EXECUTED` (for all finite checks `C1`–`C6`) / `REASONED` (for universal proofs of Theorems 1–5 over arbitrary finite $L, T$)
  - `Observability`: `BLACK_BOX`
  - Mechanically checked via `python method/TOOLS/acr.py fidelity toy_universe/fidelity_record.json` $\to$ **`CONSISTENT_AS_DECLARED`** (0 issues).
- **Isolated Offline PCP-OS VM Verification Receipt (`toy_universe/guest_run/verification.json`):**
  - Isolation enforced fail-closed (`-nic none`, `snapshot=on`, `-display none`, `python -IBO`, zero `assert` statements).
  - Measured Kernel SHA-256: `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`
  - Measured Research ELF SHA-256: `22fe7ded97ba30956edb476d21380e4529c522401142313bddd791f24e23ba9c`
  - Serial Log SHA-256: `9e82e31394c3160206aaed4f6c30b7730e4dec28031b61aa4d1220044cc70d01`
  - Cross-check result: **`130/130`** exact integer metrics matched `checks_output.json` (`0` mismatches); **`7/7`** fail-closed negative controls rejected tampered logs; QEMU termination **`CONFIRMED`** (`0` live `qemu-system-x86_64` processes remaining).
- **Reproducibility Commands (run from workspace root):**
  1. `python -O toy_universe/tlru_verify.py`
  2. `..\..\..\.venv\Scripts\python.exe -IBO toy_universe/run_tlru_guest.py`
  3. `python method/TOOLS/acr.py fidelity toy_universe/fidelity_record.json`

---

## 5. Open Gaps & Limitations

1. **Finite-Size Computational Scope:** Exhaustive enumerations cover $L \le 12$ (`C5` pinch scaling), $L = 8, T \le 20$ (`C6` head-to-head and `Janus-S` $T$-scaling), and $L = 6$ full phase-space orbit decompositions ($N = 4096$). Whether `Janus-S`'s weak positive `U_asym ~ +0.022` persists, grows, or decays as $L \to \infty$ is **UNRESOLVED** numerically (though Theorem 4's $50\%$ rim entropy-deficit cap is proved for *all* finite $L$ and *all* alphabet sizes $q$).
2. **Observable Scope:** Record fidelity was tested on a symmetric 3-site single-slice window $R_{t,i}$ vs. single-bit events $E_{t \pm \Delta, i}$. Multi-site spatial block records (width $\ge 5$) or 2-slice local patches $(S_{t-1}, S_t)$ were not exhaustively swept.
3. **Theorem 4 Mixing Hypothesis:** Theorem 4's exact orbit-averaging identity is unconditional, while the exponential-extinction corollary depends on the mixing bound $\max_j (m_{1,j}/n_j) \le c M/N$. Small-ring 1D binary RCAs exhibit significant dihedral/oscillator orbit concentration (`c = 56.9` at $L=6$ in `54R sub`), which explains why occasional resonance durations (like $T=15$) retain a single $L$-shift periodic orbit while generic durations ($T=6, 8, 10, 12, 20$) collapse to zero.
4. **No Proof-Assistant Formalization:** Theorems 1–5 are human-readable first-principles mathematical proofs (`REASONED`), not Lean 4 kernel-verified proofs.
5. **Literature Grounding Depth:** Primary literature citations `[L1]`–`[L7]` were inspected via `search_web` bibliographic/abstract summaries rather than full PDF texts.

---

## 6. Methodological Retrospective: What Helped vs. What Failed

### What Helped Most
- **Pre-committed falsifiers before rule search (`opening.md`):** Prevented post-hoc moving of goalposts when `Janus-0` collapsed and forced an honest `REFUTED_IN_SCOPE` on totality (M3) and `CONDITIONAL` on M2.
- **Exhaustive 32-rule census + linear control (`90R`):** Eliminated cherry-picking concerns and immediately isolated the role of nonlinearity/mixing (`54R`, `22R` suppressed `pre1_d1` to `<= 0.0014` in `Janus-S`, whereas linear `90R` echoed `TV = 0.8164` and `pre1_d1 = 0.1565`).
- **Exact zero-sampling enumeration before theorizing:** Running exact counts immediately uncovered **Theorem 3** (the exact lag-1 conditional symmetry trap we had not anticipated!) and the **Half-Entropy Threshold** (`h_B = h_max / 2`), turning an exploratory run into an exact deterministic theorem (Theorem 4).
- **Same-$F$ rival pairing (`54R` vs `DCA-54`, `22R` vs `DCA-22`):** Holding the spatial rule $F$ identical while changing only 2nd-order reversible XOR to 1st-order irreversible overwrite cleanly exposed `DCA`'s inverted predictability arrow (`U_fut >> U_past`) and Garden-of-Eden pathology.
- **Independent freestanding C check on offline PCP-OS with fail-closed negative controls:** Verified 130 exact integer counts/rationals across two completely independent codebases (`Python` vs bare-metal `x86_64 C`), eliminating single-implementation bugs and `-O` assert-stripping hazards.

### What Failed or Misled Initially
- **Naive lag-$\Delta t = 2$ check at $t = 2$ with $S_0 \equiv \mathbf{0}$:** Initially yielded `I- = 0.0000` purely because $t - 2 = 0$ hit the constant zero rim ($H(S_0) = 0$). Caught on inspection and replaced with strictly interior comparisons ($t = 3, \Delta t = 2$: slice $1$ vs. slice $5$).
- **Raw mutual information $I(R; E)$ alone:** Conflated prior event entropy $H(E)$ with record fidelity; pairing conditional entropy $H(E \mid R)$, Theil's uncertainty coefficient $U(E \mid R) = I/H(E)$, and exact integer Bayes recovery accuracy exposed the true asymmetry cleanly.
- **First guess that zero-rim `Janus-0` would be a smooth low-entropy regime:** Exact computation revealed that fixing only $S_0 = \mathbf{0}$ leaves $S_1$ at maximal entropy ($L$ bits = exact critical boundary $h_{\mathcal{B}} = \tfrac{1}{2} h_{\max}$), causing a weird entropy drop from $t=1$ to $t=2$ in `PH-0` and catastrophic knife-edge collapse (`N = 5`, `TV = 0.9805`) in `Janus-0`. Splitting into `sub`, `0`, and `S` resolved this cleanly.

---

## 7. Independent Attack Targets for Director Codex

When performing independent review, here are the highest-leverage targets to try to break:

1. **Attack Theorem 4's Mixing Escape Hatch (Can a structured non-mixing reversible rule beat the Pinch?):** Try to construct a local, time-symmetric reversible rule (perhaps with conserved particle number / Margolus block rule / larger alphabet $q \ge 3$) where a *subcritical* symmetric rim ($h_{\mathcal{B}} < \tfrac{1}{2} h_{\max}$) avoids BOTH exponential extinction AND trivial periodic collapse — e.g., via integrable solitons that cleanly reflect or scatter across both rims while still writing genuine internal records!
2. **Attack the 3-Site Single-Slice Observable (`C6`):** Does `Janus-S`'s weak wing-0 record advantage (`U_asym = +0.0221` in `54R`, `+0.0155` in `22R`) strengthen dramatically or vanish if you use a **larger/redundant multi-site record observable** (e.g., two disjoint 2-site spatial memories correlating with an earlier localized collision), OR if you scale to **$L = 10, 12$** (sampling or transfer-matrix exact check)?
3. **Attack `Rival DCA` with a Biased/Attractor-Conditioned or Noisy-Bulk Variant:** We tested deterministic first-order `DCA` with uniform $S_0$, where forward determinism guarantees `U_fut = 1.0` at $\Delta t = 1$. What if `DCA` is compared only on its **attractor** (eliminating Garden-of-Eden states — though at the cost of smuggling external preparation time $t \to \infty$!) or tested at **large lags** $\Delta t \ge 4$ where spatial light-cones exceed the 3-site window $R_t$?
4. **Attack `tlru_guest.c` & `run_tlru_guest.py` Independence / Edge Cases:** Audit `tlru_guest.c` for any subtle signed 64-bit overflow risk if someone scales $L$ beyond 12, check whether `run_tlru_guest.py` properly handles `supervise.py` line 49's `assert` under `-IBO` (it compensates via exact measured ELF SHA-256 readback, not via `supervise.py`'s assert), and verify `C2`'s `verify_local_axioms` on non-trivial edge cases (e.g. $L = 3$ triangles or twisted Möbius-like edge gluings).
5. **Attack the Totality Refutation (M3):** Can any *non-local* or *self-referential* modification (such as encoding the transition table $F$ inside a dedicated sub-pattern of $U$, or replacing finite-radius axioms with a minimal-complexity variational principle over all finite graphs) close any of the 5 totality seams without smuggling a meta-level selection principle?
