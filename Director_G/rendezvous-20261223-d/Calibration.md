# An alternative experiment with a kinetic assumption

[Study](README.md) · [Branch calculation](checks/departures.py) · [Adverse control](checks/faults.py)

## What changes

The [direct bounds](Sampling.md) allow unknown continuous cooling curves. Here assume **exactly** the specified Gibbs starts, bath, reversible three-state generator family and rate ratio 2. Allow an unknown fast direction, written $v=(-B,1,B-1)^T$ when the second component is nonzero. The missing projective direction $(1,0,-1)$ is also tested. Restrict only to valid generators. Allow independent controlled initializations in either of the first two states. This test predicts four **latent** TV reversals indirectly. It does not measure four signs or test the assumed family.

Use the transition matrix at a frame period $\Delta$, where $z=e^{-\Delta}$ in slow units and $S=\sum_i v_i^2/\pi_i$,

$$
P(z)=\pi\mathbf1^T + z(I-\pi\mathbf1^T)+(z^2-z)vv^TD^{-1}/S.
$$

Start at label $i$. At frames $1,2,\ldots$ observe until the first label different from $i$. Let $T$ denote its ideal frame index. For a fixed period in each trial, $T$ is geometric on the positive integers. At every preceding frame the ideal process was observed at $i$, regardless of intervening transitions. Hence

$$
p_{ij}(B,z)=\Pr(\text{first observed difference is }j)
=\frac{\pi_i\pi_j S-z v_i v_j}{\pi_i(1-\pi_i)S+z v_i^2},\qquad
d_i=1-P_{ii}=(1-z)\left(1-\pi_i+zv_i^2/(\pi_i S)\right).
$$

This accounts for arbitrarily many unobserved jumps under nondisturbing point observations. It is distinct from observing the first physical jump. For instance, $p_{13}$ changes from 0.06055858 in the continuous observation limit to 0.07891006 at $z=0.9$. Treating the recorded departure as the first jump would already invalidate this test.

## Decision fixed before drawing outcomes

Require $0.89995\le z\le0.90005$, a calibrated sampling period near 0.10536 slow times. The period may differ between independent trials. Use a single period within each one. Define $p_*=p_{13}(16/59,0.9)=0.07891006324\ldots$ using the exact value. Record success if the indicated destination is reported and failure otherwise, including a fixed zero at a 500-frame timeout.

* From 260,000,000 independent starts in state 1, require the fraction reporting state 3 to fall within 0.000065 of $p_*$.
* From 1,000 additional independent starts in state 2, require the fraction reporting state 1 to be at most 0.53.
* Predict four only if both conditions hold. Otherwise withhold a decision. Neither sample is used for tuning.

The second condition is essential. At $z=0.9$, $B\simeq0.85330527$ reproduces the first probability **exactly** with zero thermal reversals. Its second probability is about 0.71885, versus 0.46981 at the intended direction. The [exact check](results/departures.txt) uses the second root of the cleared quadratic.

## Polynomial separation

Use the conservative closed interval $[L,U]=[0.2709684,0.2714827]$. The [direction tests](checks/direction.py) reproduce the signs in the [earlier argument](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/e64723f323d8ed2dacc17d855c38d773932cddd7/Director_G/rendezvous-20261223-c/Sensitivity.md) on this interval. In increasing order of $e^{-t}$, the three interior bends are the zeroes of hot 2, warm 3 and hot 1. The reduced gap signs at zero, these bends and one are $+,-,+,-,+$. After clearing positive denominators the orientation, order and sign tests are quadratic in $B$. Checking the three Bernstein coefficients of each gives strict signs on the entire interval. Thus membership suffices.

For $B\le L$ the primary probability is at least $p_*+0.000120$. For $U\le B\le0.6$ it is at most $p_*-0.000120$. For $B\ge0.6$ the secondary probability is at least 0.59. Clearing positive denominators gives quadratic polynomials in $B$, affine in $z$. At both period endpoints the check uses positive power coefficients on the two outward rays and positive Bernstein coefficients on the middle interval. The positive leading coefficient on the upper ray includes the missing direction by normalization at infinity. These are separation statements, without requiring global monotonicity. At the target the ideal primary shift is below 0.000010, and the secondary probability is below 0.48 even after the error allowance below.

## Finite detector errors and stopping

Suppose detection does not disturb the path. Conditional on the latent path, the probability of **any** erroneous observation on each frame, including a false flag or a mistaken destination together, is bounded by $2\times10^{-7}$. This is an assumption to validate on hardware. It is stronger than a session average. Replicates must be independent, including their observation errors. Errors need not be independent across frames of a trial.

Couple the recorded binary output to the ideal destination on an infinite latent sequence. If $T\le500$ and all observations through $T$ are correct, the outputs agree. Since $d_i\ge d_*=(1-0.90005)(1-\max_i\pi_i)>0.04693$, the mean bias is no more than

$$
(1-d_*)^{500}+2\times10^{-7}\,\mathbb E\min(T,500)
\le(1-d_*)^{500}+2\times10^{-7}/d_* < 0.000005 .
$$

The timeout term alone is below $3.64\times10^{-11}$. This coupling counts every relevant frame. It needs neither outcome-dependent retries nor a hidden assumption of zero censoring. At target cadence the ideal uncapped design uses about 3.43 billion expected frame reads. Even with errors a uniform upper bound on the expected total is 5.54 billion, adding up to 500 extra reads on a prior observation error. The absolute ceiling is 130,000,500,000. These are measurement counts, excluding preparation and calibration time.

## Risk and a falsifying control

Including the bias, the primary mean at the target lies within 0.000015 of $p_*$. Every invalid direction either places the primary mean at least 0.000115 from $p_*$ on a fixed side or has secondary mean at least 0.58. On the primary comparison each relevant tail is separated by at least 0.000050. For independent Bernoulli trials with possibly unequal means, the exponential moment is bounded by that of a binomial with their average mean by concavity of the log moment. Optimizing the exponential bound gives the Bernoulli relative-entropy tail. The closest means on each relevant side and both thresholds are below 0.08. Taylor expansion in the threshold with curvature $1/[p(1-p)]\ge1/0.08$ gives an exponent at least $260000000(0.000050)^2/0.16=4.0625$. More distant null means only increase that exponent. The secondary one-sided Hoeffding exponent is at least 5.

Thus false certification is at most $\max(e^{-4.0625},e^{-5})<0.01721$ for a non-four direction. Power at $16/59$ is at least $1-2e^{-4.0625}-e^{-5}>0.9588$. This is a sufficient design, with no optimality claim.

**Outside the error budget**, choose $B=0.2715$ with only two changes. At $z=0.9$, $d_1\simeq0.0758382$, $p=p_{13}\simeq0.0787189$. On each truly unchanged frame from source 1, independently report a false departure to 3 with probability $\epsilon$. Leave the other experiment alone. Then

$$
\frac{d_1p+(1-d_1)\epsilon}{d_1+(1-d_1)\epsilon}=p_*
\quad\text{when}\quad
\epsilon=\frac{d_1(p_*-p)}{(1-d_1)(1-p_*)}.
$$

This requires about 17.03 false reports per million unchanged frames. The secondary probability remains below 0.48. The timeout perturbation is still bounded by the ideal timeout probability. The same concentration argument gives false acceptance above 95.6%. This deliberately selected counterexample shows why an unaudited detector invalidates the inference. It makes no estimate of actual hardware error incidence. [Fault record](results/faults.txt).
