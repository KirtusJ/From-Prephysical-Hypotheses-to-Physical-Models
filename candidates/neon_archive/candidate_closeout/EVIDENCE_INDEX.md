# Traceable Evidence Index & Counterexample Catalog (`candidate_closeout/`)

**Scope:** Complete portable relative index of all primary records, host verification scripts, past isolated offline PCP-OS guest receipts, fresh closeout QA checks, figure sources, and decisive counterexamples across **TLRU (`54R`)**, **RGD ($\mathcal{R}_{\ge 8}$)**, and **`PGC-Exact` (`reference67/`)**.<br>
**Preservation Guarantee:** All prior directories (`../toy_universe/`, `../after_tlru/`, `../reference67/`) were audited read-only and remain completely unmodified.<br>
**Hash Convention:** All file SHA-256 digests below are **exact on-disk byte digests** verified by [`./verify_closeout_evidence.py`](./verify_closeout_evidence.py) $\to$ [`./audit_output.json`](./audit_output.json). Note per ACR QA 3.2: a matching content hash establishes byte identity only, not mathematical correctness.

---

## 1. Past Executed PCP-OS Guest Receipts (6 Independent Runs, 346 Metrics, 42/42 Negative Controls)

*Distinction of test freshness:* All six bare-metal PCP-OS guest executions below are **archived past runs** executed during their respective ACR passes (`-IBO`, `-nic none`, `snapshot=on`, zero Python `assert`, measured kernel `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`). No redundant VM replays were run during closeout; instead, [`./verify_closeout_evidence.py`](./verify_closeout_evidence.py) freshly audited every saved `verification.json` against its corresponding `serial.log` and `checks_output.json`.

| Pass | Construction | Primary Records (Relative Links) | Guest UUID | Measured ELF SHA-256 (prefix) | Serial Log SHA-256 (prefix) | C Metrics / Neg. Controls | Termination & Fidelity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. TLRU Main** | TLRU (`54R`) | [spec](../toy_universe/specification.md) · [record](../toy_universe/acr_record.md) · [JSON](../toy_universe/checks_output.json) · [C](../toy_universe/tlru_guest.c) · [receipt](../toy_universe/guest_run/verification.json) · [serial](../toy_universe/guest_run/serial.log) | `7df92b7c-3efd-44e5-abe4-ebe106c716f6` | `22fe7ded97ba3095` | `9e82e31394c31602` | `130/130` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |
| **2. TLRU Interior** | TLRU (`54R`) | [spec](../toy_universe/interior/specification.md) · [record](../toy_universe/interior/acr_record.md) · [JSON](../toy_universe/interior/checks_output.json) · [C](../toy_universe/interior/interior_guest.c) · [receipt](../toy_universe/interior/guest_run/verification.json) · [serial](../toy_universe/interior/guest_run/serial.log) | `d72a9f8a-0c62-4394-8d32-b2b6b4e68434` | `63b21c5ac1475833` | `a05143e0d2a493e9` | `76/76` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |
| **3. TLRU Storage** | TLRU (`54R`) | [spec](../toy_universe/storage/specification.md) · [record](../toy_universe/storage/acr_record.md) · [JSON](../toy_universe/storage/checks_output.json) · [C](../toy_universe/storage/storage_guest.c) · [receipt](../toy_universe/storage/guest_run/verification.json) · [serial](../toy_universe/storage/guest_run/serial.log) | `419a14ba-df9f-496f-ad7e-249962b63e62` | `b1326dbd1cbad2d6` | `656e30bc78a0dd20` | `19/19` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |
| **4. TLRU Selection** | TLRU (`54R`) | [spec](../toy_universe/selection/specification.md) · [record](../toy_universe/selection/acr_record.md) · [JSON](../toy_universe/selection/checks_output.json) · [C](../toy_universe/selection/selection_guest.c) · [receipt](../toy_universe/selection/guest_run/verification.json) · [serial](../toy_universe/selection/guest_run/serial.log) | `052359bb-9b93-434a-87da-4fd0c0379235` | `146cd26234c93f94` | `76fbcf0caff6a9df` | `28/28` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |
| **5. RGD Post-TLRU** | RGD ($\mathcal{R}_{\ge 8}$) | [spec](../after_tlru/specification.md) · [record](../after_tlru/acr_record.md) · [JSON](../after_tlru/checks_output.json) · [C](../after_tlru/rgd_guest.c) · [receipt](../after_tlru/guest_run/verification.json) · [serial](../after_tlru/guest_run/serial.log) | `7f3624db-8a58-43c2-9d46-92e9a954fa5e` | `078daf09cbf0609e` | `bee5fb649190b45e` | `52/52` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |
| **6. PGC Reference** | `PGC-Exact` | [spec](../reference67/specification.md) · [record](../reference67/acr_record.md) · [JSON](../reference67/checks_output.json) · [C](../reference67/ref_guest.c) · [receipt](../reference67/guest_run/verification.json) · [serial](../reference67/guest_run/serial.log) | `9d545cde-2323-4665-9a49-9aa920c41d9f` | `3bf7af3ca90a3cd8` | `3de3cd6f2e8f5718` | `41/41` · `7/7` | `CONFIRMED` · `CONSISTENT_AS_DECLARED` |

*(Full 64-character SHA-256 digests for every `checks_output.json`, `verification.json`, `serial.log`, `fidelity_record.json`, and ELF binary are recorded in [`./audit_output.json`](./audit_output.json).)*

---

## 2. Archived Corrigenda & Methods-Exchange Checks (Host-Executed)

| Corrigendum | Construction | Files (Relative Links) | On-Disk JSON SHA-256 | What It Settled |
| :--- | :--- | :--- | :--- | :--- |
| **TLRU Response** | TLRU (`54R`) | [response.md](../toy_universe/response.md) · [script](../toy_universe/response_check.py) · [JSON](../toy_universe/response_checks.json) | `77b73ee7dd595538e15db9126681d616129956f29cf1cf61aff51889665f46a0` | Verified P50 Möbius counterexamples, exact occupancy variance & vacuum $c\ge N/M$, prime-`90R` $1-1/p$ zero-return durations, and external-classifier vs. intrinsic-reader separation. |
| **Interior Clarification** | TLRU (`54R`) | [clarification.md](../toy_universe/interior/clarification.md) · [script](../toy_universe/interior/clarification_check.py) · [JSON](../toy_universe/interior/clarification_checks.json) | `02bf48bbdfb438db4af95111af9534fa918a5f8d971909bd09156a60448fbd05` | Corrected Theorem I-2 finite bound to $T \ge 2(P+h)+2$, refined $M_0$ exact cutoff to $T \le 21$, verified omitted $L=9$ & $L=11$, and audited complete $3\times 3$ class exhaustion by layer `13`. |
| **Storage Postscript** | TLRU (`54R`) | [clarification.md](../toy_universe/storage/clarification.md) | *(prose corrigendum)* | Corrected `M_1` aligned wall occupancy (`3` sites, `2` suffice), `storage_verify.py` L112 stale comment (`64` samples, not `256`), and separated Neon's finite examples from Codex's relayed Lean two-stream theorem. |

---

## 3. Fresh Closeout Checks & Reproducible Figure Sources (`candidate_closeout/`)

| Artifact | Kind | Path | Purpose & Source |
| :--- | :--- | :--- | :--- |
| **Entry Card** | Documentation | [`./README.md`](./README.md) | Portable navigation guide and replay instructions. |
| **Archival Manuscript** | Definitive Report | [`./MANUSCRIPT.md`](./MANUSCRIPT.md) | Self-contained closeout presentation of TLRU, RGD, and `PGC-Exact` with steelmanning, attacks, scope clarifications, and errata ledger. |
| **Closeout ACR & QA Record** | ACR Stage/QA | [`./CLOSEOUT_ACR_RECORD.md`](./CLOSEOUT_ACR_RECORD.md) | Truthful G1–G6 closeout self-review applying `acr.core`, `acr.mathematics`, `acr.science`, and `acr.quality_assurance` 1.0. |
| **Closeout Fidelity Record** | ACR Machine Check | [`./fidelity_record.json`](./fidelity_record.json) | Validated via `python ../method/TOOLS/acr.py fidelity ./fidelity_record.json` $\to$ `CONSISTENT_AS_DECLARED`. |
| **Closeout Audit & Figure Script** | Fresh Executable Check | [`./verify_closeout_evidence.py`](./verify_closeout_evidence.py) | Executed under `python -O`; audits all 6 archived passes + 2 corrigenda + closeout fidelity + recomputed `reference67` totals, exact fraction identity, and portable relative Markdown links (`104/104` QA checks) and renders all 3 SVG figures deterministically. |
| **Closeout Audit Output** | Fresh Evidence JSON | [`./audit_output.json`](./audit_output.json) | Cryptographic manifest of all archived and generated files. |
| **Figure 1 (Lineage)** | Vector SVG | [`./figures/fig1_lineage_separation.svg`](./figures/fig1_lineage_separation.svg) | Visual separation of TLRU (`54R`), RGD ($\mathcal{R}_{\ge 8}$), and `PGC-Exact`; generated by `verify_closeout_evidence.py`. |
| **Figure 2 (REF-1 vs. PGC)** | Vector SVG | [`./figures/fig2_ref1_vs_pgc.svg`](./figures/fig2_ref1_vs_pgc.svg) | Quantitative plot directly from `../reference67/checks_output.json`; generated by `verify_closeout_evidence.py`. |
| **Figure 3 (Spacetime Traces)** | Vector SVG | [`./figures/fig3_pgc_spacetime.svg`](./figures/fig3_pgc_spacetime.svg) | Exact spacetime diagrams computed directly by `step_pgc_exact` in `verify_closeout_evidence.py` ($L=11$ growth, $L=15$ 2:1 lock, $L=7$ off-manifold clock error). |

---

## 4. Important Counterexamples Catalog (Decisive Witnesses)

| Counterexample | Target Claim Defeated / Scoped | Exact Witness Specification | Verified Location |
| :--- | :--- | :--- | :--- |
| **CE-1: P50 Möbius Strip** | TLRU Theorem 1(2) cylinder-only classification | `(n=5, D=6)` blank (`35` verts, `1` rim len `10`) and active `54R` `(n=13, D=58)` (`X0=0, X1={0,4}`, `324` active events, `1` rim len `26`) | [../toy_universe/response_checks.json](../toy_universe/response_checks.json) |
| **CE-2: Prime-Width `90R`** | TLRU Theorem 4(3) mean-to-typical leap | Linear `90R` at primes $p\in\{5,7,11,13\}$: sparse returns strictly at $p \mid D$; exponential mean alongside $1 - 1/p \to 1$ zero-return fraction | [../toy_universe/response_checks.json](../toy_universe/response_checks.json) |
| **CE-3: $P=4, T=9..11$ Window** | TLRU Theorem I-2 loose $T > 2P$ bound | `L=8` alternating seed `s=85`, $P=4, h=1$: `(111/010/000)` gives `100%` at $T=9,10,11$; balance restored at $T=12=2(P+h)+2$ | [../toy_universe/interior/clarification_checks.json](../toy_universe/interior/clarification_checks.json) |
| **CE-4: $\mu_{\mathrm{iso}}$ Bayes Sign Flip** | TLRU Wing-0 arrow identification in `Janus-S` | `54R` $L=8, T=10$ (`3,965` labeled, `176` $D_8\times\mathbb{Z}_2$ classes): $\mu_{\mathrm{iso}}$ yields past `1651/2816 (58.63%) <` fut `421/704 (59.80%)`, flipping $\mu_{\mathrm{lab}}$ (`182/305 > 2349/3965`) | [../toy_universe/selection/checks_output.json](../toy_universe/selection/checks_output.json) |
| **CE-5: `2N=12` Isolated Partial-Frozen Gem** | RGD naive isolation firewall check (resolved by coupling) | `G_adv` (`12` verts, period `2`, `4` frozen verts `{0,2,10,11}` in isolation; immediately shattered in Substep 1 upon coupling to an active 8-cycle) | [../after_tlru/checks_output.json](../after_tlru/checks_output.json) |
| **CE-6: $G_{16}^{(9)}$ vs. $G_{16}^{(10)}$ Tower** | RGD wall-free local-film topology identification | Period-`16` $\mathbb{Z}$-voltage cover of `16`-vertex gem: `144` verts ($g:1\leftrightarrow 10$, `(0,1,1)`) vs. `160` verts ($g:1\leftrightarrow 11$, `(0,0,0)`), identical tracked spacetime films ($r=1..4$, Codex extended to $r=16$) | [../after_tlru/checks_output.json](../after_tlru/checks_output.json) |
| **CE-7: `L=15` 2:1 Photon-Pressure Lock** | `PGC-Exact` universal aperiodic completeness (REF-C3) | `'000001001001101'` ($L=15$): locks at $t=11$ into period `20` on `{2,7}` (unequal gaps `5` and `10`, `1` vs. `2` photons, zero rotational symmetry) | [../reference67/checks_output.json](../reference67/checks_output.json) |
| **CE-8: `L=10` Accidental Exact Symmetrization** | `PGC-Exact` universal aperiodic completeness (REF-C3) | `'0010100111'` ($L=10$, aperiodic): collapses at $t=2$ onto exact 2-fold symmetric period-`5` antipodal orbit `{1, 6}` | [../reference67/checks_output.json](../reference67/checks_output.json) |
| **CE-9: `L=6` & `L=12` Periodic Covers** | `PGC-Exact` global size exposure on covers (REF-C4) | `'100100'` ($k=2 \implies \Delta t = 3 = L/2$) and `'100010001000'` ($k=3 \implies \Delta t = 4 = L/3$) | [../reference67/checks_output.json](../reference67/checks_output.json) |
| **CE-10: `L=7` Off-Manifold Sym-2 Clock Error** | `PGC-Exact` off-manifold clock robustness (REF-C4) | `M=[1,0..0], R=[1,1,0..0], L=[1,0..0,1]` ($L=7$): stays stationary (`span=1`) yet ticks at alternating intervals `[1, 6]` instead of `[7]` (`494/16,383` clock-corrupted) | [../reference67/checks_output.json](../reference67/checks_output.json) |
