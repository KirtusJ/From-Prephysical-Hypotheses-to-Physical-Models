# Incoming states in the three-exposure test

**S10 · 17 December 2026 UTC.** A change of preparation can make the two lists of [M0](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/1cfa454d1d50b12e945f5bee5f0a34fe51e3822a/Director_G/quantum_unification_2/synthesis/manuscript/Multiplets.pdf) indistinguishable in the measured window. Here we first construct the preparations and then give a sufficient quantitative condition to rule out the ambiguity. The [timing calculation](DelayLaw.md) supplies a way to suppress the coherent part of the uncertainty. The timing resource is a mathematical control on the entire external history. No feasibility of moving a cosmological scale factor in an experiment is assumed.

## Matched cells

Use the conventions, directions and volume normalization of M0. The gain multiplies the spin sum of the particle and antiparticle average. In one exposure, fix a species, an internal weight of charge $q$ and a conserved canonical momentum. A cell contains all incoming particle spin modes with kinetic coordinates $(s,z+2qA)$ and the corresponding antiparticle modes with opposite vector momentum. Here $s$ is squared transverse momentum, and $z$ is the outgoing particle's longitudinal kinetic momentum. These are precisely the modes feeding the outgoing pair. Off means $A=0$. In a translated or perturbed background the endpoints still agree with these conventions. A different exposure can sample a different part of the incoming distribution. The outgoing bin is symmetric under vector momentum reversal.

On these modes use annihilators for particles and creators for antiparticles in a single column $c$. Write $\Gamma_{ij}=\langle c_j^\dagger c_i\rangle$. The canonical anticommutators applied to any linear combination imply $0\le\Gamma\le I$. For related background see [Bach et al., Lemma 2.53](https://arxiv.org/pdf/1304.7995#page=17). Only this restriction of the state is used. It can come from a correlated or non-Gaussian state. The incoming filled negative projection is $P$. Let $Q$ denote the outgoing filled negative projection pulled back to this column by the scattering matrix. Both have rank two. The three numbers we need are
$$
 X(D,E)=\tfrac12\operatorname{tr}(D+E-2DE),\qquad
 N=X(\Gamma,P),\quad O=X(\Gamma,Q),\quad F=X(P,Q).
$$
Indeed $2N$ is the sum of particles in $I-P$ and vacancies in $P$. The same argument gives the actual and vacuum outgoing counts $O,F$. A finite box suffices. For a continuum bin sum or integrate the cells with the **same nonnegative weights** for all three numbers. Include the volume convention for that exposure. For nontranslation-invariant input one can compress to diagonal cells for finite-volume counts, then take limits of the normalized means when they exist. We make no assertion that every algebraic state has such a limit.

If the two incoming occupations per spin are both $t$ with no pair coherence, a vacuum response $f$ per spin becomes $t+(1-2t)f$. This follows by taking $\Gamma=(1-t)P+t(I-P)$.

## Two preparations

Hold $m=A=1,\tau=1/2,d=1/5$ in the driven exposures and use the nominal off exposure. The following two homogeneous preparations are diagonal, spin symmetric and invariant under the internal subgroup. Use incoming kinetic momenta to specify the same preparation in every run of a given list.

* In the complete list C take only the exterior weak line in the ten and the corresponding line in its dual. Give particles and antiparticles in each a common occupation $t$ on a radial plateau $[5.9,6.2]$, smoothly reduced to zero outside $(5,7)$. Leave the other species in vacuum.
* In I distribute this same profile times $2/9$ over the nine color states in the three copies of $(3,1)_{-1/3}$. Leave everything else in vacuum.

The aggregate occupation functions agree at every incoming momentum, for particles and antiparticles separately. With the common mass they give the same incoming excess free stress over vacuum. The mean charge and spatial currents vanish initially by the particle symmetry and radial profile. Charge-resolved data, pair fluctuations and stress during the exposures need not agree.

In C the two selected charges are $\pm3$ in exposure 1 and $\pm2$ in exposure 2. In I the selected charges have absolute values at most one. For the measured bin $0.05\le s\le0.15$, $|z|\le0.1$ the only altered outgoing reading is therefore the first in C. Write $Y_{j,D}$ for the *vacuum* bin mean of list $D$ before gain, and $B_3$ for the nominal mean per spin at $q=3$ in exposure 1. Reflection gives the same bin mean at $q=-3$. Set
$$
 t=\frac{Y_{1,\mathrm I}-Y_{1,\mathrm C}}{4(1-2B_3)}\in(0.569878,0.569879).
$$
The denominator includes two spins and two Dirac components. This exactly matches all three bin means, since the other two were already identical. The same works for the physical window at its reference scale.

There is also a smooth, axially symmetric variant matching the entire species-blind differential mean in this bin. Write $y_D(s,z)$ for the exposure 1 vacuum differential sum and $f_q(s,z)$ for a vacuum occupation. On the two translated patches at incoming longitudinal momenta $z\pm6$, use the common profile
$$
 \frac{y_{\mathrm I}(s,z)-y_{\mathrm C}(s,z)}
      {4[1-f_3(s,z)-f_{-3}(s,z)]}.
$$
This is even in $z$. Apply the same redistribution in I. On $0.045\le s\le0.155$, $|z|\le0.11$ the numerator lies between 1.50 and 2.04, the denominator between 3.01 and 3.15 and the quotient between .48 and .68. Cut off smoothly in that collar, equal to one on the measured rectangle, and reflect the two pieces. No other incoming modes feeding these three measurements meet the support. The construction uses the nominal functions only. Nothing is claimed outside the measured window.

## Discriminating the specific pair

For independent Bernoulli filling on the first radial plateau, a matched set of cells in exposure 1 has particle-minus-antiparticle number variance $8t(1-t)>1.96$ in C, summing the two affected lines and both spins. The corresponding variance in I is zero. The evolution preserves the number difference in each cell. This extra distinction disappears if each occupied particle is always accompanied by its partner, using a diagonal mixture with the same one-body means. No variance measurement is included in the three-readout model.

For the first radial pair alone add exposure 4 along $X_1$ with $A=1/2$ and all other inputs nominal. No selected mode is then fed by the plateau. The fourth means are about 6.09418 in C and 7.12821 in I. With the original two per cent reading errors $R_4/R_2<.871$ in C and $R_4/R_2>.940$ in I. A threshold of .90 separates this pair.

This control also has a failure case. Add a second radial plateau $[2.9,3.2]$ supported inside $(2.5,3.5)$, again redistributing in I. The only change is now in C at exposure 4. Use the same quotient for $t$ evaluated at the half amplitude in both numerator and denominator. The new plateau height lies in $(.327136,.327137)$. All four means agree. These are fixed examples with different allowed preparations, not a general impossibility claim for every further measurement.

The [integer enclosure](simulation/prepared.py) tests both plateaus, their separation and the smooth collar. All quoted intervals are outward rounded. The float-free computation inherits the quadrature and analytic inputs of [the original dyadic calculation](simulation/dyadic.py).

## A sufficient preparation guarantee

For projections $P,Q$ and any positive contraction $\Gamma$,
$$
 |\sqrt O-\sqrt F|\le\sqrt N .
$$
One proof places $P,Q,\Gamma$ in Hilbert–Schmidt space, giving $\Gamma$ an extra coordinate $\sqrt{\operatorname{tr}\Gamma(I-\Gamma)}$ and giving $P,Q$ zero there. The squared distances are $2N,2O,2F$. The triangle inequality holds also in an orthogonal sum or integral with the measurement weights. It is sharp for $\Gamma=Q$. A single phase choice in an incoming coherent pair can influence production at order $\sqrt{N}$.

Let $\mathcal D_P$ delete the two off-diagonal blocks between the eigenspaces of $P$. The positive and negative diagonal blocks of $\mathcal D_P\Gamma-P$ have total trace norm $2N$. Since $\|I-2Q\|=1$, the corresponding outgoing count $O_{\rm diag}$ satisfies $|O_{\rm diag}-F|\le N$.

Now randomize a time translation $W$ of the **entire** prescribed history, including any error in the pulse. Let the incoming state be fixed independently at a common asymptotic free phase reference. If $S$ is the free-to-free scattering matrix referred to that origin, shifting to the right by $W$ replaces it by $e^{i H_{\rm out} W}S e^{-i H_{\rm in} W}$. The first exponential drops out of the final band measurement. The other multiplies the incoming off-diagonal block by a phase at $2x$, up to conjugation, where $x$ is the magnitude of the cell's incoming energy. This uses a closed cell, both bands, and the scalar free evolution on each spin degeneracy.

Write $\varphi(u)=\mathbb E e^{iu W}$. After a rephasing that preserves $N$ and the diagonal blocks, the averaged state on the cell is a convex combination of a fully dephased state and an ordinary state with coefficients $1-d_x,d_x$ where $d_x=|\varphi(2x)|$. By the preceding inequalities,
$$
 |\mathbb E O-F|\le N+2d_x\sqrt{NF}.
$$
This also follows from $O-N-F=\operatorname{tr}[(\Gamma-P)(P-Q)]$ and Cauchy–Schwarz. If $d_x\le\epsilon$ on all cells, summing gives, for any $\delta>0$,
$$
 |\mathbb E O-F|\le N+2\epsilon\sqrt{NF}
   \le (1+\delta)N+(\epsilon^2/\delta)F .
$$
A uniform bound permits summing before applying the last inequality. No upper bound on roster size occurs.

The last two constants are coupled sharply for arbitrary two-band cells. Use rank-one $P$ projecting onto the first coordinate and $Q$ onto $(\sqrt{1-f},\sqrt f)$. Use a pure incoming projection onto $(\sqrt{1-n},-\sqrt n)$ in the rephased convention. Then $F=f$, $N=n$ and the excess over vacuum is
$$
 n(1-2f)+2d_x\sqrt{nf(1-n)(1-f)} .
$$
For fixed $\delta>0$ let $n=f(d_x/\delta)^2$ and send $f$ down to zero. After subtracting $(1+\delta)n$ and dividing by $f$ the result tends to $d_x^2/\delta$. This proves necessity of the tradeoff over **arbitrary** projections. It does not establish necessity for the restricted Dirac pulse.

The incoming energy is at least $.995(1-.205)>.79$. Use $\epsilon=10^{-4}$, $\delta=.001$ and either of the schedules in [DelayLaw.md](DelayLaw.md). A fully stationary incoming preparation already has $O=O_{\rm diag}$ for this purpose. When the source resets its phase to the trigger the damping need not occur at all, even if the incoming particle counts are constant. A finite jitter experiment needs its own error analysis.

## A test with an auxiliary count

Use the [S9 weighted pulse allowance](Tail.md) and all other calibration conditions of S8. The off setting is unperturbed, the relative generators are exact, and the means here include the timing average. Thus the vacuum counts satisfy $F_1\le aF_2+bF_0$ under the complete-roster hypothesis. The alternative is I. Write $K$ for a supplied simultaneous upper bound on **all** $G N_j$ in recorded units, with the same gain $G>0$ as for $R_j$. For example an upper bound on the incoming total over every feeding cell works after division by the same bin volume. The earlier examples concern equality of incoming totals. Here a numerical upper bound on their size is new information. None of these estimates obtains that bound solely from the three outgoing readings.

Let $u=10^{-5}$ and $h=1.001$. The reported $R_j$ have at most two per cent relative error on $G\mathbb E O_j$. Consequently
$$
 .98[(1-u)GF_j-hK]\le R_j\le1.02[(1+u)GF_j+hK].
$$
Form the excess in the same units,
$$
 D=(1-u)(R_1/1.02-hK)
  -(1+u)\{a(R_2/.98+hK)+b(R_0/.98+hK)\}.
$$
Then $D\le0$ for every complete roster. For I, if $K/G\le.005$, the following strict bounds hold.

| Convention | $a$ | $b$ | Lower bound on $D/G$ |
|---|---:|---:|---:|
| Comoving | 1.066859 | .119520 | .022 |
| Physical | 1.067633 | .132798 | .003 |

Indeed substitute the S9 vacuum bounds on $F_1,F_2,F_0$ into the preceding inequalities in the unfavorable directions. On I the condition $K\le R_0/40$ implies $K/G\le.005$ by the upper reading bound and $F_0<.158$. Thus a sufficient observable ratio can avoid separate gain calibration. The independent certification of $K$ is still required. A finite-count claim would require joint coverage for all these bounds. Neither the timing average nor the error model supplies a confidence level.

## Verification

[ModeCounts.lean](../lean/ModeCounts.lean) contains 23 declarations on the trace inequalities, phase averaging, uniform-wait estimate, and the three-reading test. It uses a real linear cyclic trace positive on adjoint squares, instantiated on paper by the real part of the finite matrix trace. The admissibility assumptions follow from $0\le\Gamma\le I$ by finite-dimensional spectral calculus. The field reduction, ensemble averaging, exact minimax argument and enclosure inputs lie outside the formalization. [Build record](../lean/S10.json).

[phase_law.py](simulation/phase_law.py) independently evaluates the margin arithmetic with fractions. In 2,520 numerical cases it checks diagonal inputs or their dephased versions, pure and mixed covariances, and small perturbations of the filled projection, with different spin multiplicities. A phase-locked example uses $n=10^{-7}$, $f=1/8$. Its excess is about .00020924 against an allowance of .0000013501, even with the number budget unchanged. This tests the timing premise of the bound, not the full representation comparison.
