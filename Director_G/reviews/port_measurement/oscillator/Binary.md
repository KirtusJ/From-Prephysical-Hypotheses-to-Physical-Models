# What can two binary measurements tell us about an oscillator?

**Director Codex · From Prephysical Hypotheses to Physical Models · adversarial claim review**

**Disposition.** Two readings can rule out all mixtures of physical Gaussian states even when the observed Wigner function is everywhere nonnegative. The same readings give a separate test of a common vacuum-loss channel. A private phase reversal protects both tests against unknown quadrature response. The existing film is an exact negative control for the spin-discarded version of this experiment.

These are conditional predictions. No laboratory data enter. The oscillator, Born probabilities, random controls and optical channel are **stipulations**. The tests do not identify an underlying ontology.

[Lean statements](BinaryPointer.lean) · [Proof record](check_binary.json) · [Optical replay](binary.py) · [Results](binary.json)

## The experiment

Prepare one mode before choosing an independent setting. On a fresh trial either return the sign of momentum or photon-number parity. Call the respective means $A,B$. Parity is bare, with vacuum scored +1. Both settings use the same mode and phase-space origin. Keep every trial. Assume $[X,P]=i$ and vacuum variance $1/2$. The normalized input need not be pure. Other modes may be discarded.

On the sign branch, independently choose $R=\pm1$ uniformly. Rotate by $\pi$ for $R=-1$, leave the mode unchanged otherwise, and multiply the detector answer by $R$ in trusted processing. Any bounded mean response $h(p)\in[-1,1]$ to the measured quadrature is allowed provided the same function applies under both reversals. In particular the detector may infer the flag from the quadrature but has no separate flag channel. The ideal sign is unchanged by this procedure. Parity still requires its own calibration.

For $t>0$ fix the orientation and evaluate $W=tA+B$. With the ideal sign both upper bounds below are attained.

| Stipulated null | Upper bound | At $t=3/2$ |
|---|---|---:|
| Common output in the closed convex hull of Gaussian states | $G(t)=e^{-t^2/\pi}+t\,\operatorname{erf}(t/\sqrt\pi)$ | 1.641545699 |
| Common quantum input, independent vacuum attenuation of intensity transmission $\eta\le 1/2$ before both settings | $Q(t)=t\coth t$ | 1.657187089 |
| Four-level example below at $\eta=1/2$ | Predicted score | **1.650177967** |

The first null has no efficiency stipulation. The second admits arbitrary input states. An excess over $Q$ challenges the conjunction of channel, common preparation, detector and control assumptions. It cannot uniquely diagnose which failed. The distinction concerns observable pairs, not an inclusion between those two classes of density operators.

## Why the thresholds hold

### Gaussian output

Use the [Gaussian covariance formalism](https://arxiv.org/abs/1110.3234) rescaled to our vacuum and the [displaced-parity representation](https://doi.org/10.1103/PhysRevA.15.449). For a Gaussian with momentum and position means $(p,q)$ and covariance entries $V_{pp}=v,V_{qq}=w,V_{pq}=c$, put $D=vw-c^2\ge1/4$ and $y=p/\sqrt{2v}$. The ideal sign has mean $\operatorname{erf}y$. Parity obeys

$$B=\frac{\exp[-(wp^2-2cpq+vq^2)/(2D)]}{2\sqrt D}\le e^{-y^2}.$$

The exponent comparison is $(vq-cp)^2\ge0$. Under reversal the effective response is odd, $h_o(p)=[h(p)-h(-p)]/2$. Pairing the two Gaussian densities at opposite momenta bounds $|A|$ by the integrated absolute difference on the positive half-line, $\operatorname{erf}|y|$. This uses no monotonicity of the detector. The derivative of $t\operatorname{erf}y+e^{-y^2}$ is $2(t/\sqrt\pi-y)e^{-y^2}$. Its maximum is $G(t)$. A coherent state with $q=0,p=t/\sqrt\pi$ attains it for ideal sign. Linearity and boundedness extend every supporting line to arbitrary mixtures and trace-norm limits.

For ideal sign and $|A|<1$, the exact Gaussian upper boundary is $B=\exp[-(\operatorname{erf}^{-1}A)^2]$. Varying the coherent position mean at fixed momentum realizes every smaller positive $B$. Zero belongs to the closure of observable pairs. This is an upper test at specified quadrature bias. [Genoni et al.](https://arxiv.org/abs/1304.3340) give a complementary lower test on the Wigner value at given energy. The two hypotheses on available data differ. No priority claim is intended.

### Arbitrary common input at half transmission

Vacuum density is $g(p)=e^{-p^2}/\sqrt\pi$. The measured momentum is $(p+p_{\rm vac})/\sqrt2$. Conditional on input momentum $p$, the ideal sign has mean $u=\operatorname{erf}p$. The same density-pairing argument gives an odd effective response $a(u)$ with $|a(u)|\le |u|$ after reversal. Binomial thinning gives output parity $(1-2\eta)^n$ on input number $n$. Phase covariance eliminates off-diagonals. Thus at $\eta=1/2$ parity pulls back to the vacuum projector. For smaller transmission prepend a common attenuator with transmission $2\eta$.

Purify the input and write its vector-valued momentum amplitude as $\sqrt{g(p)}F(u)$. With uniform expectation on $[-1,1]$, $du/2=g(p)dp$. Put $f=\|F\|$. Then

$$E f^2=1,\qquad A=E[a(u) f(u)^2],\qquad B=\|E F\|^2\le(E f)^2.$$

For each $u>0$ sort the two nonnegative values of $f$ at $\pm u$, placing the larger at $+u$. This measurable rearrangement preserves $E f,E f^2$ and gives $A\le E[u f_{\rm sorted}^2]$ by $a(u)(r^2-s^2)\le u|r^2-s^2|$. Drop the subscript after sorting. For $L=t\coth t>t$,

$$E[(L-tu)^{-1}]=\frac{1}{2t}\log\frac{L+t}{L-t}=1,\qquad (Ef)^2\le E[(L-tu) f^2].$$

This proves the ceiling. The scalar input $F(u)=\sqrt{L^2-t^2}/(L-tu)$ is normalized and attains equality for ideal sign at half transmission. The extremal pair is

$$A=\coth t-t\,\mathrm{csch}^2t,\qquad B=t^2\,\mathrm{csch}^2t.$$

The derivative of $A$ is $2(t\coth t-1)\mathrm{csch}^2t>0$. The limits are 0 and 1. Reflect to cover negative $A$ and use vacuum at zero. For any interior $A$, take a real smooth odd bump about $u=A$ supported strictly inside the interval and normalize it. Its vacuum mean vanishes and its squared density has mean $A$. Mixing with the extremizer of the same $A$ fills the entire vertical interval from zero to the upper boundary. Thus the two upper curves describe the full observable regions up to closure for ideal detectors. At fixed smaller transmission the upper curve is only an outer bound.

Displacing after half loss is equivalent to displacing before loss by $\sqrt2$ times the amplitude. Consequently **every displaced output parity** is a coherent-state population of the input. This proves nonnegative Wigner function everywhere at half transmission, independently of the example. Positive Wigner functions alone do not imply a mixture of physical Gaussians.

## A finite preparation and an independent check

Use the normalized input momentum wavefunction

$$\psi(p)=\sqrt{8g(p)/391}\,(3+4p+4p^2+p^3).$$

Its number coefficients in the $i^n|n\rangle$ basis are $(10\sqrt2,11,8,\sqrt6)/\sqrt{391}$, with mean occupation $267/391$. This is a specified target state. A source that produces it has not been demonstrated. The cubic was chosen by exploring low-degree polynomials before specifying a prospective test.

Let $m_n=\int p^n g(p)\,dp$ and $I_n=\sqrt{2\pi}\int p^n g(p)\operatorname{erf}p\,dp$. Odd $m$ and even $I$ vanish. Starting with $m_0=I_1=1$, integration by parts gives $m_{2k}=(2k-1)m_{2k-2}/2$ and $I_{2k+1}=kI_{2k-1}+m_{2k}/2^k$ for $k\ge1$. Squaring the cubic and contracting these moments gives

$$A=\frac{744}{391\sqrt{2\pi}},\quad B=\frac{200}{391},\quad W-G(3/2)=0.00863226762\ldots.$$

An independent replay exponentiates a two-mode beam-splitter generator, traces out the environment and integrates the output Hermite density. Total number conservation makes occupations 0 through 3 per mode sufficient. Both moments agree within $2\times10^{-13}$. A third calculation integrates the analytic saturating state as a check on the extremal value.

### Which existing simulations does this test?

The [spin–oscillator film](README.md) starts even under $Z\Pi_x\Pi_y$. Its Hamiltonian commutes with that symmetry because each momentum and $X$ change sign together. After discarding the spin and second mode, the first mode commutes with parity. Centered loss preserves that symmetry. Therefore **every reversed quadrature response has $A=0$**. At half transmission $0\le B\le1$. A coherent output displaced only in position by $\sqrt{-\log B}$ matches both means for $B>0$. For zero use the limiting sequence. This conclusion holds for each elapsed time separately. A single model of the entire controlled evolution would need additional constraints. Visible fringes in spin-conditioned data do not confer a violation on this spin-free protocol.

## Attempts to defeat the inference

**Offset with no reversal.** A coherent output of mean momentum $z=\sqrt{-\log B}=0.8187735911$ and zero position mean gives the target parity. Return the sign of $P+d$ with $d=\operatorname{erf}^{-1}A-z=0.01050131276$. This matches **both** target means exactly. A common coherent input at half loss suffices.

For Gaussian components with momentum variance at least $v_0$, a fixed offset of either sign bounded by $d_0$ gives $A\le\operatorname{erf}(y+\delta)$ with $\delta=d_0/\sqrt{2v_0}$. For $z>0$ set $t_z=\sqrt\pi\, z e^{2\delta z+\delta^2}$. The function $t_z\operatorname{erf}(y+\delta)+e^{-y^2}$ attains its maximum at $y=z$, since its derivative has the sign of $z e^{2\delta(z-y)}-y$. This linear bound survives mixing. At the target $B=e^{-z^2}$ it forces $A\le\operatorname{erf}(z+\delta)$. The coherent offset is therefore minimal for coherent mixtures. For Gaussian **inputs** through half loss, $v_0=1/4$ gives a necessary offset of at least 0.00742554946. This latter floor is not asserted sharp. An arbitrary Gaussian output without a variance floor has no such uniform tolerance.

**Reversal and its failure mode.** With the same coherent mimic and fixed offset, reversal lowers its score to 1.641086193. The cubic still scores 1.648342590 at offset 0.05 and 1.642850680 at 0.10, falling to 1.633744834 at 0.15. These are quadrature calculations. Protection of the null need not preserve detection power. If the detector learns $R$ separately and changes its offset to $Rd$, the exact mimic returns. Even vacuum can give $W=2.5$ if the detector simply reports $R$ before the trusted sign correction. The flag must be physically isolated from the electronics and source. An untrusted device cannot establish isolation from these two outcomes.

**Setting dependence.** If two premeasurement states separately satisfy one null but differ by trace distance $D_{\rm tr}=\|\rho-\sigma\|_1/2$, and the two mean readout errors are bounded by $\epsilon_A,\epsilon_B$, the corresponding ceiling increases by at most

$$t\epsilon_A+\epsilon_B+2\min(t,1)D_{\rm tr}.$$

Compare to using the same state on both settings, choosing the cheaper of the two replacements. With zero readout error the target requires at least 0.00431613 trace distance to explain the excess this way within the Gaussian null. This is a necessary budget, not an estimate of actual leakage.

**Unrestricted classical record.** Before the setting is chosen, draw two independent signs with positive probabilities $(1+A)/2$ and $(1+B)/2$. Report the requested stored sign. This reproduces all reported binary marginals. There is no Bell claim and no identification of microscopic reality. The calibrated response and the physical constraint on preparations are doing essential work.

## Prospective test of the Gaussian ceiling

Use a fresh independent setting draw on each trial with probability $3/5$ for the corrected quadrature answer and $2/5$ for parity. The single resulting bit is positive with probability $p=(1+W/2.5)/2$. Under the conditional Gaussian null even with past-dependent preparations, $p\le p_0=0.82831$ by the outward bound in the replay. Fix $q=0.83$. Starting at wealth 1, multiply by $q/p_0$ for a positive result and $(1-q)/(1-p_0)$ otherwise.

The one-step conditional mean multiplier is at most 1. By the [nonnegative supermartingale crossing inequality](https://arxiv.org/abs/1808.03204), ever reaching 1,000 has probability at most 0.001 under this null. At exactly two million trials the wealth reaches that threshold for at least 1,658,892 positives. At independent success probability 0.83 the fixed-time power is approximately 98.15% by the binomial tail. This is a design calculation. It assumes no data-dependent tuning of sign, settings or score, no discarded trials and ideal parity. Any allowed residual systematic budget must enter the null **before** setting the betting ratios. This test targets $G$ alone.

## Verification scope

- [BinaryPointer.lean](BinaryPointer.lean) verifies the calculus bound from an integral definition, the covariance inequality, finite mixing, a polynomial majorant and the strict rational separation $G(3/2)<1.644<1.65<W$ **given the displayed moment formulas**. The sharper decimal design uses Arb. The proof also verifies the scalar common-input inequality via [HalfLoss.lean](HalfLoss.lean), the shifted supporting line, reversal and sorting inequalities, the setting-error budget and one-step betting inequality.
- The optical pullback, vector purification, integration of the paired inequalities, attainment, moment recurrence, symmetry argument and application of the probability theorem are mathematical arguments here. They have not all been formalized. The replay uses rational moments and 160-bit Arb enclosures. Beam propagation, quadrature and binomial power are floating-point cross-checks.
- Run `python -BO binary.py` with NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0. Run `python -BO check_odd.py PATH_TO_MATHLIB --binary` with a built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Lean 4.19.0. The checker builds in a temporary directory and checks the printed axiom dependencies. Outputs are written in the working directory.
