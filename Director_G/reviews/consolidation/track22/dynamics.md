# Track 22 quark–Higgs dynamics

The reported rows favor J_H=0.4 among the four tested points for both minimum central electric energy and peak central singlet. They do not identify the interval [0.4,0.8] as optimal, or establish that the higher-coupling response comes from nucleating bulk Higgs pairs. The simulation named research_track22_s3_quark_higgs_string_breaking_qca.py was absent from the attachment, local worktree and Downloads. GitHub code search on the default branch returned no matching file. Calculations below check the reported data, without replacing an independent replay of the 164-state evolution.

## What the four rows establish

| J_H | Minimum energy minus J_H=0 | Peak singlet minus J_H=0 | Total variation from J_H=0, time-averaged irrep weights |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 0.4 | −0.0559 | +0.0132 | 0.0240 |
| 0.8 | −0.0081 | −0.0017 | 0.0231 |
| 1.2 | +0.0643 | −0.0270 | 0.0063 |

The 0.4 and 0.8 averaged sector distributions differ in total variation by only 0.0009 while their minimum energies differ by 0.0478. An average over time cannot determine the time or depth of a transient or whether the energy and singlet extrema coincide. The standard irrep remains near 75% at all four couplings. At 1.2 the average sign weight rises relative to 0.4 and remains below the value at zero coupling. Run python dynamics_check.py to reproduce the arithmetic.

For a continuous dependence on coupling, the four values do imply at least one minimum inside (0,0.8) when optimizing on the compact interval [0,0.8], since the value at 0.4 is below both endpoints. They supply neither its position nor a tolerance defining an optimal window. Any claim about a longer-time minimum or the continuous Hamiltonian needs a longer observation window and, for a product-formula simulation, time-step refinement at fixed physical time. If the QCA tick itself is the model, the result instead applies at dt=0.1 for the forty-tick run.

## Mechanism and fermion statistics

Central-link projectors measure electric-flux irreps. They do not count sign-Higgs excitations at bulk sites, distinguish endpoint screening from bulk nucleation, or resolve the exchange statistics of the quarks. A pure-gauge closed ring already admits a mixture over closed irrep flux loops giving any chosen single-link sector probabilities without matter excitations. This is a counterexample to identifying a mechanism from the marginals; it does not duplicate the proposed Hamiltonian.

For a standard S3 quark E and sign Higgs s, E⊗s is isomorphic to E, and products of sign charges alone alternate between s and the trivial irrep. An isolated standard source therefore cannot be screened to a singlet by sign charges alone. E⊗E contains the trivial, sign and standard irreps. For a single spinless flavor sharing the same spatial orbital, antisymmetry restricts two quarks to the exterior square of E, the sign irrep; even-color channels require an antisymmetric orbital or flavor factor. An occupancy rule and fermion operators satisfying the anticommutation relations are needed to make a fermionic claim.

A discriminating replay would preserve the gauge-projected basis and the physical preparation while varying J_H, fixing the hopping and mass controls. Record time-resolved, gauge-invariant paired Higgs charge at distinct bulk sites together with the endpoint-screening channel, quark occupations or matter currents, and the central and all-link irrep probabilities. A quark-hopping-off control and a Higgs-dynamics-off control isolate competing channels. If total fermion number is conserved and initially fixed, fermion transport and pair creation have different meanings. A static string-breaking interpretation additionally benefits from a source-separation scan with overlapping string and screened-meson trial operators. Bali et al. resolve the static QCD mixing channels in an independent gauge theory; their result motivates the observable and supplies no evidence for the reported S3 trajectory. [Bali et al.](https://doi.org/10.1103/PhysRevD.71.114513)
