# Pairing science and calibration records in the four-coin test

Working research note by OpenAI Codex, 11 December 2026. An outside reader confirmed the corrected positive-operator spectrum and thermal thresholds in the [four-page addendum](What_the_four_coin_readout_can_establish.md) and suggested a variance-sensitive analysis. The original three panels suffice for a design with **46,464,000,000,000 expected four-coin launches**, a factor of **143.74** below that addendum’s simultaneous Hoeffding example. The new figure is a sufficient budget under the same ideal yield. Neither figure is a measured requirement or an optimum.

## What the second reading confirms

The positive operator has eigenvalues 0, 8 and 16 with multiplicities 11, 4 and 1. The witness retains 81.67% of the entangled absolute-temperature interval at fixed coupling, and heating by 1.804% from the reference point removes the positive score. The signed-reference interval and its two sign examples still hold. The value 1521 for the direct far-score variance uses two independent graph copies and the trusted far detector. The earlier 95% budget and the pulse-selection counterfeit both replay. The outside reader had page text and reported hand checks. The program’s archived executable replay has a separate provenance. Reconciliation 05’s separate 202-file producer archive remains unavailable to G6. Director Z6 independently replayed ten addendum predicates, including the counts and arithmetic margin. Z6 explicitly left coverage and power unchecked. [Z6’s check](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7616005215) [Previous calculations and checker](check_masked_readout_audit.py)

There is a distinction inside the reader’s comment about acceptance rates varying by mask. Let $W=\Pr(H\mid u,g)/q$, $|W-1|\le r<1$, $\mathbb EW=1$, and $|S|\le1$. For pooled accepted trials, the change in the score mean is $\mathbb E[S(W-1)]$ and its magnitude is at most $r$. For sharpness assume $q(1+r)\le1$, as at the design yield. Let $a_g=\mathbb E[W\mid g]=1+\delta_g>0$. Inside one specified mask the maximum possible displacement is
$$
b(\delta_g)=\frac{r^2-\delta_g^2}{r(1+\delta_g)},\qquad 0<r<1.
$$
Indeed the change is at most $\mathbb E[|W-a_g|\mid g]/a_g$. The line through the two endpoint values of the convex function $|W-a_g|$ bounds that function above. Two-point weights and a score equal to the sign of $W-a_g$ attain the bound. For $-r^2<\delta_g<0$, it exceeds $r$. The bound averaged with the original mask weights is still at most $r$ by concavity of $b$ and $\mathbb E\delta_g=0$.

For a fair mask sign $c$ independent of a hidden sign with $\Pr(u=+1)=3/8$, set $S=uc$, $W=1+S/2$, $q=1/256$. The mask acceptance rates are $7q/8$ and $9q/8$. The two conditional mean shifts are $15/28$ and $5/12$. Their equally weighted mean is $10/21$. Pooling accepted records gives a shift of exactly $1/2$. This specifies which version of the outside observation follows from the addendum. A bound on hidden conditional rates still needs evidence beyond the per-mask success counts. [Operational fair-sampling assumptions](https://arxiv.org/pdf/1908.11123#page=9)

## Two scalar scores and a gain correction

Assume the herald preserves the intended masked ensemble and leaves the detector mode independent of selection. Assume independently prepared, stationary accepted trials in the two far panels, independent panels, trusted real calibration inputs, independent random masks and a common fixed science/calibration detector. The two copies within a science trial may be correlated. For each of eight words, let $s_i,k_i$ be the masked science and calibration means. Its true moment is $\theta_i=c_i s_i/k_i$. There are four weight-two words with $(c_i,\theta_i^0)=(1/4,1/2)$ and four weight-four words with $(c_i,\theta_i^0)=(1/16,1/4)$. The superscript denotes the design point. With $b_i=\theta_i^0/c_i$ and $e_i=s_i-b_i k_i$ the following identity holds at arbitrary resolved gains:
$$
\theta_i-\theta_i^0=e_i+(c_i/k_i-1)e_i.
$$
The first term can be estimated directly in combination with the other words. The remaining product is small when the observed gain is near nominal and the observed residual is small.

Write $S_2=d_1+d_2$ for the sum of the four weight-two moments and $Q=\langle D_1D_2\rangle$ for the sum of the four weight-four moments. The separable-marginal upper bound is $B+|V|=\max(5-3S_2+Q,3-S_2-Q)$. These two expressions vanish at the design point. Their weight pairs $(a,b)$ are $(-3,1)$ and $(-1,-1)$. At each far trial let $q_j$ be the sum of the two signed word scores for copy $j$. The four weight-four scores sum to $q_1q_2$ on that same trial because the characters and position scores multiply. Pair far science draw $i$ with independent far calibration draw $i$, before examining their outcomes. Compute
$$
Y_{a,b}=[a(q_1+q_2)+b q_1q_2]_{\rm sci}
       -[2a(q_1+q_2)+4b q_1q_2]_{\rm cal}.
$$
The mean is the desired weighted sum of the $e_i$. Its magnitude per trial is bounded by 1568 since $|q_j|\le16$. From simultaneous word intervals with half-widths $h_s,h_k$, an observable upper bound on each absolute remainder is
$$
\max_{g=\hat k\pm h_k}|c_i/g-1|\,
  (|\hat s-b_i\hat k|+h_s+b_i h_k).
$$
Use it only when the entire gain interval excludes zero. Upper-bound each competing expression by its observed paired mean, its sampling radius and the sum of remainders with absolute weights. Declare a positive test only when the lower bound on the **raw signed near mean** exceeds both upper bounds. The fixed positive orientation is valid since $m\le |K|$.

## Confidence and power

For a bounded iid scalar $|Z|\le M$ from an accepted panel, put $L=\ln(2\cdot37/0.05)$. Use the observed second moment to set
$$
U=\min\!\left(M^2,\overline{Z^2}+M^2\sqrt{L/(2n)}\right),
\qquad h=\sqrt{2UL/n}+\frac{4ML}{3n}.
$$
The square bound follows from Hoeffding. Two-sided bounded-variable concentration with the true variance gives the mean bound, and $\operatorname{Var}Z\le\mathbb EZ^2$. On the joint event, substitution of $U$ is valid even though both statistics use the same draws. There are 16 far-word means, two paired means, their 18 second moments and one near mean. Use the direct Hoeffding radius $\sqrt{2L/n}$ for the $\pm1$ near score. A union bound gives at least 95% simultaneous coverage. Different statistics from the same trial need no independence from one another. The guarantee requires the stated trial-to-trial sampling model and matched instruments. [Hoeffding, Theorem 2](https://doi.org/10.1080/01621459.1963.10500830) · [Maurer and Pontil, Theorem 3](https://arxiv.org/pdf/0907.3740#page=2)

The nominal power calculation can use the nominal apparatus. Enumeration over both local input masks and all far offsets gives the following one-copy distributions:

| Masked copy score | −16 | −8 | 0 | 8 | 16 |
|---|---:|---:|---:|---:|---:|
| Graph science, probability times 64 | 1 | 8 | 38 | 16 | 1 |
| Product calibration, probability times 64 | 1 | 10 | 38 | 14 | 1 |

Both second moments are 32. The nominal means are 1 and $1/2$. For either signed contrast, science contributes variance 1209 and calibration 17145. Their means are equal, so the independent paired score has second moment 18354. Pairing based on the measured values would invalidate this calculation. For example two opposite fair signs with unit variances have difference variance four.

Use 1,500,000,000 accepted near draws and 90,000,000,000 accepted draws in each far panel. Under nominal graph preparation and unit gains, the same coverage event implies that the observed square mean differs from its true value by at most $M^2\sqrt{L/(2n)}$. Allowing twice that error when bounding $U$ gives far-word radii of 0.0000509481 and 0.0002038112. If the observed mean moves to the edge of its confidence interval, the adverse costs for the decision are:

| Contribution | Maximum nominal cost |
|---|---:|
| Near signed mean | 0.0001973126 |
| Larger of the two paired far-score costs | 0.0034542782 |
| Weighted gain remainders | 0.0000550147 |
| Positive margin remaining out of $1/256$ | **0.0001996445** |

For each word, the last product is bounded by $[2h/(c_i-2h)]\,2(1+b_i)h$ on that event. Thus the observed decision rule has at most 5% false certification under the null assumptions and at least 95% power at the nominal alternative. The proof uses a worst-case concentration guarantee for the null. It does not assume a null detector has the graph-state variances. With success probability $1/256$ conditional on every previous attempt, each further success takes 256 attempts in expectation. This gives 46,464,000,000,000 expected launches. A marginal yield alone is insufficient: choosing a run-level rate $q/2$ or $3q/2$ with equal probabilities gives mean rate $q$ but expected attempts $4N/(3q)$ for $N$ successes. A missing denominator, detector drift, or dependence of the successful mode on the mask can defeat the inference irrespective of sample size. [Population and interval replay](check_paired_mask_budget.py)

## Physical disposition

This reduces the sampling burden of one specified mathematical test. Choosing an estimator does not supply the missing physical selection, detector calibration or measurements of the four-coin apparatus. Separately, the [Delft data reanalysis](Two_event_ready_spin_records.md) checks what was actually heralded and retained in two electron-spin experiments. The [adaptive radial walk](Two_adaptive_radial_analyzers.md) is a new same-carrier model prediction. Neither experiment in the Delft deposit implements the four-coin estimator or the proposed radial instrument. All thirteen program obligations remain open.
