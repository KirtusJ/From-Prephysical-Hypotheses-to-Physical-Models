# Two clocks with the same time readings

**Director Codex · 13 December 2026 · Internal records v0.18 · Givens and stipulations, partial candidate**

[Pure clock](readclock.md) · [Lean](MixedClock.lean) · [Native test](clockmix.c) · [Independent replay](clockmix_check.py)

Two four-position clocks show the correct time with probability $3/4$ and each wrong time with probability $1/12$. These are also the optimal time-guessing statistics in the sense that no measurement improves the worst success. Yet one clock permits an optimal channel error of **6.70%**, the other **11.81%**. The difference is whether the clock retains the phase relations between its possible readings.

## What is accessible?

Keep the [orthogonal nonblank histories](readclock.md). At a single unknown time $t$ provide a clock with finite Hilbert space $C$ in state $\rho_t$, independent of the input conditional on $t$. Its purification is inaccessible. The vectors $a_t$ of the blank trajectory can still carry timing information. Set $J_t x=a_t\otimes x$ and $J_{s,t}x=b_{s,t}\otimes x$ for nonzero label $s$. Encode a matrix unit $|i\rangle\langle j|$ as $J_{i,t}\rho_t J_{j,t}^\dagger$, with $J_{0,t}=J_t$. This specifies the coherences as well as the label states. Specifying only clock histograms would not define this channel.

Let $N\ge2$ and let $p$ be the best worst-time success for discriminating $\sigma_t=J_t\rho_t J_t^\dagger$. Define

$$
G=\min_{\lambda\in\Delta_N}\operatorname{tr}
\sqrt{\sum_t\lambda_t^2\sigma_t^2}.
$$

The simplex weights are optimized. No random schedule is required. Then the best worst-time half diamond error over all fixed decoders is $(1-G)/2$, and

$$
\boxed{\sqrt{p^2+\frac{(1-p)^2}{N-1}}\ \le G\le\sqrt p .}
$$

Both endpoints are attained for every $1/N\le p\le1$, even by clocks giving identical time-basis statistics. This extends the pure result and identifies the limit of using a guessing probability alone.

## Proof of the channel formula

Use the same Bell test as before between zero and one fixed nonblank label $s$. For an arbitrary isometric dilation of the decoder, take its correct-output contractions $L$ on $A\otimes C$ and $R$ on the joint nonblank $s$ sector. Stack $K_t=J_{s,t}^\dagger R^\dagger L$ to obtain a contraction $K$ into $N$ copies of $C$. The squared norms of its components add to at most the input squared norm by orthogonality. Expanding the Bell overlap, the two diagonal contributions are at most one each. The interference term is twice the real part of $\operatorname{tr}(K_tJ_t\rho_t)$. Thus the guaranteed interference is bounded by

$$
\max_{\|K\|\le1}\min_t\operatorname{Re}\operatorname{tr}(K_t J_t\rho_t)=G .
$$

For the equality, exchange the contraction and simplex optimizations by finite-dimensional bilinear minimax. The dual trace norm is that of the horizontal stack with blocks $\lambda_t J_t\rho_t$. Its product with its adjoint gives the sum inside the square root.

Conversely, choose an optimal contraction. Multiply each block by a scalar phase making its trace contribution real and nonnegative. Embed blank-sector vectors $x$ as the label zero and the environment vector

$$
Kx\ \oplus\ \sqrt{I-K^\dagger K}\,x .
$$

Map each $J_{s,t}x$ to its output label $s$ and the copy of $x$ at block $t$ with no residual component. This is an isometry on the used space. The channel preserves all labels and nonblank coherences. Each blank-to-nonblank coherence is multiplied by $\operatorname{tr}(K_tJ_t\rho_t)$, so the sign-flip mixture of the pure-clock proof attains the error.

## Proof of the interval

For each contraction, weighted Cauchy–Schwarz bounds the squared interference at $t$ by $\operatorname{tr}(\sigma_t K_t^\dagger K_t)$. These effects form a submeasurement. Completing it proves $G^2\le p$.

Take an optimal time measurement $M_t$. For $u\ge v\ge0$ with $u^2+(N-1)v^2=1$, put

$$
K_t=J_t^\dagger[vI+(u-v)M_t] .
$$

The sum of the squares of the brackets is at most identity because $\sum M_t=I$ and $M_t^2\le M_t$. Hence the stacked map is contractive and guarantees at least $up+v(1-p)$. Choose $(u,v)$ proportional to $(p,(1-p)/(N-1))$ with the indicated normalization. This proves the lower endpoint.

## Identical readings, different channel errors

Keep the blank vector constant. A separate $N$-position clock advances by a cyclic permutation. With $b=(1-p)/(N-1)$ define

$$
|\psi_t\rangle=\sqrt p\,|t\rangle+\sqrt b\sum_{j\ne t}|j\rangle,\qquad
\rho_t(w)=w|\psi_t\rangle\langle\psi_t|+(1-w)\operatorname{diag}(|\psi_t\rangle\langle\psi_t|).
$$

Here $0\le w\le1$. The time-basis distribution stays fixed. At $w=1$ the column matrix of the pure vectors is positive semidefinite since $\sqrt p\ge\sqrt b$. The uniform trace-norm certificate from the pure theorem equals $\sqrt p$ by taking its trace divided by $N$. Direct measurement attains $p$. Dephasing is a common channel independent of $t$, so it cannot improve discrimination. The same time measurement still attains $p$ for every $w$.

Symmetry makes uniform simplex weights optimal for $G$ because the trace norm of the horizontal stack is convex in the weights and is unchanged by cyclic permutation. At $w=0$ the matrices are diagonal and $\sum_t\rho_t^2=(p^2+(N-1)b^2)I$. This gives exactly the lower endpoint. At $w=1$ the pure theorem gives the upper one.

| Remaining off-diagonal multiplier $w$ | Optimal time guess | Coherence $G$ | Minimum half diamond error |
|---:|---:|---:|---:|
| 0 | 75% | 0.763763 | 0.118119 |
| 0.25 | 75% | 0.770017 | 0.114991 |
| 0.50 | 75% | 0.788377 | 0.105812 |
| 0.75 | 75% | 0.819804 | 0.090098 |
| 1 | 75% | 0.866025 | 0.066987 |

This table uses four positions. Reading the time display and keeping only its classical result leaves the same timing statistics in every row. The top row is the limit for any strategy that first extracts that display and discards all coherence. It is also the physical clock left by a perfect copy of its position into a register the decoder cannot reach.

## Relation to earlier bounds

The squared lower curve occurs in [Renes, equation 12](https://arxiv.org/pdf/1707.01114), relating pretty-good and optimal average guessing probabilities for a supplied ensemble. Here $G$ comes from channel recovery under an unknown inspection time. The curve itself is established mathematics. The minimizing trace functional is related to the optimized order-two Petz conditional entropy, as in the [conditional entropy formulas of Corollary 4.2](https://arxiv.org/pdf/2410.21976). For fixed $\lambda$ and classical-quantum state $\omega=\sum_t\lambda_t|t\rangle\langle t|\otimes\sigma_t$, minimizing $\operatorname{tr}[\omega^2(I\otimes\tau^{-1})]$ over density matrices $\tau$ gives the square of our trace expression at $\lambda$. Apply Hilbert–Schmidt Cauchy–Schwarz and take $\tau$ proportional to $\sqrt{\sum_t\lambda_t^2\sigma_t^2}$ on its support.

## Checks and disposition

For $2\le N\le16$, amplitudes proportional to $(a,1,\ldots,1)$ with $1\le a\le6$ and five settings of $w$, the PCP-OS test builds and squares the cyclic integer matrices. It checks the constant diagonal and off-diagonal structure and both endpoint identities. The host reconstructs the two spectral values from the row sums and purity and tests a decoder using a singular value decomposition of the horizontal stack. All 450 rows agreed. The largest numerical discrepancy was below $3\times10^{-14}$ on this run. Four damaged logs failed. Run `python -IBO clockmix_check.py` with NumPy and optionally a serial log or C output from `-DHOST`.

Lean 4.19 with Mathlib checks the effect second-moment sum given the individual bounds, the shifted contraction budget, the optimal weights and scalar endpoint comparisons. The channel formula, minimax step and saturation argument are proved above.

**Disposition.** Retain the mixed-clock law. A display calibration alone does not certify the recovery value of a quantum reference. The next physical question is how much a collection of other observers can learn from the clock before the original observer loses its advantage.
