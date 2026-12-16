# Q25 · Split heterotic bundles and classical Yukawa couplings on a tetraquadric quotient

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 18-page paper](output/pdf/Q25%20-%20Split%20heterotic%20bundles%20and%20classical%20Yukawa%20couplings%20on%20a%20tetraquadric%20quotient.pdf) · [LaTeX](Bundle.tex) · [Earlier vacuum and embedding test](Rigid.md)

## Split classification

Start with the smooth tetraquadric quotient, equivariant line-by-line descent, an index-one visible four-line sum and an index-one hidden line sum. All rows and columns sum to zero. Use no Wilson line, five-brane or charged expectation values, and impose the specified nonzero leading corrections. Three visible spinors without conjugate families imply a zero classical $\mathbf{16}\,\mathbf{16}\,\mathbf{10}$ map.

The column norm budget of twelve is derived from integrated Bianchi cancellation. The guest enumerates visible rows and the host enumerates columns. They agree on 328 multisets, with 15 orbits up to permutations of the four axes. The simultaneous moment equations leave three numerical orbits. Two place all families in one line. The third includes a trivial upstairs line and forces every pair product to vanish in ambient cohomology. This is a conditional finite classification. It is not a general no-go for compactifications or even for deformations on the same threefold.

A specified example has the requested family count, one ten and twelve charged singlet modes. The criterion fails both at the classical cup product and at the corrected moments. The sharp squared residual $7008\epsilon^2/17$ is for the chosen generator norm only.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q25.A](guest/q25/geometry/report.md) | Free quotient and integral class | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757204589) |
| [Q25.B](guest/q25/spectrum/report.md) | Spectrum and ambient products | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757241136) |
| [Q25.C](guest/q25/fayet/report.md) | Abelian moments | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757190550) |
| [Q25.D](guest/q25/search/report.md) | Finite charge classification | Parent construction |

BundleCharge and BundleMoment on the host check 14 selected declarations. The 15-orbit classification is supported by two finite enumerations and the written argument.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q25/replay.py
python -IBO -X utf8 checks/compose_bundle.py --out Bundle-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Fresh boots matched 638 rows and comparators rejected 6,763 named changes. The parent and guests share the computer. The checked PDF has SHA-256 `46118628789f41c13a75d44576a9e20664714b1e43d17f5af41f7078fec77176`.
