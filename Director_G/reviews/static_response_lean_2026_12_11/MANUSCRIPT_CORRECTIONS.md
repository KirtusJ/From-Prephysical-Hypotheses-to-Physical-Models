# Proposed bounded manuscript corrections

These are reviewable recommendations against the supplied 17-page revision. They do not authorize replacement of the canonical manuscript or imply that the proposed numerical helpers establish theorems beyond their stated domains.

## Required corrections

| Location | Proposed correction | Reason |
|---|---|---|
| Remark 4 | Replace **exact** `−100/101` by `−(100+10^-28)/101`, or label the shorter value approximate. | Checked by 12 Lean declarations; the qualitative result is unchanged. |
| Limitation 1 | Remove the parenthetical extension based only on `Tr exp(−βH₀)<∞`. Keep Section 6 finite dimensional. | The strengthened counterexample has finite zero-field fourth moments and all relevant inverse moments but no finite Gibbs trace on a field neighborhood. |
| Computational table/captions/replay description | Distinguish exact diagonal-model lower bounds, ordinary dense-eigensolver estimates, and externally justified certificates. | A computed full gap can exceed the exact full gap. Removing the amplitude cutoff is necessary but does not validate rounding error. |
| Compact-fit implementation description | State that the implemented search is numerical and local; record grid endpoints, successful refinements, failures and fallback status. | A feasible residual is an upper bound on the global minimum. A local solver cannot by itself justify rejection of the entire shape family. |
| Gain-invariance regression | Include a nonzero-residual data vector at gains `1,10^160,10^-160`, compute the test on normalized data/noise, and represent raw RSS by scale when necessary. | Exact-fit controls fail to exercise the overflowing calculation. |
| Thermal helper scope | Support complex Hermitian matrices correctly; explicitly guard ordered/simple-spectrum input and finite positive normalization. | The original sigma-y result is wrong; unsupported domain cases otherwise return NaN, infinity, or misleading values. |
| Sixth-order helper | Remove the absolute curvature cutoff as a way to decide whether scale-invariant `K` is defined. Normalize port coefficients and expose unresolved numerical normalization. | A weak exact spin has `K=5` independently of port scale. |
| Abstract | Replace strict `>99.8%` by the observed `99.8–100%` range; distinguish near-null alias rates from the 6.9% harmonic-boundary rejection. | The table does not support the stricter wording or a literal “unrejected” boundary. |
| Figure 2 and claim crosswalk | Attribute JSON-driven data specifically to panel B; identify analytic/hardcoded ingredients in panel A. Repair stale key references using the actual JSON structure. | Shared table data is confirmed, but not every panel is data-driven as claimed. |
| Conclusion | Describe the observed full-drive/reduced-drive comparison; remove the universal “only when” phrasing. | The adaptive drive criterion is explicitly a heuristic and cannot resolve exact aliases or arbitrarily close alternatives. |

## Suggested scope replacement

> Part I assumes the stated finite-dimensional or pure-point analytic-perturbation hypotheses. The finite-temperature results in Section 6 are proved in finite dimension, with the simple-spectrum assumption where eigenstate coefficients are used and the basis-independent zero-Curie condition where specified. An infinite-dimensional thermal extension requires additional hypotheses ensuring a trace-class Gibbs family on a field neighborhood and justifying its trace derivatives; no such extension is asserted here.

## Suggested computational certification paragraph

> The exact resonance-floor theorem requires a genuine lower bound on every active frequency. For diagonal encoded finite models this replay can check a proposed bound using exact rational comparisons. For dense floating matrices, the reported eigengap is an estimate unless accompanied by a validated enclosure or an independent certificate bound to the same model. A file digest identifies the model representation; it does not establish the spectral inequality.

## Suggested fitting paragraph

> The compact model gives a mathematical minimum for a nontrivial field grid and nonzero response vector. The supplied numerical routine searches that family using distinct grid knots and local refinement, returns a feasible fit, and records optimization status. It does not certify global optimality. Descriptive residual and noise-standardized statistics are computed on normalized data; raw residual sums of squares are represented with a scale when binary64 would overflow or underflow. Zero data receives an explicit computational convention rather than an identification claim. The chi-square threshold remains an approximate reference for the reported benchmark survey.

The constructive interval-cover proposal in the rendezvous is a separate possible route to certified rejection. It should not be conflated with a repaired local optimizer, or silently substituted into the existing power table without a new study. Its proposed conservative threshold has its own assumptions and evidence.

## Scientific interpretation that should remain

The exact finite lower bound and its equality structure survive. Saturation constrains a net amplitude and, with additional exact conditions, a port-accessible sector; it does not determine total Hilbert-space dimension or individual transition sparsity. Near-saturation need not control a normalized sixth-order ratio. A finite gap and an absolute port bound can coexist with shrinking response scales. None of these mathematical results identifies an underlying physical ontology from the response alone.

## Literature housekeeping

Add the [2003 Kuzyk erratum](https://doi.org/10.1103/PhysRevLett.90.039902) to the literature record associated with the cited 2000 work. Cite the original [Biernacki–Krzyż power-series quotient lemma](https://bc.umcs.pl/Content/30632/PDF/czas4050_9_1955_8.pdf) for the monotonicity step. State full-text access limitations rather than treating an abstract or citation record as a complete source audit.

The analytic counterexample and the finite Lean extensions are supplied as audit evidence. Incorporating them into the paper is an authorial choice; fixing the unsupported thermal-scope sentence does not require adding a long new section.
