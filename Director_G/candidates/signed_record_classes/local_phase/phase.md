# How many synchronized preparations expose a finite clock?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Shared-time source](mean.md) · [R8, adverse reference](../../../../candidates/recurring_distinctions/README.md) · [Lean](PhaseGrid.lean) · [PCP-OS](phase.c) · [Replay](phase_check.py)

Three synchronized preparations of our disconnected source cannot distinguish a uniformly sampled circle from an equally weighted regular octagon. **Every possible joint read** has the same distribution. At four preparations the two states differ. With the octagon aligned to a calibrated axis, an ordinary product of eight binary readings attains the optimal equal-prior success probability $257/512$, about **50.1953%**.

There is a sharp resource statement behind this small effect. For $b$ synchronized preparations the minimum number of deterministic angles with positive weights that exactly reproduce the circle state is **$2b+1$**.

## What is supplied

Each preparation means the entire three-plane disconnected system of the [uniform read-time experiment](mean.md#a-disconnected-construction), before any optional dephasing. The $b$ inputs are independent conditional on one common angle $\theta=2t$. The uniform circle and the finite alternative receive identical operations and access. No time labels, earlier environmental records or side information are supplied to the test.

[R8](../../../../candidates/recurring_distinctions/README.md#1-exact-specification) has an eight-phase factor. As a challenge, **add** the rule taking phase $j$ to $\theta=\delta+2\pi j/8$ and weight complete cycles equally. R8 itself does not derive this angle assignment, our three planes, their dynamics, a Born rule or a way to assemble synchronized trials. A whole-cycle frequency can be compared with this ensemble. A fresh independent random draw at each use is a stronger assumption.

The mathematics is related to [Peherstorfer on positive trigonometric quadrature](https://arxiv.org/abs/1001.2451) and the separation of discrete and continuous phase randomization in [Cao et al.](https://arxiv.org/abs/1410.3217). Our input consists of finite real factors. No optical experiment is assumed.

## Reduction to an angle ensemble

Let $v_\theta=(\cos(\theta/2),-\sin(\theta/2))$. Plane $A$ is in this state. The contact on $BT$ maps $|0,u\rangle$ to

$$
\cos(\theta/2)|0,u\rangle-\sin(\theta/2)|1,Ju\rangle.
$$

A fixed real decoder applies $-J$ on $T$ conditional on $B=1$. It recovers $v_\theta$ on $B$ and an independent mixed spectator. This equivalence preserves trace distance. The useful state is therefore $v_\theta^{\otimes m}$ with $m=2b$. For the aligned parity test even the decoder is unnecessary because it commutes with the measured $Z_B$.

In the complexified eigenbasis of $J$, the normalized symmetric vectors indexed by $j=0,\ldots,m$ have amplitudes, up to a common phase and a choice of ordering,

$$
\sqrt{p_j}\,e^{\mathrm i j\theta},\qquad p_j=2^{-m}\binom m j .
$$

The angle law $\mu$ gives matrix entries $\sqrt{p_jp_k}\,\widehat\mu(j-k)$, where $\widehat\mu(f)=\int e^{\mathrm i f\theta}\,d\mu(\theta)$. Thus matching the uniform circle is exactly cancellation of frequencies 1 through $m$. These are real states in the original coordinates and an optimal test of their difference can be chosen real.

## Exact agreement and its first failure

The continuous matrix is diagonal with $m+1$ positive eigenvalues. Each angle contributes a rank-one projector. At least $m+1$ angles are necessary, and a regular polygon with $m+1$ vertices suffices by the finite geometric sum.

At this minimum the regular polygon is forced up to rotation and permutation. The square matrix with entries $\sqrt{w_s}\exp(\mathrm i j\theta_s)$ has orthonormal rows by the moment equations. Its column norms force all $w_s=1/(m+1)$, and orthogonal columns force distinct phase ratios to be nontrivial $(m+1)$st roots of unity. For $m=6$, seven angles can therefore suffice. Eight equal-count phases are supplied in the adverse example.

For a regular grid of size $M$ the first uncancelled frequency is $M$. At $m=M$ only the two opposite corners differ from the circle state. In the symmetric basis they are $c e^{\pm\mathrm iM\delta}$ with $c=2^{-M}$. The resulting difference has eigenvalues $\pm c$ and trace distance $c$.

No other mixture of at most $M$ angles improves on this at $m=M$. A unit vector in its kernel inside the symmetric subspace has probability zero under that mixture and at least $\min_j p_j=2^{-M}$ under the circle. The regular grid achieves the smallest possible distance. This is a statement about angles with the specified conditional source. Arbitrary tables, correlated preparations or additional mixed conditional states are outside this rank count.

For even $M$ the aligned product $Z^{\otimes M}$ has conditional expectation $\cos^M\theta$. The difference in means at $\delta=0$ is $2c$, attaining the trace-distance limit for a binary test. With eight readings the circle mean is $70/256$, the octagon mean $72/256$. Choosing the octagon on positive parity gives success $257/512$. This is one equal-prior trial, without any claim about practical sample cost.

## Who supplies the angular zero?

Rotate the grid by an unknown fixed offset $\delta$. The parity difference becomes $2c\cos(M\delta)$. An offset $\pi/16$ hides the octagon from that particular eight-reading test. A single batch has no guaranteed advantage against arbitrary offset, because the uniform mixture of offsets gives the circle state exactly.

Now supply **two batches** with independently chosen grid indices, the same unknown offset, and independent uniform circle angles under the alternative. This is a separate access assumption. Let $R$ be the continuous one-batch state and $E=|M\rangle\langle0|$ in symmetric coordinates. The finite one is $R+c(e^{\mathrm iM\delta}E+e^{-\mathrm iM\delta}E^\dagger)$. Uniformly averaging the two-batch state over $\delta$ leaves a difference

$$
c^2(E\otimes E^\dagger+E^\dagger\otimes E).
$$

The trace distance is $c^2$. This bounds the worst-offset advantage of any fixed test by $c^2/2$ above chance. A concrete test attains the bound **for each offset**.

1. Choose $j=0,1,2$ uniformly, independently of the source. Use the same axis angle $\gamma=2\pi j/(3M)$ in both batches.
2. In each batch measure parity with single-factor mean $\cos(\theta-\gamma)$, using the decoded coordinates. Multiply the two parity results.
3. Choose the grid for a positive product and the circle otherwise.

Indeed, if the circle parity mean is $z_0$, the finite mean is $z_0+2c\cos(M(\delta-\gamma))$. Independent indices let us square the means. Averaging the three settings cancels the cosine and gives mean squared cosine $1/2$, so the difference in product means is exactly $2c^2$. At $M=8$ success is $65537/131072$, about **50.00076%**. A fixed relative calibration of the two tests is still needed. Independently redrawing a uniform offset per batch erases the distinction completely.

## What could fool us

- Giving each preparation an independent phase destroys the synchronized high harmonics. At $M=8$ each isolated preparation already matches the circle.
- Correlating the two indices across batches invalidates the squaring step. An R8 successor sequence cannot be called independent merely because each marginal is uniform.
- Increasing the allowed phase count after choosing a test defeats every fixed batch threshold. A mapping and a resource budget have to be specified in advance.
- Arbitrary access to a physical clock, resets and previous records can distinguish hypotheses outside this protocol. A lack of contrast here does not demonstrate a continuous underlying time.

[Lean](PhaseGrid.lean) checks the geometric cancellation and first wrap, the weighted kernel lower bound, a two-axis squared-amplitude identity and both rational success values. The tensor reduction, rank argument and three-setting minimax proof are analytic. [The guest](phase.c) sums products over all eight phases and computes the zero Laurent coefficient independently in integer arithmetic. All 153 rows through degree 16 matched a second calculation using beta moments and modular binomial sums. [The replay](phase_check.py) also checks the real decoder, compressed real states, 19 grid sizes, 152 irregular grids, the blind axis and shared versus refreshed offsets. Run **python -IBO phase_check.py** with NumPy and optionally a serial log or **-DHOST** output.
