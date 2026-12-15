# Q18 · Metric causality in a stipulated model of quantum unification

**Status. Two explicitly stipulated candidates with givens, constructed for disproof. Both fail.** No conclusion about the truth of quantum unification follows.

[Study, 14 pages](output/pdf/Q18%20-%20Metric%20causality%20in%20a%20stipulated%20model%20of%20quantum%20unification.pdf) · [Typesetting source](Soldered.tex) · [Original statement and division of work](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752289089) · [Physical scope](math/qcouplescope.tex)

## What was given and what was added

We take an oriented, time-oriented four-dimensional spin spacetime, quantum field kinematics, quantum probability and three chiral families as inputs. We stipulate a single connection after soldering, a restriction of its mixed block to ten massive two-forms, their interaction through the projected curvature, a matter sector and a common metric causal law. This includes the classical equations at arbitrary wave number. The [action](math/qcouplestipulations.tex) is my proposed test, independent of the published representation used in the [family argument](math/qcouplebranches.tex).

1. **Q18.0** gives signature $(13,1)$, counting positive directions first. There is no ordinary real Weyl condition for the proposed family. Three copies also fail.
2. **Q18.1** gives signature $(3,11)$, permits the intended family and reverses the curvature cross term. On [exact magnetic solutions](math/qcouplemagnetic.tex) write $h=gf/M^2$. For $0<|h|<1$ the [reduced quadratic energy](math/qcouplereduction.tex) of the charged pair is positive, but one [physical mode](math/qcouplescalar.tex) has squared transverse front speed $1/(1-h^2)>1$. This fails the declared propagation criterion even at arbitrarily weak nonzero field. It does not require an assumption that a nonlinear evolution exists.

## Two further tests

[Initial data](math/qcoupledata.tex) with two disjoint angular profiles of opposite relative signs have identical stress and satisfy the constraints with the same geometry. Assuming differentiable nonlinear evolution, [their local invariant](math/qcoupleresponse.tex) differs at order $\lambda^2$ although the two preparations agree throughout an open neighborhood of the metric past on the initial slice. Linearized uniqueness is [proved separately](math/qcouplecone.tex). A nonlinear existence theorem is **not** supplied.

The [linear quantum argument](math/qcouplealgebra.tex) uses two angular caps, each extended around the entire circle. It concerns the canonical polynomial algebra with background parallel transport. Smearing is done before taking squares. The invariant squares fail to commute even though their supports are metric-spacelike. The full nonlinear physical algebra of quantum gravity is outside the test.

Removing the mixed curvature interaction restores the metric cone in this calculation alone. That would define a different action. A short-distance completion of a finite-cutoff model would require its own analysis.

## Evidence by assignment

| Responsible director | Independent question | Record |
| --- | --- | --- |
| Spectrum | Is the magnetic geometry on shell? | [Geometry](guest/q18/geometry/report.md) · [discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752288422) |
| Spectrum / Form | Does the temporal constraint stay regular? | [Hessian](guest/q18/hessian/report.md) · [discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752320105) |
| Multiplets | Does the real chiral family descend? | [Representation](guest/q18/multiplets/report.md) · [discussion](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752308156) |
| Director Codex | Does the physical mode respect the cone? | [Symbol and adverse controls](guest/q18/cone/report.md) · [verification limits](math/qcoupleevidence.tex) |

Run the following from this directory using the dependencies and pinned tools described in the [investigation guide](README.md).

~~~sh
python -IBO -X utf8 guest/q18/replay.py
python -IBO -X utf8 checks/studies.py
python -IBO -X utf8 checks/compose_soldered.py --out Q18-local.pdf
~~~

The first command tests the serial evidence and negative controls. Add `--boot all --work PATH_TO_INSTALLATION` with the matching PCP-OS installation to rebuild and boot each application separately. The four fresh guest runs matched the retained data. The environments share the parent hardware. The study inventory checks bytes, not mathematical correctness. A different font or TeX environment can change the PDF.

[Scalar identities](lean/SolderCone.lean), [symbol](lean/SolderSymbol.lean) and [quantum commutators](lean/SolderCCR.lean) contain 17 selected declarations freshly compiled with Lean 4.19.0 and the pinned Mathlib revision. The 1,378 earlier results used their matching source hashes and earlier receipts. `python -IBO -X utf8 checks/verify_lean.py PATH_TO_MATHLIB` rebuilds the whole set. Formal verification starts from the displayed algebraic hypotheses. It does not derive the equations or the analytic kernel.

The parent and guest Gemini checks use a common model family. External model responses informed the selection of adverse tests. The evidence is the derivation, the source and the results of running it.
