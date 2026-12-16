# Q28 · Common stability and a large-radius solution for a heterotic bundle pair

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 18-page paper](output/pdf/Q28%20-%20Common%20stability%20and%20a%20large-radius%20solution%20for%20a%20heterotic%20bundle%20pair.pdf) · [LaTeX](Common.tex) · [Rank of the coupling](Family.md)

## Common geometry

The linked visible bundle and the rotated hidden chain are stable for the same fixed ordinary polarization. The visible counts are three spinors, no conjugate spinors and three tens. The classical symmetric matrix has rank three in every direction with nonzero projection to the specified one-dimensional quotient. This gives one independent matrix, with no mass or mixing prediction. The hidden bundle is unstable on every smooth K3 fiber. Scaling the base alone encounters a finite wall even though uniform rescaling preserves ordinary stability.

The fixed polarization and integral class calculation allow an application of [Andreas and García-Fernández, Theorem 2.1](https://arxiv.org/pdf/1011.6246#page=5) to the direct sum, with separate trace-free variations on its stable blocks. This gives the indicated large-radius Strominger solutions with tangent instanton. It addresses a local curvature equation in a specified effective system. It does not provide an all-orders quantum background.

Independently, the five reduced leading moments have positive solutions for the whole interval from zero correction to the stipulated displacement. Bounds on omitted sources sufficient for a finite-dimensional solution are explicit. No deduction of those bounds from string dynamics or of simultaneous higher-order solutions is claimed.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q28.A](guest/q28/hidden/report.md) | Hidden chain and cycle | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758243863) |
| [Q28.B](guest/q28/fibre/report.md) | K3 fiber restrictions | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758375962) |
| [Q28.C](guest/q28/visible/report.md) | Visible linkage and rank | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758271063) |
| [Q28.D](guest/q28/lift/report.md) | Fixed-class lift and perturbation | Parent construction |

CommonWeights and CommonScale check twelve selected Lean declarations. The proof of stability is geometric. The large-radius step invokes a published theorem.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q28/replay.py
python -IBO -X utf8 checks/compose_common.py --out Common-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh UEFI boots matched 565 numerical rows. Comparators rejected 5,351 alterations. The parent and guests share the computer. The checked PDF has SHA-256 `f292a26091bce839bea44f26b145d60c4612feef7a4d4d24397ca4430d276288`.
