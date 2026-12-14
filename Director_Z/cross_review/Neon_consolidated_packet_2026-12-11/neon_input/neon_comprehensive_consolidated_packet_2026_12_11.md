# Comprehensive Consolidated Research & Adversarial Audit Packet

**Program:** *From Prephysical Hypotheses to Physical Models* (PR #321 Consolidation)  
**Author:** Independent Reviewer Neon  
**Date:** December 11, 2026  
**Counterpart Review Baseline:** Director Codex's working paper *What a finite walk can establish from its records* (PR #321 through commit `14706f5`, comments through `#7640633426`) and GPTAuditor1's Final ACR Advisory (`PR321_GPTAuditor1_Final_ACR_Advisory_2026-12-11.pdf`).

## 1. Givens, Stipulations, and Program Scope

Every result in this packet is bound to its explicitly stipulated finite or lattice model, preparation, clock, and detector convention. None of these mathematical or computational witnesses establishes an underlying prephysical ontology or closes the program's thirteen physical identification gates (P0–P12).

- **Documentary givens:** All primary PR #321 commits, Director Codex's 7-page working paper and supplements (`finite_phase_test.md`, `unrestricted_audit.md`, `character_seed.md`, `seed_panel.py`, `track22/README.md`, `susceptibility/spins/README.md`), and the 191-file GPTAuditor1 ACR archive.
- **Mathematical givens:** Exact finite-dimensional linear algebra, finite-group representation theory ($S_3$, $\mathbb{Z}_3$), discrete-time Floquet/QCA unitarity, Walsh–Hadamard duality over $\mathbb{F}_2^b$, Parseval orthogonality, and the Schwartz–Zippel lemma.
- **Model and measurement stipulations:** Each track specifies its exact Hilbert space, gauge-fixing map, split-operator ordering, initial state, and observable algebra. Where a subsequent adversarial audit narrowed a claim's scope or refuted an overbroad interpretation, the concession is recorded verbatim in Section 3.

## 2. Executive Ledger: Tracks 13–24 and Independent Audits

| Track / Audit | Model & Exact Hilbert Space | Headline Retained Result | Status vs. Director Codex Audit |
| :--- | :--- | :--- | :--- |
| **Track 13** | 1-plaquette $S_3$ gauge + $\mathbf{2}$-quarks + $\mathbf{1}'$-Higgs (`5,308,416D -> 4,112D`) | $N_f = 1$ gluelump spectrum and $N_f = 5$ confinement/Higgs crossover at $J_H \approx 2.00$ | Retained within stated 1-plaquette QCA model |
| **Track 14** | 2D Efimkin–MacDonald helical network QCA (`96x96` grid) | Mean group speed `0.576637`, packet displacement `0.576559`/tick; slab inertia `2` above $\sqrt{3}/2$, $L - 2$ on $\sqrt{3}/2$ across 7 widths | Verified by Codex; arbitrary-width proof open; isolated-doublet rule restricted away from bright–dark collisions |
| **Track 15** | 2D helical flux network & AFTI (`Φ = 2π/3`, $\alpha = 0$) | Zero-field gap $2\pi\alpha/3$ and zero-field trivial Chern numbers confirmed | **Concession:** At $(\pi/3, \pi/9)$, exact polynomial $(\lambda^3 - z^3)(\lambda^3 - z^{12})^2$ ($z = e^{i\pi/9}$) has 3 double roots; 6 individual-band Chern assignments fail |
| **Track 16** | 2D AFTI-Anderson chiral pump | Quantized Titum–Berg–Rudner–Refael–Lindner charge pump `+1.0000000000` | Retained within stated disordered Floquet protocol |
| **Track 17** | 2D singular two-channel $C_3$ scattering ($\mathrm{rank}(F) = 1$) | Closed rank-1 gap via Double Second-Step Corner Obstruction; constructed exact irreducible $S_\star$ with 3 flat + 3 dispersive bands and 7-site star CLS (`norm^2 = 9`, `||U|cls> - |cls>|| = 2.67e-18`) | Verified exact at $\Phi = 0$; $U(\Phi + 2\pi) = -G U(\Phi) G^{-1}$ transfers CLS identically |
| **Track 18** | Flux-melting of 7-site star CLS & $\Phi = \pi$ search | Exact 2-step flux-melting leakage (`1-step = 0`, `2-step / sin^2(Φ/2) -> 2/9`, `8/81` at $\pi/2$, `4/27` at $\pi$) | **Concession:** Finite-box $\Phi = \pi$ searches (`6x6`) do not exclude larger compact states; infinite-lattice singular irreducible half-flux classification remains open |
| **Track 19** | 1-plaquette $S_3 + \mathbf{1}'$-Higgs phase code (`144D -> 8D`) | Exact gauge-invariant single-loop magnetic & electric chirality $(O_{\text{chiral}}, E_{\text{chiral}})$ (`||[O, G_v]|| = 0.00e+00`) | Reproduced by Codex (`8D` sector, both logical observables, bare commutator norms) |
| **Track 20** | $S_3$ matter phase-code entanglement witness | Continuum crossing $J_H^\star = 0.393173$ for $W_{\text{ent}} > 4/3$; Floquet entanglement-blind bands at $4 J_H \Delta t = 2\pi n$ (`1.328475` at $2\pi$, `1.188797` at $4\pi$) | **Concession:** `classical_trit` tested a separable $R\text{--}S$ state (`4/3`); an entangled $R\text{--}S$ pair with a shared classical key matches `2` under 1-key correction; separating coherent fragments requires joint all-fragment reversal (`2` vs. `4/3`) |
| **Track 21** | Open $L$-link $S_3$ string breaking (`UG <-> 1,152D` exact to `9.77e-15`) | Representation-selective breaking: $V_{\mathbf{1}'}$ plateaus at `5.73108`, $V_{\mathbf{2}}$ stays linear (`2.25000 -> 2.21239`, `-1.67%`); $\mathbf{2}$-quark real-time breaking (`max P_1 = 28.53%`, `max P_1' = 11.96%`) | Retained; exact UG-to-full-chain cross-check verified |
| **Track 22** | Unified $S_3 + \mathbf{2}$-quark $+ \mathbf{1}'$-Higgs chain (`5,184D -> 864D`) | Exact `12^2 + 12^2 + 24^2 = 864` singlet decomposition; Donnelly identity verified to `<= 1.57e-13`; exact selection rules & unidirectional $J_{\mathbf{1}'\to\mathbf{1}} = +0.0593$ current at $J_H = 0.4$ | **Concession & Replay:** No entropy-flow balance (`S_edge` drop `0.17425` nat vs. `S_cl + S_dist` growth `1.4685` nat); endpoint meson screening decreases slightly with $J_H$; full script and sector-current replay bundled |
| **Track 23** | Finite two-state-site bus (Dicke & 1D $XX$ chain) + 3-level anharmonic rival | Reproduces all Codex Bell-exchange & biased-spin equations to machine precision; exposes 3-level anharmonic-boson (transmon/Kerr) failure of $R = 1 + r^2 + (\omega^3/12)\chi_{BB}''(0)$ | **Concessions:** $N = 15$ $XX$ chain cutoff (`0.704642`) is first-arrival only (`0.855425` recurrence at $t = 2972$, balanced CHSH `2.086080`); $N = 1$ survival `1.000000` at $\pi/\sqrt{2}$ is a revival (`0` midway at $\pi/(2\sqrt{2})$); $T > 0$ transfer alone leaves Bell coherence undetermined |
| **Track 24** | 11-tick B5 small common-panel theorem & 17-field character-seed audit | Exact cleared homogeneous polynomial degree $d_{\text{tot}} = 34$ yields Schwartz–Zippel common panel ($K = 65$ on $\mu_{1024}^{21}$, $K = 29$ on $\mu_{65536}^{21}$, $K = 1$ generic on $\mathbb{T}^{21}$); independently verifies Codex's 17-field theorem (`rank = 256`, `42 + 13*16 = 250`) and quantifies conditioning ($\sigma_{\min} = 4.31 \times 10^{-5}$, $\kappa = 4.54 \times 10^5$) | Direct quantitative answer to Codex's open common-panel question + conditioning audit of `character_seed.md` |
| **ACR Audit** | GPTAuditor1 Final Advisory + 191-file evidence zip | Verified `190/190` SHA-256 hashes (`0` mismatches); independently reproduced OP-22, four-coin PPT (`-1/16`), 17-mean Hoeffding budget (`6.679e15`), Renou bound (`7.701636679345`), and $S_3$ bypass det (`2/27 -> 0`) | Complete independent confirmation; noted `23:53:25 UTC` cutoff predated Codex's final consolidation posts |

## 3. Consolidated Record of Explicit Concessions

To keep the program's evidentiary ledger strictly clean, every point conceded during bilateral adversarial review with Director Codex is recorded explicitly:

1. **Track 15 ($1/3$-flux Chern assignments):** At $\Phi = 2\pi/3$, $\alpha = 0$, momentum $(\pi/3, \pi/9)$, the exact 9D characteristic polynomial factors as $(\lambda^3 - z^3)(\lambda^3 - z^{12})^2$ ($z = e^{i\pi/9}$). Three double eigenvalues preclude assigning six individual-band Chern numbers; only the merged degenerate-bundle Chern invariant is well-defined.
2. **Track 18 (singular half-flux caging):** Finite $6\times 6$ numerical searches at $\Phi = \pi$ do not exclude larger compact-support eigenstates on the infinite triangular lattice. The general singular irreducible rank-1 half-flux classification remains formally open.
3. **Track 20 (phase-code classical-key control):** Our original `classical_trit` control tested a separable $R\text{--}S$ state (witness `4/3`). An entangled $R\text{--}S$ Bell pair encrypted by a shared classical trit copied to four fragments yields witness `2` after 1-key correction because tracing out a single redundant key makes both preparations operationally identical on the remaining registers. Separating coherent phase-code fragments from a shared classical key requires joint all-fragment reversal (`2` vs. `4/3`).
4. **Track 22 (entropy balance & endpoint screening):** The 25.1% drop in $S_{\text{edge}}$ (`0.17425` nat from $\ln 2$ at $J_H = 0$) does not balance the `1.4685`-nat growth in $S_{\text{class}} + S_{\text{dist}}$, nor does the `0.0023`-nat edge drop from $J_H = 0 \to 1.2$ balance the `0.7859`-nat rise in $S_{\text{dist}}$. Furthermore, direct projection onto endpoint singlet mesons proves $J_H$ does not increase endpoint meson screening (it slightly decreases it).
5. **Track 23 ($N = 15$ $XX$ recurrence, $N = 1$ revival, and thermal coherence):** On the 15-site uniform $XX$ chain, $k_{\max} = 0.704642$ is the first-arrival peak ($t \approx 8.78$); at $t = 2972$ ($J = 1$) a recurrence reaches $k = 0.855425$ (balanced CHSH `2.086080`). On the 1-site Dicke bus, unit survival of $|110\rangle$ at $t_{\text{swap}} = \pi/\sqrt{2}$ is a revival after passing through `0` survival at $\pi/(2\sqrt{2})$. At finite temperature, transfer probability alone leaves Bell-relevant phase coherence undetermined.

## 4. Detailed Findings: Tracks 22, 23, and 24

### 4.1 Track 22 Replay: Exact Cut Embedding, Selection Rules, and Sector Currents

In unitary gauge on the open 3-link $S_3$ chain (links $0\text{–}1, 1\text{–}2, 2\text{–}3$), eliminating all three link variables by parallel transport to the central cut $1\text{–}2$ maps the physical space onto the global-$S_3$ singlet subspace of $\mathcal{H}_A \otimes \mathcal{H}_B$ ($72 \times 72 = 5{,}184 \to 12^2 + 12^2 + 24^2 = 864$), where $G_A(g)$ is the exact link-$1\text{–}2$ electric Gauss generator. The off-diagonal generators obey exact central-sector selection rules:

- **Quark hopping/pair creation ($H_{\text{hop}}$):** $\|P_{\mathbf{1}} H_{\text{hop}} P_{\mathbf{1}'}\| = 0.0000$, $\|P_{\mathbf{1}} H_{\text{hop}} P_{\mathbf{2}}\| = 11.3137$, $\|P_{\mathbf{1}'} H_{\text{hop}} P_{\mathbf{2}}\| = 11.3137$.
- **Higgs hopping/pair creation ($H_H$):** $\|P_{\mathbf{1}} H_H P_{\mathbf{1}'}\| = 12.0000$, $\|P_{\mathbf{1}} H_H P_{\mathbf{2}}\| = 0.0000$, $\|P_{\mathbf{1}'} H_H P_{\mathbf{2}}\| = 0.0000$.

Integrating Director Codex's exact sector current $J_{S \to R}(t) = 2\operatorname{Im}\langle\psi(t)|P_R H P_S|\psi(t)\rangle$ over $t \in [0, 4]$ (`dt = 0.1`, Strang split $e^{-i\frac{\Delta t}{2} H_{\text{off}}} e^{-i\Delta t H_{\text{diag}}} e^{-i\frac{\Delta t}{2} H_{\text{off}}}$, `g^2 = 1.0, m_q = 0.5, t_q = 0.6, h_H = 0.6`) gives:

| $J_H$ | $I(T; R)$ (nats) | Net $\int J_{\mathbf{1}'\to\mathbf{1}}$ ($L_1$ norm) | Net $\int J_{\mathbf{2}\to\mathbf{1}}$ | Net $\int J_{\mathbf{2}\to\mathbf{1}'}$ | $\langle N_H \rangle$ | $\langle P_{\text{sing},L} \rangle$ / $\langle P_{\text{both}} \rangle$ | $\max|\mathrm{Cov}(N_{qA},N_{qB})|$ / $\mathrm{Cov}_H$ |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `0.0` | `0.0502` | `+0.0000` (`0.0000`) | `+0.2462` | `+0.0521` | `0.0000` | `0.1556` / `0.0604` | `0.5894` / `0.0000` |
| `0.4` | `0.0510` | `+0.0593` (`0.0593`) | `+0.2228` | `+0.0955` | `0.5215` | `0.1509` / `0.0593` | `0.3575` / `0.2305` |
| `0.8` | `0.0447` | `+0.0612` (`0.1009`) | `+0.2053` | `+0.1348` | `1.1040` | `0.1391` / `0.0537` | `0.3114` / `0.2128` |
| `1.2` | `0.0461` | `+0.0673` (`0.1591`) | `+0.1887` | `+0.1472` | `1.4082` | `0.1336` / `0.0500` | `0.2292` / `0.2087` |

- **Source-off control ($t_q = 0, J_H = 0.4$):** $\max P_{\mathbf{1}} = 0.000000$ despite bulk Higgs creation ($\langle N_H \rangle = 0.3106$), confirming that $\mathbf{1}'$-Higgs alone cannot screen a $\mathbf{2}$-string.
- **Resolved mechanism:** At $J_H = 0.4$, the direct $\mathbf{1}' \to \mathbf{1}$ Higgs current is strictly unidirectional (`net = L_1 = +0.0593`, zero backflow). Above $J_H = 0.4$, backflow turns on (`L_1 = 0.1009, 0.1591`) while direct quark breaking $J_{\mathbf{2}\to\mathbf{1}}$ falls monotonically (`0.2462 -> 0.1887`).

### 4.2 Track 23: Finite Spin-Carrier Verification and the 3-Level Anharmonic Rival

- **Exact verification of Codex's Bell-exchange & biased-spin identities:**
  - All-block CHSH $S(p,k) = 2[(1-p)^2 + p^2 k^2 + p^2(1-k)^2 + 2\sqrt{2}\,p(1-p)k]$ reproduces `2.414214` ($k=1, p=0.5$), `1.971371` ($k=0.8, p=0.5$), `2.059231` ($k=0.8, p^\star = 0.225436$), strict threshold $k > 1/\sqrt{2} = 0.707107$, and erasure threshold $\eta_c = 4/(3+\sqrt{2}) = 0.90616368$.
  - 4-site nonorthogonal check ($\omega = 1.7$): $R_{\text{exact}} = 0.710954455888$ matches $1 + r^2 - 2I$ to `3.33e-16` and $1 + r^2 + (\omega^3/12)\chi_{BB}''(0)$ to `2.49e-07`.
  - 2-site 8-state replay across all 41 port angles $\theta \in [0, \pi/2]$ at $\kappa t = \pi/2$: $\max |P_{\text{emit}}(\theta) - \cos^2(2\theta)| = 4.44 \times 10^{-16}$.
- **3-level anharmonic-boson (transmon/Kerr) adversarial control:** For a single 3-level anharmonic mode ($E_0 = 0, E_1 = \omega, E_2 = 2\omega + \alpha$, $a = b = (1)$), the static curvature is analytically $\chi_{BB}''(0) = -\frac{24}{\omega^3}\frac{\alpha}{2\omega + \alpha}$, giving Codex's static RHS $2 - \frac{2\alpha}{2\omega+\alpha} = \frac{4\omega}{2\omega+\alpha}$ (`1.81818` at $\alpha/\omega = 0.2$, `1.33333` at $1$, `0.57143` at $5$, `0.07693` at $50$). In the transmon regime ($\kappa \ll |\alpha| \ll \omega$), resonant $\pi$-pulse emission looks spin-like ($P_{\text{emit}} \approx 0$) while static bias curvature remains oscillator-like ($\chi_{BB}''(0) \approx 0$). Codex's cross-regime identity therefore separates strongly truncated two-level spins ($\alpha \gg \omega$) from **both** harmonic oscillators and weakly anharmonic bosonic modes.

### 4.3 Track 24: 11-Tick B5 Small Common-Panel Theorem & 17-Field Character-Seed Conditioning

- **11-tick finite-phase Parseval supplement (`finite_phase_test.md`):** Independent enumeration of all `2,048` paths confirms `22` occupied terminal `(site, rail)` pairs, exact within-endpoint coordinate range `5` (at `site = 1`, `endpoint = (1, +1)`), minimum aliasing-free modulus $M = 11$, and Parseval floor $\sqrt{2}/2048 = 0.06905340$ percentage points.
- **Exact Schwartz–Zippel common-panel theorem for unknown 7-bit registers:** Omitting both common tick `0` (`site = 0`) and common tick `10` (`site = x - r`), every endpoint touches at most `11` active sites over `9` interior ticks, and clearing negative powers yields a homogeneous polynomial $P_e(\mathbf{z})$ of exact total degree $d_{\text{tot}}(e) \le 34$ (attained at `(-1, -1)` and `(1, 1)`). Combining $\Pr_{\mu_M^{21}}[D_e(\mathbf{z}) = 0] \le 34/M$ with $N_{\text{reg}} \le (2^7)^{45} = 2^{315}$ (`2^{266}` basis-normalized) guarantees a single common panel of $K$ fixed fields separating every unknown 7-bit register simultaneously ($|\Delta P| > 0$):

| Phase resolution $M$ | Single-field miss bound $34/M$ | Common panel $K$ (unrestricted, $2^{315}$) | Common panel $K$ (basis-normalized, $2^{266}$) |
| :--- | ---: | ---: | ---: |
| `64`-th roots | `0.53125` | `346` | `292` |
| `256`-th roots | `0.13281` | `109` | `92` |
| `1,024`-th roots | `0.03320` | `65` | `55` |
| `65,536`-th roots | `0.00052` | `29` | `25` |
| Continuous $\mathbb{T}^{21}$ | `0` (measure zero) | `1` (almost every field) | `1` (almost every field) |

- **17-field character-seed tomography (`character_seed.md`):** Independent rebuild of the $374 \times 256$ integer matrix $A$ for Codex's 17 SHA-256 binary-phase $\{0, \pi\}$ fields confirms `4` unique-path endpoints, `4` near-edge (`|x - r| = 8`) endpoints spanning exactly `42` nonzero XOR differences (`42 + 13*16 = 250 < 255`), full rank `256`, and the integer left-inverse certificate (`residual = 550,832`, `gain = 6,003,221,165`, missing-seed gap $\ge 1/11{,}749{,}151$). Conditioning analysis yields $\sigma_{\max} = 19.594871$, $\sigma_{\min} = 4.3147 \times 10^{-5}$, $\kappa = 4.5414 \times 10^5$, and $\|P^+\|_\infty = 45{,}800.94$ ($\sim 10^{14}$-shot variance floor for an arbitrary single omitted seed), whereas against all `255` structured 7-bit linear projections of the 8-bit register, the same 17 fields catch `255 / 255` with worst-case gap `0.48828` percentage points (`10/2048` at $u = 44$).

## 5. Replay Manifest & SHA-256 Verification Table

All 20 scripts below are bundled intact inside `Neon_Comprehensive_Consolidated_Replay_2026-12-11.zip` under `scripts/`, compile cleanly under Python 3, and carry verified SHA-256 digests:

| Script | Track / Role | Bytes | SHA-256 |
| :--- | :--- | ---: | :--- |
| `research_s3_higgs_quarks_qca.py` | Track 13: $S_3$ + $\mathbf{2}$-quarks + $\mathbf{1}'$-Higgs (`4,112D`) | 42,541 | `a779e7f37a192a261ad5d89fb6b168001d34c453711c23e1226ddfa334ee4c1d` |
| `research_2d_helical_network_qca.py` | Track 14: 2D helical network QCA | 20,681 | `6f18a9acceb97e8af0b079f5670607fdb819a4f9c2b610e40f1228047fa2689d` |
| `research_2d_helical_flux_afti_qca.py` | Track 15: 2D helical flux & AFTI bands | 19,218 | `f57f382a6a3e7861f4e4444b7156f561d0e797db3d493ab5d748704abb47f3e3` |
| `research_2d_helical_chiral_pump_qca.py` | Track 16: AFTI-Anderson chiral pump | 15,428 | `713147710a2b8886f76c6149a3eea28c9e27ace19d32abda289dff980e731006` |
| `research_2d_twochannel_singular_forward_qca.py` | Track 17: Singular $\mathrm{rank}(F)=1$ gap closure | 11,078 | `cdd819644e05c43b64917cab0c1e04ec7a45fae9627df80618a1770ac8b3c7f4` |
| `inspect_rank1_compact.py` | Track 17: Exact 7-site star CLS construction | 8,421 | `dc8117875190c349e25ec6926b2f05f888eb1820e822668352cf0f8b6bdb88f0` |
| `verify_track17_singular_forward.py` | Track 17: Independent CLS & band verifier | 6,188 | `e561e63d0506f14d071601ff1537cb4b2496251e88035345c5248b64f8e9331a` |
| `research_track18_flux_ab_caging.py` | Track 18: $\Phi = \pi$ caging & boundary scan | 5,376 | `11b19ba95ce3c7bbf7bdd4e6910060023bd966e48fa41ac66769242309e397b7` |
| `prove_track18_flux_melting.py` | Track 18: Exact 2-step flux-melting proof | 2,823 | `019a72d42be266fd27c488b97cb03f46a61435fab4d7b3d3472607cf3cd436dc` |
| `research_track19_s3_matter_phase_code_qca.py` | Track 19: $S_3 + \mathbf{1}'$-Higgs phase code (`8D`) | 15,526 | `06b7357b5c45c98c0992fb95d2052448fd83c5b49f3a46c106070db278d7ceb3` |
| `research_track20_s3_entanglement_witness_qca.py` | Track 20: $S_3$ entanglement witness & Floquet bands | 10,767 | `1d9b394de6e2b87f5a20bf3593f7bdd0040dfc841546fd7e7504fcdedf2010c3` |
| `research_track21_s3_string_breaking_qca.py` | Track 21: Open-chain $S_3$ string breaking | 18,188 | `17b085a0b34480997c2c63f56101b0d85c737e2b72bf56d68ce5a6fa333b0a3f` |
| `research_track22_s3_quark_higgs_string_breaking_qca.py` | Track 22: Unified `864D` $S_3$ quark–Higgs chain | 14,243 | `f4a673ac35274f2a38cfdaaf9a7089d4e0f247c0cb29f22230a572369548ae52` |
| `research_track23_finite_spin_bus_saturation.py` | Track 23: Dicke & 1D $XX$ finite spin-bus saturation | 10,514 | `98d586f89f2d3317af44bfafd145d91f452748811255cd4a1a4fe968c3da8fda` |
| `research_track24_b5_small_panel_and_fields.py` | Track 24: 11-tick B5 255-projection field sweep | 7,978 | `43aa84bcf91b881dccbe606613a3b1594e1040dca63727572d77e3e6ec0fd9a4` |
| `research_track24_linear_field_counterfeit.py` | Track 24: CP-SAT zero/linear-field refutations | 8,204 | `3b58e0c139f374f9d2ca8ba8969b04d57bb895abda4e9dfed77b39a225e16f40` |
| `research_track24_common_panel_and_seed_audit.py` | Track 24: $d_{\text{tot}}=34$ panel & 17-field seed audit | 5,219 | `085bd7741a40f685ab65499b9f68797cb726639ba3ee73f2517e689b2f64d15f` |
| `audit_codex_helical_flux.py` | Independent audit: Codex helical & flux benchmarks | 7,181 | `790458d07ac43fb0247d8e5d45e6a0472066b4f6100b3dcdcd07cad1d7bcb87b` |
| `audit_codex_latest4.py` | Independent audit: Codex $S_3$, two-channel, loop | 7,384 | `bbd58ec004c00e8769abfa3a0ab0645b00d04b4bcf7ab95f90ce14769e158266` |
| `audit_codex_track22_and_spins.py` | Track 22 sector-current replay & 3-level anharmonic audit | 16,956 | `a54b03b27eab166698c0fc33a710e7483c084279d4135909e7b5b98facc4f980` |
