# Linearized curvature and local stress measurements in a finite region

[Q15.E manuscript, 30 pages](output/pdf/Q15E%20-%20Linearized%20curvature%20and%20local%20stress%20measurements%20in%20a%20finite%20region.pdf) · [LaTeX](Flux.tex) · [Source criterion](Ward.md) · [Time slabs](Phase.md)

## Matter and geometry

Take the canonical stress of $N$ independent real massless scalar fields in the Minkowski vacuum, divided by $\sqrt N$. Impose the linearized Einstein equation as an exact operator identity with the coupling absorbed into the curvature. The paper constructs a [curvature on the original Fock space](math/flxfield.tex). It also gives a local Gaussian curvature with the [same full ordered two-point function](math/flxcovariance.tex) and a different source.

A [smeared curvature on a shell](math/flxshell.tex) in the first theory generates a time shift of observables in the interior. This excludes relative locality to the original stress. An observer with access only to stress operators in a connected open set has the [orthogonal invariants of the first derivative fields](math/flxreconstruction.tex). The Gaussian theory commutes with its interior stress, even though linear response calculated from the vacuum commutator agrees. There is also a [difference on time slabs](math/flxcomparison.tex) when one includes all the tensor components.

## Energy restriction

Write $S_N$ for the supremum of the squared norm of the commutator of the shell unitary and an interior stress unitary, applied to the vacuum. Restrict the mean matter energy after the interior operation to at most $E$. For the time shift $\Delta=\lambda/\sqrt N$ and a double cone of radius $r$, set $\delta=|\Delta|/r$, $b=E|\Delta|$. Let $x_*$ solve $\tan(x/2)=x$ in $(0,\pi)$ and put $a=\min(\pi,\max(b,x_*))$, $q=\min(1,b/a)$. The [asymptotic law](math/flxoverview.tex) is

$$
S_N=2q(1-\cos a) - q(-\cos a)\frac{\pi^2}{4}\delta^2+o(q\delta^2).
$$

It holds uniformly in the species count and positive budget as $\delta$ decreases to zero within the spatial margin. With no budget use $a=\pi$ and $q=1$. The correction comes from [timelike commutation](math/flxsupport.tex). The [limiting energy profile](math/flxlimit.tex) concerns deviations about the optimal frequencies. An [energy-correlated pair](math/flxpackets.tex) and a [bounded local unitary](math/flxfilter.tex) attain the two orders asymptotically. A simpler [quadratic operation](math/flxwitness.tex) attains the leading slope in the stated scaling.

These assertions concern a specified operator equation and a vector norm. They establish neither a causal communication protocol nor the dynamics of spacetime. See [physical limitations](math/flxrestrictions.tex).

## Reproduction

Run in this directory with the [listed dependencies](README.md).

```text
python -IBO -X utf8 checks/response.py
python -IBO -X utf8 checks/flux_table.py
python -IBO -X utf8 guest/check_flux.py
python -IBO -X utf8 checks/compose_flux.py
```

The [interval results](checks/response.json) and [guest record](guest/logs/Q15E_Flux.serial) can be compared with the [PCP-OS program](guest/Q15E_Flux.c). Two numerical methods share the same interval library. The emulated guest and host share a computer. The [scope of the numerical and formal checks](math/flxcalibration.tex) distinguishes them from analytical arguments in the paper.

SHA-256 of the manuscript at Q15.E is `7dfcd1258d24d872915495a7892b158e057c9483938991cccf15931aa5ba24fc`.
