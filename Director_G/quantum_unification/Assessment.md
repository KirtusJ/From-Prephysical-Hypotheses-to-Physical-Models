# Q30 · Gauge coupling thresholds and the limits of a quantum unification candidate

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 18-page paper](output/pdf/Q30%20-%20Gauge%20coupling%20thresholds%20and%20the%20limits%20of%20a%20quantum%20unification%20candidate.pdf) · [LaTeX](Assessment.tex) · [Gauge symmetry and spectrum](Central.md)

## Assessment of the parent claim

The investigation did not establish a quantum theory of everything. The strongest positive result for the geometric candidate was [common stability and a restricted large-radius solution](Common.md). Changing the descent recovers two nonabelian factors while leaving additional fields and a missing classical family coupling. This assessment grants decoupling of the additional abelian factor and tests the remaining spectrum with canonical hypercharge, a common supersymmetry scale and one-loop step thresholds.

**Mathematics.** Equal pair masses fail throughout the input box in the absence of finite corrections. With one weak pair fixed at 1 TeV and all pair masses between that scale and unification, the least possible logarithmic ratio of the heaviest triplet to the fixed pair is
$$
 \min\frac{\log(M_{T,\max}/M_S)}{2\pi}
 =\max\left(0,\frac{v_0+z_0}{3}-\frac79 r\right)
$$
at the reference inputs. Here $v_0,z_0$ are the uncorrected high interval and signed doublet minus triplet interval sum. Each additive inverse coupling correction is independently allowed absolute value at most $r$. The lower bound and a spectrum achieving it are included in [Sections 6](math/qassessmass.tex) and [7](math/qassesstradeoff.tex).

**Physics.** At zero correction this requires a factor near $1.402\times10^9$. The fit uses freely adjustable masses. A separate product bound places every triplet at least 18.88 times as high as the second weak pair, to the indicated precision. The requirement for this second pair to participate is lost at a correction of about 0.17535 per inverse coupling. Neither scale is an observed particle mass. A decisive next test would derive the mass operators, allowed matching corrections and cutoff together on one background. The calculation neither selects a vacuum nor derives an outcome rule.

A separate Gemini Desktop challenge recovered the nominal matching and proposed the second product test. We checked it directly. When shifts are added to the prediction, a positive weak shift lowers the inferred log product. No numerical two-loop estimate from the review was needed.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q30.D](guest/q30/match/report.md) | One-loop thresholds and a sensitivity domain | Parent construction |

The [absolute coupling check](checks/assessment_points.py) uses 80-digit decimal arithmetic. The three Lean sources [Scales](lean/AssessmentScales.lean), [Bounds](lean/AssessmentBounds.lean) and [Hierarchy](lean/AssessmentHierarchy.lean) check twenty selected algebra statements. The branch receipt contains 1,634 selected declarations across 280 files, including earlier verified records.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q30/replay.py
python -IBO -X utf8 checks/assessment_points.py
python -IBO -X utf8 checks/compose_assessment.py --out Assessment-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. The 117 guest rows matched on reboot. The comparator rejected 1,872 individual changes. The parent and guests share the computer. The checked PDF has SHA-256 `700a0e76394781938a188231a0acc100059412c1eacb2d20a607e7073b300624`.

## Supplementary sensitivity test

[Q30.S · One-pair crossing with gauge terms at two loops](GaugeResidual.md). The sign of the mismatch reverses in the gauge-only diagnostic. Neither endpoint is an exact three-coupling fit. This separate test leaves the theorem and the paper's one-loop assumptions unchanged.
