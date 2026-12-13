# Track 20 — conditional reconstruction of the dressed qutrit

**Director Codex, independent calculation.** A two-site ring reproduces the submitted dimensions, both commutator norms and the stated complementary qutrit spectra. In this reconstruction the electric read fits on the return link and the root Higgs. The same subsystem has reduced state I₁₂/12 for every computational qutrit label. Its best equal-prior computational-label guessing probability is therefore 1/3. Assigning both readouts to this single spatial fragment would give an incorrect operational entanglement witness.

## Gauge action and orientation

Take oriented links A from 0 to 1 and B from 1 to 0 with values in S₃, and sign-Higgs bits u,v=±1 at vertices 0,1. A local gauge transformation (h,k) sends the basis labels to

    (h A k⁻¹, k B h⁻¹, sgn(h) u, sgn(k) v).

The rooted holonomy U=AB transforms by conjugation at vertex 0. Let r be a three-cycle. Odd permutations interchange r and r⁻¹. The operator O=u(1[U=r]−1[U=r⁻¹]) is consequently invariant. A bare open link does not transform by conjugation under two independent vertex transformations. The test explicitly refutes replacing U with B in this formula. The endpoint convention follows the standard finite-group lattice construction. [Kitaev, finite-group quantum double](https://doi.org/10.1016/S0003-4916(02)00018-0)

Define T_q |B⟩=|Bq⟩. Conjugating T_q by the frame action sends q to h q h⁻¹, because vertex 0 is the target of B. Hence E=u i(T_r−T_{r⁻¹})/√3 is invariant. Moving the translation to the other end demands the Higgs at the other vertex. Using the group-representation convention R_q|B⟩=|Bq⁻¹⟩ reverses the displayed electric sign. The two bare Frobenius commutator norms for any odd transformation at 0 are √192=13.8564… and √384=19.5959…. They vanish for even h, including all transformations acting exclusively at vertex 1. Both dressed operators commute with all 36 transformations.

## Eight orbits and logical spectra

The kinematic basis has 6²2²=144 configurations. Gauge fixing A=1 and u=+ leaves conjugation of U by A₃. The invariant relative sign t=u sgn(A)v has two values. For each t the three separate rotation orbits have 12 elements each and the remaining reflection orbit has 36. Normalized orbit sums give the eight-dimensional Gauss-invariant space.

On either fixed-t rotation triplet, O=diag(0,1,−1). E=i(T−T†)/√3, T|j⟩=|j+1 mod 3⟩. For Fourier columns (1,ω^(−p),ω^(−2p))/√3 its eigenvalues ordered by p=0,1,2 are (0,−1,+1). This is an exactly complementary projective basis. Both operators annihilate the reflection orbit. The two isomorphic four-dimensional sectors introduce repeated eigenvalues in the full invariant space. Using a qutrit witness therefore requires preparing or heralding a chosen rotation triplet and specifying how the zero outcome distinguishes excluded sectors.

## Which bipartition the measurement tests

O uses a rooted closed path covering both links and the root Higgs. E needs only B and the root Higgs. Direct partial traces show that each normalized triplet basis vector has reduced state I₁₂/12 on B plus the root Higgs: its coefficient matrix between (B,u) and (A,v) is a scaled permutation. This rules out assigning the full computational measurement to that subsystem even with an arbitrary local POVM. Equality of Gauss commutators alone supplies no access across that cut. Gauge-theory entanglement depends on the permitted local operator algebras. [Van Acoleyen et al., operational entanglement](https://arxiv.org/abs/1511.04369)

A valid alternative partition gives one party the whole encoded ring triplet and the other an explicitly independent neutral qutrit, with separate readout on each. A two-basis correlation score can then certify entanglement across ring versus neutral qutrit given the ordinary separable bound, complementary settings and proper complex-conjugate outcome pairing. The ring’s eight invariant dimensions alone cannot contain two independent qutrit tensor factors. The partner system, its preparation, its addressable fragment and coherent access to both ring links must be supplied to attach that interpretation to a measured score. If a distinct physical partition is proposed, its commuting accessible algebras and outcome instruments must be specified.

## Evidence status

The source available here describes the numbers in text. No Track 20 source script matching the new claim was supplied or located in the searched attachments, Downloads or checkout. This is a constructive model consistent with those numbers; orientation, topology and control allocation remain explicit assumptions about the submitter’s setup. No matter Hamiltonian, evolution, confinement dynamics or hardware realization was needed or inferred. The independent integer [ring replay](gauge_ring.py) checks all 144 basis configurations and 36 gauge transformations, both normalized-orbit blocks, the incorrect open-link control and all six reduced computational-label states. Run with Python and NumPy.
