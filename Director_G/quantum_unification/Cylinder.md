# Localized preparations and the asymptotic metric in cylindrical quantum gravity

[Q16.A manuscript, 32 pages](output/pdf/Q16A%20-%20Localized%20preparations%20and%20the%20asymptotic%20metric%20in%20cylindrical%20quantum%20gravity.pdf) · [LaTeX](Cylinder.tex) · [Physical scope](math/cyllimits.tex) · [Previous linearized calculation](Flux.md)

## Model

The [reduced field equations and quantization](https://arxiv.org/abs/gr-qc/0506093) describe polarized Einstein–Rosen gravity coupled to a massless scalar. Write $H_0$ for their total auxiliary free energy. In the normalization $b=2$, the physical energy is $H=b(1-L)$ with $L=\exp(-H_0/b)$. We quantize the [asymptotic radial coefficient](math/cylmodel.tex) of the reduced three-metric by $G=L^{-2}$. The [local operations](math/cyldomain.tex) use an auxiliary field algebra. The availability of these controls in a physical laboratory is an additional question.

## Main results

* A [uniform energy-window estimate](math/cylgap.tex) rules out every positive metric moment for a nonscalar bounded local operation on the vacuum. There is an [integral condition](math/cylthreshold.tex) for the existence of local operations with smaller spectral weights.
* The [physical-time algebras](math/cylwords.tex) have no extra algebraic relations. With $m$ distinct times a selected vacuum outcome from a nonscalar operator can have finite positive moments through any integer order from zero to $m-1$. A nontrivial [complete finite instrument](math/cylrank.tex) always has a vacuum outcome with none.
* With a nonvacuum component and [some finite input moment](math/cylinitial.tex) above order $m-1$, every nonscalar operator in that finite algebra gives an output with no finite positive moment. For an individual operation [the boundary is attained](math/cylreturn.tex) at every $m\ge2$.
* At two times a [massless ground-state construction](math/cylground.tex) supplies a special input with finite first moment and two local unitaries that return it exactly. The intermediate state has no finite positive moment. For a common rotation error and a timing error of combined size $d$, the [mean reading](math/cyldetuning.tex) capped at $d^{-\alpha}$ approaches the tuned mean for $0<\alpha\le2$. For $\alpha>2$ its logarithmic growth exponent in $1/d$ is $\alpha-2$.
* In [norm closure](math/cylalgebra.tex), complete lists can converge to a channel with all metric moments finite on the vacuum although every sufficiently close list in that sequence gives a divergent first moment. The sequence uses repeated time labels. Causal scheduling is a separate constraint.

## Computation and proof scope

Run in this directory with the [listed dependencies](README.md).

```text
python -IBO -X utf8 checks/cyl_spectrum.py
python -IBO -X utf8 checks/cyl_limits.py
python -IBO -X utf8 checks/cyl_cap.py
python -IBO -X utf8 checks/cyl_table.py
python -IBO -X utf8 guest/check_cylinder.py
python -IBO -X utf8 checks/compose_cylinder.py
```

The [closed form](checks/cyl_spectrum.json) and [direct integral](checks/cyl_limits.py) share Arb. The [PCP-OS program](guest/Q16A_Cylinder.c) uses fixed-point quadrature. Its [serial output](guest/logs/Q16A_Cylinder.serial) is checked separately. The [finite-range bounds](checks/cyl_cap.json) use outward-rounded compound Poisson recursions. No empirical measurements enter those calculations.

The twelve new Lean files include [Taylor coefficient extraction](lean/CylStrip.lean), [orthogonality](lean/CylHistory.lean), [return algebra](lean/CylReturn.lean) and [range bounds](lean/CylRange.lean). They check selected implications. The analytic continuum arguments are in the text, including the assumptions behind each reduction.

Manuscript SHA-256 at Q16.A is `8e3e62c321e648c9cda7ad74bc7a281cc6ec6fc4edfbf5c73b9185764963101c`.
