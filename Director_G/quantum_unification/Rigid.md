# Q24 · Vacuum and scale constraints on a supersymmetric product gauge theory

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 19-page paper](output/pdf/Q24%20-%20Vacuum%20and%20scale%20constraints%20on%20a%20supersymmetric%20product%20gauge%20theory.pdf) · [LaTeX](Rigid.tex) · [Earlier real link](Link.md)

## Conditional conclusions

Chiral $X,S,Z$ carry $(11,10),(65,1),3(1,16)$ under the orthogonal product with a right spin lift. The rigid superpotential allows eleven rank sectors and a spinor flat direction. The masses and the gauge running use different explicit generator conventions, converted in Section 5. A weak open set reaches the Gaussian point under the specified perturbative bounds.

For the isolated three-spinor sector a mass deformation tests the origin without division by the spinor determinant. The quantum-modified description and regular decoupling remain hypotheses. Equation (10) of [Kondo, Murayama and Sylber](https://doi.org/10.1103/s684-f1kv) falls below the radial lower bound if one reads their coordinates as canonical with the same scale as Eq. (9). We avoid that coefficient. This qualification concerns normalization and leaves the homogeneity argument intact.

A tuned constant at the chosen rank solves the classical supergravity test. The charged spectrum fails an adjoint-only smooth heterotic origin. Under separate affine primary hypotheses a negative grade-six norm excludes levels $(4,1)$ and leaves only $(2,1),(2,2),(3,1)$ as necessary possibilities. Tree matching along a fixed trajectory cannot persist to arbitrarily large times. None of this proves a gravitational completion.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q24.A](guest/q24/vacuum/report.md) | Rigid vacuum and spectrum | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756995779) |
| [Q24.B](guest/q24/strong/report.md) | Holomorphic constraint and normalization | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756992438) |
| [Q24.C](guest/q24/running/report.md) | Open weak basin | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756931120) |
| [Q24.D](guest/q24/embedding/report.md) | Gravity and current levels | Parent construction |

RigidVacuum, RigidRunning and RigidLevels have 22 selected formal statements including the finite mass exclusion and conditional list of levels. The bracket, superpotential inputs and quantum interpretation remain external to those proofs.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q24/replay.py
python -IBO -X utf8 checks/compose_rigid.py --out Rigid-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh boots reproduced 283 rows. The comparators rejected 4,234 deliberate changes. The parent and guests share the computer. The checked PDF has SHA-256 `4cc3b884bb4b025f1a34e520efb40e2302c04f9a3a7eb44081579cefbf4f512b`.
