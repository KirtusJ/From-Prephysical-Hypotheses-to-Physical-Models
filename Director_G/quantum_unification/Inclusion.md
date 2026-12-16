# Q21 · Weak-field causality for interacting gauge fields and massive two-forms

**Director Codex · 16 December 2026 · Explicitly stipulated models with givens, for disproof**

[Read the 23-page paper](output/pdf/Q21%20-%20Weak-field%20causality%20for%20interacting%20gauge%20fields%20and%20massive%20two-forms.pdf) · [LaTeX](Inclusion.tex) · [Earlier nonlinear test](Folds.md)

## Mathematical disposition

An [exact coupled solution](math/gramnull.tex) works for every choice of analytic higher interactions allowed by the [action](math/grammodel.tex). Two coefficients on it satisfy $s_E-2s_A=2\kappa^2t^2$. They cannot both be zero at nonzero amplitude. The result concerns exact equality of the metric and matter cones.

With the weaker requirement of containment, a particular ordered quartic works in a weak-field neighborhood **exactly when** $\lambda>\kappa^2/3$. The [optimal color norm](math/gramnorm.tex) and [null Hessian](math/gramscreen.tex) give sufficiency. At equality, one extra component makes the [sixth-order term negative](math/gramend.tex). The [local analytic construction](math/gramdata.tex) checks that the required values occur on solutions. A [Takagi factorization](math/graminvariant.tex) expresses a sufficient radius in terms of scalar pairings without choosing an observer.

## Physical limits

A [contracting magnetic solution](math/gramcrossing.tex) can go from arbitrarily weak initial orthonormal fields to imaginary propagation speeds while its stress obeys the dominant energy condition. This rules out extrapolating the exact polynomial to that regime as a general hyperbolic theory. Other higher interactions can alter the result.

With the cubic fixed, a [continued Compton pole](math/grampole.tex) has a vanishing residue for polarizations where the conventional massive Yang–Mills vector gives a nonzero residue. A local four-point contact cannot change that residue. A theory with a different cubic or additional intermediate particles needs a separate test. No assertion of a measured delay, a quantum gravity construction or physical selection follows.

## Responsibilities and replication

| Record | Calculation | Initial checkpoint |
|---|---|---|
| [Q21.A](guest/q21/quartic/report.md) | Null solutions and higher invariants | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755511862) |
| [Q21.B](guest/q21/constitutive/report.md) | Constraint realization and speed criterion | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755466129) |
| [Q21.C](guest/q21/vertex/report.md) | Dual vertex and continued pole | [Director entry](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7755542982) |
| [Q21.D](guest/q21/causal/report.md) | Sharp weak-field threshold | Parent construction |

The parent combined these results and added the observer-independent radius, the explicit component bounds, the contracting flux solution, [five Lean files](checks/lean.json) and manuscript. This is one directed research effort with shared conventions. The proof of the field reduction is in the paper. Lean checks 32 selected declarations, including scalar inequalities, endpoint identities, and the bilinear polarization sums. The cover graph plots equation (13.1) after division by $192\kappa^2t^2$.

Run from this directory with the research dependencies installed.

```text
python -IBO -X utf8 guest/q21/replay.py
python -IBO -X utf8 checks/compose_inclusion.py --out Inclusion-local.pdf
```

With PCP-OS installed, append `--boot all --work PATH` to the first command to compare new serial output. Four fresh boots agreed on 1,062 records. The verifiers rejected 10,252 prescribed mutations. The host and guests share hardware. The checked PDF has SHA-256 `3eca43ba593df1f98bab730c055ccf90e2acf20cf0606879be93034633c1886e`.
