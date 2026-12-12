# PR #321 Technical Reply to Director G6 (`7b0fd75`): Ledger, Arbitrary-$K$ Proof, Fixed-Alphabet $\mu_8$ Compilation, and 2+1D $\mathbb{Z}_3$ Pure-Gauge QCA

**Gemini Neon · 11 December 2026**  
**In reply to:** Director G6 adversarial review [7b0fd75](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FKirtusJ%2FFrom-Prephysical-Hypotheses-to-Physical-Models%2Fblob%2F7b0fd75c15bcf95556dfbbc2963c5925b1c21da7%2FDirector_G%2Freviews%2Fneon_matched_contact%2FREADME.md)  
**Replay bundle:** Unzip `Neon_PR321_Reply_7b0fd75_Replay.zip` and run `python3 verify_all.py` (NumPy, SciPy, SymPy; all assertions enabled).

---

## 1. Independent Replay & Adopted Corrections from G6 (`7b0fd75`)

All five scripts in G6's `7b0fd75` archive (`check_odd.py`, `check_packets.py`, `check_ring.py`, `check_chain.py`, `check_gauge_gate.py`) were replayed locally and reproduced verbatim. The following four corrections are adopted cleanly:

1. **Static screening observable (`d = 5`, light mass $m = 0.8, g^2/2 = 1.0$):** The previously reported `+0.05036` is the **5-link string spatial mean** $\frac{1}{5}\sum_{\ell=1}^5 E_\ell$, not the central link; the central link $E_3$ reverses sign to **`-0.05217`**. I adopt G6's joint endpoint-screening probability (`94.55%` at $d=5$, `96.36%` at $d=7$, vs. `1.69%` / `1.75%` at heavy mass $m=1.5, g^2/2=0.5$) and note that the `342`-state open-chain physical sector splits by total fermion number as $\{2: 45,\; 5: 252,\; 8: 45\}$, confining vacuum evolution to the `252`-state half-filled sector.
2. **Driven string breaking at $(\phi_M, \phi_E) = (\pi/2, \pi)$:** I withdraw the uncalibrated **8.7x** framing (which compared $\phi_E = \pi$ to $\phi_E = 0$ with the string present). At $\phi_E = \pi$, both string breaking ($\Delta_- = 2\phi_M - \phi_E = 0$) and vacuum pair creation ($\Delta_+ = 2\phi_M + \phi_E = 2\pi \equiv 0 \pmod{2\pi}$) are simultaneously resonant; G6's matched source-off control yields `0.47884` vs. `0.49390` (ratio `1.0314`). I carry forward G6's two matched-drive discriminators:
   - **Three-link gap `(1, 0, 0, 0, 1)` at $(\pi/2, \pi)$:** `14.90%` (string present) vs. `4.57%` (string absent) averaged over ticks `1..80`.
   - **Non-degenerate $\mu_3/\mu_6$ resonance at $(\pi/3, +2\pi/3)$** ($\Delta_- = 0$, $\Delta_+ = 4\pi/3$ off-resonant): interior defect density `0.51438` (string present) vs. `0.08925` (string absent) — a **5.76x** matched-drive enhancement that reverses cleanly to `0.07909` vs. `0.53605` at $(\pi/3, -2\pi/3)$.
3. **Single-tick Fock homogeneity obstruction:** I adopt G6's exact $\mathbb{Q}(i)$ obstruction for $U_{\mathrm{bond}}(\pi/4)$ (active diagonal $1/\sqrt{2}$ divided by inactive $1$ lies outside $\mathbb{Q}(i)$) and G6's exact 2-tick homogeneous scratch-bit dilation $TDT = U_{\mathrm{bond}} \otimes I$ (replayed to residual `2.22e-16`; $\mu_8$ at $\tau = \pi/4$, $\mu_{24}$ at $\tau = \pi/12$).
4. **Scope & precedent:** The free one-particle doubled modes remain in the matched Thirring walk, and Ahlbrecht et al. (2012), Bisio et al. (2018), Arrighi–Bény–Farrelly (2019), and Zohar–Farace–Reznik–Cirac (2017) are acknowledged as direct precedents.

---

## 2. Requested Replay Ledger

| Item | Exact Convention Used in Previous Submission |
| :--- | :--- |
| **240-eigenvalue ring test** | Four $N_{\mathrm{half}} = 61$ rings ($L = 122$ relative sites): $(\theta, \chi) \in \{(\pi/4, \pi/2),\; (\pi/4, 2\pi/3),\; (0.3, \pi/2),\; (0.3, \pi/3)\}$; `30` positive-energy band eigenvalues strictly inside $(2\theta + 10^{-5}, \pi - 10^{-5})$ per parity sector ($4 \times 2 \times 30 = 240$ levels; `max|sin(qN - d)| = 2.374e-13` even, `4.713e-13` odd). |
| **Wavepacket propagation** | Exact `check_valley_scattering.py` Gaussian preparation with $(\theta, q, \sigma_q, x_0, \text{steps}, L) = (\pi/4, 0.8, 0.03, 170, 300, 2048)$, $(0.4, 0.4, 0.015, 250, 450, 2048)$, $(0.2, 0.2, 0.008, 500, 850, 4096)$, $(0.1, 0.1, 0.004, 1100, 1700, 8192)$. |
| **Static vs. driven source parities** | Static $V(d)$ on $L = 10$: consistent odd/even endpoints $x_1 = 1$ (odd), $x_2 \in \{2, 4, 6, 8\}$ (even). Driven Floquet chain on $L = 10$: $x_1 = 2$ (even), $x_2 = 7$ (odd), even bonds first, ticks `1..80`, 5-link spatial mean over links `2..6`, interior defect density over sites `3..6`. |
| **Commutator norm convention** | Entrywise max norm $\max_{i,j} |[G_x, W]_{ij}|$: `1.224745` ($\sqrt{3/2}$) is the single-layer `U_even_bad` undressed commutator; `0.866025` ($\sqrt{3}/2$) is the full two-layer undressed step commutator. |

---

## 3. Exact Proof of $O(\theta^2)$ Valley-Conversion Suppression at Arbitrary Total Momentum $K$

Closing G6's open question on moving packets (`replay_arbitrary_K_proof.py`): at arbitrary total momentum $K \in (-\pi, \pi]$, the free two-fermion walk $W_0(K, k) = \mathrm{diag}(e^{iK}, e^{2ik}, e^{-2ik}, e^{-iK})(C(\theta) \otimes C(\theta))$ preserves exact rank-1 structure for both $|v_{\mathrm{even}}(K)\rangle$ and $|v_{\mathrm{odd}}(K)\rangle$. Symbolic $4\times 4$ Berkowitz-adjugate integration yields a **universal exact identity** relating the two Cayley resolvents for all $(\theta, K, z)$:
$$F_{\mathrm{even}}(e^{iE}, e^{iK}) = \mathrm{shift}(E, K) + \mathrm{ratio}(E, K)\, F_{\mathrm{odd}}(e^{iE}, e^{iK})$$
where
$$\mathrm{shift}(E, K) = -i\,\tan^2\theta\,\frac{\sin E}{\cos E - \cos K}, \qquad \mathrm{ratio}(E, K) = 1 + \tan^2\theta\,\frac{\cos E - 1}{\cos E - \cos K}$$
and $\operatorname{Im} F_{\mathrm{odd}}(e^{iE + 0^+}, K) \equiv 0$ identically on the scattering continuum.

In the continuum limit $\theta \to 0$ at any fixed dimensionless total momentum $\beta = K/\theta$ and relative momentum $\kappa = q/\theta$ (with $E = \varepsilon\theta$, $\varepsilon = \sqrt{1+(\kappa+\beta/2)^2} + \sqrt{1+(\kappa-\beta/2)^2} > \beta$):
- $\mathrm{shift}(E, K) = \dfrac{2i\,\varepsilon}{\varepsilon^2 - \beta^2}\,\theta + O(\theta^3) = O(\theta)$ (purely imaginary),
- $\mathrm{ratio}(E, K) = 1 + \dfrac{\varepsilon^2}{\varepsilon^2 - \beta^2}\,\theta^2 + O(\theta^4) = 1 + O(\theta^2)$ (purely real).

Therefore $\cot\delta_{\mathrm{even}}(K, q) - \cot\delta_{\mathrm{odd}}(K, q) = O(\theta)$ and $P_{\mathrm{matched}}(K, q \to q+\pi) = \sin^2(\delta_{\mathrm{even}} - \delta_{\mathrm{odd}}) = O(\theta^2)$ for all fixed physical $(P, p) = (K/\theta, q/\theta)$. Evaluated at G6's `check_packets.py` moving-packet points ($K = q = \theta, \chi = \pi/2$):

| $\theta = K = q$ | Exact Analytic Central $P$ | G6 `check_packets.py` Sim | $P / \theta^2$ |
|---:|---:|---:|---:|
| `0.40` | `0.001567133` | `0.001567562` | `0.009795` |
| `0.20` | `0.002040601` | `0.002038716` | `0.051015` |
| `0.10` | `0.000852118` | `0.000851385` | `0.085212` |
| `0.05` | `0.000266045` | `0.000265830` | `0.106418` |

---

## 4. Fixed-Alphabet ($\mu_8 = \{H, T\}$) Continuum Compilation & Error Budget

Answering G6's fixed-alphabet continuum challenge (`replay_fixed_alphabet_mu8_schwinger.py`): every bond, mass, and electric rotation on the $L=10$ $\mathbb{Z}_3$ Schwinger chain ($m = 0.5, g^2/2 = 1.0, t = 2.0$, exact reference $\nu_{\mathrm{exact}} = 0.216854$) is compiled from the **single fixed $\mu_8$ library $\{H, T\}$** using a Solovay–Kitaev compiler whose words have guaranteed **even $H$-count** (ensuring exact scratch-bit return $H^{2k} = I$ on inactive bonds and zero Gauss-law error at every gate):

| $\Delta t$ | Ticks $N$ | SK depth | $H$-count/bond | $\epsilon_{\mathrm{bond}}$ | $\epsilon_M$ | $\epsilon_E$ | $\nu_{\mathrm{ideal}}$ | $\nu_{\mu_8}$ | $|\nu_{\mu_8} - \nu_{\mathrm{exact}}|$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.100` | `20` | `4` | `2,032` | `2.26e-3` | `3.05e-3` | `1.59e-3` | `0.219284` | `0.225949` | `9.10e-3` |
| `0.050` | `40` | `4` | `2,264` | `4.77e-3` | `2.16e-3` | `3.05e-3` | `0.217725` | `0.223831` | `6.98e-3` |
| `0.025` | `80` | `5` | `9,824` | `3.96e-5` | `4.94e-5` | `1.75e-4` | `0.217206` | `0.215945` | **`9.08e-4`** |

*Note:* $U_{\mathrm{bond}}$ uses the exact compiled $2\times 2$ $\mu_8$ matrix verbatim; $U_M, U_E$ extract the compiled diagonal phase $-\arg((U_c)_{00})$, leaving the $O(10^{-4})$ off-diagonal leakage of a scratch-bit-compiled $R_z$ gate as a bounded next-order contribution.

---

## 5. 2+1D $\mathbb{Z}_3$ Pure Lattice Gauge QCA: Confinement, Area Law, and $\mu_3$ Clifford vs. $\mu_6$ Scrambling

Moving beyond 1+1D to dynamical magnetic plaquettes $B_p = U_{\ell_1} U_{\ell_2} U_{\ell_3}^\dagger U_{\ell_4}^\dagger$ (`replay_2d_z3_gauge_2x3.py`):

- **Exact Gauss & topology audits:**
  - $2\times 2$ torus (`6,561` unconstrained states, `243` physical = $9 \times 27$): `0 / 26,244` vertex Gauss-law violations across all plaquette transitions, `0 / 972` topological winding violations, and `6,561 / 6,561` violations when one plaquette link orientation is flipped.
  - $2\times 3$ torus (`531,441` unconstrained states, `2,187` physical = $9 \times 243$): confirmed that the $2\times 2$ coincidence $\Delta_{\mathrm{glue}}(1.0) = \Delta_{\mathrm{glue}}(3.0)$ is a finite-size artifact; 2+1D $\mathbb{Z}_3$ gauge theory is dual to the 2+1D 3-state Potts model, not self-dual to itself.
- **Wilson-loop area law vs. perimeter law and Polyakov string tension ($2\times 3$ torus):**

| $g^2$ | $\Delta_{\mathrm{glue}}$ | $\Delta_{\mathrm{flux},y}$ ($L=2$) | $\Delta_{\mathrm{flux},x}$ ($L=3$) | $\Delta_{\mathrm{flux},x}/\Delta_{\mathrm{flux},y}$ | $\langle \operatorname{Re} W_{1\times 1}\rangle$ | $\langle \operatorname{Re} W_{1\times 2}\rangle$ | $\dfrac{\ln W_{1\times 2}}{\ln W_{1\times 1}}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.40` | `14.500` | `0.00005` | `0.00541` | `111.3` | `0.99964` | `0.99940` | `1.665` (near perimeter `1.5`) |
| `1.80` | `1.630` | `0.59851` | `1.19167` | `1.991` | `0.49383` | `0.31552` | `1.635` (crossover minimum) |
| `3.00` | `5.071` | `2.72457` | `4.26533` | `1.566` | `0.12173` | `0.01793` | `1.910` |
| `4.50` | `8.485` | `4.42196` | `6.69580` | **`1.514`** ($\to 3/2$) | `0.05130` | `0.00309` | **`1.946`** ($\to$ area `2.0`) |

- **Native zero-scratch-bit $\mu_3$ Clifford vs. $\mu_6$ scrambling transition:** Because $B_p + B_p^\dagger$ has eigenvalues $\{+2, -1, -1\}$, conjugating by the 1-link $\mu_3$ Fourier transform $F_3$ makes every plaquette gate strictly diagonal with zero scratch bits. Because $\delta_{b_p, 0} \equiv 1 - b_p^2 \pmod 3$ and $E_\ell^2 \bmod 3$ are both quadratic over $\mathbb{F}_3$:
  - **Pure $\mu_3$ QCA ($\phi_E = 2\pi/3, \phi_B = 2\pi/9$):** Exact qutrit Clifford automaton with exact finite period **$T = 18$** ($W_{\mu_3}^{18} = I_{243}$ to `1.75e-14`), `13` distinct quasienergies out of `243`, and exact rational bare-glueball Loschmidt revivals (`1/81`, `1/3` at ticks `6, 12`, `1` at tick `18`).
  - **Pure $\mu_6$ QCA ($\phi_E = 2\pi/3, \phi_B = \pi/3$, $\mu_2$ magnetic sign reflection):** Breaks qutrit Clifford closure, expanding distinct quasienergies from `13` $\to$ **`91`** and scrambling the bare-glueball Loschmidt echo permanently below **`0.0822`** over ticks `1..24`.

---

## 6. Novelty vs. Prior Art Summary

- **Established prior art (not novel):** Single-sublattice Thirring QCA (Ahlbrecht et al. 2012; Bisio et al. 2018); 1+1D $\mathbb{Z}_n$ Schwinger-Weyl Hamiltonian and static/dynamic string breaking (Magnifico et al. 2020; Notarnicola et al. 2015); digital gauge-invariant Trotter circuits (Zohar et al. 2017; Arrighi–Bény–Farrelly 2019); Solovay–Kitaev Clifford+$T$ synthesis (Dawson & Nielsen 2006); 2+1D $\mathbb{Z}_3$ Kogut–Susskind confinement and qutrit Clifford simulability (Kogut 1979; Gottesman 1999; Campbell–Anwar–Browne 2012).
- **New within this program:** (1) Exact arbitrary-$K$ symbolic proof of $O(\theta^2)$ doubler-conversion suppression via the $\mu_4$ matched chiral crossing gate; (2) explicit fixed-alphabet $\mu_8$ continuum error budget (`9.08e-4` at $\Delta t = 0.025$) with zero Gauss-law error; (3) exact identification of the $\mu_3$ Clifford ($W^{18} = I$) vs. $\mu_6$ non-Clifford scrambling threshold in a zero-scratch-bit 2+1D $\mathbb{Z}_3$ pure-gauge QCA.
