# Which measurements reverse their ordering during three-state cooling?

23 December 2026 · [Review question](Question.md) · [Reproduction and review record](Review.md)

The [original example](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/7bf8de64f6d891a3b9b2d98ebd0014c1b20353ea/Director_G/rendezvous-20261223-b/Thermal.md) survives an attempt to refute it. Both populations approach the same thermal equilibrium under a single reversible generator. Their total variation distances change order **four times**. Two distinct restrictions govern the interpretation. The rates must give a rather specific pair of modes. The choice of what is measured determines whether the reversals are visible at all.

| Readout applied to these same populations | Strict order changes | Times in units of the slow decay time |
|---|---:|---|
| Total variation from all three probabilities | 4 | 2.98446, 3.57514, 4.60273, 5.63987 |
| Total variation after randomly swapping reported labels 1 and 2 with probability 0.005 | 2 | [Sensor thresholds](Sensitivity.md) |
| Same sensor at probability 0.1 | 0 | |
| Absolute probability error, state 1 alone | 2 | 1.02380, 5.63987 |
| Absolute probability error, state 2 alone | 2 | 2.98446, 7.60053 |
| Absolute probability error, state 3 alone | 0 | |
| Mean energy, signed comparison | 1 | 4.57981 |
| Absolute error in mean energy | 2 | 4.57981, 9.19588 |
| Relative entropy to the bath, reverse relative entropy, squared Hellinger, Pearson chi-squared | 0 | [Uniform bound](Order.md) |
| One deliberately constructed real analytic convex divergence | At least 8 | [Exact witness](Construction.md) |

A comparison of two scalar expectations and a divergence of full populations are different measurement procedures. In particular total variation optimizes over possible events separately for each population. The optimizing event can change during relaxation. No one fixed binary detector can reproduce all four changes.

The first TV tie is also the last finite instant at which every convex likelihood-ratio divergence ranks the hotter population at least as far from equilibrium. Thereafter the two populations are **incomparable** under this family, even after the original TV ordering returns. The [order analysis](Order.md) gives the exact boundary and an optimal bound on the ratio of maximum to minimum curvature that guarantees a fixed ordering. [Constructed divergences](Construction.md) show why changing the divergence can invalidate any finite universal count.

## Reconstructing the dynamics

With $k_B=1$, put $w=(23,26,21)$, $E_i=-\log w_i$ and $p(j)_i=w_i^j/\sum_k w_k^j$. The hot, warm and bath laws are respectively $X=p(1)$, $Y=p(2)$ and $\pi=p(5)$. Thus $X$ and $Y$ start at five and two and a half times the bath temperature. Every label denotes one microstate. With $v=(-16,59,-43)^T$ and $D=\operatorname{diag}(\pi)$, the specified column generator is

$$
Q=\pi{\bf 1}^T-I-\frac{vv^TD^{-1}}{v^TD^{-1}v}.
$$

To challenge the rates we built the symmetric off-diagonal flows $\pi_i\pi_j-v_iv_j/(v^TD^{-1}v)$ and determined the diagonal from conservation. Dividing column $j$ by $\pi_j$ returns the specified $Q$ exactly. The minimum off-diagonal is the positive fraction $5184555147106082934039/112157275147891502041780$. The bath is stationary and detailed balance holds. Initializing the two Gibbs laws is a stipulation. At this one bath temperature reversible positive rates also admit symmetric Arrhenius barriers, with no unique microscopic mechanism inferred.

For either $p=X,Y$, set $z=e^{-t}$, $d=p-\pi$, $a=2d+Qp$ and $b=d-a$. The initial value and slope fix the candidate solution

$$ p_t-\pi=z(a+zb). $$

[Exact computation](checks/law.py) verifies $Qa=-a$ and $Qb=-2b$ for both preparations. Thus the polynomial solves the initial value problem identically. No fitted exponential or time grid is needed.

Divide the TV difference by $z>0$. It is half the difference of two sums of absolute affine functions. The six coordinates have three distinct internal zeros. On the four resulting pieces, the gap has opposite strict signs at each pair of endpoints. Interpolation gives the [four exact roots](results/readouts.txt). No coordinate vanishes there and each slope is nonzero. Multiplication by $z$ and the change of variable preserve transversality. For an additional test, probes at $z=1/2,1/25,1/50,1/125,1/500$ yield signs $+,-,+,-,+$. Every test uses exact fractions. Reported times are decimal displays of $-\log z$.

Neither population ever moves away from equilibrium in full TV. All positive-time propagators have strictly positive entries, so positive and negative parts of a nonzero zero-sum deviation cancel strictly in the one-norm. The reversals compare two decreasing distances. The last reversal restores the original order. These transient changes must be distinguished from a lasting inversion in the [Markovian Mpemba framework of Lu and Raz](https://arxiv.org/abs/1609.05271).

## A fixed detector and the energy measurement

A fixed real vector $g$ gives a scalar expectation error $z(A+Bz)$ where $A=g^Ta$, $B=g^Tb$. Comparing two signed errors leaves a single affine factor after cancelling $z$, hence at most one isolated tie. Equality of the absolute errors splits into equality or opposition of those two factors. Either the magnitudes agree identically or there are at most two ties. [Lean](lean/Signal.lean) checks the three-ties implication for arbitrary real coefficients. A classical two-outcome sensor has response probabilities $g_i\in[0,1]$ and measured TV equal to the absolute error of this expectation. Randomization preserves the bound. This comparison alone does not presume Markov dynamics for the observed two labels.

For mean energy one can use $g_i=\log(26/w_i)$ because adding a constant cancels. The [energy calculation](checks/readouts.py) encloses each logarithm by summing $2\sum_{k=0}^{11}x^{2k+1}/(2k+1)$, where $x=(26-w_i)/(26+w_i)$, and bounding the nonnegative residual by $2x^{25}/(25(1-x^2))$. All interval endpoints are rational. The hot mean goes below the bath mean at $t\simeq6.56177$. The warm mean stays above. The second absolute-error tie therefore compares deviations of opposite signs. Mean energy is a physical observable and need not approach equilibrium monotonically. Neither its signed nor its absolute error serves as a substitute for a full thermal divergence.

## What survives changes to the setup?

* [Sensitivity of the generator and sensor](Sensitivity.md) gives the exact local probability thresholds for mislabeling and the admissible interval of fast directions, with all temperatures held fixed.
* [Convex comparison and the curvature threshold](Order.md) determines the all-divergence ordering at every finite time. It proves the zero counts for familiar divergences.
* [Smooth and analytic counterexamples](Construction.md) hold the trajectories fixed. They concern the freedom to choose a mathematical comparison in advance. Their late-time signals can be arbitrarily small.

These are model calculations. No experimental resolution, finite-sample inference or priority claim is made.
