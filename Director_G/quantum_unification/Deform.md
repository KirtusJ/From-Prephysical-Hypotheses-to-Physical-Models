# Q26 · Stability and vanishing of couplings on a tetraquadric quotient

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 16-page paper](output/pdf/Q26%20-%20Stability%20and%20vanishing%20of%20couplings%20on%20a%20tetraquadric%20quotient.pdf) · [LaTeX](Deform.tex) · [Split classification](Bundle.md)

## Deformations with fixed topological presentation

For the example of Q25, the hidden sector acting alone requires two simultaneous cohomology jumps to solve the indicated leading moments. On a specified smooth free member three nonzero arrows integrate to a hidden extension. All six leading equations balance. The hidden bundle is classically stable there. The visible sum has unequal ordinary slopes.

Every sufficiently small holomorphic deformation of the visible presentation still lifts to the ambient product. The three spinors and one ten persist, with identically zero classical cubic. On an irreducible algebraic family meeting this germ on an open, vanishing continues on the locus of minimal multiplicities. At a jump by j tens with three families fixed, the image in the space of symmetric family matrices has dimension at most min(j,6). The rank of an individual matrix requires a different argument.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q26.A](guest/q26/hidden/report.md) | Integrable hidden extension | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757462572) |
| [Q26.B](guest/q26/ambient/report.md) | Ambient lifting | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757480222) |
| [Q26.C](guest/q26/cone/report.md) | Singlet cone | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7757472645) |
| [Q26.D](guest/q26/coupling/report.md) | Continuation and jumps | Parent construction |

DeformKernel and DeformMoments on the host check eleven selected declarations. The analytic slice, sheaf arguments and extension products are proved in the paper.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q26/replay.py
python -IBO -X utf8 checks/compose_deform.py --out Deform-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh UEFI boots matched 504 rows. Comparators rejected 4,334 changed fields. The parent and guests share the computer. The checked PDF has SHA-256 `4315bbe32dba234f117d08530e73cd73c3e2b40e06e7c9e38158cabe47fcf34c`.
