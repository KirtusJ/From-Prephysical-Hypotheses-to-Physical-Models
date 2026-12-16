# Q27 · Rank of the three-family Yukawa matrix on a tetraquadric quotient

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 20-page paper](output/pdf/Q27%20-%20Rank%20of%20the%20three-family%20Yukawa%20matrix%20on%20a%20tetraquadric%20quotient.pdf) · [LaTeX](Family.tex) · [Previous deformation test](Deform.md)

## Conditional rank and its limitation

This is a different visible topological class. On a smooth free tetraquadric quotient, 48 of the 64 determinant-preserving character assignments give a rank-two classical family matrix. At the other 16 assignments the relevant ten is absent. At generic complex structure a neighborhood of the indicated split point admits no higher rank. At P29 a new extension is available. In the marked cochain convention the missing coefficient has magnitude 638 times the absolute extension parameter. Its nonzero value gives rank three. Two cochain evaluations agree. None of these numbers is a measured mass.

The first hidden chain supplies a classically stable hidden bundle in the chosen interval and both sectors meet the leading moment conditions. Its chamber fails the simultaneous ordinary stability test. The C summand has positive degree throughout the ray. Increasing x to repair the rank-two visible subbundle also destabilizes the original hidden chain. A Gemini Desktop check identified the subline issue without the hidden data. The full test uses both sectors.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q27.A](guest/q27/extension/report.md) | Hidden extension | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757753578) |
| [Q27.B](guest/q27/matter/report.md) | Hidden matter | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757826258) |
| [Q27.C](guest/q27/flavour/report.md) | Nonsplit product | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757920381) |
| [Q27.D](guest/q27/yukawa/report.md) | Split character count | Parent construction |

FamilyRank and FamilySlope check twelve selected declarations in host Lean. The existence of the holomorphic extensions and the ordered product use the written proof and accompanying calculations.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q27/replay.py
python -IBO -X utf8 checks/compose_family.py --out Family-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh boots matched 398 numerical records. Comparators rejected 4,108 alterations. The parent and guests share the computer. The checked PDF has SHA-256 `e54175e12fda141595faf8e8cd322927b2907f28c4065f2b77d11e1581a44e49`.
