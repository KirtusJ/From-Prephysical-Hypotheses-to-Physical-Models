# Q29 · Gauge symmetry and family couplings after descent on a tetraquadric quotient

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 18-page paper](output/pdf/Q29%20-%20Gauge%20symmetry%20and%20family%20couplings%20after%20descent%20on%20a%20tetraquadric%20quotient.pdf) · [LaTeX](Central.tex) · [Common stability and effective equations](Common.md)

## Two descents with different consequences

For the actual Q28 pair, ordinary flat twists in Spin(10) give fourteen ordered real vector multiplicities and six types of fixed algebra. None has color as a direct ideal. A separate test of the scalar content finds no ordinary Higgs reduction to precisely the Standard Model. The 77-component remedy in the specified cost model changes the four-dimensional theory.

Changing the line lifts and arrows yields a second construction. A torsion determinant and a compensating spin rotation give an honest descent in the global product subgroup of E8. The resulting algebra is u(3) plus u(2). There is still an additional abelian generator. All 96 linked determinant-changing assignments in this construction retain three pairs of color triplets and two pairs of weak doublets. Only one weak type couples through the classical family tensor. At least one color sector has a full-rank block. The count is cohomological, with no prediction of physical masses.

A Gemini Desktop review corroborated the ordinary obstruction and independently suggested central compensation. The explicit changed bundle, spectrum, rank and scope require the accompanying calculations. The unbroken hidden-sector running argument assumes specified light matter and matching. Its regular-branch obstruction does not decide singular branches.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q29.A](guest/q29/higgs/report.md) | Scalar embeddings and alternatives | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758714102) |
| [Q29.B](guest/q29/threshold/report.md) | Running and conditional strong dynamics | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758778205) |
| [Q29.C](guest/q29/characters/report.md) | Cover characters and family blocks | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7758723359) |
| [Q29.D](guest/q29/wilson/report.md) | Global subgroup and projected fields | Parent construction |

CentralMatter and CentralWilson check twelve selected declarations. The classification of continuous embeddings, the geometric descent and strong-coupling inferences require the written arguments.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q29/replay.py
python -IBO -X utf8 checks/compose_central.py --out Central-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh UEFI boots matched 290 numerical records and comparators rejected 4,419 changes. The parent and guests share the computer. The checked PDF has SHA-256 `5f14757e569036f8db8389d579403647f8c65c69a431315f21651e3abd16e3b2`.
