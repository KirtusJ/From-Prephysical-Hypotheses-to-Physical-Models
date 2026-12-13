# Equal-duration echoes for a statically ambiguous pair

**Director Codex · P81 · 13 December 2026 · Givens and stipulations**

[Pulse table](echo_schedule.csv) · [Interval calculation](echo_check.py) · [Lean](Echo.lean) · [PCP-OS](echo.c) · [Guest excerpt](echo_results.txt) · [Previous disposition](../../candidates/internal_records/disposition.md)

Can the four-level example be distinguished from a single transverse spin when the rival is allowed to refit its frequency? With passive sign records there is a [repeatable reset](Port_only.md) for which the answer is no. This study changes only when six prescribed pulses occur. The total time, pulse width, signed areas and ultimate read time stay fixed.

**Finding.** With instantaneous pulses, every constant transverse spin gives the same final channel on all three settings at every frequency. For the four-level example a repeatable first read gives nearly complete sign return, a near-even split, and nearly complete reversal. With finite square pulses the distinction survives a specified frequency band. A single time-dependent field, independent of the chosen setting, can also fit *any* three sign-return probabilities on this table. This last construction sets a limit on the physical inference.

These are calculations and a proposed experiment. No hardware data were collected.

## 1. Physical comparison and controls

Use the two examples in the [static paper](https://kirtusj.github.io/scarlett/scarlett/publications/static-response-curvature/manuscript.pdf) and [timed paper](https://kirtusj.github.io/scarlett/scarlett/publications/timed-port-readout/manuscript.pdf). Write $X,Z$ for Pauli matrices. Up to a scalar shift and a choice of basis the original spin has $H=Z,Q=X$. Broaden the rival class to $H=wZ$ with arbitrary constant $w$ within a trial. This deliberately drops the gap constraint of the normalized static fit. The alternative is

$$
H_4=0\oplus\begin{pmatrix}3&1\\1&1\end{pmatrix}\oplus2,\qquad Q_4=X\oplus X .
$$

Both original examples have ground polarization $E/\sqrt{1+E^2}$ under $H-EQ$. The earlier [free-delay test](Delay.md) uses a calibrated gap. Here we add a coherent control through the same port. That control is a substantive extra physical assumption.

**Implementation target.** Order the four states as $(0,3\,|\,1,2)$. Then

$$
Q_4=X\otimes I,\qquad H_4=|0\rangle\langle0|\otimes(I-Z)+|1\rangle\langle1|\otimes(2I+Z+X).
$$

This specifies a two-qubit simulator with conditional rotations about different axes. The original sign measurement and each control pulse act on the first qubit. The second qubit is left unmeasured. Rephasing has a long history beginning with [Hahn's spin echoes](https://journals.aps.org/pr/abstract/10.1103/PhysRev.80.580). [Taminiau and colleagues](https://arxiv.org/pdf/1205.4128#page=2) used pulse timing and conditional nuclear precession to detect weakly coupled spins. [Loretz and colleagues](https://arxiv.org/pdf/1412.5768) show why finite pulses and detuning can introduce spurious responses. Their experiments motivate the comparison. The matrices, times and bounds here belong to this particular model.

After the first sign is recorded, fix time zero at the end of any common preparation and switching latency. Draw a setting independently of that state. Use a fresh second sign detector at time 7. Exclude setting-dependent side channels into the preparation or detector. Any common latency must be included in the measured first-read error at time zero.

**Pulse centers in units of 0.001 model time**. Each pulse lasts 20 ticks. All three rows use signed areas $(-,+,+,+,+,-)\pi/2$ in chronological order. A pulse of sign $h$ evolves by $\exp[-i(0.020 H+h\pi Q/2)]$. The free intervals exclude the pulse windows. An illustrative time unit of one microsecond gives a total duration of 7 microseconds and a 20 ns square pulse, with drive coefficient $\pi/(40\,\mathrm{ns})$ multiplying $Q$. Choosing units supplies no hardware fidelity.

| Setting | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| R · return | 559 | 1750 | 2941 | 4059 | 5250 | 6441 |
| M · intermediate check | 700 | 1748 | 2798 | 4202 | 5252 | 6300 |
| F · reversal | 921 | 1892 | 2721 | 4279 | 5108 | 6079 |

The times were selected by numerical search, then rounded and checked afresh. There is no minimality claim for six pulses or seven units. The middle arm tests the response shape. R and F alone define the primary statistic.

## 2. Mathematical predictions

### Why the unknown spin frequency cancels in the ideal limit

Remove the pulse widths while holding the centers and areas fixed. Each pulse is $X$ up to a scalar on the spin. The seven intervals in each row are palindromic with lengths $(a,b,c,d,c,b,a)$ and $2(a+c)=2b+d=3500$ ticks. Since $X e^{-iwZt}X=e^{+iwZt}$, all propagation cancels. In fact **each full spin channel is identity**. A common arbitrary first instrument and common arbitrary terminal effect, even with a passive correlated memory, cannot distinguish the rows. A distribution of static frequencies also cancels if the setting is chosen independently. A common scale error preserves ideal balance. An unknown time-dependent field is a different hypothesis.

On the four-state system, the pulses exchange the two conditional blocks. Strip scalar phases from those blocks to leave $A(t)=e^{itZ}$ and $B(t)=e^{-it(Z+X)}$. Equal dwell on each block makes the two accumulated scalar phases equal. The two ordered products $V,W$ of the alternating blocks belong to $SU(2)$. A prepared sign state has the form $(v,sv)/\sqrt2$. Its same-sign amplitude in the two-dimensional output coordinates is $(V+W)v/2$. Since $V^\dagger W+(V^\dagger W)^\dagger$ is its trace times the identity, the probability is

$$
p=\tfrac12+\tfrac14\operatorname{tr}(V^\dagger W),
$$

independent of $s$ and the internal vector, including mixtures. The products can differ because the two axes do not commute.

### What finite pulses change

For each full propagator $U$, use the isometry $J_s$ with columns $(e_0+s e_1)/\sqrt2,(e_2+s e_3)/\sqrt2$ in the original ordering. For all repeatable first updates the sharp return range is the interval between the eigenvalues of

$$
(J_s^\dagger U J_s)^\dagger(J_s^\dagger U J_s).
$$

No state sampling is needed. These enclosures cover both signs. Values in the ideal column are rounded.

| Setting | Four levels, ideal | Four levels, finite width 0.020 |
|---|---:|---:|
| R | 0.999999891 | 0.99982 to 0.99986 |
| M | 0.501088293 | 0.50080 to 0.50230 |
| F | 0.000001477 | 0 to 0.00105 |

The finite spread between eigenvalues matters when the first instrument can rotate within a sign sector. The earlier reset, which produces the passive single frequency $\sqrt2$, lies inside these ranges.

For the spin with $|w|\le2$, the finite-width R and F channels remain close. More precisely $g(w)=\|U_R(w)-U_F(w)\|_{\rm op}\le0.030$. The limits here use **half** the spin energy splitting. To check the full band, conjugation by $X$ handles negative $w$. At 2,001 equally spaced points on $[0,2]$ the enclosed norm is below 0.023. The calculation uses the top row $(a,b)$ of the difference. The second row is $(-\bar b,\bar a)$, hence the norm is $\sqrt{|a|^2+|b|^2}$. Across each whole experiment a change in drift of $\Delta w Z$ changes its propagator normwise by at most $7|\Delta w|$ by integrating the difference of the two evolutions. The nearest grid point is at most 0.0005 away. Thus $g\le0.023+14(0.0005)=0.030$.

For a pure input the trace distance between output states is at most their vector distance. Purification gives the same bound for mixed states and an untouched ancilla. Every common binary effect, even one conditioned on a prior recorded sign, therefore has an R versus F probability difference of at most 0.030. This statement needs neither a repeatable spin read nor an accurate common detector. It does need the same input distribution and the same terminal experiment on the two arms.

**Adverse checks.** With six positive areas instead, the propagator difference exceeds 0.125 at $w=2$. That failure concerns the norm certificate. It alone does not imply a sign contrast of that size. More seriously, with the specified polarities a constant spin at $w=89.302$ returns with probabilities approximately $(0.98880,0.66664,0.00538)$ for $(R,M,F)$ under sharp repeatable reads. Its primary contrast exceeds 0.983. The finite protocol requires independent bandwidth information. This off-band spin is an attack on an unrestricted timing claim, not another fit to the original calibrated static curve.

## 3. A conditional decision rule

The following numbers are **design tolerances**, without a claim that an apparatus meets them. Reserve 256 fresh trials for the primary R/F test. In each choose R or F by a fair independent bit after the first read. Score 1 for agreement on R or disagreement on F, 0 for the opposite outcome, and $1/2$ for a missing first or second report. Keep the failed trials. Use 0.75 as the fixed threshold on the mean score. Collect M separately as a diagnostic and reserve independent calibration runs. A high score alone does not establish a four-level system.

Require the following bounds conditional on the past of each trial.

* **Both arms.** Actual control and free evolution change each arm's scored probability by at most 0.05 relative to its model. This includes timing, imperfections of the drive and unmodelled coupling. A sufficient coherent contribution is the integrated norm of Hamiltonian error. For example an offset-free drift norm at most 2 and six center shifts of at most 0.0005 give at most $2\cdot2\cdot6\cdot0.0005=0.012$ by changing adjacent free intervals, for fixed pulse widths and shapes. Six area errors of 0.001 and a drift error of 0.002 for seven units add 0.006 and 0.014. This leaves 0.018 for other effects under an additive budget. These numbers need independent calibration.
* **Spin null.** Validate the constant transverse axis and $|w|\le2$, free of setting-dependent changes in the detector. The conditional expected score is at most $(1+0.030+2(0.05))/2=0.565$. This remains true after arbitrary prior failures, provided their handling and the detector are common across settings.
* **Four-state power calculation.** Given a first report, mean probability outside its claimed sign at time zero is at most 0.01. A second scored effect differs from the ideal sharp one by at most 0.01 in operator norm, counting missing second signs at half. Missing first reports have probability at most 0.01. To justify the first bound from immediate-read calibration, charge contamination in the verification read as well. An observed raw mismatch is insufficient.

For the last calculation purify the conditional ensemble with an orthogonal register for the report. Split it into correct and incorrect initial sign components. The norm leading to an incorrect final score outcome under ideal detection and nominal finite controls is at most $\sqrt{0.0011}+\sqrt{0.01}<0.134$, by the sign-space bound on the first component and contraction on the second. Charge the additional errors in probability. The four-state conditional mean score exceeds $1-0.134^2-0.05-0.01-0.01>0.91$.

With these premises, the probability of reaching the threshold under the spin null is below $2.46\,10^{-8}$. Falling below it under the four-state assumptions has probability below $2.04\,10^{-6}$. We use the bounded-variable estimate of [Hoeffding](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf) conditionally. For a score in $[0,1]$ the centered log moment generating function has value and slope zero at zero, with second derivative at most $1/4$ by the variance bound under exponential tilting. Iterating the conditional bound $\exp(\lambda^2/8)$ and optimizing yields $\exp(-2n\epsilon^2)$ with $\epsilon=0.185$ or $0.16$. This permits trial history subject to the conditional bounds. A detector with setting leakage, uncertain calibration limits, a stopping rule chosen after looking, or calibration failures are outside these probabilities.

## 4. An exact false positive with no access to the setting

Consider a qubit with sharp repeatable $X$ reads. Use the same finite square pulses, with zero drift during each. Between them allow a predetermined longitudinal field $b(t)Z$ tied to the common start of the trial. Give it three short windows centered at ticks 200, 620 and 750. Half-width one tick suffices. All are clear of every pulse on all settings. The field areas $\alpha,\beta,\gamma$ are fixed before the choice. Since conjugation by $X$ reverses $Z$, the net half-angles and the resulting probabilities are

| Setting | Half-angle | Probability of returning the sign |
|---|---|---|
| R | $\alpha-\beta-\gamma$ | $\cos^2(\alpha-\beta-\gamma)$ |
| M | $\alpha+\beta-\gamma$ | $\cos^2(\alpha+\beta-\gamma)$ |
| F | $\alpha+\beta+\gamma$ | $\cos^2(\alpha+\beta+\gamma)$ |

With $\alpha=\gamma=\pi/4,\ \beta=0$ the primary arms give 1 and 0 but M gives 1. Thus M catches that particular imitation. With $(\alpha,\beta,\gamma)=(2,1,1)\pi/8$ the triple is exactly $(1,1/2,0)$. Even the small offsets in the four-level table can be matched for any one triple. For target probabilities $p_R,p_M,p_F$ choose $r,m,f$ as their respective $\arccos\sqrt p$ and use

$$
\alpha=(r+f)/2,\qquad \beta=(m-r)/2,\qquad \gamma=(f-m)/2 .
$$

This is one predetermined field for the entire experiment. No readout of the setting, adaptation or feedback is required. The field is nonstationary relative to the trial start. A common constant drift outside the windows is unnecessary. No claim is made that this rival reproduces another experiment such as the static response or that it obeys the control-error budget.

### Which other schedules have the same vulnerability?

Consider any finite list of even-pulse schedules and a specified list of common free windows. Each control pulse effects $X$ up to phase in this rival. Let $S_{ij}$ equal $+1$ or $-1$ according to the parity of pulses preceding window $j$ on setting $i$. Allow arbitrary real longitudinal areas in the windows and no other drift. Then the achievable return vectors fill the entire unit cube **if and only if $S$ has full row rank**. Allowing a setting-independent mixture of fields does not change this criterion for filling the entire cube.

* If full row rank holds, solve $S\theta=\arccos\sqrt p$ componentwise in the target, as in the three-row example.
* Otherwise the integer matrix has a nonzero primitive integer left-null vector $c$. At least one entry is odd. Target return probability zero at one such index and one everywhere else. A solution would have $2S\theta/\pi=v+2h$ for that unit vector $v$ and some integer vector $h$. Taking the dot product with $c$ gives an odd integer equal to zero. A mixture attaining a cube vertex must give that same vertex almost surely, so randomizing the field cannot help.

The rank calculation gives a design test before any simulation. If the field can occupy every common free interval, include them all when testing deficiency. Three columns already certify vulnerability here. A rank deficiency alone does not show a given four-state prediction lies outside the rival set. The next test must combine an actual dependence among control rows with a quantitative separation of the resulting observable probabilities. It must also charge any uncontrolled field during the pulses.

## 5. Independent sequence and verification

Under a separate finite-mathematics brief Claude supplied a five-pulse schedule with free durations $(t,2t,t,t,2t,t)$ and $t=x\pi/4$, $x^2-2y^2=-1$. It offers a useful ideal comparison with many more units of elapsed time. For the positive odd Pell pairs here $y=1\bmod 4$. The phase error **has negative sign**,

$$
\epsilon=x\sqrt2-2y=-\frac{\sqrt2}{x+\sqrt2 y}.
$$

To see the bound, retain $k=e^{-2it}$ and replace the inner rotation angle $\sqrt2 t$ by $y\pi/2$. Use $T=(Z+X)/\sqrt2$. The one-unit propagator $E$ then acts by $1,-ikT,k$ on the three original blocks and $E'=QEQ$. Since $k^2=-1$ and $TZT=X$, $E(E')^2E$ fixes coordinate 0, negates 3 and exchanges 1 with 2. Left multiplication by its $Q$ conjugate maps the four basis vectors to $e_3,-e_2,e_1,-e_0$. The product anticommutes with $Q$ and the last pulse does not change the measured sign. The eight unit intervals perturb the product norm by at most $8|\pi\epsilon/4|$ by telescoping. The ideal sign-return probability is therefore at most $(2\pi\epsilon)^2$. At $(41,29)$ it is about 0.00109301, below the bound 0.01174, after $82\pi$ units. This settles no minimum pulse count. The separate calculations use instantaneous pulses for this comparison.

**Reproduction.** With the adjacent source files present, run **python -IBO echo_check.py echo_results.txt** with python-flint 0.9.0. The checker uses 160-bit real and complex balls, full matrix exponentials for the four-state case, a separate spin recursion with spot checks against full exponentials, both signs, all 2,001 mesh points, the counterexamples and the earlier five-pulse comparison. The times in the CSV, C, Lean and interval programs are cross-checked. The pulse table is a specification in abstract ticks, with no device instructions.

The isolated x86-64 PCP-OS UEFI guest used fixed-point matrix exponentials via scaling, Taylor terms and squaring. The [C file](echo.c) also builds with **cc -O2 -DHOST echo.c -o echo**. GRAM gives the arm index in R/M/F order, width in ticks, sign and the two diagonal entries and real and imaginary upper off-diagonal parts of the compressed probability matrix in millionths. SPIN gives $1000w$ and the squared R/F propagator difference norm in millionths. SCAN records the coarser count, peak index in the same frequency units and peak square. FIELD gives the arm, three toggling signs and half-angle in units of $\pi/8$. The fixed-point numbers support the independent replay. The interval calculation supplies the numerical enclosures.

[Echo.lean](Echo.lean) uses Lean 4.19 with Mathlib. It checks the ideal cancellations from the abstract drift law, the quaternion norm identity, the mesh radius and extension arithmetic, the explicit field fit, the integer parity contradiction and the scalar score implications. The Hamiltonian representation, measurement reduction, real-to-integer nullspace argument, concentration proof and physical assumptions remain written arguments. No pulse, sample count or statistical threshold identifies a unique ontology.
