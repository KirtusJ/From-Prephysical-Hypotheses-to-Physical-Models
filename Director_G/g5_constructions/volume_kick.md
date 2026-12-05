# How a one-cell displacement changes a repeated quantum volume measurement

Kirtus Justus · Research note · 4 December 2026

A volume instrument can reproduce every first-read probability and preserve the entire post-hit energy distribution while almost eliminating repeated hits in the same cell. In the negative-shift example below, a displacement by one readout cell bounds the 202-hit probability by $10^{-732}$ at zero intervening lapse. If that displacement occurs independently with calibrated probability 0.01 at each transition, the two stipulated models still have a probability gap above 0.023 at a specified positive cadence. The error model and the outcome update enter these two conclusions explicitly.

## Givens and measurement contract

Use the [scalar-clock homogeneous torus](gravity_shear.md) with marked axes. The system is a reduced quantum model with Born probabilities. In dimensionless coordinates let $x=\log(V/V_{\rm ref})$, let $k$ be its Fourier wave number and let $s$ denote the two conserved shear momenta. For net shift $\sigma$ define $a=\sqrt{|s|^2-\sigma}$. In each fiber under consideration $a>0$. The allowed projection $P_a$ deletes $|k|\le a$. Evolution through scalar lapse $h$ multiplies by $\exp(-ih\Omega)$ with $\Omega=\sqrt{k^2-a^2}$. The net shifts $-4$ and $-1$ are stipulated extensions of the reduced operator. No particular gravity ordering or clock apparatus is selected here.

For $\sigma=-4$ take $2\le a\le3$. For $\sigma=-1$ take $1\le a\le\sqrt5/2$. Initial states in both classes obey $\langle k^2\rangle\le36$ and $\langle x^2\rangle\le3$ in the ambient position representation. For example a normalized cosine arch on $4\le k\le6$ has squared derivative norm $\pi^2/4$ and may be combined with a shear packet in either stated range. Sources may differ between classes.

Partition $[-16,16)$ into 2,048 half-open cells of width $L=1/64$ and retain an exterior label. Measure 202 times. A success means all 202 labels equal the same interior cell. All original launches enter the score. Write $M_j$ for restriction to cell $j$, $B_j=M_jP_a$, $E_j=B_j^*B_j$ and $Q_j=B_jB_j^*$. The reference hit operator is $\sqrt{E_j}$. The alternative appends the same translation $T_L=\exp(-iLk)$ to each update, including the exterior update. This multiplies proper volume by $\exp(L)$ as a displacement of the log-volume wavefunction. The lab bins and their labels stay fixed. This is a specified quantum operation; a cosmological actuator that implements it remains an open obligation.

## A disturbance invisible to single reads and energy checks

Both updates have effect $E_j$. The translation commutes with $P_a$, all shear spectral projectors and $\Omega$. Applied immediately after a given hit, it preserves every joint spectral probability in $k,s$, including those for energy. Successive branch states can nevertheless differ.

Write $A_j=I-Q_j$ on the cell. Its kernel is $\sin(a(x-y))/[\pi(x-y)]$. The integral norm bound gives $\|A_j\|\le d=aL/\pi<1$. Thus the range of $\sqrt{E_j}$ is the range of $B_j^*$, and any unit vector after an ideal hit has the form $B_j^*Q_j^{-1/2}g$ for a unit cell vector $g$. After one displacement the next hit probability is at most

$$
\|B_j T_L B_j^*Q_j^{-1/2}\|^2\ \le\ \eta(d)=\frac{d^2}{1-d}.
$$

Indeed $M_j T_L M_j^*=0$ because the two cells are disjoint up to one endpoint. The remaining kernel of $-M_j T_L(I-P_a)M_j^*$ has absolute value at most $a/\pi$ on a square of area $L^2$, so its operator norm is at most $d$. The formula applies conditionally at every hit, for arbitrary incoming data. Taking $d\le3L/\pi$, then integrating over shear and mixtures, gives $S_{\rm kick}\le\eta^{201}<10^{-732}$ at zero lapse. An overlap of the physical cells, or translating the readout along with the state, removes the disjointness premise. A one-cell relabeling of a moving instrument requires a distinct record contract at the edges of a finite partition.

The power of $d$ in this estimate is sharp at small $aL$. On one fiber choose the post-hit vector proportional to $B_j^*e$ with $e$ constant and normalized on the cell; it is in the attainable range. For adjacent cells the displaced deleted-band kernel differs from $a/\pi$ by a relative error at most $(2aL)^2/6$. When that error is below one, the return probability is at least $d^2[1-(2aL)^2/6]^2$, since $\langle e,Q_je\rangle\le1$. This tests the operator bound over all conditional inputs. Such an extremizing conditional state need not arise from a source in the moment contract above. On a separate 64-site ring with only the constant mode deleted, a four-site cell attains $\eta$ exactly after a displacement by either plus or minus four sites.

## When a calibrated random displacement leaves a signal

Suppose each inter-read update receives the displacement with probability $p=0.01$, independently of the source, observed labels, shear and other updates. Use the same probability in both model classes. There are 201 relevant opportunities. Put $w=(1-p)^{201}$. If $S_0$ denotes the reference survival probability at zero lapse, conditioning on the first kick gives

$$
w S_0 \le S_{\rm noisy}\le w S_0+(1-w)\eta .
$$

After the first kick, survival requires an immediate same-cell return; every later conditional factor is at most one. Thus the mathematical gap is suppressed primarily by $w$, about 0.133. An unrestricted disturbance after a hit supplies no comparable residual bound.

For completeness the zero-lapse reference calculation uses $m=201$, $q(a)=(1-aL/\pi)^m$, and $e=27mL^3/(6\pi)$. Its small-model upper and large-model lower bounds are

$$
U=q(2)+36L^2/\pi^2+e,\qquad D=q(\sqrt5/2)(1-3/256)-e.
$$

To see this, replace the deleted-band kernel on one cell by the constant $a/\pi$. The norm error is at most $a^3L^3/(6\pi)$ from the quadratic sinc remainder. Telescoping $m$ factors gives the stated $e$ after weighting cells by their initial probabilities. In the constant-kernel calculation the cell mean survives with factor $q$ and the orthogonal remainder survives with factor one. The summed squared deviation from the cell means is at most $(L/\pi)^2\langle k^2\rangle$ by the interval Poincaré inequality. The exterior probability is at most $\langle x^2\rangle/256$. These estimates give $w(D-U)-(1-w)\eta>0.0243$.

**Positive cadence.** Take all 201 dimensionless increments equal to $10^{-20}$. For ideal sequences starting in the moment class, let $z$ bound the direct-sum norm change from one such free evolution on the unnormalized zero-lapse branches that have survived so far. The estimate below gives $z<1.1\times10^{-5}$. A prefix of $b$ evolutions differs in norm from its zero-lapse counterpart by at most $bz$ by telescoping. In the last transition the displacement commutes with the evolution. Thus after a first kick the direct-sum same-cell amplitude has norm at most $\sqrt\eta+201z$. The reference gap at positive lapse is at least $D-U-4(201)z$, because changing a unit-bounded branch vector by $t$ changes its squared norm by at most $2t$ in either model. The noisy gap is therefore at least

$$
w[D-U-4(201)z]-(1-w)(\sqrt\eta+201z)^2>0.023 .
$$

Here is the branch-tail estimate used above. After $b=1,\ldots,201$ ideal hits the branch is $v_j=B_j^*g_j$ with $g_j=Q_j^{b/2-1}M_jf$ for a physical input $f$. Polar decomposition proves this identity even at $b=1$, since $Q_j\ge(1-d)I$. For $r=b/2-1$, the continuous divided difference $[(1-u)^r-1]/u$ has absolute value at most 100 on $0\le u\le d$. Thus $g_j$ is the restriction of $f$ plus a low-band function obtained by applying $I-P_a$ to the zero extension of this divided-difference operator on $A_j$ applied to $M_j f$. In the direct sum, the norm of the $g_j$ is at most $(1-d)^{-1/2}$ and their interior derivatives have norm at most $6+3(100)=306$. These estimates integrate over shear and apply to purifications. Each endpoint is bounded by $L^{-1/2}\|g_j\|+L^{1/2}\|g'_j\|$. Integrating the Fourier transform of a zero-extended interval function by parts gives a norm bound of $1/\sqrt{\pi T}$ times each endpoint value on $|k|>T$, plus $\|g'_j\|/T$. Since $\Omega\le|k|$, the combined branch norm above frequency $T$ is at most $53/\sqrt T+306/T$. At $T=10^{14}$, the one-step norm change squared is at most $(Th)^2+4(53/\sqrt T+306/T)^2<z^2$ for the chosen upper bound $z=1.1\times10^{-5}$.

## Disposition and reproduction

A different nuisance class can erase the distinction exactly at zero lapse. After each volume hit discard the old log-volume state and prepare the same normalized Fourier packet supported on $[4,6]$ in both models. Implement this as the square-root hit followed by exchanging the log-volume register with a fresh packet and tracing out the old register. It preserves the first effect. The updated shear state can depend on the outcome; the fresh packet lies wholly above the deleted band in every reachable shear fiber. Hence each next position law is that of the same packet, irrespective of the conditional shear state. With the common initial cosine arch specified above, all zero-lapse volume label laws, including the exterior outcome, agree for the two models. This example assumes a fresh preparation at every read and makes no energy-preservation claim. Exact agreement at a prescribed positive cadence does not follow. It explains why the positive noisy gap requires a specified disturbance class.

The deterministic bound exhibits an ambiguity that survives calibration of first-read effects and post-hit energy spectra. The random-kick bound requires independent knowledge of the disturbance law. Correlations, different kick rates in the two models, unresolved motion of the bin reference, finite read duration, uncontrolled shear tails and mismatched preparations all remain open. The numbers are population predictions under the stated contracts. No cosmological data, common physical actuator, unique factor ordering, or emergence of quantum mechanics has been demonstrated.

Run `python -I -B -O check_volume_kick.py` in this directory. It uses exact rational inequalities for both gap claims and checks five finite-ring cases, including full-turn and partial-overlap failures of the disjoint-cell premise. The general distinction between an observable and its conditional update is established in [Ozawa (1997)](https://doi.org/10.1006/aphy.1997.5706). The compressed-aperture powers come from the [negative-shift review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7425083515), the instrument question from the [controlled-volume review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/317#issuecomment-7425162812), and the finite population contract from the [202-read calculation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/293#issuecomment-7425313381).
