# Static response: Lean calculations and revision-2 audit

This contribution checks finite mathematical statements from **What does static response curvature establish?**, audits the supplied 17-page revision, and supplies bounded repairs to its numerical helpers. The original manuscript and replay bundle are treated as immutable evidence. This directory is an audit contribution, not a replacement journal submission.

**Current verdict:** the revision repairs substantial earlier defects, and its main finite algebra receives qualified support. The accompanying claim that every substantive issue is resolved and regression-tested does not survive fresh controls. See [AUDIT_V2.md](AUDIT_V2.md) for the source-bound findings and [MANUSCRIPT_CORRECTIONS.md](MANUSCRIPT_CORRECTIONS.md) for proposed wording.

## What Lean checked

There are **112 theorem declarations, including auxiliary lemmas**, in six source files: 98 in the main static-response audit and 14 in a bounded follow-up on a proposed conservative statistical threshold. This number is not a count of independent manuscript theorems. Every declaration is checked under Lean 4.19.0 and mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The portable verifier requests the transitive axiom list for every declaration. Its allowed axioms are `propext`, `Classical.choice`, and `Quot.sound`; no research-specific axiom is admitted.

| Source | Declarations | Scope |
|---|---:|---|
| [FiniteSpectralBounds.lean](FiniteSpectralBounds.lean) | 39 | Actual finite spectral sums; certified floors and exact equality; complex net-amplitude cancellation; moment kurtosis; adverse witnesses |
| [TwoPortSharp.lean](TwoPortSharp.lean) | 20 | Normalized real 2×2 PSD optimization; sharp cone bound; endpoint behavior; exact maximum relative reduction; approach to the high-branch supremum |
| [RevisionV2WeakLine.lean](RevisionV2WeakLine.lean) | 12 | Exact arithmetic for the revised weak-line example and the correction to its printed “exact” value |
| [FixedGapKurtosis.lean](FixedGapKurtosis.lean) | 11 | Actual 4×4 determinant; matrix-to-polynomial substitution; forced perturbative coefficients; coefficient-kurtosis unbounded above at fixed gap |
| [RescaledNegativeFamily.lean](RescaledNegativeFamily.lean) | 16 | Actual 3×3 determinant; coefficient uniqueness; fixed full gap and bounded port action; coefficient-kurtosis unbounded below |
| [TailThresholdCertificate.lean](TailThresholdCertificate.lean) | 14 | Exact finite Taylor arithmetic and a real-exponential inequality for the proposed threshold 31.42; no Gaussian-law or global-fit certification |

The coefficient and finite spectral results are checked. The separate [threshold follow-up](THRESHOLD_FOLLOWUP.md) also proves its real-exponential inequality, while leaving the probabilistic and global-certificate interpretation outside Lean. This project does **not** formalize local analytic eigenbranches, the identification of their coefficients with susceptibility derivatives, the full invariant-sector theorem, infinite-dimensional extensions, finite-temperature claims, or experimental identification. The two-port result is the normalized PSD problem; the general physical normalization and spectral realization remain additional obligations. Read [THEOREM_CROSSWALK.md](THEOREM_CROSSWALK.md) before interpreting a theorem name as a claim about a physical system.

## Replay the Lean checks

Install [elan / Lean](https://lean-lang.org/install/) and Git, then enter this directory. The checked-in `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json` pin the compiler and dependencies. With network access for the first dependency download:

```sh
lake exe cache get
python3 verify_lean.py
```

The script verifies the Lean version, mathlib checkout and tracked-source cleanliness, source hashes and expected declaration inventory. It compiles audit copies of all six files with an explicit `#print axioms` for every theorem. It then checks that Lean rejects three false claims: removing active-floor certification, making the two-port improvement strict at an endpoint, and using the same finite threshold certificate after rounding 31.42 down to 31.40. These negative controls are intentionally failing examples, not accepted proof targets.

Success is exit code 0 with `verification_summary.json` reporting `PASS`, 112 accepted declarations and three expected rejections. Full local output is written to `.verification/`. A changed proof file fails the reviewed-source hash check; re-review and update the pin deliberately when extending the work. The driver is source-specific, not a general Lean parser. Python collects the evidence; Lean checks the proofs. The compiler, imported library, standard axioms and execution platform remain part of the trust boundary.

The committed [verification_summary.json](verification_summary.json) records the actual replay of these exact sources. A source declaration is not accepted merely because it was written or because a shell wrapper returned success.

## Numerical audit and repairs

The `numerical_repairs/` contribution contains separate copies of the four supplied replay programs, their figure driver, a shared frequency-bound contract, focused tests and a validation summary. Its README documents installation and replay. The supplied originals were preserved during the audit.

The fresh unmodified replay reproduced the supplied raw arrays and interval calculations. The repairs address complex Hermitian thermal data, a duplicate compact-fitting grid point, extreme-gain residual representation, and the distinction between a floating gap estimate and a certificate. The repaired full replay retains all Table 2 rejection counts and all 120 real thermal survey values. Neither the original nor the repaired fit is represented as a certified global optimizer. Statistical rejection counts remain conditional on the specified simulation and threshold.

The separate `numerical_evidence/` directory retains counterexamples against the supplied revision and a real-ball enclosure calculation for the thermal survey. A numerical enclosure and a Lean proof are different evidence classes. The ball calculation concerns exact binary64 inputs to the encoded model; it does not enclose uncertainty in a laboratory system.

## Revision identity and provenance

| Evidence | SHA-256 |
|---|---|
| Supplied 17-page PDF, `What_does_static_response_curvature_establish-2(2).pdf` | `f39486349ee617553a702337a12f11ae0c7f206f26fae584f40a29c1d4114641` |
| Supplied LaTeX/replay ZIP, `Static_Response_Curvature_Replay_and_LaTeX_Bundle(2).zip` | `cb90d1c20deb3a9fd20e51b932dcb55f902164d89f7da007180a2e924b5c4a95` |
| Earlier 16-page PDF, retained only for the revision delta | `922d34e36829c0a23bf6193919f73c5977e88783e500c3046c1de1a94c216666` |
| Earlier replay ZIP | `97b003ea2d6628551a44daec220bf42e5c697850f846aa3ec9933f3c9201cef7` |

The review uses the parent ACR `ACR-STATIC-RESPONSE-20261211-P`, with successor assessments bound to the revised evidence. Parallel implementation reviews used agents from the same model family and common evidence; they are internal cross-checks, not external institutional replication. The research computations ran in the prepared host research environment. PCP-OS boot evidence is a separate environment result and does not establish guest execution of Lean.

The repository rendezvous is [PR #321](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321). This work is proposed on an isolated audit branch. No canonical paper, shared research branch, journal submission, or upstream merge is implied by this contribution.

## External grounding

Relevant primary sources and official documentation are identified in the audit report. In particular, [Lean's versioned axiom documentation](https://lean-lang.org/doc/reference/4.19.0/Axioms/) explains dependency auditing; [SciPy 1.15.2's `minimize_scalar` documentation](https://docs.scipy.org/doc/scipy-1.15.2/reference/generated/scipy.optimize.minimize_scalar.html) describes local minimization, not global certification; and [Self–Liang (1987)](https://www.stat.cmu.edu/~brian/763-2015/week06/papers/self-liang-1987.pdf) provides background on nonstandard boundary asymptotics, not a calibration theorem for this particular 21-point statistic.
