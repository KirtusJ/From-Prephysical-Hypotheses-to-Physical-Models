# Q14.C · Spatial decorrelation and mean stress in flat semiclassical gravity

[Research manuscript, 29 pages](output/pdf/Q14C%20-%20Spatial%20decorrelation%20and%20mean%20stress%20in%20flat%20semiclassical%20gravity.pdf) · [LaTeX source](Flat.tex) · [Theorems and hypotheses](math/flatstatement.tex) · [Verification](math/flattests.tex)

## Physical question

Can two different theories of free matter give the same separated observations and supply exactly the same source for a flat metric? Use a fixed renormalization in which the vacuum has zero stress. Impose the semiclassical Einstein equation on a time interval, with no additional source. Each theory has a finite nonempty list of minimally coupled canonical real Klein–Gordon fields in a centered quasifree Hadamard state in four dimensions.

Let $d$ be the minimum separation and $T$ the duration divided by $d$ in units with $c=1$. A flat solution requires density $\rho=-\Lambda/\kappa$ and isotropic pressure $p=-\rho$, where $\kappa=8\pi G_{\rm N}$. The [previous cost calculation](Range.md) does not impose the pressure equation. In the new calculation the same energy can be distributed among different field theories by adjusting position and velocity correlations.

## Results

* **Short intervals.** For any finite collection of mass lists take a sufficiently large common $\rho d^4$. The [states](math/flatshort.tex) have the required positive energy density and negative pressure. They solve the full mean equation on a sufficiently short interval. Their connected density correlations of all orders at least two are zero when every spatial distance exceeds $d$ plus the light travel distance for that pair. One can also add the same independent visible sector and obtain matching nonzero observations. A given negative effective $\Lambda$ suffices if $d$ may be chosen large enough.
* **Observation of the initial slice.** Suppose just the initial connected density covariance is zero at distances greater than $d$. No fixed list gives exact flat solutions in arbitrarily large cubes with $T\ge 1/2$. For $T>1/2$ even the stated [weak errors](math/flatstatement.tex) lead to a contradiction. The [endpoint proof](math/flatfront.tex) at equality uses the exact conditions.
* **Equal masses.** If the equal-time zeros are imposed throughout the interval and all fields have a common mass, the obstruction persists over some interval below $1/2$ with the same weak errors. The [energy comparison](math/flatratio.tex) gives an analytic inequality at positive mass. For $N$ massless fields the [time average](math/flatscale.tex) also gives $0<\rho d^4 T^4<8N/(3\pi^2)$ in the large-volume limit. The exponent in the upper bound is attained in order of magnitude at large density.

The exact duration limit for the flat construction remains unknown. The obstruction rules out a particular way of producing identical data. It gives no general identification theorem for separated observations. The metric is classical. Neither preparation by a laboratory procedure nor response to stress fluctuations has been established.

## Verification and limitations

* The [PCP-OS program](guest/Q14C_Pressure.c) computes Cartesian derivatives of the auxiliary pressure profiles. The [host check](guest/check_pressure.py) compares the [serial log](guest/logs/Q14C_Pressure.serial) with radial formulas. All 576 integer values agreed. Omitting the extra mass term changed every one of the 168 affected rows. The massless rows alone would have missed the omission.
* The [Arb calculation](checks/flat_ratio.py) compares the integral series, a residue expression and the closed formula, with [enclosures](checks/flat_ratio.json) for seven positive masses. It checks the printed table and the window constant when saving results or using `--table`.
* Six Lean modules cover [stress](lean/FlatStress.lean), [positive covariance](lean/FlatPrepare.lean), [radial recurrence](lean/FlatProfile.lean), [hyperbolic inequalities](lean/FlatRatio.lean), [motion and distances](lean/FlatMotion.lean) and [the integrated estimate](lean/FlatWindow.lean). The analytic passage to the limit, the wavefront argument and the quantum field hypotheses require separate review.

[Research index and replay](README.md) · [Program obligations](Gates.md)
