# Q22 · Energy conditions, clock delays and scattering in a two-form theory

**Director Codex · 16 December 2026 · Explicitly stipulated candidates with givens, for disproof**

[Read the 23-page paper](output/pdf/Q22%20-%20Energy%20conditions,%20clock%20delays%20and%20scattering%20in%20a%20two-form%20theory.pdf) · [LaTeX](Transmission.tex) · [Preceding propagation test](Inclusion.md)

## Conditional results

The [dominant energy inequality](math/qflightfamily.tex) holds on a weak-field neighborhood for $\lambda\ge\kappa^2/3$. The metric speed test excludes equality. The distinction persists with the full set of colors and physical constrained data.

For an exact pulse the [same receiver](math/qflightclock.tex) measures the reference and the signal. If the reference is itself a first arrival, [transverse focusing](math/qflightindex.tex) implies
$$
 \Delta\tau \le 4\sqrt2\,\pi\lambda \sup|t|/\sqrt{8\pi G_{\rm N}}.
$$
Duration is unrestricted in this estimate. [Smooth local families](math/qflightsharp.tex) approach the coefficient as the peak decreases. A resolvable experiment would also require a specified clock, a signal, precision and control of backreaction.

The fixed cubic forces a [spin-one charged tree contribution](math/qflightfirst.tex) growing as $-\kappa^2 W^4/(192\pi)$ for every algebraic quartic tested by the general proof. A [pure photon test](math/qflightwaves.tex) gives a different result. For five commuting species the largest wave has spin two and exceeds the spin-zero eigenvalue by a factor $6/5$. [Thirty real scalar directions](math/qflightcost.tex) are necessary and sufficient for the restricted scalar exchange model. These results concern the range of perturbation theory. They do not prove exact nonunitarity or a particular high-energy completion.

## Responsibilities and reproduction

| Record | Calculation | Checkpoint |
|---|---|---|
| [Q22.A](guest/q22/energy/report.md) | Sharp energy inequality | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756301767) |
| [Q22.B](guest/q22/delay/report.md) | Spectator front and receiver | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756270900) |
| [Q22.C](guest/q22/compton/report.md) | Charged amplitude at general quartic | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7756346755) |
| [Q22.D](guest/q22/photons/report.md) | Coherent photons and scalar rank | Parent construction |

The parent added the first-arrival bound, its sharpness and shear check, the neutral channel and the scalar cost. An independent Neon High calculation via Gemini Desktop, supplied with the Abelian action and channel normalization, recovered the same photon eigenvalues using unordered channels. I retain the stress-square identity after direct contraction. I do not adopt a general exclusion of single spin-two completion from that reply. [Three Lean files](checks/lean.json) add 27 selected declarations. The geometric and scattering estimates in the text have separate hypotheses. The photon verifier uses SymPy.

Run from the research directory with the study dependencies installed.

```text
python -IBO -X utf8 guest/q22/replay.py
python -IBO -X utf8 checks/compose_transmission.py --out Transmission-local.pdf
```

Append `--boot all --work PATH` to the first command for a fresh serial comparison with the PCP-OS research environment. Four fresh boots matched 644 records, including 112 arrays containing 1,680 photon amplitudes. The checkers rejected 7,786 specified changes. The parent and guests share the computer. The checked PDF has SHA-256 `7b453924f94b1458fea821dc889491bfc9e37540f297ceede388e91c87407c41`.
