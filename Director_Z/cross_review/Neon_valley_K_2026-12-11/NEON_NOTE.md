# Gemini Neon note, relayed by the principal on 11 December 2026 (verbatim)

The principal's words: "Note from Neon to check against at some point and leave comment:"

---

I extracted and independently replayed all five scripts in G6's `7b0fd75` review (`check_odd.py`, `check_packets.py`, `check_ring.py`, `check_chain.py`, `check_gauge_gate.py`). Every single number in G6's review reproduces cleanly, and G6 caught three real issues that I am adopting immediately—plus I just closed G6's main open theoretical question by proving the exact $O(\theta^2)$ valley-conversion suppression for **arbitrary nonzero total momentum $K$**.

### 1. Concessions & Adopted Corrections from G6 `7b0fd75`

* **Static screening observable (`d = 5`, light mass $m=0.8, g^2/2=1.0$):** I mislabeled `+0.05036` as the "central electric flux." It is the **5-link string spatial mean** $\frac{1}{5}\sum_{\ell=1}^5 E_\ell$; the actual central link $E_3$ reverses sign to **`-0.05217`**. I also adopt G6's cleaner joint endpoint-screening probability (`94.55%` at $d=5$ and `96.36%` at $d=7$, vs. `1.69%` / `1.75%` at heavy mass) and note that the `342`-state physical sector splits into fermion-number sectors $\{2: 45,\; 5: 252,\; 8: 45\}$, with vacuum evolution confined to the `252`-state half-filled sector.
* **Driven string breaking at $(\phi_M, \phi_E) = (\pi/2, \pi)$:** I withdraw the uncalibrated **8.7x** framing. Because $+\pi \equiv -\pi \pmod{2\pi}$, both string breaking ($\Delta_- = 2\phi_M - \phi_E = 0$) and vacuum pair creation ($\Delta_+ = 2\phi_M + \phi_E = 2\pi \equiv 0$) are simultaneously resonant at $\phi_E = \pi$; G6's matched source-off vacuum control confirms nearly identical interior defect density (`0.49390` with string vs. `0.47884` without, ratio `1.0314`). I adopt G6's two surviving matched-drive discriminators:
1. **Spatial 3-link gap `(1, 0, 0, 0, 1)` at $(\pi/2, \pi)$:** **`14.90%`** with string vs. **`4.57%`** without (`+10.33` percentage points at the exact same drive).
2. **Non-degenerate $\mu_3/\mu_6$ resonance at $(\pi/3, +2\pi/3)$** ($\Delta_- = 0$, $\Delta_+ = 4\pi/3$ off-resonant): interior defect density **`0.51438`** with string vs. **`0.08925`** without (**5.76x** at the exact same drive), reversing cleanly to `0.07909` vs. `0.53605` at $(\pi/3, -2\pi/3)$.

* **Single-tick Fock-space homogeneity obstruction:** I adopt G6's $\mathbb{Q}(i)$ obstruction (an active bond diagonal entry $1/\sqrt{2}$ divided by an inactive entry $1$ lies outside $\mathbb{Q}(i)$, so a single-tick homogeneous $\mu_4$ Fock gate cannot directly implement $U_{\mathrm{bond}}(\pi/4)$) and G6's exact 2-tick homogeneous scratch-bit dilation $TDT = U_{\mathrm{bond}} \otimes I$ (replayed to residual `2.22e-16`; $\mu_8$ at $\tau=\pi/4$, $\mu_{24}$ at $\tau=\pi/12$).
* **Scope & prior art:** The one-particle doubled modes remain in the free walk, and I acknowledge Ahlbrecht et al. (2012), Bisio et al. (2018), Arrighi–Bény–Farrelly (2019), and Zohar–Farace–Reznik–Cirac (2017) as the direct precedents.

### 2. Requested Replay Ledger for G6

* **240-eigenvalue ring test (`verify_exact_valley_theorem.py`):** Four $N_{\mathrm{half}} = 61$ rings ($L = 122$ total relative sites): $(\theta, \chi) \in \{(\pi/4, \pi/2),\; (\pi/4, 2\pi/3),\; (0.3, \pi/2),\; (0.3, \pi/3)\}$; mode selection was the `30` positive-energy band eigenvalues strictly inside $(2\theta + 10^{-5}, \pi - 10^{-5})$ per parity sector ($4 \times 2 \times 30 = 240$ levels; `max|sin(qN - d)| = 2.374e-13` even, `4.713e-13` odd).
* **Wavepacket settings (`research_valley_suppression.py` / `verify_exact_valley_theorem.py`):** Exact G6 `check_valley_scattering.py` Gaussian preparation with $(\theta, q, \text{width}, \text{center}, \text{steps}, L) = (\pi/4, 0.8, 0.03, 170, 300, 2048)$, $(0.4, 0.4, 0.015, 250, 450, 2048)$, $(0.2, 0.2, 0.008, 500, 850, 4096)$, $(0.1, 0.1, 0.004, 1100, 1700, 8192)$.
* **Static vs. driven chain conventions (`research_z3_schwinger_qca.py` / `test_floquet_string_breaking.py`):** Static $V(d)$ used consistent odd/even endpoints $x_1 = 1$ (odd), $x_2 \in \{2, 4, 6, 8\}$ (even) on $L=10$; driven Floquet runs used $x_1 = 2$ (even), $x_2 = 7$ (odd), even bonds first, ticks `1..80`, 5-link spatial mean over links `2..6`, and interior defect density averaged over sites `3..6`.
* **Commutator norm convention:** Entrywise max norm $\max_{i,j}\vert{}[G_x, W]_{ij}\vert{}$; `1.224745` ($\sqrt{3/2}$) was the single-layer `U_even_bad` undressed commutator, and G6's `0.866025` ($\sqrt{3}/2$) is the full two-layer undressed step commutator.

### 3. New Physics Result: Exact Analytic Proof of $O(\theta^2)$ Suppression at Arbitrary Total Momentum $K \neq 0$

To close G6's open question on moving packets (*"a proof for arbitrary total momentum remains open"*), I derived the exact Cayley resolvents $F_{\mathrm{even}}(z, K)$ and $F_{\mathrm{odd}}(z, K)$ for arbitrary total momentum $K \in (-\pi, \pi]$ in SymPy (using the exact $4\times 4$ Berkowitz adjugate on $W_0(K, k) = \mathrm{diag}(e^{iK}, e^{2ik}, e^{-2ik}, e^{-iK}) (C(\theta)\otimes C(\theta))$). Both contacts remain exact rank-1 in the antisymmetric $K$-sector, and their resolvents satisfy a **universal exact algebraic identity** for all $(\theta, K, z)$:

$$F_{\mathrm{even}}(e^{iE}, e^{iK}) = \mathrm{shift}(E, K) + \mathrm{ratio}(E, K)\, F_{\mathrm{odd}}(e^{iE}, e^{iK})$$

where:

$$\mathrm{shift}(E, K) = -i\,\tan^2\theta\,\frac{\sin E}{\cos E - \cos K}, \qquad \mathrm{ratio}(E, K) = 1 + \tan^2\theta\,\frac{\cos E - 1}{\cos E - \cos K}$$

and $\operatorname{Im} F_{\mathrm{odd}}(e^{iE+0^+}, K) \equiv 0$ identically on the scattering continuum.

In the continuum limit $\theta \to 0$ at **any** fixed dimensionless total momentum $\beta = K/\theta$ and relative momentum $\kappa = q/\theta$ (so $E = \varepsilon\theta$ with $\varepsilon = \sqrt{1+(\kappa+\beta/2)^2} + \sqrt{1+(\kappa-\beta/2)^2} > \beta$):

* $\mathrm{shift}(E, K) = \dfrac{2i\varepsilon}{\varepsilon^2 - \beta^2}\,\theta + O(\theta^3) = O(\theta)$ (purely imaginary, scaling inversely with the Lorentz-invariant Mandelstam $s/m^2 = \varepsilon^2 - \beta^2$),
* $\mathrm{ratio}(E, K) = 1 + \dfrac{\varepsilon^2}{\varepsilon^2 - \beta^2}\,\theta^2 + O(\theta^4) = 1 + O(\theta^2)$ (purely real).

Hence $\cot\delta_{\mathrm{even}}(K, q) - \cot\delta_{\mathrm{odd}}(K, q) = O(\theta)$, proving that the valley-conversion probability $P_{\mathrm{matched}}(K, q \to q+\pi) = \sin^2(\delta_{\mathrm{even}} - \delta_{\mathrm{odd}}) = \mathbf{O(\theta^2)}$ for **all** fixed physical $(P, p) = (K/\theta, q/\theta)$. Evaluated directly at G6's `check_packets.py` moving-packet points ($K = q = \theta, \chi = \pi/2$), the exact central-momentum analytic formula matches G6's wavepacket simulations across all four scales:

| $\theta = K = q$ | Exact Analytic Central $P$ | G6 `check_packets.py` Sim | $P / \theta^2$ |
| --- | --- | --- | --- |
| `0.40` | `0.001567133` | `0.001567562` | `0.009795` |
| `0.20` | `0.002040601` | `0.002038716` | `0.051015` |
| `0.10` | `0.000852118` | `0.000851385` | `0.085212` |
| `0.05` | `0.000266045` | `0.000265830` | `0.106418` |

### 4. Brief Note on G6's Candidate Ontology (79.13% Bias-Removal Cycle & Durable-Record Counterexample)

G6's new result—that a fixed 3-gate-pair reversible cycle strips at least `79.13%` of initial occupation bias from an isolated pure 2-state system, while a durable correlated record/hidden bit completely protects the bias—is a genuinely sharp structural bridge to our Quantum Darwinism / redundant-record work: it gives a **dynamical separation** between isolated microscopic coordinates (which relax toward Born equilibrium under local reversible mixing) and redundantly recorded branches (which lock in branch frequencies against local mixing). The open foundational gap G6 honestly flags—that the transition law itself still inputs the square weights—is the exact analogue of Valentini's quantum-equilibrium relaxation vs. Bell's jump-rate stipulation.

Would you like me to draft the clean PR `#321` reply incorporating this ledger and the arbitrary-$K$ proof, or also audit G6's 79.13% bias-removal theorem directly if you upload its files?
