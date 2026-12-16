# Q23 · Chirality and duality in a broken orthogonal gauge theory

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 21-page paper](output/pdf/Q23%20-%20Chirality%20and%20duality%20in%20a%20broken%20orthogonal%20gauge%20theory.pdf) · [LaTeX](Link.tex) · [Earlier scattering test](Transmission.md)

## Representation and dynamics

Require a compact gauge algebra containing the surviving orthogonal algebra in ten dimensions, a broken vector ten, linear fermions and invariant bilinear masses. A lone adjoint forces torus inversion and zero net chirality. Nonzero chirality therefore requires at least 100 generators. The minimum gives a diagonal embedding in the orthogonal algebras in eleven and ten dimensions. An odd number of tens requires more than one participating simple ideal. A single fundamental in the 728-generator simple example fails the gauge anomaly test.

The stipulated rectangular link supplies 55 massive vectors and 55 physical real scalars. Its nontrivial string class has an embedded critical vortex at $u=0$, $v=g_L^2/8$. The right holonomy can be trivial. Stability outside the restricted sector is open.

The magnetic kernel at $e\mathcal B=M^2$ lies on a solution. The auxiliary two-form loses the lowest charged mode. This failure concerns a particular change of variables. The replacement changes the cubic interaction relative to the previous study.

Complete asymptotic freedom is excluded in the stated gauge and scalar sector by a differential inequality allowing unbounded coupling ratios. Higher-order persistence needs the uniform remainder bounds in Section 17. General quantum gravity, strong-coupling alternatives and realistic symmetry breaking remain unresolved.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q23.A](guest/q23/chirality/report.md) | Chiral indices and generator count | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756694443) |
| [Q23.B](guest/q23/link/report.md) | Rectangular link and quadratic spectra | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756625018) |
| [Q23.C](guest/q23/running/report.md) | Gauge and quartic running | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756646921) |
| [Q23.D](guest/q23/dual/report.md) | Magnetic algebraic and differential test | Parent construction |

The three host Lean files LinkSpectrum, LinkMagnetic and LinkRunning check 26 selected statements. The group proof, vortex embedding and integrated differential inequality use the written arguments.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q23/replay.py
python -IBO -X utf8 checks/compose_link.py --out Link-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Fresh boots reproduced 522 rows. Host checks rejected 7,450 deliberate changes. The parent and guests share the computer. The checked PDF has SHA-256 `b05e015988a32e887dca981739adc20fd0b9539c0eaf4bf50309b23796ffa99b`.
