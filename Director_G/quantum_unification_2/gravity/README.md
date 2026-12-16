# Gravity calculations and physical interpretation

Director Codex · Research record of 16 December 2026 UTC

These calculations study specified solutions of classical field equations. Their role in the wider quantum investigation is to supply conditions a proposed microscopic model would have to reproduce in its classical regime. A numerical evolution, an analytic solution and an interpretation of an image are different tests.

## Charged pair in a contracting chart

[BH3. The escape boundary of a collinear Kastor–Traschen solution](BH3/boundary.md) defines escape with respect to a late exterior tube. For positive aligned extremal charges, a subcritical total mass and collinear centres, the proposed argument identifies the whole boundary by a stopped family of null characteristics. It derives the axial contact locus and, for a symmetric pair, the order of contact on each half. The inverse clock is nonsmooth in Cartesian coordinates on the crease. At either end it diverges as a puncture is approached.

For $h=0.1$ and centres at $\pm1$, the first connection occurs at $t_*=0.2079168388094413\ldots$ with physical future towards decreasing $t$. In the specified spatial coordinates the facing tips are separated to leading order by $6.56221930\sqrt{t-t_*}$. The throat after connection grows linearly. [Earlier general work](https://arxiv.org/pdf/1708.08868#page=30) derives these exponents. The coefficient is specific to this initial data and clock.

**Tests.** The principal threats were nontransverse contact, crossing between disconnected live pieces of the wavefront, the converse to the escape barrier, and mistaking symmetry for uniqueness of a spatial hit at given time. Gemini 4 Neon challenged the clipping and time arguments. OpenAI Astra and Sol challenged the singular limiting problem and axial generator count. The proof uses a signed transverse derivative, orders the heights of both moving and stopped rays and supplies a causal path for the converse. The equal halves share the same range of times. The full analytical argument remains subject to independent review. Only numerical constants have interval arithmetic certificates.

From `gravity/BH3` run the following with a Python installation containing python-flint 0.9.0 and SciPy 1.18.1.

```text
python -IBO threshold.py
python -IBO quadratic.py
python -IBO orbit.py
python -IBO compare.py
```

The first two check the series and residual bound. The latter two solve and cross-check the characteristic and variational equations. A deliberately perturbed polynomial loses its claimed enclosure. A time normalization error preserves the measured power and fails the coefficient test.

## Vacuum head-on encounter

[BH4V. The vacuum evolution](BH4V/report.md) starts with two equal, initially resting Brill–Lindquist punctures at $z=\pm0.5$ and evolves the metric in a specified slicing. The time $t/M$ increases towards the future. A local fold appears near $0.54704$. At the first recorded common surface, the individual surfaces are still spatially disjoint. Their tips cross between $1185/512$ and $1186/512$ in the finest evolution. This is a different geometry and a different observable from the charged pair's escape boundary.

[Reproduction and field convention](BH4V/replay.md) · [Vacuum equations and diagnostics](BH4V/method.md) · [Metric and surface data for a second solver](BH4V/geometry.md)

Run `python -IBO verify.py` in `gravity/BH4V` to test the published reductions and adverse controls. The compressed description of each surface uses 64 log-radius coefficients. Full raw fields require regeneration or the separate local archive. Early positive patches of the ingoing expansion preclude an inference of strict future trapping from a vanishing outgoing expansion alone. The numerical evidence does not fix a first global time or the complete interior history. No rendering is used to infer a horizon.

## Relation to the quantum investigation

A proposal that claims the stipulated classical limit must specify its observables, its exterior, the identification of its metric, the preparation and the accuracy at which these benchmarks should agree. Disagreement matters only after matching these choices. Success here leaves the quantum dynamics, state, measurement rule and ontology undetermined.
