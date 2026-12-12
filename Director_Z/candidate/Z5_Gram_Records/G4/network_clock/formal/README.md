# Limited formal verification

The accepted `ClockColumns.lean` proves column orthogonality for a finite clock permutation whose individual blocks have orthonormal columns. It does not formalize the arc schedule, root phases, source preparation, probabilities or the real-network theorem.

`TripleIdentity.lean` proves the noncommutative polynomial identity used in the conservative analytic bound. It does not formalize the norm estimates, purification, source separability or averaging argument.

Environment actually used: Lean 4.19.0; Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From a Mathlib checkout at that commit with built dependencies, run:

```sh
lake env lean /absolute/path/to/ClockColumns.lean
lake env lean /absolute/path/to/TripleIdentity.lean
```

The emitted axiom lists are included in the receipts. The accepted clock proof uses `propext`, `Classical.choice`, and `Quot.sound`; the triple identity uses `propext` and `Quot.sound`. Neither accepted proof contains or depends on `sorryAx`.

The first clock attempt failed because the final simplification did not receive an available clock-inequality hypothesis. That source and compiler output are retained in `attempt1/`; they are not accepted proof. The corrected source passed in `attempt2/`. The triple identity passed on its first attempt. The initial failed axiom output is not evidence of an accepted theorem.

The two-column noninjective-clock counterexample in the exact premise controls shows why the clock permutation hypothesis cannot simply be dropped.
