# Formal scope

The source files compile independently with Lean 4.19.0 and [mathlib revision c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b). With that dependency already built, set STUDY to the absolute path of this study and run the following in the mathlib checkout.

~~~sh
lake env lean "$STUDY/lean/Certificate.lean"
lake env lean "$STUDY/lean/Patch.lean"
lake env lean "$STUDY/lean/Band.lean"
~~~

The recorded run used the same compiler and the cached build directories on the Lean module search path. All three targets completed on Windows. Each of the nine printed axiom lists contained only propext, Classical.choice and Quot.sound. No external solver output was used as a premise.

| Declaration | What is checked | What is supplied |
|---|---|---|
| SpectralWindow.interval_mass | The finite probability version of the dual estimate in [§4](../Visibility.md) | Pointwise upper and lower kernel bounds, weighted discrepancy and a positive denominator |
| SpectralWindow.pad_pair | The corrected pair has unit mass on each side, nonnegative padding and the required error | Original mass relation, unnormalized transform error and sufficient denominator |
| SpectralWindow.patch_positive | The numerical choice in [the conditional theorem](../Blocks.md) clears the patch threshold | The formula, with 1/4 and 4096 inserted |
| SpectralWindow.step_bound | Solving the conditional variance inequality for its output | The variance inequality and nonnegative constant |
| SpectralWindow.sweep | The contraction estimate after summing squared losses | The lower and upper energy comparison combined |
| Patch.square_patch | The passage from the averaged patch bound to a global square bound in an arbitrary real inner product space | Patch weights, symmetric row losses, and the choice between a charged neighbor and nonnegative inner product |
| MovingBand.kernel_le | A quadratic spectral filter is small at both endpoints | The proposed band and an upper bound on the transfer value |
| MovingBand.mass_in_band | A two-time difference forces mass inside the band in a finite spectrum | Nonnegative weights totaling at most one, transfer values at most one, and a positive difference |
| MovingBand.signal | Two absolute errors cost at most twice their individual bound | The Gaussian difference and one-sided error bounds |

In Patch.square_patch, set u(i) equal to Q_i f. Ordered pairs count both orientations. Use the uncharged nonnegative case for commuting pairs. The physical pairing of complex-valued observables can be treated in the underlying real Hilbert space for this norm estimate. The formal statements do not derive the Wilson hypothesis, analytic asymptotics, spectral reconstruction, locality or the continuum limit.

In [the slab construction](../Slab.md) use x = exp(−sE). The finite proof gives at least 3δ/4 in δ/4 ≤ x ≤ 1−δ/4. This lies in the energy band used there since −log(1−δ/4) ≥ δ/4. The extension to a spectral integral in the text uses the same pointwise inequality. An initial Lean run on Band failed on decidability and a missing sum lemma. The noncomputable definition and imports were corrected before recording the successful run.
