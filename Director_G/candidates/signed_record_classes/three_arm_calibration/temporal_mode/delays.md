# When can a random delay expose a hidden switch?

**Givens and stipulations, partial v0.1 · 13 December 2026**
[Two-arm setup](README.md) · [One-pole alternative](resonator.md) · [Numerical and adverse checks](delays.py)

**Result.** For the same-pulse overlap $-1/2$ and arbitrary signed switching, the supremum of the expected cyclic correlation is $(3+\beta)/4$, where $\beta$ is the largest nonconstant cosine coefficient of the delay law, interpreted as a supremum. Continuous uniform delays give 0.75. A steady complex pair gives one at every delay. Any fixed finite menu of continuous-time delays has supremum one, even with random selection. The difference matters whenever a simulation represents time by a finite array.

## Operation

The duration is one. Work with each arm normalized to unit energy and extended by zero outside the pulse. For an arm $X$ define

$$
 L_X(d)=\int_0^{1-d}\langle X(t),X(t+d)\rangle\,dt,\qquad 0\le d\le1.
$$

Use the real part for complex inputs. Subtracting the integrated energies of equal-gain sum and difference copies retrieves a real field overlap after the known scale factor is removed. This requires phase referencing, calibrated replica gains and consistent treatment of labels at different times. It is a first-order **field** measurement. The [review of pulse measurements, §3](https://www.mdpi.com/2076-3417/10/21/7401) distinguishes field autocorrelation from intensity autocorrelation. Neither a time stamp nor a multiplication of already averaged powers supplies the required cross term.

Two replica comparisons at delays $d$ and $1-d$ on copies of the **same** pulse give the circular overlap

$$
 R_X(d)=L_X(d)+L_X(1-d),\qquad S(d)=(R_A(d)+R_B(d))/2.
$$

This is the inner product with a cyclic shift and lies in $[-1,1]$. The periodic extension is a calculation on one isolated pulse. No train of identical pulses is assumed. The two delays and the unfiltered powers must refer to the same realization. In particular a positive weight on $d=0$ counts $L_X(0)$ exactly once. A flat complex envelope pair at relative phase 120 degrees gives $S(d)=1$ for all $d$.

## Exact worst case

Choose $d$ independently of the prepared pulse with law $\mu$ on the circle. Define

$$
 b_n=\int\cos(2\pi n d)\,d\mu(d),\qquad
 \beta=\sup_{n\ge1} b_n .
$$

By Fourier expansion of the cyclic shift and Parseval, $E S(d)=w_0+\sum_{n\ge1}w_n b_n$, with $w_n$ the mean normalized energy at the pair of frequencies $\pm n$. These weights sum to one. The series is absolutely convergent because the coefficients are bounded and the energy finite. The [common temporal-mode theorem](README.md) applied to the constant function gives $w_0\le3/4$. Consequently

$$
 E S(d)\le (3+\beta)/4 .
$$

The bound is sharp. Use a single label and $f(t)=\sqrt2\cos(2\pi n t)$. Set $A=(\sqrt3+f)/2$, $B=(-\sqrt3+f)/2$. Both have unit energy, their sum has unit energy, and $S(d)=(3+\cos(2\pi n d))/4$. Choose a maximizing frequency or approach the supremum. This construction constrains the integrated energies. If constant instantaneous total and combined powers are also required, use the square-wave construction below for the finite-menu obstruction.

The discrete counterpart on $N$ equal time bins uses only frequencies $1,\ldots,N-1$. A real maximizing cosine must be normalized by its actual root mean square, including the even-grid Nyquist case. On the four-bin circle a uniform draw among the three **nonzero** shifts has $\beta=-1/3$ and yields a sharp ceiling of $2/3$. A continuous-time adversary is not constrained to this grid.

## Why changing the list of delays cannot cure aliasing

Take any $m$ programmed delays $d_i$ and integer $M>1$. Put the fractional-part vectors of $k(d_1,\ldots,d_m)$, $k=0,\ldots,M^m$, into $M^m$ equal boxes. Two share a box. Subtract the indices to get $1\le n\le M^m$ with every $nd_i$ within $1/M$ of an integer. Thus $\beta=1$. A rational grid admits exact aliases. Irrational choices may require higher frequencies, with no uniform gap if switching is unrestricted. This proof selects a source against the **law** before the fresh draw. It gives the source no foreknowledge of that draw.

The result survives an extra instantaneous power constraint. Replace $f$ above by a balanced square wave completing $n$ cycles with values $+1,-1$. Then $A^2+B^2=2$ and $(A+B)^2=1$ throughout. The fraction of time for which a cyclic shift flips the square wave is $2\,\mathrm{dist}(nd,\mathbb Z)$, giving

$$
 S(d)=1-\mathrm{dist}(nd,\mathbb Z).
$$

Every listed delay can therefore be made arbitrarily close to a full pass. For example, at delays $\sqrt2-1,\sqrt3-1,\pi-3$ the replay finds a 38,526-cycle witness with worst correlation about 0.98941. This numerical example illustrates the analytic argument. It is not a claim about bandwidth available in a laboratory.

## A calibrated alternative and its price

A sufficient continuous calibration is that at least a fraction $1-\epsilon$ of the **actual conditional delay law** is uniform, with the rest arbitrary. Then $\beta\le\epsilon$. A bound on deviation from nominal delay in seconds alone is insufficient. A finite menu can still work if independent evidence limits which harmonics carry energy. With at most $\eta$ of total normalized energy outside the calibrated nonzero frequencies, add at most $(1-\beta_{\rm band})\eta$ to the finite-frequency bound, using an upper bound $\beta_{\rm band}$ on those frequencies.

For example, precommit to 64 trials with the following conditions on each, including conditional on history.

1. The fresh delay is independent of the prepared pulse and has $\beta\le0.10$. The calibrated unfiltered powers give $|c+1/2|\le0.05$ on a passing pulse.
2. Accept only when the recorded score $Z=(1+S)/2$ is at least 0.98 and cannot overstate the true score by more than 0.01. Count missing, saturated and uncertifiable trials as failures.
3. Require **all 64** to pass. On an eligible pulse the constant-mode weight is at most 0.775. The conditional expected true score is at most $719/800$. By Markov, the pass chance is at most $719/776$, since a pass needs true score at least 0.97. An ineligible pulse cannot pass if calibration holds. Iterating the conditional inequality gives a probability below 0.007578 for all 64. Add any joint failure allowance for the calibration. No independence of past preparation choices is needed.

This is a design sensitivity, not a measured error rate. A digital delay controller does not automatically realize the distribution in item 1. For that reason the [resonator design](resonator.md) is the preferred first physical check. Both proposals require coherent comparison across time. Reading a carrier with a phase reference can change which quadratures are collected.

[Retention.lean](Retention.lean) proves the finite uniform identity by reindexing the group sum. [Readout.lean](Readout.lean) checks the finite weighted bound, box collision and delay-score arithmetic. The Fourier expansion, construction of boxes from delays, and passage to continuous time are analytic. `python -IBO delays.py` checks the two-replica identity, harmonic attainments, constant-power aliases, carrier and pooled counterexamples and the rational trial calculation.
