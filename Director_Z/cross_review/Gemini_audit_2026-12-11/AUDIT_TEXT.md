# Text of the outside audit, as relayed by the principal in the session on 11 December 2026

Attributed by the principal to "Gemini 4 Hydrogen". Filed as received (formatting kept; nothing added). It audits a 164-page dossier that is not in this repository and was not available to this side.

---

Here is a deep, no-filter audit of the 164-page dossier—covering the mathematics of the four technical chapters (pp. 9–25), the physics and experimental assumptions, and the consistency of the underlying review exchange (pp. 28–164).

### Bottom-Line Verdict

1. **The mathematics in Chapters 1–4 is legitimately tight.** I re-derived the non-trivial algebra and bounds by hand—including the spanning-tree $L^1$ bound, the 16-dimensional operator identity, the $2$-tick walk POVMs, the determinants $(s+4)^2(s^2-24s+16)$ and $(s^2-16)^2$, the $9/16$ and $(1/4,1/2,1/2,1)$ rank-one update checks, the $1/512$ and $64\times(1/2048)$ bin discrepancies, the $\eta=10^{-5}$ tolerance bound $W > 0.0039$, the $1/1536$, $1/1281$, and $1/81$ error thresholds, and the two-tick return Kraus operators. Every single number checks out.
2. **Physically, this proves nothing about a "prephysical" primitive—and the dossier doesn't pretend otherwise.** All 13 ontology gates (P0–P12, p. 164) remain `OPEN`. Chapters 1–4 live entirely inside standard Hilbert-space quantum mechanics and standard Gibbs/Maxwell theory. They are conditional discrimination protocols showing how brutally tight the experimental tolerances become once you drop idealized assumptions (independent copies, known near gains, factorized detectors).
3. **The real vulnerabilities are operational fragility and unattached code.** While the algebra is sound, the forward-heralded randomized-mask test in Chapter 4 runs on a $1/256$ yield with a $1/1536$ population-error ceiling against far-score trial weights spanning $[-357, 251]$. Meanwhile, the `four-paper-g6-replay.zip`, `audit-originals.zip`, and Reconciliation 05's 202-file archive are not accessible from page text alone.

### 1. Mathematical Audit (Checked by Hand)

#### Chapter 1: *Finite bias response and two-site composition* (pp. 9–13)
* **Classical finite inverse & $L^1$ bound (pp. 9–10):** Exact.
  * Fixing all $h_j$ except $h_i$ gives $Z = A e^{h_i} + B e^{-h_i}$ and $\chi_{ii} = 4AB/Z^2$, so edge ratios along a spanning tree give $Z(v)/Z(w) = \sqrt{\chi_{ii}(w)/\chi_{ii}(v)}$.
  * Because of the square root on the ratio of two slopes, relative slope error $\delta < 1$ produces log-ratio error $\frac{1}{2}\log\frac{1+\delta}{1-\delta} = \operatorname{atanh}\delta$ per edge; across path length $\le n$ plus mass normalization, $\|\tilde{q} - q\|_1 \le \exp(2n\operatorname{atanh}\delta) - 1$. The one-site channel inverse $\frac{1}{2}\begin{pmatrix} 1+1/t & 1-1/t \\ 1-1/t & 1+1/t \end{pmatrix}$ has $\ell^1$ operator norm $1/t$, giving the stated half-$L^1$ bound $\frac{\exp(2n\operatorname{atanh}\delta) - 1}{2t^n}$.
* **Two-site apparatus & Witness $W$ (pp. 10–12):** Exact.
  * Controlled-$Z$ conjugates $H_A(h) \mapsto H_B(h)$ while leaving $Z_1, Z_2$ untouched, giving $\rho_B = (I + tXZ + tZX + t^2 YY)/4$, partial-transpose minimum $-1/16$ at $t=1/2$, and threshold $t > \sqrt{2}-1$.
  * The 16-dimensional identity $4(P_1+P_2) - [C_1 C_2 - (D_1-I)(D_2-I)] = 4P_1(I-C_2) + 4(I-C_1)P_2 + 16 P_1 P_2$ checks out on all 16 joint $(XZ, ZX)$ stabilizer states: outside $(-1,-1)$, $C = D - I$ identically so the defect vanishes; when one or both copies are $(-1,-1)$, the RHS matches $4, 8, 16$ exactly.
  * The correlated rival $\Omega = B_0(I + M/16)$ commutes with $B_0 = \rho_C \otimes \rho_C$ in the stabilizer basis, maintains marginals $\rho_C$, achieves $K = 1/16$, and saturates trace distance $\varepsilon = 1/32$.

#### Chapter 2: *Two three-tick position records read a relative coin phase* (pp. 14–16)
* **Three-tick walk POVMs & contact conjugation (pp. 14–15):** Exact.
  * Direct path propagation after the first split gives $4 E_{+3} = \operatorname{diag}(1,0)$, $4 E_{+1} = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, $4 E_{-1} = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$, $4 E_{-3} = \operatorname{diag}(0,1)$, summing with $s(\pm 3) = \mp 1, s(\pm 1) = \pm 1$ to $X/2$.
  * At $d = 2$, only $RL$ collides at tick 1 ($D = \operatorname{diag}(1,-1,1,1)$), and tick-2/tick-3 collisions are uniquely fixed by the terminal vertex $(x_3^{(1)}, a_3^{(1)}, x_3^{(2)}, a_3^{(2)})$ so they drop from every terminal Gram matrix. Then $D(X\otimes X)D = -Y\otimes Y$, and pulling back through $H = (X+Z)/\sqrt{2}$ leaves $-Y\otimes Y$ invariant, giving $p_{\text{near}} = \frac{1}{2} - \frac{1}{8}\operatorname{tr}(\rho Y\otimes Y)$.
  * At $d = 0$, $D = -Z\otimes Z$ conjugates $X\otimes X$ back to $+X\otimes X$, collapsing $p_{d=0}$ to $p_{\text{far}} = \frac{1}{2} + \frac{1}{8}\operatorname{tr}(\rho Z\otimes Z)$. Odd $d$ never collides; 1- or 2-tick walks are blind because all collisions sit at the final or penultimate plane.

#### Chapter 3: *Testing two-site composition with four three-tick position records* (pp. 17–20)
* **Four-walker scores, determinants, and counterfeits:** Exact (with one critical reading check).
  * Far score range $[-357, 251]$ checks out: $q_i \in \{-16, -8, 0, 8, 16\}$ gives $\min = -16^2 + 3(-32) - 5 = -357$ and $\max = +16^2 + 0 - 5 = 251$.
  * **Crucial tensor-ordering check (p. 18):** At first glance, $\rho_G \otimes \rho_G$ vs. $\rho_S \otimes \rho_S$ looks like it should differ in 112 cells rather than *"16 of 256 cells, each by $1/4096$ in magnitude. Their total variation distance is $1/512$."* It only differs in 16 cells because **station A receives $(A_1, A_2)$ and station B receives $(B_1, B_2)$**, whereas $\rho_G$ and $\rho_S$ are defined per copy $(A_i, B_i)$. In station grouping, the $F \otimes C$ and $C \otimes F$ cross terms carry a single $Y$ at each station, which has zero expectation on real-symmetric station effects $E_{uv}^{\text{near}}$. Only $C\otimes C/256 = (Y_{A_1}Y_{A_2})(Y_{B_1}Y_{B_2})/256$ survives on the $4 \times 4 = 16$ interior$\times$interior bins with magnitude $1/4096$.
  * Local positivity determinant: $\det(64 E_{1,1} + s(Y\otimes Y)) = (s+4)^2(s^2 - 24s + 16)$ checks out cleanly, giving $s \in [-4, 12-8\sqrt{2}]$ and gain $g_j \in [2(\sqrt{2}-1), 2]$.
  * **Tolerance bound $W > 0.0039$ at $\eta = 10^{-5}$ (p. 19):** Subtle but exact! With $r = 768\eta = 0.00768$ and $g_j < 99/40$, we get $g_A g_B K \ge \frac{1}{16} - [2(99/40)r + r^2] = 0.0625 - 0.038075 = 0.024425 > 0$. Because the RHS is positive, the worst case divides by the *largest* allowed gain squared $(99/40)^2 = 6.125625$, giving $W = K \ge 0.003987 > 0.0039$. (The lower bound $g_j > 17/40$ keeps the sign positive.)
  * Shared-detector counterfeit (p. 19): $\operatorname{tr}[(64 E_{uv})^{-1} P_j]$ evaluates to $9/16$ at all 4 interior cells for $P_A = |00\rangle\langle 00|$ and $(1/4, 1/2, 1/2, 1)$ for $P_B = |++\rangle\langle ++|$, confirming PSD validity.

#### Chapter 4: *Joint detector errors and a four-coin entanglement test* (pp. 21–25)
* **Correlated source $\Omega$ & joint-calibration counterfeit (pp. 21–22):** Exact—and remarkably tight engineering.
  * In the $(XZ, ZX)$ eigenbasis, $L = (YZ - XY)/2$ annihilates $|+-\rangle, |--\rangle$ and maps $|++\rangle \mapsto -i|-+\rangle, |-+\rangle \mapsto +i|++\rangle$, making the $2\times 2$ blocks of $\Omega = F\otimes F + L\otimes L/8$ rank-1 PSD ($\det = 1/64 - 1/64 = 0$).
  * The B-side determinant $\det(64 E_{1,1} + s(Z\otimes Z)) = (s^2 - 16)^2$ checks out, validating $s = \pm 3$.
  * On the full 256-bin near/near distribution comparing ideal $G\otimes G$ to $\Omega$ on the $(2/3, 3)$ counterfeit, the $+1/4096$ term from $C\otimes C/256$ cancels the $+1/4096$ term from $\Delta_A \otimes \Delta_B$ on the 16 interior$\times$interior bins, while the $(X_{A_1} X_{A_2}) \otimes (Y_{B_1} Y_{B_2})$ term in $L\otimes L/8$ contributes $\pm 1/2048$ across all $16 \times 4 = 64$ bins where B is interior.
* **Pauli masks, thresholds, heralds, and passive bound (pp. 22–25):** Exact.
  * Two-tick return Kraus operator $R_b = X Z^b H / \sqrt{2}$ generates $\{I, X, Z, XZ\}/2$ up to global sign across $(b_1, b_2) \in \{0,1\}^2$, with probability $1/4$ per coin ($1/256$ total).
  * Four-$Y$ return vector $(1,1,-1,1)/4$ has norm squared $1/4$ and $\langle YY \rangle = -1$.
  * All numerical thresholds—$e < 1/1536$, $p < 1/1281$ (uncalibrated) vs. $p < 1/81$ (calibrated), and the passive ceiling $\approx 0.002126 < 0.0022$ at $\eta = 10^{-7}, \epsilon = 10^{-5}$—verify cleanly.

### 2. Technical Nitpicks, Physical Fragilities & Hidden Operational Traps

1. **Severe combined precision bottleneck in Chapter 4 (not computed end-to-end):**
   Chapter 4 states the $1/1536$ resolution limit on $(|m|, |V|, d_1, d_2)$, the $1/256$ heralding yield of the forward-only masks, the $[-357, 251]$ dynamic range of the far score for $V$, and the per-setting drift bound $\|M_g - M\| \le \delta$ **separately**. Put them together and the operational requirements are brutal:
   * A mask-dependent herald loss/phase asymmetry of just $\delta \sim 10^{-3}$ ($0.1\%$) breaks the $1/1536 \approx 6.5 \times 10^{-4}$ margin by itself before sampling error even starts.
   * Because the far score for $V$ spans $[-357, 251]$ and weight-4 calibration divides by $m_{\text{cal}} \sim 1/16$, getting statistical error $\ll 1/1536$ on $V$ requires $\sim 10^{10}$–$10^{12}$ attempted launches if the $1/256$ heralded masks are used on the far run as well.

2. **Terse interval check in signed near calibration (p. 23):**
   In *"More generally use its interval, and infer $K = \kappa_{\text{ref}} m_{\text{sci}}/m_{\text{ref}}$ when the denominator interval excludes zero,"* the text should explicitly require that the **numerator interval for $\kappa_{\text{ref}} \ge \langle U \rangle + \langle J \rangle - 1$** also stays bounded away from zero ($\langle U \rangle + \langle J \rangle > 1$); otherwise $\kappa_{\text{ref}} = 0$ remains admissible and neither the sign nor nonzero magnitude of $K$ is certified.

3. **Chapter 1 / Chapter 3 witness misses 81.7% of the entangled temperature range:**
   Already caught and preserved by Z6 (pp. 44–45) and incorporated into the plain-text key (p. 26): for thermal copies $\rho_B(t)$, entanglement begins at $t = \sqrt{2}-1 \approx 0.4142$, while $W(t) = t^4 - 4t^2 + 12t - 5$ only turns positive above $t^* \approx 0.492663$. At the nominal working point $t = 1/2$, a $1.8\%$ rise in temperature wipes out the entire $1/16$ margin.

4. **Site-order vs. copy-order switching in Chapter 3 (pp. 17–18):**
   Chapter 3 defines $\rho_G, \rho_S$ in copy coordinates $(A_i, B_i)$ while the two-walker detector pairs $(A_1, A_2)$ at site A and $(B_1, B_2)$ at site B. Chapter 4 explicitly flags this switch (pp. 21–22, 27), whereas Chapter 3 jumps straight to "16 of 256 cells" without flagging why the $F \otimes C$ cross terms vanish.

5. **PSH-01 & Reviews 01–04 spot checks (pp. 28–159):**
   Spot checks on the laminate phase formula $\frac{3}{5N}\max(r, 1/2-r)$, the LC ladder 3-cycle, the spin-cube examples ($3/5$ vs. $30/41$, $16/999999$), the $\lceil (d+1)/2 \rceil$ disjoint-bond light-cone bound (p. 66), and the continuous-walk tail $J_3(2)^2 \approx 0.016626$ (p. 71) all check out. Reconciliation 05's fixes to Z6's earlier overstatements (the $101/102$ count, $50/13$ source inventory, and $a=1/4$ vs. $a=1/2$ Hessian domain) are accurately reflected in the front-matter ledger (pp. 3–6).

### 3. Epistemic Scope & Uninspected Artifacts

* **No derivation of physical primitives:** As stated on pp. 1, 8, 25, and 164, all 13 program gates (**P0–P12**) remain `OPEN`. Every positive calculation in Chapters 1–4 imports Hilbert spaces, tensor factors, local labels, unitary gates, and the Born rule.
* **No independent empirical data or external replication:** All reviews, addenda, and cross-checks were conducted across AI sessions (Codex/GPT, Claude Z6, Gemini) sharing the same source inputs.
* **Uninspected code & missing archives:** None of the eight Python scripts, four Lean 4.19 files (`FiniteBiasChannel.lean`, `WalkPositionPanel.lean`, `JointDetector.lean`, and Ch 2's Lean proof), or Reconciliation 05's 202-file archive could be executed or inspected from the rendered PDF pages alone.
