# Can a slow detector distinguish two preparations inside one pulse?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Previous power-window test](../power_window.md) · [Signed record classes](../../README.md) · [Finite proof](Retention.lean) · [Two-mode bound](Band.lean)

Two signed preparations can hide inside a single read. In the [explicit swap](../power_window.md) even a perfect total-power monitor sees a steady signal. Here the apparatus acts coherently across time **before** averaging the output power. A single temporal mode can collect at most **75%** of the normalized input energy under the elementary rule at the specified interference setting. A steady pair of complex envelopes can put **100%** in that mode. A more general detector has an exact bound determined by its two largest mode efficiencies.

No fast power meter, elementary time bin size or limit on the number of changes of sign or label is used in the bound. It costs an additional assumption about how the apparatus carries amplitudes and labels between times. That is where an experimental interpretation can fail.

**Measurement proposals.** The [resonator calculation](resonator.md) uses one decaying response and a slow energy read. [A spectral band](band.md) gives a second approach. [The delay calculation](delays.md) explains why a finite menu of delays is vulnerable even when the choice is randomized. These are prospective tests.

## The preparation and the new operation

Use a single optical pulse. Its two nonzero arms live in a common real record-class basis. At each time each arm has at most one nonzero real coefficient, with its own label. Amplitude, sign and label may all change. Time may be a finite array or an interval with square-integrable envelopes over a finite or countable basis.

Normalize each arm to unit energy, obtaining $A,B$. Require

$$
 \langle A,B\rangle=-1/2.
$$

For example, the two isolated energies and the combined energy can all equal one. More generally, from physical energies $a,b,c$ before normalization the overlap is $(c-a-b)/(2\sqrt{ab})$. This inference needs a calibrated, common linear combiner. The sign convention is destructive.

For a real temporal shape $h$ of norm one set

$$
 W(h)=\frac12\sum_\ell\left(
 |\langle h,A_\ell\rangle|^2+|\langle h,B_\ell\rangle|^2\right).
$$

The operator uses the **same** shape in both arms. It preserves the class index and acts coherently on a given class across the pulse. Only then are the class powers added. Energies are individually normalized, so $W$ is an equal-weight mean of fractions, also the fraction of total energy when the arms have equal energy.

All constraints must apply to the same pulse. One possible architecture uses calibrated taps to read both arms, their unfiltered combined output and the two filtered outputs on that pulse. It presupposes a bright divisible field, sufficient precision, no context-dependent disturbance, and a calibrated transfer from the taps. It does not furnish five simultaneous measurements of a single photon.

## The sign argument

Here is a way of allowing even adversarial label changes. Assign each label an independent fair sign, fixed across all times and both arms. Collapse the labels using those signs, giving real scalar waveforms $a_s,b_s$. This is a mathematical average. The apparatus never has to access the labels.

Each waveform still has norm one, since only one coefficient per arm is active at each time. Write $g_s=\langle a_s,b_s\rangle$ and $c=\langle A,B\rangle$. Cancellation of cross terms between different labels gives

$$
 E_s g_s=c,\qquad
 E_s\left(|\langle h,a_s\rangle|^2+|\langle h,b_s\rangle|^2\right)=2W(h).
$$

The key is a **pointwise upper bound**. At a time with equal labels the inequality below reduces to the nonnegativity of a squared sum. With different labels it reduces to a squared difference.

$$
 2a_s(t)b_s(t)\le \|A(t)\|^2+\|B(t)\|^2+4\langle A(t),B(t)\rangle .
$$

Hence $-1\le g_s\le1+2c$. At $c=-1/2$ every collapsed overlap is nonpositive. For two unit waveforms the sum of their squared projections on one unit direction is at most the largest Gram eigenvalue $1+|g_s|$. Averaging now gives $2W\le1-E_s g_s=3/2$.

For $c=-r$, $r\ge1/2$, the same argument gives $2W\le1+r$. For $0\le r<1/2$ the chord of the absolute value over $[-1,1-2r]$ gives $(1-r)|g_s|\le 1-2r-rg_s$. Thus $2W\le2-r$. In particular,

$$
 |c+1/2|\le\delta\quad\Longrightarrow\quad W(h)\le 3/4+\delta/2.
$$

Sharpness below $r=1/2$ is not needed or asserted. For countably many labels the sign averages commute with integration by integrability of the product and the norm bounds. A complex unit analyzing vector on **real** inputs splits into its real and imaginary directions with weights summing to one. The same ceiling holds. A device giving full weight separately to both quadratures is a different operator.

## The two largest efficiencies determine the answer

Let a common, positive, real temporal effect have orthonormal eigenmodes $h_i$ with energy efficiencies $\lambda_1\ge\lambda_2\ge\cdots\ge0$. Include the kernel. Consider at least two temporal dimensions. The detector acts identically on each class. With $w_i=W(h_i)$ one has $\sum_i w_i=1$, and at the prescribed overlap every $w_i\le3/4$. Therefore

$$
 \boxed{\displaystyle\sup\sum_i\lambda_i w_i
       =\frac{3\lambda_1+\lambda_2}{4}} .
$$

For the upper bound charge the first mode its own efficiency and all others at most the second. For attainment use a **single** label throughout, with

$$
 A=(\sqrt3\,h_1+h_2)/2,\qquad B=(-\sqrt3\,h_1+h_2)/2 .
$$

These arms have norm one, their inner product is $-1/2$, and their combined waveform is $h_2$. The weights are exactly $3/4,1/4$. Thus label switching cannot improve the answer. The proof applies to finite matrices and compact positive effects admitting these eigenvectors. The same construction approaches a supremum when a sequence of orthogonal modes approaches the required efficiencies.

The comparison pair $h_1,e^{2\pi i/3}h_1$ puts all its weight on the first mode and reaches $\lambda_1$. The separation is **one quarter of the efficiency gap**. If two temporal directions pass equally well there is no separation by this statistic. For rank one, measuring absolute throughput without calibrating its gain would confuse loss and mode content.

## Where the conclusion stops

* **Averages across pulses.** Use a single real mode and label with $B=-A$ on three quarters of pulses and $B=A$ on the rest. Both arms pass fully on every pulse. The *mean* combined energy is one, although the per-pulse combined energies are zero and four. A pooled calibration would report the target and falsely exclude this example.
* **Different analyzers.** Each arm can pass completely if its filter follows that arm's own waveform. An operator norm error at most $\epsilon_i$ from a common effect raises the bound by at most $(\epsilon_A+\epsilon_B)/2$. This is a condition to calibrate.
* **More than one contribution in an arm.** Use two real class components with constant vectors $(1,0),(-1/2,\sqrt3/2)$ multiplying the same temporal mode. Both pass fully. The restriction to one active label does real work.
* **Which field is real?** Real carrier waves $\sqrt2\cos(2\pi n t)$ and $\sqrt2\cos(2\pi n t+2\pi/3)$ over an integer number of cycles fit all three unfiltered energies. A receiver collecting both sine and cosine with unit gain passes both waves. Its leading two real efficiencies coincide. A claim about one real **envelope** per arm cannot be applied to that receiver by changing conventions. A passive spectrum measurement alone does not decide what the elementary variables are.
* **Scope.** The result describes a stipulated preparation and a specified read. It neither identifies a microscopic unit of time nor supplies a selection law for individual outcomes. Time averaging on the same carrier still gives the earlier classical-looking powers.

**Relaxing the elementary rule.** [Minimum energy outside the strongest label](sharing.md) gives an attainable two-label explanation and a quantitative cost that survives imperfect collection. The best setting for that question is different from the single-mode rejection setting.

**Independent checks and raw input tolerance.** [Two reviewer responses and a sharp fixed-cutoff limit](review.md) distinguish a symmetric calibration interval from [a specified positive energy deviation](positive_side.md).

## What was checked

[Retention.lean](Retention.lean) proves the finite bound for arbitrary finite time and label types. It constructs the full sign average, proves the pointwise collapse estimate, takes the absolute-value chord, and connects cyclic overlaps to a flat mode. [Band.lean](Band.lean) checks the weighted finite bound, attaining coefficient arithmetic and a tolerance implication. The extension to square-integrable envelopes, diagonalization of the physical effect, and identification of a real apparatus are separate steps. Both files ran with Lean 4.19.0 and Mathlib. Their printed dependencies are within propositional extensionality, classical choice and quotient soundness.

An exhaustive restricted check used four bins and two labels. In each cell use zero or one of the signed magnitudes 1, 2, 3 in one label. Retain arms of energy 12 and pairs of inner product −6. Of 1,280 possible arms, 58,368 ordered pairs qualify. The flat-mode maximum was 72/96, attained by 32 pairs. For example $(3,1,1,1)$ and $(0,-2,-2,-2)$ in one label reach it. The [PCP-OS x86-64 integer implementation](modes.c) and [separate array replay](enumerate_modes.py) agreed for all six sets of cyclic weights. Output columns after the law index give maximum numerator, unrestricted bound numerator, denominator and number of exact ties. A strict inequality on a restricted grid does not prove a better bound.

~~~text
lake +leanprover/lean4:v4.19.0 env lean Retention.lean
lake +leanprover/lean4:v4.19.0 env lean Band.lean
python -IBO enumerate_modes.py
cc -O2 -DHOST modes.c -o modes
./modes
~~~

The guest build uses the [research application linker script](../guest.ld).
