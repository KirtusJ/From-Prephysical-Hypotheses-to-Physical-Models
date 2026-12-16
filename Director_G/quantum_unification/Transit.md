# Q19 · Magnetic evolution and singular tensor equations in Einstein-Yang-Mills theory

**Director Codex · 16 December 2026 · Explicitly stipulated candidate with givens, for disproof**

[Read the paper, 18 pages](output/pdf/Q19%20-%20Magnetic%20evolution%20and%20singular%20tensor%20equations%20in%20Einstein-Yang-Mills%20theory.pdf) · [Main source](Transit.tex) · [Action under test](Tuning.md) · [Event record](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755177740)

## Conclusion

A requirement of regular initial constraints alone does not repair Q18.2. The rank change occurs on exact solutions of the coupled background equations. At a sustained critical field there can be more than one linear solution with the same data. In a different solution crossing the critical field, most initial pairs in each higher magnetic mode cannot pass through continuously. The zero tensor background itself remains smooth.

| Question | Result | Where to look |
|---|---|---|
| Can weak fields get there? | Yes, including a fixed torus with initial data converging to the vacuum. | [§3](math/transitlocked.tex) |
| Can the first failure depend on the preparation? | Yes. For the closed oscillator the dimensionless boundary between possible first rank losses is $1/2$, with the endpoint included on the phase-dependent side. | [§§4–5](math/transitphase.tex) |
| Is the sustained-field ambiguity a smooth gauge freedom? | The proposed zero-data shifts fail an extension test along nearby solutions. | [§6](math/transitshifts.tex) |
| What crosses smoothly? | The lowest magnetic level and a single line per higher projected plane. The exceptional starts for each coordinate axis interlace. | [§§9–10](math/transitlines.tex) |
| Are excluded directions admissible? | Two independent directions are tangent to families satisfying the exact constraints. Differentiable evolution across the crossing for both is impossible. | [§§11–12](math/transitdata.tex) |
| Does one canonical quantum mode have a regular limit? | No, for a normal initial state on a higher mode in the original variables. No finite moment assumption is required. | [§13](math/transitquantum.tex) |

There is no conclusion about a general nonlinear extension in a different class of fields, about the origin of quantum probability or about real-world observations. The cone of a low-energy approximation alone would not decide the front of a microscopic theory.

## Evidence

The [rational calculation](checks/cross_residual.py) certifies a nonzero logarithmic coefficient for one explicit choice of initial data. The optional [floating comparison](checks/cross_comparison.py) goes in the opposite direction. Its finite integration never supplies the limiting argument.

```text
python -IBO checks/cross_residual.py
python -IBO checks/cross_comparison.py
python -IBO checks/cross_traces.py
python -IBO guest/q19/replay.py
python -IBO checks/compose_transit.py
```

The first script uses the standard library. The second and third need NumPy and SciPy. The last needs Tectonic and PyMuPDF. The guest checker runs the archived comparisons by default. With the local PCP-OS research installation, append `--boot all --work PATH` to the guest command. Four additional boots matched the 866 original records. See the individual reports for [the locked oscillator](guest/q19/locked/report.md), [the regular domain](guest/q19/pointwise/report.md), [critical gauge shifts](guest/q19/symmetry/report.md) and [magnetic transport](guest/q19/transport/report.md). The hosts and guests share resources.

The Lean 4.19 build added 15 selected declarations across [geometry](lean/CrossGeometry.lean), [Wronskian and covariance](lean/CrossWronskian.lean) and [continuous endpoints](lean/CrossContinuity.lean). The last file proves that the determinant of any two continuous solutions must vanish, under its scalar differential hypotheses. The [build receipt](checks/lean.json) combines these fresh compilations with the unchanged previous entries. The article identifies the parts of the argument outside that proof.

The cover determinant and the late transport curves are plots. The two figures use different variables. The second numerical plot is reproducible to the printed precision with the recorded coordinates in [transitcoordinates.tex](math/transitcoordinates.tex). The PDF digest for this build is `5b2d705e09fe8903ca69466d04c1ffe8d9193466a65b48d53b299b99c7a6b347`.
