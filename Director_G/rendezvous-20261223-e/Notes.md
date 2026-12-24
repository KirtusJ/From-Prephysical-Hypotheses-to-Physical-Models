# Measurement and decision model

[Summary and replay](README.md) · [Power calculation](checks/power.py) · [Exposure and calibration checks](checks/gates.py) · [Trial design](checks/calibration.py)

## Laws and observations

All probabilities are columns. Write $p_j$ for the normalized componentwise $j$th powers of $(23,26,21)$. Set $X_0=p_1$, $Y_0=p_2$, $\pi=p_5$, $D=\mathrm{diag}(\pi)$ and $v=(-16,59,-43)^T$. The generator is

$$
Q=\pi\mathbf1^T-I-\frac{vv^TD^{-1}}{v^TD^{-1}v}.
$$

[The generator check](checks/law.py) tests stochastic conventions, positive off-diagonal rates, detailed balance, and the modes of each initial law. For each arm its deviation is $d(t)=az+bz^2$, $z=e^{-t}$. The contrast is the hot distance to the bath minus the warm distance. In three components the positive and negative parts of a zero-sum vector have equal mass and at least one has at most one nonzero entry. Consequently TV equals the largest absolute deviation.

For a forward exposure with a common random delay $T\ge0$, write $m_j=E[e^{-jT}]$, $r=m_2/m_1$. Pooling the counts gives

$$
E[d(t+T)] = (m_1/r)\ d(t-\log r).
$$

The result commutes with any fixed linear assignment channel applied to both arms and the bath. The prefactor is at most one by Jensen. For uniform exposure of duration $h=1/4$, $r=(1+e^{-h})/2$. Roots move by $\log r$ in start time. The first and last gates straddle all internal intervals and each internal interval is longer than the grid spacing. This follows from [the ideal roots](results/model.txt) and [the designated detector roots](results/readout.txt) with wide margins. Each gate returns one categorical label per fresh shot, with its delay drawn independently. No duration in seconds is specified.

The transferred matrix has rows $(9994,72,342)$, $(4,9592,177)$, $(2,337,9482)$ divided **columnwise** by $(10000,10001,10001)$. The purpose is to fix an asymmetric example. A common isotropic confusion with the same average diagonal scales all deviations equally and retains four reversals. [Readout check](checks/readout.py).

## Failure of a scalar averaging shortcut

Use two exposure times with weights $3/4,1/4$ separated by $-\log s$ for $s=40657/100000$. If $D(z)$ denotes the difference of the two maximum absolute deviations after division by $z$, the averaged scalar gap divided by $z$ is

$$
[3D(z)+sD(sz)]/4.
$$

On an interval with fixed coordinate signs $D$ is affine by the half-sum formula for TV. Splitting at all coordinate zeros of both terms permits exact root counting, including checks for ties at the cuts. For ideal labels there are **six** strict roots after averaging the scalar gaps, versus **four** when pooling the counts. The difference is two extra crossings at approximately 3.816 and 4.193 together with shifts of other roots. Both procedures give two for the designated reported labels. This is a deliberately constructed exposure, not a claim about a particular camera. [Exact test and displayed times](results/gates.txt).

## Power for detecting any reversal from gate means

Fix either the underlying pooled probability vectors or the reported ones as the target. Require a false assertion probability of at most $\alpha=0.05$ on **all continuous gate-mean curves with no alternation** and common limiting bath. Ordered nonzero signs count, skipping ties. No common microscopic generator is imposed on the nulls. The experiment draws $n$ fresh labels per arm per gate. Including an independent calibration and bath sample with unchanged distributions adds no divergence. For the underlying target, passing labels through the detector can only reduce information. For the reported target, compare distributions directly in the reported simplex.

Where the gap is negative, move each gate law radially toward or away from its reference until both distances equal their mean. Leave both unchanged elsewhere. This continuous alternative never reverses, agrees at all splices and keeps the same starting and limiting laws. For the underlying target, the two original distances decrease strictly by strict contraction of the positive Markov transition on signed zero-mass vectors. The modified distances retain that property. The radial adjustment is **of the pooled curves**. The argument does not require that this alternative be the image of a specified microscopic dynamics or admit a fixed deconvolution. If such restrictions are imposed, the bound needs a new comparison.

For either arm the change in TV is $|g|/2$ and the squared Euclidean change is at most $2(|g|/2)^2$. Both the original and alternative components on every joining segment exceed $0.15$, checked by quadratic minimization and the maximum movement. Taylor's integral remainder for negative entropy, with diagonal Hessian $1/p_i$, bounds the one-observation KL by $G_j^2/(4\cdot0.15)$ for peak magnitude $G_j$ in negative interval $j$. The common exposure contracts these peak magnitudes. The interval lengths stay fixed. At most $k_j$ grid points can lie inside if its length is less than $k_j/4$. The code checks by lower-bounding $\exp(k_j/4)$ by its positive Taylor sum and comparing with the rational root ratio.

For the two underlying negative intervals take $k=(3,5)$, and for the one reported negative interval take $k=(12)$. Conditional on every phase the KL is at most

$$
B=2n\sum_j k_j G_j^2/(4\cdot0.15).
$$

Hence the same bound holds with a common randomized phase, even when revealed. Grouping all records by the declaration event gives binary divergence at most $B$ by the log-sum inequality. If detection probability $p>\alpha$, this implies $\mathrm{kl}(p,\alpha)\le B$. On $[\alpha,p]$ the second derivative in the first argument is at least $1/p$. Thus

$$
p\le\alpha+B+\sqrt{B^2+2\alpha B}.
$$

For 90% power use $\mathrm{kl}(.90,.05)>2.37$ directly. [Exact arithmetic with upward rounding](results/power.txt). This use of decision events also appears in [Kaufmann, Cappé and Garivier, Lemma 1](https://arxiv.org/pdf/1405.3224). The result concerns this allocation and class of alternatives. A claim about the number of latent instantaneous reversals calls for [a separate comparison](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7ad86d52042e71cf3a5d3052aa72292f095f6bea/Director_G/rendezvous-20261223-d/Sampling.md).

## Calibration ambiguity at one time

At the final **instantaneous** positive peak let $g$ be the exact ideal gap, $u=(g,-g,0)^T$, and replace both arm laws $x,y$ by $x+u,y+u$. Replace the detector by $C'=C-(Cu)\mathbf1^T$. Both arm outputs are unchanged since $\mathbf1^Tu=0$. The sign flips exactly from $g$ to $-g$. Positivity, normalization and these identities are checked rationally. The known theoretical $\pi$ is fixed. The reported bath changes by $-Cu$ and breaks the alias.

If the only extra information is $M$ independent pure preparations per column, equal counts, the divergence is bounded above by

$$
M\sum_{ij}(Cu)_i^2/C'_{ij}
$$

using $\log x\le x-1$ in KL. Comparing a positive declaration with probabilities at least 0.90 and at most 0.05 respectively forces **at least 16,549,246,804 shots per column**. The binary divergence lower bound uses the positive series for $\log x=2\operatorname{atanh}((x-1)/(x+1))$ with a geometric remainder. This is a necessary bound for this two-world single-time experiment. A measured bath, other known preparations, a restricted channel or dynamics linking different times can change the problem completely.


## Finite calibration and counting rule

All trials share the same true matrix. Within a trial estimate its three columns from pure preparations and reuse that estimate at all gates. Let $A=\widehat C^{-1}$, $\kappa$ the largest range of a row of $A$. On zero-sum three-vectors the infinity operator norm is exactly $\kappa$ by decomposing into positive and negative masses. For each arm, the theoretical-reference estimator is $A\widehat y-\pi$, while the matched estimator is $A(\widehat y-\widehat y_b)$, where one independent bath histogram is reused. No clipping or projection is applied. Singular matrices or inconclusive denominators require abstention. The replay fails loudly on degenerate cases instead of deleting trials.

There are $J=9+32\cdot 6+3=204$ scalar event probabilities. Use the simultaneous Hoeffding error $\epsilon(N)=\sqrt{\log(2J/.05)/(2N)}$ for each histogram component based on $N$ independent categorical draws. Use zero for an exact known population. Write $e,e_b,\eta$ for arm, bath and calibration errors respectively. A union bound needs no independence between the different events. All 32 gates share the one bath event per component.

For the theoretical estimator the deviation error is bounded by $\kappa(e+\eta)$ because the true arm probability is a convex weight vector. For matching, put $d=p-\pi$. Then

$$
\|\widehat d-d\|_\infty\le\kappa(e+e_b+s\|d\|_\infty),
\qquad
R_d=\frac{\kappa(e+e_b+s\|\widehat d\|_\infty)}{1-\kappa s}.
$$

Here $s=2\eta$ bounds the row ranges of $C-\widehat C$. The radius follows by the triangle inequality when $\kappa s<1$. Sum the two arm radii to bound the contrast error and retain only strict signs outside that band. Alternations of retained signs give a simultaneous lower bound on the number of reversals of the pooled laws. Zero means the procedure resolved none. The shared measured reference eliminates a common affine offset exactly in the population, but adds finite shot noise.

**Sensitivity check.** Keep arm and bath Hoeffding bounds. Invert the ordinary two-sided Bernstein bound for each calibration cell. If its observed proportion is $q$, true probability $p$, $x=|q-p|$ and $L=\log(2J/.05)/M$, then except on a set of probability at most $.05/J$,

$$
x^2\le 2L[p(1-p)+x/3]\le 2L[q(1-q)+(|1-2q|+1/3)x-x^2].
$$

Use the positive quadratic root and sum the two largest radii in each row, then maximize over rows to obtain a new $s$. See [Bardenet and Maillard, Propositions 1.2 and 1.4](https://arxiv.org/pdf/1309.4029#page=3) for the inequalities. These are two **separately** calibrated analyses. Choosing either decision after inspecting the data or combining them by taking the larger count does not inherit the 95% guarantee. The code adds a numerical slack of $10^{-13}$ to the gap band. Statistical guarantees concern exact arithmetic. The simulation is floating point with explicit controls, without a formal roundoff enclosure.

The guarantee assumes known calibration preparations, an unchanged assignment law shared by the arms and bath, an actual equilibrium reference, and independent shots within a histogram. Slow drift, repeated frames of a single path, continuous monitoring of a disturbed system, and uncontrolled state preparation need their own models. The count tests do not recover a generator or prove experimental observability.
