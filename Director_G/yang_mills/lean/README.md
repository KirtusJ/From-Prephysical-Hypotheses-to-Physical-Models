# Formal scope

The source files compile independently with Lean 4.19.0 and [mathlib revision c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). With that dependency already built, set STUDY to the absolute path of this study and run the following in the mathlib checkout.

~~~sh
lake env lean "$STUDY/lean/Certificate.lean"
lake env lean "$STUDY/lean/Patch.lean"
~~~

The recorded run used the same compiler and the cached build directories on the Lean module search path. Both targets completed on Windows. Each of the six printed axiom lists contained only propext, Classical.choice and Quot.sound. No external solver output was used as a premise.

| Declaration | What is checked | What is supplied |
|---|---|---|
| SpectralWindow.interval_mass | The finite probability version of the dual estimate in [§4](../Visibility.md) | Pointwise upper and lower kernel bounds, weighted discrepancy and a positive denominator |
| SpectralWindow.pad_pair | The corrected pair has unit mass on each side, nonnegative padding and the required error | Original mass relation, unnormalized transform error and sufficient denominator |
| SpectralWindow.patch_positive | The numerical choice in [the conditional theorem](../Blocks.md) clears the patch threshold | The formula, with 1/4 and 4096 inserted |
| SpectralWindow.step_bound | Solving the conditional variance inequality for its output | The variance inequality and nonnegative constant |
| SpectralWindow.sweep | The contraction estimate after summing squared losses | The lower and upper energy comparison combined |
| Patch.square_patch | The passage from the averaged patch bound to a global square bound in an arbitrary real inner product space | Patch weights, symmetric row losses, and the choice between a charged neighbor and nonnegative inner product |

In the last result, set u(i) equal to Q_i f. Ordered pairs count both orientations. Use the uncharged nonnegative case for commuting pairs. The physical pairing of complex-valued observables can be treated in the underlying real Hilbert space for this norm estimate. The formal statements do not derive the Wilson hypothesis, analytic asymptotics, spectral reconstruction, locality or the continuum limit.
