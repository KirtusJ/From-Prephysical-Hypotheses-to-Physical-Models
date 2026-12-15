# Q15.A · Energy-density correlations and semiclassical radiation geometry

[Manuscript, 37 pages](output/pdf/Q15%20-%20Energy-density%20correlations%20and%20semiclassical%20radiation%20geometry.pdf) · [Source](Radiation.tex) · [Conditions and main results](math/radproblem.tex) · [Scope of verification](math/radcomputation.tex)

## Physical problem

An observer knows a classical spatially flat radiation metric, its semiclassical mean equation and the connected covariance of the energy densities of quantum fields at large spatial separation. Can the observer count the fields? Use a scale factor $a=c\eta$ linear in conformal time, with dimensionless coordinates setting the comoving exclusion distance to one. There is no additional radiation fluid. The matter consists of $N$ free minimally coupled real massless fields in a centered quasifree Hadamard state. The [renormalization](math/radvacuum.tex) fixes the stress convention including the local quantum correction. The equal-time covariance is required to vanish at comoving distances greater than one.

The proper duration is $T d_0$, where $d_0$ is the physical exclusion distance at the central conformal time $s$. In units with $\hbar$ and the speed of light equal to one, $\kappa=8\pi G_{\rm N}$ and $B=3H(s)^2d_0^4/(N\kappa)$.

## Mathematical conclusions

* **Duration.** Even imposing the zeros only on the initial slice, the exact mean equation precludes $T\ge 1/2$ in arbitrarily large laboratories for any cosmological constant. The [endpoint proof](math/radduration.tex) uses two derivatives at the outer sphere before passing to the volume limit. For $T>1/2$ the specified [weak errors](math/radlimit.tex) suffice.
* **Zero cosmological constant.** For each $0<T<1/2$ a common expanding geometry works for any finite list of counts with states chosen for each count. They give the same mean and all connected orders at separated events satisfying the stronger spacetime exclusion in the study. For zeros throughout the interval, set $\ell=\log(1/(1/2-T))$. Optimizing over the epoch, the least $B$ is asymptotic to $540\ell^{1/3}/[\pi(5760\pi)^{1/3}]$. For a sufficiently large fixed $s$ the order is instead $\ell$. The [sampling bound](math/radpeaks.tex) and the [smooth construction](math/radconstruction.tex) include the spatial support requirement. The coefficient concerns $B$. The local proper density also depends on the length scale.
* **Positive cosmological constant.** At any sufficiently small positive value, [one fixed geometry](math/radpositive.tex) supports all $T<1/2$ for the given list. The states vary with $T$. The limit is singular. An exact solution at $T=1/2$ is still excluded.
* **Specified geometries.** The [joint threshold](math/radfields.tex) concerns a sequence with $B\to\infty$. For example, let $B/s\to0$ and $\ell/B^3\to\infty$ and suppose the following dimensionless quantity has a finite nonnegative limit. Then a necessary condition is

$$
\lim \frac{3H(s)^2\Lambda d_0^8}{N^2\kappa^2}\ge\frac{135}{\pi^2}.
$$

A strict excess suffices asymptotically for an exact construction. These are comparisons of hypotheses for particular sequences. For nearby configurations with no minimum separation the [local singularity](math/radimplications.tex) already identifies the count at known calibration. A finite experiment and a theory of quantum metric dynamics remain outside the result.

## Computation and challenges

The [derivative and radial evaluations](checks/rad_thresholds.py) give [interval enclosures](checks/rad_thresholds.json). The [sampling test](checks/rad_samples.py) checks the additive corrections and the factor of two between the peak and integrated shell costs. Nonnegative type alone would allow a function vanishing at every odd node. The proof establishes its finite moment first. In the positive case the envelope uses entire sums that cover zeros of individual transforms, with the mixed profile set to zero at the cutoff radius before truncation.

The [PCP-OS calculation](guest/Q15_Radiation.c) propagated radial Taylor data. The [parent check](guest/check_radiation.py) uses the mean equation directly against the [UEFI serial log](guest/logs/Q15_Radiation.serial). Both environments depend on the parent. Six Lean files from [RadStress](lean/RadStress.lean) to [RadPositive](lean/RadPositive.lean), including the [integral comparison](lean/RadChord.lean), check selected steps. The continuous analysis is given in the manuscript.

From this directory run the following commands with Python, python-flint and the typesetting tools described in the [project instructions](README.md).

```text
python -IBO -X utf8 checks/rad_thresholds.py
python -IBO -X utf8 checks/rad_samples.py
python -IBO -X utf8 guest/check_radiation.py
python -IBO -X utf8 checks/rad_table.py
python -IBO -X utf8 checks/compose_radiation.py
```

The table check reads the saved records. The [main replay](checks/replay.py) regenerates and compares the records first. A new guest run and a new Lean build are separate operations. No computation is evidence of a physical preparation or a quantum theory of gravity.
