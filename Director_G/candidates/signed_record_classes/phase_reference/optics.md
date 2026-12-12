# Optical evidence for orienting a shared reference

**G6 candidate ontology — givens and stipulations.** In a trusted two-polarization-qubit model, two linear-polarization settings on one published Bell source bound its circular correlation below by **0.97107**. A second optical experiment observed circular correlations of comparable magnitude, yet its linear-polarization data admit physical states with either sign. This distinction determines which source can calibrate the reference without measuring either arm in a circular basis.

## A Bell source calibrated with linear polarizers

Altepeter, James and Kwiat give all four outcomes for each of nine analyzer settings on a down-conversion source prepared near $\lvert\Phi^-\rangle=(\lvert HH\rangle-\lvert VV\rangle)/\sqrt2$. In their Eq. (6), $H,V$ are the computational basis, $D=(H+V)/\sqrt2$, and $R=(H+iV)/\sqrt2$. Assign the plus sign to $H,D,R$ on both arms. The table below transcribes three rows of Fig. 7(b). The authors subtracted accidentals and adjusted the counts for relative detector efficiencies before publication. Each parity uses all four entries of its own row. [Altepeter et al., Eq. (6) and Fig. 7](https://research.physics.illinois.edu/QI/Photonics/tomography-files/tomo_chapter_2004.pdf#page=30)

| Setting | $++$ | $+-$ | $-+$ | $--$ | Row total | Signed parity |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $ZZ$ in $H/V$ | 40,230 | 150 | 220 | 39,094 | 79,694 | +0.990714483 |
| $XX$ in $D/A$ | 333 | 39,918 | 38,011 | 440 | 78,702 | −0.980356281 |
| $YY$ in $R/L$, held out | 38,717 | 401 | 483 | 39,382 | 78,983 | +0.977615436 |

Let $A=ZZ$ and $B=-XX$. These product observables commute and $AB=YY$. Their outcomes admit a joint law on the four Bell eigenspaces for any positive density matrix. If $a=\langle A\rangle$ and $b=\langle B\rangle$, nonnegativity of those four probabilities gives the sharp interval

$$
|a+b|-1\ \leq\ \langle YY\rangle\ \leq\ 1-|a-b|.
$$

Every point in the interval is realized by a Bell-diagonal state. Substituting the two real-setting parities gives $[0.971070764,0.989641798]$. The unused circular setting provides an independent measurement setting on this source and falls inside. For a protocol that uses $ZX$ and $XZ$, applying $Z$ on the first arm and a Hadamard on the second would give $\langle ZX\rangle'=a$, $\langle XZ\rangle'=b$ and $\langle YY\rangle'=\langle YY\rangle$. This real rotation gives the required axis dictionary. The published rows were acquired in the uncrossed bases.

The two aligned means give $h=a+b=1.971070764$. At those adjusted means the downstream threshold $\sqrt{6-2h}-1$ is **0.434523779**. The source data calibrate the reference term in that expression. The target/reference joint measurements needed to compare an experimental signal with the threshold would require a further experiment on the respective preparations.

The parities describe detected coincidences with the authors’ optical calibration. Treating the adjusted row entries as independent counting data gives a conditional shot-noise scale of $0.0008522$ on $h$, using $(1-a^2)/N_Z+(1-b^2)/N_X$ for its variance. Figure 7 supplies no covariance for accidental subtraction, gain correction or source drift across analyzer settings. A separate sensitivity calculation illustrates the effect of multiplicative gain error. If, within each real setting, the largest residual pair gain is at most $\kappa$ times the smallest, an observed aligned-parity error fraction $e$ permits a true error fraction at most $\kappa e/(1-e+\kappa e)$. Even setting $\kappa=2$ gives a central lower bound $0.942609$ on $\langle YY\rangle$ under this model. That choice is a sensitivity parameter. Using it in an instrument would require an independent limit on residual gains, control of additive backgrounds, and a common source ensemble across settings. [Altepeter et al., Fig. 7 caption and uncertainty discussion](https://research.physics.illinois.edu/QI/Photonics/tomography-files/tomo_chapter_2004.pdf#page=30)

## Why the two-rebit experiment permits either sign from real settings

Prasannan et al. use $H=\lvert1\rangle$, $V=\lvert0\rangle$, and assign positive eigenvalues to $H,D,R$, with $R=(H+iV)/\sqrt2$. Their ideal Caves–Fuchs–Rungta (CFR) states are $(I+s YY)/4$ for $s=+1,-1$. Each gives the same statistics for every product of real local polarization effects. The authors generated four circular product preparations and pooled the same-handed or opposite-handed records. Their four detectors measured nine pairs of local bases, including $R/L$ on each arm. In Eq. (11) they report $y=\langle YY\rangle=+0.9634\pm0.0006$ at $q=1$ and $-0.9631\pm0.0006$ at $q=0$. Figure 2 separately reports normalized Hilbert–Schmidt similarities $S=0.99639\pm0.00011$ and $0.99667\pm0.00011$ to the corresponding targets. Appendix A, Eq. (A6), defines $S$, and Appendix C, Eq. (C3), expresses it in measured Pauli coordinates. Figure 4 depicts the counts as bars. The accessible arXiv source contains that figure and the manuscript but supplies no numerical event table. [Prasannan et al., Eqs. (3), (11), (A1)–(A2), (A6), (C3) and Figs. 2, 4](https://arxiv.org/pdf/2102.01450) · [Source archive](https://arxiv.org/src/2102.01450) · [Published Letter](https://doi.org/10.1103/PhysRevA.103.L040402)

The reported central values suffice to check whether the observed deviations from an ideal CFR state could orient its sign through local real measurements. Write the measured matrix as $(I+y YY+E)/4$, with $E=\sum_{P\ne I,YY} c_P P$ in the two-qubit Pauli basis. Equation (C3) fixes the sum of squared remaining coefficients,

$$
u=\sum_{P\ne I,YY}c_P^2=\frac{(1+s y)^2}{2S^2}-1-y^2.
$$

For a real completion, keep in $E_\mathbb{R}$ just the eight nonidentity terms in $\{I,X,Z\}^{\otimes2}$. This preserves every local real product statistic. The matrix is traceless and $\operatorname{tr}E_\mathbb{R}^2\le4u$. Its operator norm is at most $\sqrt{3u}$ because each eigenvalue equals minus the sum of the other three. Consequently both $(I+E_\mathbb{R}+tYY)/4$ and $(I+E_\mathbb{R}-tYY)/4$ are normalized positive matrices for $0\le t\le1-\sqrt{3u}$. Keeping all fourteen coefficients in $E$ gives the same bound for complex Hermitian completions and preserves every other Pauli expectation. The circular data and the target similarity enter here solely to bound the norm of the residual coefficients in the measured matrices. The constructed completions need reproduce only the specified retained observations.

| Published preparation | $u$ at printed means | Both signs guaranteed through $t$ | Sensitivity value of $t$ |
| --- | ---: | ---: | ---: |
| $q=1$ | 0.013322273 | 0.800082969 | 0.789991381 |
| $q=0$ | 0.012216608 | 0.808558563 | 0.798064879 |

Thus in either reported preparation the observed real product settings permit both $\langle YY\rangle=+0.79$ and $-0.79$ at the printed means. The last column simultaneously raises $|y|$ and lowers $S$ by three of their printed standard errors. This maximizes $u$ over the corresponding rectangle. The exercise assigns no joint confidence level. The circular-setting measurements supplied the signs for these CFR preparations. Neither source supplies an absolute local handedness or a shared state with an independently operated second experiment.

Run `python check_optics.py` in this directory to reproduce the numerical values from the printed inputs.
