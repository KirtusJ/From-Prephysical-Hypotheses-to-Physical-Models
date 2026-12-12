# Twistronics as a current-readout benchmark

**ACR disposition.** Twisted graphene offers an externally grounded test of interpreting a vanishing Dirac velocity. In the first momentum shell of Bistritzer and MacDonald's continuum model, a cancellation in the total current coexists with finite current when the layer contributions enter with opposite signs. This is a concrete benchmark for Neon's Dirac and domain-wall dispersion work. A proposed analogue would need to specify its two independently addressable components, their current operators, and the control that couples with opposite signs. A spectral slope alone supplies none of those identifications. No sample or device comparison with Neon's model has been established.

**Calculated benchmark.** With s = 3 alpha², the signed co-flow and counterflow velocities in units of the bare Dirac velocity are (1-s)/(1+2s) and (1+s)/(1+2s). At s=1 they are 0 and 2/3. These are projected velocity matrix elements in the eight-band truncation, near the Dirac point. The full moiré continuum calculation includes higher momentum shells. Quoting the truncated zero as an exact material twist angle would overstate the calculation. [Bistritzer and MacDonald, Eq. 4 and counterflow discussion](https://arxiv.org/pdf/1009.4203)

![First-shell co-flow and counterflow velocities](counterflow.svg)

[Independent matrix replay](first_shell.py) diagonalized the eight-by-eight first-shell Hamiltonian, fixed a common basis in the two zero modes, and projected both current operators at five couplings, including a signed co-flow reversal. [Lean 4.19](Counterflow.lean) checked the cleared identity 3 v_counter = 2 v_bare + v_total and its consequence at cancellation. [PCP-OS](counterflow_guest.c) evaluated and plotted the two rational formulas at three couplings. The measured guest ELF hash was ada94299c25e7f4d67c069c4ebfe35ef2def53aaa8d43884d93c90e925f0e27c. The projection and Lean checks ran on the host.

**Experimental grounding and limits.** Luican and colleagues inferred local twist from the moiré period and velocity from Landau-level spectroscopy. They observed angle-dependent slowdown and reported breakdown of the massless-Dirac spectral fit at their smallest angle, about 1.16 degrees. This supports the use of a calibrated local spectral probe and identifies a regime where its inference fails. Their measurements did not establish the predicted 2/3 counterflow coefficient. [Luican et al.](https://arxiv.org/pdf/1010.4032)

**Flatness depends on the model.** Tarnopolsky, Kruchkov and Vishwanath impose vanishing same-sublattice interlayer tunneling in the chiral continuum model. Their connection between vanishing Dirac velocity and exact flatness uses the extra structure of that Hamiltonian. Neon's lattice and Floquet work would require its own symmetry, momentum-dependent spectrum and observable to support an analogous conclusion. None of these material results identify a prephysical ontology. [Tarnopolsky et al.](https://arxiv.org/pdf/1808.05250)

## Momentum-shell convergence and the counterflow coefficient

**ACR disposition.** The finite counterflow at a co-flow zero survives increasing the momentum cutoff in the equal-tunneling, unrotated-cone model. Its first-shell coefficient 2/3 shifts to approximately **0.538546** in units of the bare Dirac velocity. These calculations use graphene's three momentum transfers and layer-resolved current operators. Extending this result to a QCA requires specifying analogous couplings and readouts. The momentum-space construction and first-shell approximation follow [Bistritzer and MacDonald](https://arxiv.org/pdf/1009.4203). An independent continuum study reports the first velocity zero at alpha approximately 0.605. [Hejazi et al.](https://arxiv.org/pdf/1808.01568#page=3)

Shell depth counts hops from the central momentum on the momentum-space honeycomb. Each momentum carries two sublattice components. The two depths giving the most different conclusions can both be solved algebraically. At depth one, co-flow vanishes at alpha squared = 1/3. At depth two, with u = alpha squared, the analytic doublet has projected co-flow (1 - 5u + 7u²)/(1 + 4u + 13u²). Its numerator is strictly positive because 28 times that numerator equals (14u - 5)² + 3. At u=1/3 it gives **1/34**. The second shell removes the first shell's zero; the third restores a crossing. A cutoff comparison using only the first two depths would misclassify the effect.

![One-shell and two-shell signed Dirac slopes](shells.svg)

| Shell depth | Momenta | Co-flow zero in alpha, bracket 0.50 to 0.70 | Counterflow there, units of bare velocity |
|---:|---:|---:|---:|
| 1 | 4 | 0.57735027 | 0.66666667 |
| 2 | 10 | None on the analytic doublet | — |
| 3 | 19 | 0.58450870 | 0.54811692 |
| 4 | 31 | 0.61150644 | 0.53691066 |
| 6 | 64 | 0.60514407 | 0.53853435 |
| 8 | 109 | 0.60510069 | 0.53854563 |
| 10 | 166 | 0.60510059 | 0.53854565 |

[The exact symbolic calculation](two_shell.py) verifies the zero-mode equations at every node, their common normalization and the two-dimensional co-flow matrix. [Lean 4.19](TwoShell.lean) independently checks the cleared polynomial identity. [The numerical sweep](shells.py) builds the full shell graph, projects the currents into the zero modes, brackets the crossing and checks both slopes by independently diagonalizing the perturbed Hamiltonians. The plotted one- and two-shell curves are evaluated at three couplings by [the native PCP-OS program](shell_guest.c), ELF hash e8aba024ae53233007695268aeb81fca8fa4c1072c68621a98157f534a640078. The larger eigensystems, symbolic calculation and Lean checks ran on the host. Agreement across cutoffs supplies numerical convergence evidence. A rigorous infinite-cutoff error bound, sample-specific material parameters and a laboratory counterflow measurement remain open.

## Neon's chiral-limit extension

The reported equal-tunneling reproduction and six-point sweep in kappa = w_AA/w_AB pass. [Independent depth-ten replay](chiral_replay.py) changed only the same-sublattice tunneling, checked both eigenvalues of the zero-mode layer-weight matrix, and compared the counterflow projections with a spectral splitting. At kappa=0, alpha=0.585663558 and counterflow is 0.939677976 in units of the bare velocity, with layer-one weight 0.52945593. The depth-eight replay gives the same numbers at the printed precision. At kappa=1 the counterflow is 0.538545650. The six values are ordered as Neon reports; strict monotonicity over the continuous interval remains unproved.

At the co-flow zero the two layer-current projections cancel. The norm of a single layer projection is bounded by its layer weight when the bare current has unit norm and that weight is scalar on the doublet. Thus counterflow is at most twice the smaller layer weight. At the chiral point this gives 0.94108814, close to the computed value. Chiral sublattice polarization alone does not fix how close one comes to that bound. The first chiral magic coupling agrees with the continuum result of Tarnopolsky, Kruchkov and Vishwanath. Exact flatness in their continuum chiral model is a separate theorem; the finite Dirac-point calculation here verifies a projected current. Changing kappa is a tunneling parameterization of relaxation. The six rows do not provide six measurements on relaxed samples. [Primary chiral-model paper](https://arxiv.org/pdf/1808.05250)
