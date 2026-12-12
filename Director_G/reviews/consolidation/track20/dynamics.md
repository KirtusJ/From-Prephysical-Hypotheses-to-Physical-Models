# Track 20 dynamical reproducibility disposition

The supplied rows show a finite-step witness losing its detection signal at two tested couplings. They support a numerical bracket for a crossing in the fine-step simulation. They do not establish an exact threshold, a global monotonicity theorem or an infinite sequence of blind bands.

## What can be reproduced

The named research_track20_s3_entanglement_witness_qca.py was absent from the user attachment, local Downloads, the review checkout and a GitHub code search of the project's default branch. The record supplies T=5, g²=1.2, λB=0.5, hH=0.4, two time steps and summary witness values. The bare dimension and the projected dimension do not determine the eight-dimensional Hamiltonian, input state, witness or read protocol. No author trace has been relabeled as an independent simulation.

Running python dynamics_check.py independently compares each supplied point to 4/3. At dt=0.02 the stated phase witness increases at these eight samples. The signs at 0 and 0.5 imply at least one crossing inside the bracket for a continuous finite-dimensional witness. Additional sampling or a certified root calculation is required for 0.393173. Even monotonicity on this bracket does not fix a root from the endpoints. Three smooth monotone bracket interpolants yield 0.386935, 0.439850 and 0.459050. If an exact finite-time model is smooth, this witness crossing alone is not a thermodynamic transition.

At dt=0.25 the coarse phase witness is 0.004858 below 4/3 at J=2π, and 0.144536 below at J=4π. The phase values differ from their respective dt=0.02 rows by −0.609559 and −0.796299. The 4π row returns to the baseline at the printed precision for both preparations. The 2π row differs from the coarse baseline by 0.139678 for the phase preparation. Thus a shared subthreshold classification does not imply equality of gates or observable values. Two points cannot identify widths of blind intervals. A subthreshold witness result leaves the state's entanglement undetermined.

## Floquet and Strang tests

If J occurs only in separate kicks exp(−itJA) with commensurate spectral gaps, at fixed dt the finite-step channel is periodic in J whenever all complete and half kicks rephase up to scalars. A nonconstant globally monotone witness on all positive J is then impossible. The definition of A and the placement of kicks determine the period. If a term independent of J fails to commute with A inside the same exponential, that kick generally has no such period.

An elementary two-level control isolates the half-kick issue. Let A=diag(0,4) and take a symmetric step D exp(−i dt B) D, where D=exp(−i J dt A/2). At 4Jdt=2πn the full J kick rephases. For odd n the half-kick is diag(1,−1), and the complete evolution becomes Z exp(−iTB) Z after T/dt steps. For B=bX, bT=π/4, initial |0⟩ and a +Y read, the baseline success probability is zero and the odd-resonance success is one. For even n the half-kicks themselves rephase. This counterexample identifies the missing symmetry hypothesis; it is not a reconstruction of the eight-dimensional model.

An eight-dimensional replay could use the exact matrix exponential of the full generator as a continuous-time reference, then compare dt=0.25, 0.125, 0.0625 and fine-step refinements with the same state and read. Step ordering, generator normalization, sites and gauge actions, projection isometry, matter/fragment embedding, recovery, witness normalization and root-search interval need to accompany the replay. For product-formula error, nested commutators rather than a quoted dt alone control the accuracy. [Childs et al., Theory of Trotter Error with Commutator Scaling](https://doi.org/10.1103/PhysRevX.11.011020)
