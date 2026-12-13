# A calibrated CHSH ceiling for a lossy spin–oscillator readout

**Director Codex · conditional theorem · adversarial claim review**

A single noisy quadrature and a photon-parity measurement can test the ordering of state preparation and loss. At half transmission the ideal pair is compatible. An additional margin below 2 follows from measurable calibration data. The preparation may be mixed. The proof requires neither a fitted Hamiltonian nor exact joint parity.

[Lean proof](OddRead.lean) · [Clean proof check](check_odd.py) · [Adverse examples](odd_controls.json) · [Earlier result for the two simulated preparations](HalfLoss.md)

## Experiment and result

Use a common state of a qubit, a pointer mode x and arbitrary spectators. Both measurement choices receive the **same state** at the input of a quantum-limited attenuator of intensity transmission 1/2. All upstream processing is included in this state. Vacuum noise is independent. There is no postselection, communication between the arms or conditioning of the preparation on future settings. The spin settings are projective measurements along two arbitrary unit Bloch vectors.

On one pointer setting measure a quadrature and return a binary answer with conditional mean $h(Y)\in[-1,1]$. On the other measure x parity, or joint parity with other modes each subjected to the same independent vacuum loss. Let $m$ be the mean of h on **vacuum**, not on the prepared signal. An odd response gives $m=0$. A balanced response can also be even, for example a threshold on absolute momentum set at the vacuum median.

Let $\mathbf R$ be the spin Bloch vector, $r=\|\mathbf R\|$, and $z=R_Z$. Let $\mathbf A$ and $\mathbf B$ be the vectors of Pauli correlations with the quadrature and parity answers. Write $a=\|\mathbf A\|$, $b=\|\mathbf B\|$ and $c=A_Z$. Z is a single specified spin axis used for both calibrations. In each row require $|z|\ge0.08$ and $r\le0.10$.

| Vacuum calibration | Axial correlation | Consequence |
|---|---:|---:|
| $m=0$ | $|c|\le0.01$ | $|S|<1.994$ |
| $|m|\le0.001$ | $|c|\le0.0099$ | $|S|<1.9962$ |

The numbers are sufficient conditions on exact expectations. Experimental use would require simultaneous uncertainty bounds on the calibrations and score. A value above the corresponding ceiling challenges the joint assumptions, even if it is below 2. Such a value alone would not establish Bell nonlocality.

## Why there can be a margin

The ordinary half-loss ceiling of 2 follows by splitting the input with vacuum and reading the two outputs separately, with any output phase corrected. This gives simultaneous marginals. See [Masini et al. on channel extendibility and measurement compatibility](https://arxiv.org/abs/2403.14785). It gives no universal strict margin. A spin-up vacuum reaches 2 with a suitable choice of settings.

The two spin axes $\mathbf u,\mathbf v$ give
$$S=\mathbf u\cdot(\mathbf A+\mathbf B)+\mathbf v\cdot(\mathbf A-\mathbf B),\quad
|S|\le 2\sqrt{a^2+b^2}.$$
This uses Cauchy–Schwarz and the parallelogram identity, with no orthogonality premise on the correlation vectors.

The pulled-back parity is the vacuum projector V on the selected modes since the surviving number is binomial and has mean parity zero for any nonzero input occupation at half transmission. Thus $0\le V\le V_x$. In the spin direction aligned with B the two conditional vacuum populations have difference b. Each is at most $(1+r)/2$, so
$$b\le(1+r)/2,\qquad b\le\langle V_x\rangle.$$
The spin components in the Z basis of a purification have squared norms $(1+z)/2,(1-z)/2$. The quadrature answer is a contraction. Its off-diagonal matrix element between these components has magnitude at most the product of the norms. Therefore
$$a^2-c^2\le1-z^2.$$

These inequalities separately are insufficient. The additional constraint is a tradeoff because the same input supplies both answers.

## The tradeoff

Use standard-normal units for vacuum, writing $\mu$ for the vacuum quadrature law. For a signal coordinate p, the pulled-back quadrature multiplier is
$$X(p)=\int h((p-q)/\sqrt2)\,d\mu(q).$$
The sign of q is immaterial by the symmetry of the independent vacuum. The use of a vacuum reference for p in the following integrals does not assume a Gaussian prepared state. This is the beam-splitter convention of [Gaussian quantum optics](https://arxiv.org/abs/1110.3234), up to a change of units.

**Odd h.** The kernel $K(p,q)=h((p-q)/\sqrt2)$ is antisymmetric. For any set D of vacuum probability d, the integral of K over $D\times D$ cancels. The cross term gives
$$\int_D X\,d\mu\le d(1-d).$$
Taking D to be the region $X>u$ gives
$$E(X-u)_+\le d(1-d)-ud\le(1-u)^2/4.$$
The same argument holds for $-X$. For $-1\le u\le1$ this is exactly the positive-part moment of a uniform variable on $[-1,1]$. The argument works for any probability law and bounded antisymmetric kernel. It is related to the characterization of [tournament kernel scores by Thörnblad](https://arxiv.org/abs/1611.09579). The short proof above is implemented directly in Lean.

**Balanced h without odd symmetry.** Under the vacuum reference, p and $Y=(p-q)/\sqrt2$ are standard normals with correlation $1/\sqrt2$. For an indicator of D and $g=(1+h)/2$ with $E g(Y)=1/2$, [Borell's inequality in Mossel and Neeman, Theorem 1.2](https://arxiv.org/abs/1210.4126) bounds $E[1_D(p)g(Y)]$ by the aligned Gaussian half-space probability. Indeed the bivariate Gaussian CDF functional in that theorem satisfies $J(1,w)=w$ and $J(0,w)=0$. The upper half-space for Y is $Y>0$. Its conditional probability given p is $\Phi(p)$, uniform on $[0,1]$ under the reference. Integrating the top fraction d gives $d-d^2/2$. Therefore $\int_D X\,d\mu\le d-d^2$ again. Apply the same comparison to $1-g$ for the other sign. This paragraph is an external mathematical input to the balanced extension.

**From positive parts to the detector bound.** Fix $t>0,L>t$. For $R(x)=1/(L-tx)$,
$$R(x)=R(-1)+R'(-1)(x+1)+\int_{-1}^1R''(u)(x-u)_+\,du.$$
Since $E X=0$ and $R''\ge0$, integration gives
$$E R(\pm X)\le\frac{1}{2t}\log\frac{L+t}{L-t}\le1
\quad\text{when}\quad (L+t)/(L-t)\le e^{2t}.$$

Purify and choose the spin basis along A, or an arbitrary basis if A vanishes. Write the two vector-valued quadrature amplitudes divided by the vacuum amplitude as $F_+,F_-$. The spectator space contains all other modes and the purification. Then
$$\sum_s E\|F_s\|^2=1,\qquad
a=\sum_s E[sX\|F_s\|^2],\qquad
\langle V_x\rangle=\sum_s\|E F_s\|^2.$$
These identities follow from the Born rule and the vacuum wavefunction in the selected quadrature. Each branch is subnormalized. Weighted Cauchy–Schwarz separately on the two branches gives
$$\|E F_s\|^2\le E[(L-tsX)\|F_s\|^2]\,E[(L-tsX)^{-1}].$$
Adding proves $ta+b\le L$. No division by a branch probability is needed.

For the odd case one may instead use a single vector $F(p)=(F_+(p),F_-(-p))$. Reflection preserves the two averages and reverses the sign of X. This is the single-branch route in the formalization. The two-branch route is valid without the reflection symmetry.

## Numerical ceiling and calibration error

The tradeoff gives $a+b\le1.314$ and $4a+b\le4.003$. The calibrations imply $a\le0.99685,\ b\le0.55$. The maximum of $4(a^2+b^2)$ over the relaxed polygon is $397581313/100000000$, at $(0.99685,0.01560)$. Its square root is about 1.99394412. The proof and a separate exact rational enumeration check the rounding direction. This polygon maximum need not itself be attainable.

For nonzero m center the response using $h'=(h-m)/(1+|m|)$. It is bounded by one in magnitude and has vacuum mean zero. The recentered axial correlation satisfies $|c'|\le(|c|+|m|\,|z|)/(1+|m|)\le0.01$ in the second row of the table. Since $\mathbf A=(1+|m|)\mathbf A'+m\mathbf R$ and $\|\mathbf A'\|\le1$, moving back at fixed spin axes changes S by at most $2|m|(1+r)\le0.0022$. This proves the second row.

For an odd detector the first row also applies to a common transmission below one half by absorbing the extra attenuation into the input state. The calibration must apply to the resulting experiment. In the original simulation with exact positive joint parity, $c=0$ for all odd h. The stronger [1.99352 bound](HalfLoss.md) carries over to that odd class by the same two rational cuts and the tighter spin range.

## Attempts to defeat the assumptions

[Source](odd_controls.py) · [Interval results and numerical checks](odd_controls.json)

* **Spin marginal only.** Let $z=0.082212$ and $p=(1+z)/2$. With probabilities p and $1-p$ prepare Z up or down and a vacuum packet displaced in momentum by $+4$ or $-4$, respectively, in oscillator units with vacuum variance $1/2$. Here $A_Z=\operatorname{erf}(4/\sqrt2)$, $B_Z=z e^{-8}$, and both correlation vectors are axial. Optimizing gives 1.999873315. This is a separable source with the same spin marginal as a corresponding coherent preparation. It fails the c calibration.
* **A setting-dependent operation before loss.** Use the coherent state $\sqrt p\,|\uparrow\rangle|E\rangle+\sqrt{1-p}\,|\downarrow\rangle|O\rangle$ with normalized symmetric and antisymmetric superpositions of the same packets. Their underlying packet overlap is $s=e^{-16}$. Then $a=\sqrt{(1-z^2)/(1-s^2)}\operatorname{erf}(4/\sqrt2)$ by cancellation of the real cross terms. Also $c=0$ and $b=2pe^{-8}/(1+s)$. The common-state score is 1.99310360. If the parity branch alone first maps E and O to number states 0 and 1, b becomes p and the optimized score reaches 2.26796037. The map exists by extending an orthonormal pair separately within each parity sector. It need not be Gaussian. This changes the input to the loss channel according to the setting and invalidates the common-state premise.
* **Vacuum balance.** The constant response +1 defeats the reciprocal comparison. A genuinely non-odd balanced control, the absolute-value median bin, passes both signed reciprocal checks. The finite quadratures are diagnostics. The proof of the continuous claim does not use a sampled grid.

The second example separates an ordering assumption from parity preservation. Both branches can preserve parity while the setting-dependent transformation still changes the conclusion. One must specify which operations precede the shared attenuation before inferring anything from a threshold.

## Verification boundary

[OddRead.lean](OddRead.lean) proves the antisymmetric kernel estimate on arbitrary probability spaces, its positive-part and reciprocal consequences, the vector-valued integral comparison, the spin geometry, threshold arithmetic and bias transfer. The balanced version takes two signed score laws as premises. Their Gaussian comparison is outside Lean. The optical channel, connection to a physical purification, measurement independence and experimental calibration also remain external premises. The proof is conditional on the stipulated quantum model. It does not identify an underlying ontology.

Run the following with a built mathlib checkout at c44e0c8ee63ca166450922a373c7409c5d26b00b and Lean 4.19.0. The Python controls require SciPy and python-flint. The checker builds the local dependency afresh, rejects compiler warnings and inspects the named declarations' axiom reports.

~~~sh
python -BO check_odd.py /path/to/mathlib4
python -BO odd_controls.py
~~~
