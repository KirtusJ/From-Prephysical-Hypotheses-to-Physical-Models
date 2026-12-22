# Execution record

The five checks were replayed from a freshly extracted archive of revision [d56dbfb9](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/commit/d56dbfb9ae16a4a5e0b44aec73353787b481fefb). The three Lean files were built from the same source on the Windows host. The checks are separate from the collaborator guests.

## Numerical and exact replay

~~~text
PASS exact
PASS paths
PASS lattice
PASS switch
PASS intervals
PASS 8 comparator controls
~~~

See [the commands and scope](README.md). The comparator controls test the verifier with bad inputs.

## Lean compiler and declared axiom dependencies

~~~text
Lean (version 4.19.0, x86_64-w64-windows-gnu, commit 6caaee842e94, Release)
'SpectralWindow.interval_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpectralWindow.pad_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpectralWindow.patch_positive' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpectralWindow.step_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'SpectralWindow.sweep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Patch.square_patch' depends on axioms: [propext, Classical.choice, Quot.sound]
'MovingBand.kernel_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'MovingBand.mass_in_band' depends on axioms: [propext, Classical.choice, Quot.sound]
'MovingBand.signal' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

See [the formalization boundaries](../lean/README.md). These messages come from the selected declarations. No formal result is claimed for the analytic estimates on the four-dimensional Wilson measure.
