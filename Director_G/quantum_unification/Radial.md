# Energy fluctuations of a radial quantum field between moving boundaries

[Q17 study, 19 pages](output/pdf/Q17%20-%20Energy%20fluctuations%20of%20a%20radial%20quantum%20field%20between%20moving%20boundaries.pdf) · [Source](Radial.tex) · [Theorem and hypotheses](math/radialsummary.tex) · [Earlier ring dynamics](Motion.md)

A reflected pulse can come back with the original optical slopes while the fluctuations of the outgoing energy are infinite. The [periodic example](math/radialorbit.tex) uses an empty solution of the classical ring equations. The quantum calculation follows the linear scalar perturbation. The rings, supports and measuring apparatus have no quantum dynamics in this calculation.

## What distinguishes the cases

The model assumes smooth, strictly separated, subluminal Dirichlet boundaries on a compact time interval. Choose [comparison coordinates at each cut](math/radialcircle.tex). The relative map is $h=\Lambda_0^{-1}\circ\Lambda_1$. For the incoming vacuum the results are as follows.

| Condition | Conclusion in this comparison |
|---|---|
| $h'$ jumps | No unitary implementation on the specified Fock spaces. |
| $h'$ continuous | Unitary implementation and finite mean outgoing excitation energy. |
| $h'$ continuous but $\Lambda_1'$ jumps | The radial potential gives [squared logarithmic growth](math/radialmatching.tex) of the second weighted sum. |
| $h'$ and $\Lambda_1'$ continuous | A jump in $h''$ gives logarithmic growth. Otherwise the variance is finite. |

Growth rates are for equal cutoffs on both mode indices. [The variance argument](math/radialenergy.tex) proves equivalence of finiteness and includes both covariances. Neither rate is a coefficient for the complete finite-cutoff variance. Adjustments to the comparison state change the observable. A different question is whether a physical clock realizes that measurement.

## Review and comparisons

[Allocation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751209918). Each role below used a separate disposable PCP-OS guest with its own executable. The roles share Codex, the host, the base disk, firmware, compiler and emulator. Clocks reviewed a separate Q16.C claim.

| Role and record | Question | Evidence |
|---|---|---|
| [Optics](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751394812) | Free optical coefficient | [Q17A_Optics](guest/q17/optics/report.md) |
| [Optics / Transport](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751378750) | Reflection coincidences | [Q17B_Transport](guest/q17/transport/report.md) |
| [Spectrum](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751387798) | Static return and higher moments | [Q17C_Return](guest/q17/spectrum/report.md) |
| [Spectrum / Form](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751548423) | Positivity of the frozen generator | [Q17D_Form](guest/q17/form/report.md) |
| Codex | Radial potential and mixed terms | [Q17E_Radial](guest/q17/radial/report.md) |
| [Clocks](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751650595) | Continuous clock margin and resource bounds | [Q17F_Clocks](guest/q17/clocks/report.md) |

Gemini Desktop, the parent and guest Gemini interfaces and Claude Code Opus supplied external criticisms. Two proposed divergences did not survive inspection. A static full round trip cancels the first term of the off-diagonal block. The [remaining power](guest/q17/spectrum/report.md) is enough for the cubic sum. For a translating interval the large near-diagonal mixing of two positive frequencies does not estimate the production of negative frequencies. The latter integral has a **sum** of phase derivatives. The [ray integral](math/radialbounds.tex) gives a derivative of the outgoing datum, requiring [division by the outgoing frequency](math/radialscatter.tex).

The [clock comparison](guest/q17/clocks/report.md) answers [an external review](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7748793272). One pure state lowers the entropy cost and improves on the mixture. Its grid minimum exceeds 0.19 but its continuous minimum is strictly between 0.189985316535 and 0.189985316536. The report distinguishes interval enclosures from the proposed analytic bounds on resources. These bounds do not enter Q17.

The later [Q17.G analysis](VacuumProbability.md) gives a finite measurement for the case of a slope jump. The [first-mode test](guest/q17/single/report.md) adds a seventh application to the common replay.

## Reproduction

From this directory, run the following with Python 3.11 or later and python-flint 0.9.0.

```
python -IBO -X utf8 guest/q17/replay.py
python -IBO -X utf8 checks/compose_radial.py
```

The first command checks retained receipts and recomputes the comparisons without booting. For a fresh comparison add `--boot all --work PATH` to that command with the matching installation containing `vm` and `tools`, or replace `all` with a role directory name. The [loader](guest/run.py) requires the pinned Windows research installation, PyFatFS, QEMU, UEFI firmware and Lean toolchain. Fresh runs use a temporary copy each time and compare every program output. Boot timing can vary.

The second command needs Tectonic and PyMuPDF. On the authoring host two builds gave SHA-256 `dca08d295cb680c314eb65225e318015adf536e78c6cf5f62b783043fc688b23`. Builds on other hosts may vary.

[OpticalMirror](lean/OpticalMirror.lean), [OpticalReturn](lean/OpticalReturn.lean), [OpticalOrbit](lean/OpticalOrbit.lean) and [OpticalMoment](lean/OpticalMoment.lean) contribute 19 selected Lean declarations. See [build instructions](README.md). The continuum wave estimates and quantization remain analytic arguments.

## Output-only variance

[Q17.I](guest/q17/variance/report.md) supplies a separate argument for the measured variance of the first K outputs. If the separate optical slopes are continuous the coefficient of log K is five thirds of the corresponding Q17 square-sum coefficient. When those slopes jump despite continuous relative slope, the squared logarithm keeps its original leading coefficient. [Q17.H](guest/q17/dimension/report.md) is the parallel revisit of the Q16.C clock. Both were prompted by [the review of Q16.C through Q17.G](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7752253393).
