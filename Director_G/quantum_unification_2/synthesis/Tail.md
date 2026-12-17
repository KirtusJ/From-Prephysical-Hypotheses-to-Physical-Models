# Stability under changes in the longitudinal gauge pulse

**S9 · 17 December 2026 UTC.** This calculation develops the question left open in [the review of S7](Premises.md). Use the external Dirac Hamiltonian and bin of [M0](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cfa454d1d50b12e945f5bee5f0a34fe51e3822a/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf), including the in vacuum, exact directions, free fields and no backreaction. Use the [rounded S8 rule](Linear.md) with coefficients $a,b$. This note concerns directions held fixed, with the temporal **shape** of the spatial connection allowed to change. It does not allow a rotation of the direction or a change of either asymptote.

## Statement

Write $g=A(1-\tanh(\eta/\tau))$ and $\lambda=2/\tau$. Each driven exposure may have its own integrable real error $v$ in $g$, tending to zero at both ends. The extra Hamiltonian term is $q v\alpha_\parallel$. Exposure 0 remains off. Then the bin mean per weight, including the average over the two incoming spin states, changes by at most
$$
 \int |v(\eta)|\min\{|q|,8/(3g(\eta))\}\,d\eta .
$$
This also holds pointwise in the bin. No bound on derivatives of $v$ is used.

If $\int |v|/g\le 1/20000$ in each driven exposure, **increase $a$ by .003** and keep $b$ fixed. The complete-list inequality with the two per cent reading errors still holds. List I has excess divided by the common gain greater than .045 in the comoving case and .026 in the physical case. These are sufficient margins. We make no optimality claim after adding shape uncertainty.

The rate in $1/g=(1+\exp(\lambda\eta))/(2A)$ is sharp for uniform continuity in the family of weights $1+\exp(\kappa\eta)$, $0\le\kappa<\infty$. For every $\kappa<\lambda$, even errors tending to zero both in that weighted norm and in every Schwartz seminorm can force a false rejection for a sequence of genuine complete multiplets. The errors can be smooth and compactly supported individually. Their supports have no common final time. All statements hold at each fixed calibration in the box. Across the box a common rate $2/.495$ suffices with a fixed factor on negative times, and no smaller nonnegative rate suffices.

## Uniform estimate

Use a nonzero signed charge $q$, $r=|q|g$, $J=\operatorname{sgn}(q)\alpha_\parallel$, $w=r+\operatorname{sgn}(q)z$. In the unperturbed Hamiltonian $H=wJ+B$, the perpendicular Clifford coefficients $B=(\sqrt s,ma(\eta))$ have norm less than $1.28$ throughout the bin. Indeed $s<.152$, $|z|<.101$, and $ma\le1.005(1.205)$. Let $P$ be the instantaneous negative projection and $\rho$ the transported filled negative projection. They agree asymptotically in the past. For any finite charge, the unperturbed tails relative to the two constant limiting Hamiltonians are integrable. Scattering limits in the interaction picture exist by unitary comparison. This argument includes the changed pulse.

At times when $r\ge8/3$, the whole previous history has $w>0$. In this history write $V=B/w$. The path of $V$ is a line segment since $B$ is affine in $w$. Each component of $V$ is nonnegative and nondecreasing. Its length up to the observation time is at most $|V|$. Normalizing $(1,V)$ to unit length has differential norm at most one. The Clifford representation takes Euclidean norm to operator norm. It follows that for $P_J=(I-J)/2$,
$$
 \|P-P_J\|\le |V|/2,\qquad
 \|\rho-P\|\le \int_{-\infty}^\eta\|P'\|\le |V|/2 .
$$
The middle inequality follows by integrating the derivative of $P$ in the unperturbed Heisenberg picture, since $[H,P]=0$. Therefore
$$
 r\|[J,\rho]\|\le 2r\|\rho-P_J\|
 \le 2.56r/(r-.101)\le8/3 .
$$
At smaller $r$ use $\|[J,\rho]\|\le1$ by the projection block decomposition. The case $q=0$ is unchanged. The difference between the perturbed and unperturbed projections obeys the perturbed commutator evolution with source $-i qv[\alpha_\parallel,\rho]$. Conjugation by a unitary preserves the norm. Projecting onto the two-dimensional positive out band and dividing the trace by two cannot increase this bound. This proves the estimate even when the two Clifford sectors give different occupations.

For related bounds on nonadiabatic transitions see [Hatomura and Kato](https://doi.org/10.1103/PhysRevA.102.012216). Here the reason for the uniform estimate is the small commutator of the perturbing generator with the **unperturbed occupied projection** throughout the past of a large longitudinal momentum.

## Propagation to the readings

Set $\epsilon=1/7500$. For each nonzero charge the nominal bin mean is greater than .092. Here is a short justification. By reflection take $q\ge1$. At fixed inputs and bin position the nominal occupation increases with $h=qA$ for $h\ge .99$. In the notation of [the component calculation](Linear.md), $(2h+z)md < h\sqrt{s+m^2(1-d)^2}$ over the box. Consequently $c=x-2r_{\rm drive}$ decreases with $h$. This increases $f_0$ and also makes $\partial_h B\ge\partial_h(2x)>0$ for the scalar argument $B=x+2r_{\rm drive}-y$ in $T$. Since $0<B\le 2x$ and the logarithmic derivative of $1-\exp(-kv)$ decreases in $v$, the factor $T$ is nondecreasing. Now apply the $q=1$ lower enclosure. The same monotonicity and the infinite-charge upper enclosure give a mean below .13 for all charges including zero. For zero the mean is below .0018.

Let $x,y$ be matched nominal component means in exposures 1 and 2, and $z_0$ a matched off mean. Then $x\le ay+bz_0$. Each change is at most $\epsilon$, and for a nonzero charge
$$
 (1+a+.003)\epsilon<.003(.092)\le.003 y .
$$
Thus $x+\epsilon\le(a+.003)(y-\epsilon)+bz_0$. A neutral match needs no change. Summation and the gain argument give the null inequality. For I replace the lower $L$ by $L-90\epsilon$ and the upper $U$ by $U+90\epsilon$ and apply the increased coefficient. The two margins follow.

## Delayed pulse on a complete multiplet

Take any $N\ge4$ and the Dirac representation $\mathrm{Sym}^N(\mathbb C^5)$, counting the dual as in M0. Put $M=N+4$, $w_0=1/200$, $t_0=(12+\log M)/\lambda$. In exposure 1 alone choose
$$
 v(\eta)=\frac{\pi}{Mw_0}\phi\big((\eta-t_0)/w_0\big),
$$
where $\phi$ is smooth, nonnegative, supported in $[0,1]$ and has unit integral. The connection perturbation is $-vX_1$ along the spatial axis. A purely temporal term $q v I$ would only change the phase. Both endpoints and the net impulse are unchanged. The weighted norm for $\kappa<\lambda$ is $O(M^{-1+\kappa/\lambda})$. The derivatives of the connection and the electric field errors in conformal coordinates decay in every Schwartz seminorm, since any power of $\log M$ divided by $M$ tends to zero. The construction leaves the scale factor unchanged.

Let $\theta_q=\pi q/M$. On each mode the change is described, up to operator error below .007, by a kick $\exp(-i\theta_q\alpha_\parallel)$ on the unperturbed outgoing spinor, with phases referred to $t_0$. In fact, the integrated difference of the unperturbed Hamiltonian from its out limit after $t_0$ is at most
$$
 (6.06N+.42)e^{-12}/(\lambda M).
$$
Use $|q|\le3N$. One such tail replaces the true state at $t_0$ by the unperturbed out state referred to $t_0$. A second replaces the background during and after the kick by the out limit. Dropping this limit during the kick costs at most $1.28w_0$. All comparisons are between unitaries. Free propagation after the kick preserves the observed band. This estimate thus requires neither a small kick angle nor an assumption about relative phases.

For the character calculation put $\vartheta=2\pi/M$, $a_1=e^{i\vartheta}$, $b_1=a_1^{-3}$. In the symmetric power before including its dual, $\chi=\sum_q e^{i\vartheta q}$ with multiplicities is the complete homogeneous polynomial of degree $N$ at $(a_1,a_1,a_1,b_1,1)$. Extract the coefficient of $X^{-1}$ at infinity in
$$
 \frac{X^{N+4}}{(X-a_1)^3(X-b_1)(X-1)} .
$$
It equals the sum of the finite residues. Subtracting 1 from the numerator leaves that coefficient unchanged and cancels the simple poles. At the triple node the remaining residue is
$$
 \frac M{a_1^2(a_1-b_1)(a_1-1)}
 \left(\frac{M-1}{2}-\frac{a_1}{a_1-b_1}-\frac{a_1}{a_1-1}\right).
$$
Taking its real part gives
$$
 \Re\chi=
 -\frac{M\{(M-3)\cos(3\vartheta/2)+[\cot(2\vartheta)+\cot(\vartheta/2)]\sin(3\vartheta/2)\}}
 {8\sin(2\vartheta)\sin(\vartheta/2)}<0
$$
because $0<\vartheta\le\pi/4$. The mean of $\sin^2\theta_q$ is therefore greater than $1/2$ even after including the dual. For general repeated-node formulas see [González-Serrano and Maximenko](https://doi.org/10.3390/math13010034).

Write $P_\pm$ for out projections and $y$ for out energy. The identity $P_\pm\alpha_\parallel P_\pm=\pm(z/y)P_\pm$ follows from the anticommutator with the out Hamiltonian. On any vector initially in the negative band, the squared fraction transferred by the kick is $D_q=(1-z^2/y^2)\sin^2\theta_q\ge.99\sin^2\theta_q$. On the positive band the retained fraction is $1-D_q$. Average the squared norms over incoming spins, momenta and charges. For each charge the prior mean in the positive band was at most .13. Apply the reverse triangle inequality in this direct integral, also allowing for the .007 error. The resulting positive-band mean per weight exceeds
$$
 \big(\sqrt{.99(.87)/2}-\sqrt{.13(1-.99/2)}-.007\big)^2>.15 .
$$
The null right side per weight at zero reading error is at most $(51/49)(1.073\cdot.13+.133\cdot.0018)<.146$. The false rejection holds with the original, optimized and increased coefficients. In a matched control with the same pulse, masses and calibration in the two permuted exposures, the charge counts still agree exactly.

A change $o(1/N)$ in ordinary $L^1$ produces $o(1)$ change per weight on this family by the elementary bound $3N\|v\|_1$. The example has norm $\pi/(N+4)$. It settles the order needed for an order-one change in this observable. It makes no resource claim for producing a large representation or realizing these late controls in an interacting theory. Coherent interference of temporally separated field pulses has been studied in other regimes, for example by [Akkermans and Dunne](https://doi.org/10.1103/PhysRevLett.108.030401).

## Verification

* [TailCriterion.lean](../lean/TailCriterion.lean) checks 11 scalar steps including the error and final margin arithmetic. [Compilation record](../lean/S9.json). The Clifford equations, interval enclosures, character calculation and transport are supplied analytically. The formal results are conditional on their inputs.
* [speed.py](simulation/speed.py) uses python-flint 0.9.0 at 144 bits. In addition to the earlier integer interval proof it controls the large-charge gap by integrating the derivative in $t=1/q$. It bounds the derivative of the difference of the two leading corner terms before the tail. At $t=0$ the constant part cancels by definition of the exact vertex. The averaged loss at $p_+$ minus 1.0647 times that at $p_-$ has derivative above .0002 on the interval. For $f_0$ alone, monotonicity in $h$ follows from the sign of $\partial_h c$ established above. Thus both corner loss derivatives are nonnegative. The tail divided by $t$ costs less than .0001 as in S8. For a cell the calculation evaluates at the center, bounds variation in $t$ using its first derivative there and a second-order remainder, and integrates out the first-order terms successively in $S,Z$. Taylor coefficients are ordinary power-series coefficients. The endpoint rule uses three-point Gauss quadrature on each of 36 subrectangles with sixth-coefficient enclosures. The mean absolute sixth powers on a unit-radius interval and its rule sum to $1/7+3/25=46/175$. This calculation tests a different enclosure strategy for the same model.
* [delayed.py](simulation/delayed.py) compares the exact nominal probability, an instantaneous kick applied to the evolved state at $t_0$ and direct evolution with the finite bump. It integrates Bloch equations for both inequivalent Clifford sectors. The two sectors can differ after adding the bump. The profile is proportional to $\exp(-.8/[u(1-u)])$ in $(0,1)$. Direct evolution uses DOP853 over $[-9,9]$ with the bump separately resolved in $u$. The calculation varies the tolerance from $2\cdot10^{-8}$ to $2\cdot10^{-10}$ together with a change of tensor Gauss order from three to five. These floating-point checks provide no certified truncation error. The character sum is compared with the formula at 97 sizes, including direct monomial enumeration for the first 13.

| $N$ | Nominal | Instantaneous | Finite delayed perturbation |
|---:|---:|---:|---:|
| 4 | .09518856 | .45330767 | .45336524 |
| 9 | .10955932 | .47378170 | .47394650 |

These examples use the central input values of M0. Run with Python 3.14, NumPy 2.5.5, SciPy 1.18.1 and python-flint 0.9.0.

```sh
python -IBO simulation/speed.py
python -IBO simulation/delayed.py
```
