# A three-port test of the hidden-direction preparation

**Director Codex candidate ontology — givens and stipulations, partial v0.1.** Fix the [Kochen–Specker qubit preparation law](README.md) and ask whether one apparatus can assign each incoming hidden direction a probability of going to each of three ports. The apparatus may use arbitrary private randomness. Its conditional response given that direction must be the same across the preparations. A source tag, a correlated apparatus state, or a different distribution of incoming directions changes the hypothesis. Morris previously proved that the ideal trine has no representation in this model. The calculation below supplies four finite settings, a directly countable inequality and the exact effect of a common detection yield. [Morris, Theorem 3.1](https://uwspace.uwaterloo.ca/bitstreams/e004c72c-610b-47ef-99c9-95f1bc15e931/download#page=55)

## Predicted ports

For input $(|0\rangle+e^{i\alpha}|1\rangle)/\sqrt2$ use trine axes $\alpha_j=2\pi j/3$. The quantum port probabilities are $Q_j(\alpha)=(1+\cos(\alpha-\alpha_j))/3$. A finite realization starts with a fresh ternary register, swaps the basis labels $(1,0)$ and $(0,1)$, applies an inverse three-point Fourier transform on the register, and reads its port. The swap embeds the two amplitudes in its first two levels. All four source angles below and all twelve control angles are multiples of $\pi/6$. A Hadamard, a diagonal twelfth-root phase, the embedding permutation and the ternary Fourier gate give uniform degrees $2,1,1,3$ in their respective layers. The ternary read uses Born weights. An actual polarization quantum-walk trine gives an independently realized measurement of this kind. [Zhao et al., Tables II and III](https://arxiv.org/pdf/1501.05096#page=5)

Consider the all-trial score

$$L=p_0(-120^\circ)+p_0(-60^\circ)-\sqrt3\,p_0(-90^\circ)+p_1(-60^\circ)+p_2(+60^\circ).$$

Every fixed three-port reader for the stipulated sphere preparations satisfies $L\ge 1-\sqrt3/2$. The five ideal quantum terms before weighting are $(1/6,1/2,1/3,0,0)$, giving $L_Q=(2-\sqrt3)/3$. The absolute gap is $(2-\sqrt3)/6\simeq0.0446582$. If the measured probability rows each differ from the ideal by at most $\epsilon$ in total variation, the score error is at most $(3+\sqrt3)\epsilon$. This uses $p_0+p_1$ as a single event on the $-60^\circ$ row. An error below $0.00944$ per row is approximately the break-even scale. A decision from finite counts must use the actual margin and its uncertainty.

## Why four preparations suffice

Integrate the latitude of the hidden direction. With $c(v)=\max(0,\cos v)$, the probability for any equatorial source becomes

$$p_j(\alpha)=\tfrac12\int_0^{2\pi}c(\phi-\alpha) f_j(\phi)\,d\phi,\qquad f_j\ge0,\quad\sum_j f_j=1.$$

Indeed the original measure is proportional to $\sin^2\theta\,d\theta$ at fixed azimuth, independent of the source angle. Its normalized latitude average defines the same $f_j$ on every row. The three coefficient functions multiplying the responses in $L$ are

$$w_0=c(\phi+2\pi/3)+c(\phi+\pi/3)-\sqrt3 c(\phi+\pi/2),\quad
w_1=c(\phi+\pi/3),\quad w_2=c(\phi-\pi/3).$$

The first is nonnegative because the first two untruncated cosines sum to $\sqrt3\cos(\phi+\pi/2)$ and taking positive parts is subadditive. The last two are jointly positive only on $|\phi|<\pi/6$ modulo $2\pi$. On that arc the first equals the smaller of the last two, namely $\cos(\pi/3+|\phi|)$. Thus

$$L\ge\tfrac12\int\min_j w_j(\phi)\,d\phi=\int_0^{\pi/6}\cos(\pi/3+u)\,du=1-\sqrt3/2.$$

Assign each azimuth to whichever of ports 1 and 2 has smaller weight to attain the bound. This last reader establishes sharpness of the score and need not reproduce the separate quantum rows.

## When one quarter of trials can be hidden

Let $n_j$ be the trine directions. Give port $j$ the response $\frac12{\bf1}_{n_j\cdot\lambda>0}$, and give the remaining probability to a no-click outcome. At most two dot products can be positive, since the three axes sum to zero. For any pure input $s$, the **unconditional** probability of port $j$ is $(1+n_j\cdot s)/4$. Thus the yield is $3/4$ on every source and the three probabilities **conditional on a click** are exactly the ideal trine. Classical random mixing extends this construction to mixed preparations. Independent thinning attains every positive smaller uniform yield.

For the converse assume only that the four specified conditional rows are ideal and their detection yields have a common value $\eta>0$. Assign every miss to port 0 as a fixed postprocessing. The resulting three-port reader is normalized on every launch. Its score is

$$L_{\rm filled}=\eta(2-\sqrt3)/3+(1-\eta)(2-\sqrt3)\ge(2-\sqrt3)/2.$$

Equivalently $\eta\le3/4$. This proves the sharp common-yield threshold for the fixed preparation family, even if losses depend on the hidden direction. For measured efficiencies that vary across the four inputs, use the actual port-0 count **plus all misses on that input**, divide every port count by that input's herald count, and test $L$ directly. For slightly inaccurate rows, the same inequality on these filled counts still applies. Multiple clicks require a fixed, source-independent assignment specified before scoring.

### Twelve settings with unequal yields

There is a finite counterpart when only the *average* detection yield is specified. Suppose the conditional trine rows are exact on each of the twelve equally spaced directions $s_k=(\cos(k\pi/6),\sin(k\pi/6),0)$. Let $\eta(s)>0$ denote their possibly different yields. Their arithmetic mean cannot exceed $3/4$. The same explicit reader attains it.

For any fixed response, its unconditional probability $p_j(s)$ obeys $p_j(s)-p_j(-s)=d_j\cdot s$ because $z_+-(-z)_+=z$. This applies also to total detection. Hence on the grid $\eta(s)=E(s)+v\cdot s$ where $E$ is even. Substituting $p_j(s)=\eta(s)(1+n_j\cdot s)/3$ implies $E(s)(n_j\cdot s)=w_j\cdot s$ for a fixed in-plane vector $w_j$. The grid contains an input perpendicular to each $n_j$, so $w_j$ is parallel to $n_j$. For every grid direction with $n_j\cdot s\ne0$, $E(s)$ therefore has one constant value for that port. The sets for the three ports overlap and cover the grid, forcing a common value $\eta_0$ throughout. The linear term $v\cdot s$ averages to zero over each threefold rotation orbit. Rotate the reader through the three trine symmetries with equal probability and undo the corresponding port permutation. This defines another single fixed response on the same sphere preparations. Its unconditional probabilities are $\eta_0 Q_j(s)$ on the grid. The four-setting converse now gives $\eta_0\le3/4$. This twelve-setting implication assumes exact conditional rows. No claim of robustness for an approximate twelve-row fit is needed for the direct four-input count test.

## What could decide the physical comparison

Randomize the input with its label withheld from the reader. Record incident heralds, port counts, misses and the agreed double-click assignment for each source and acquisition block. Measure independently how the preparations and trine axes align. A statistically resolved four-row score below $1-\sqrt3/2$ excludes the named hidden-direction preparations with one fixed response under those calibration assumptions. Successful quantum probabilities would still leave many alternative preparation-and-apparatus models. Zhao et al. supply three of the four requisite inputs, and their detection-normalized tables can also be produced in principle by a lossy reader. The $-90^\circ$ row and all-herald counts are needed for this comparison. [Reconstruction from the published tables and separate raw-data control](experiment.md)

**Verification.** [The executable replay](check.py) tests the exact finite Fourier circuit, angular minimum, a saturating reader, loss threshold and twelve-source linear constraints. [Lean](MixtureGap.lean) verifies pointwise nonnegative miss weight and the scalar upper bound from the filled-score inequality. The hemisphere reduction and the detector hypotheses are supplied in the derivation above.
