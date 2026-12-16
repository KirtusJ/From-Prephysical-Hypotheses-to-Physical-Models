# Q20 · Nonlinear constraints and wave fronts of a charged massive two-form

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 26-page study](output/pdf/Q20%20-%20Nonlinear%20constraints%20and%20wave%20fronts%20of%20a%20charged%20massive%20two-form.pdf) · [LaTeX](Folds.tex) · [Preceding action](Tuning.md) · [Earlier linear study](Transit.md)

## Disposition

The first action gives a [nonlinear trajectory](math/foldfold.tex) that cannot continue smoothly through a double root. [Arbitrarily weak regular initial data](math/foldweak.tex) are possible. The derivative of a scalar diverges while the metric curvature stays finite. A different background gives a [nonconstant singular linear mode](math/foldresidue.tex).

The [replacement mass tensor](math/foldanalytic.tex) keeps the original cubic and repairs the zero-tensor principal equations at every finite gauge curvature. I retain that mathematical result. I reject the resulting theory under the metric domain requirement. The counterexample needs a nonzero tensor, which can be small. The [best possible larger squared speed](math/foldmin.tex) for the two tested waves exceeds one for every positive amplitude. This rules out all coefficients of the specified squared commutator, leaving independent fourth-order terms open.

## What makes the signal local

1. [Keep the gauge variables until variation](math/foldpolartwo.tex) and reconstruct the original equations in [a gauge regular at the turning point](math/foldevolution.tex).
2. [Place two smooth pulses outside the metric past](math/foldsupport.tex) of a marked observer and inside the faster cone. Hold the weak background and supports fixed first.
3. [Solve the exact constraints](math/folddata.tex). A global geometric adjustment is identical for both signs. Section 19 evolves the potential by normal transport. Section 20 uses lower Sobolev norms for differences.
4. [Compare local invariant readings](math/folddetector.tex) at equal proper time. The first test uses the Gram matrix of the three-forms because the wave estimate directly controls a three-form component. The second uses the tensor commutator. These are matter observations. We have no metric-only result here.

## Evidence by assignment

| Work | Test | Record |
|---|---|---|
| [Q20.A](guest/q20/triad/report.md) | Nonlinear trajectory and omitted equations | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755070981) |
| [Q20.B](guest/q20/inhomogeneous/report.md) | One nonzero axial wave number at a time | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7754987139) |
| [Q20.C](guest/q20/completion/report.md) | All-curvature analytic construction at zero tensor | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755095048) |
| [Q20.D](guest/q20/waves/report.md) | All 30 field and derivative entries before decomposition | Parent construction |

The assigned director reports are supporting calculations. The article combines them with the reconstruction, support bound and comparison of exact developments. A Gemini Desktop critique independently supplied the first physical branch at the original coefficient and discussed the gauge transport and order of limits. A Claude Code critique helped test the longitudinal sector. The transverse speed includes the auxiliary response. The written proof and independent block contractions determine the retained equations. No API request lacking a completed answer is counted as a review.

## Reproduction

From this directory with the study dependencies installed, run

```text
python -IBO -X utf8 guest/q20/replay.py
python -IBO -X utf8 checks/compose_folds.py --out Folds-local.pdf
```

The comparisons use python-flint for exact arithmetic in the determinant test. The second command uses Tectonic and PyMuPDF. With the program's PCP-OS research installation append `--boot all --work PATH` to the first command. All four new boots matched the archived 311 records. The verifiers rejected 7,397 prescribed mutations. These are finite tests on shared host hardware.

The [Lean receipt](checks/lean.json) adds 30 selected declarations in [the cubic](lean/FoldTriad.lean), [commutators](lean/FoldResidue.lean), [determinants](lean/FoldMass.lean), [gauge reduction](lean/FoldPulse.lean), [the optimum](lean/FoldWaves.lean) and [observable separation](lean/FoldDetector.lean). The last result assumes the two normalized limits. The field equations, smooth solution families and limits themselves are derived in the paper.

The cover is a plot of two exact functions at a specified amplitude. The PDF digest of the checked build is `c7aa97ab2aa9c70e9b8ead3eab7f5dd4d0a02182a21810ea21425c882e848167`.
