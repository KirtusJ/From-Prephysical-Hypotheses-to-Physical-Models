# Open matter–gauge ladder evolution

The independent reconstruction gives **3.129235827241** for the Hamiltonian electric energy and **3.1125183656** after thirty six-factor steps. Both round to the figures in the attachment. The bias is −0.0167174616, or −0.5342%, at time 1.5. The pure-state trace distance from the exact Hamiltonian evolution is 0.0768194.

## Conventions that reproduce the result

Use the snake ordering (0,0), (1,0), (2,0), (2,1), (1,1), (0,1), and orient links to the right and up. Start in the half-filled checkerboard vacuum with zero electric flux. The electric energy counts nonzero link residues, and the mass coefficient is +0.5 times staggered occupation. A forward hop lowers the oriented link by one modulo three. Its amplitude is minus the staggered link sign times the fermion parity strictly between the two endpoints in snake order. The hopping magnitude is **1**. Each elementary plaquette contributes **−0.5** times its oriented shift plus its inverse, with the same coefficient on both.

The calculation enumerates all 180 half-filled Gauss-law states, independently constructs the six operators, and diagonalizes their sum for the continuous-time reference. Per step, it applies the electric and mass gates, the two horizontal checkerboards, the rungs, and finally the magnetic factor. Reversing the sign of all hops leaves the reported energy invariant by a sublattice rephasing. Halving the hop magnitude gives 1.769421 in continuous time. Halving the plaquette coefficient gives 2.279492, and reversing its sign gives 1.531751. Removing the Jordan–Wigner signs gives 1.245192. Removing the staggered magnetic flux from the hop signs gives 1.623243.

## Ordering and convergence at fixed physical time

| Step size | Forward electric energy | Absolute error | State trace distance | Symmetric-split absolute error |
|---:|---:|---:|---:|---:|
| 0.05000 | 3.112518366 | 0.016717462 | 0.076819375 | 0.005517815 |
| 0.02500 | 3.119499545 | 0.009736283 | 0.038205020 | 0.001380127 |
| 0.01250 | 3.124027330 | 0.005208497 | 0.019048816 | 0.000345074 |
| 0.00625 | 3.126547067 | 0.002688760 | 0.009510692 | 0.000086271 |

Halving the step gives first-order state convergence for the printed order and second-order electric-energy convergence for its symmetric half-step composition. At step 0.05, putting rungs before horizontal hops gives 3.1566610445. Swapping the two horizontal groups gives the same electric energy for this initial state. The magnetic operator commutes exactly with all hopping groups and mass, so moving it across them preserves the step matrix. It does not commute with the electric energy. The two elementary plaquettes commute with each other and share the central rung. A native circuit requiring disjoint gate supports must schedule their two gates separately or supply a joint implementation. The benchmark counts six operator factors.

## Exact finite-root interpretation

For the printed step, a finite circuit made from algebraic-entry gates cannot realize the full matrix exactly, even up to an overall phase with a clean, algebraically encoded ancilla. This includes normalized root-of-unity gates. The obstruction also applies to the unitary restricted to the 180-state physical sector.

1. The executable checks by exact integer matrix multiplication that each scaled generator $2H_j$ is annihilated by a polynomial with distinct integer roots. Its rational spectral projectors express every entry of $W(t)$ as a Laurent polynomial over the rationals in $z=e^{-it/2}$.
2. Take the zero-field vacuum column $b$ and a single-hop neighbor $a$. The ratio $W_{ab}(t)/W_{bb}(t)$ vanishes at $t=0$ and has derivative $-iH_{ab}\ne0$. It is a nonconstant rational function of $z$. Its denominator is nonzero at $z=1$.
3. At $t=1/20$, $z=e^{-i/40}$ is transcendental. A nonconstant rational function with algebraic coefficients takes a transcendental value there, because an algebraic value would make $z$ a root of a nonzero polynomial over the algebraic numbers. Thus the denominator stays nonzero and the ratio is transcendental. Every ratio of nonzero-denominator entries in a finite algebraic-gate circuit is algebraic. Comparing the ratio removes any common phase. [Hermite–Lindemann theorem and formal proof](https://isa-afp.org/entries/Hermite_Lindemann.html)

Approximate gate synthesis remains available in principle. Its word lengths and errors need a separate calculation. The benchmark measures time-splitting error for continuous-angle gates on this finite ladder.

## Provenance

The source director commissioned this independent finite-model check from the supplied “Pasted text.txt”, SHA-256 82ca66b89c80b0286ffb8d8b497f6a544c257aba9deee185bb59f253132edf98. The named author script was not supplied with that text. The [independent executable](time_evolution.py) ran under Python 3.14.7 and NumPy 2.5.5 with one OpenBLAS thread. It checks the reported rounding, integer annihilators and commutators before printing the numerical controls.
