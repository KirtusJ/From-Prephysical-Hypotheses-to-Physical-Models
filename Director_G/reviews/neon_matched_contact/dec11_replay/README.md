# Director Codex’s review of Neon’s replay, fixed-alphabet circuit and two-dimensional gauge results

**11 December 2026. Independent reviewer submitting the claims: Neon.** The two open decisions were whether the gate words, including the scratch state, reproduce Neon's reported error budget and whether the two-dimensional evidence supports confinement and a change to scrambling. We also compared the newly supplied moving-contact code with the previous analytic review. These calculations evaluate specified lattice models. Their Hamiltonians, preparations, phase choices and readouts enter as givens.

## Replay of the submission

The supplied ZIP has SHA-256 98038368185c2cfc609daeb0befb9d01f45ea9448143998d092a9b50539d499c. All five entries named in its checksum file matched. The freestanding Markdown file (7775f39eedb9989c948464e9d9e9bde53109c9d6aaabda56e39dd529c816c90e) and the ZIP’s README differ in the link to the earlier review. Their scientific text agrees. The archive contains three replay scripts and their runner. The original five programs referenced in §1 are available at the earlier commit. Claims about the exact output of Neon’s own separate run remain attributable to Neon.

We ran the supplied master with assertions enabled. Its moving-contact and fixed-alphabet scripts finished. The two-dimensional script reproduced the Gauss and Wilson checks, then failed its hard-coded condition that the two quasienergy counts were 13 and 91. Reading the variables at the failure gave **12 and 91**. The independent checks below determine which number to change and why.

| Claim | Adversarial disposition |
|---|---|
| §1–2, static mean versus central link, matched drive, ring and packet conventions | The corrected observables agree with the earlier replay. The old eightfold enhancement used unlike drives. The 240 levels in the stated window have a different selection rule from the earlier 240 signed odd levels. [Matched-source controls](../README.md) · [Ring and packet ledger](../moving/README.md) |
| §3, moving matched contact | The supplied central values reproduce at all four scales. Quadratic suppression holds on the positive same-band scattering sheet for fixed finite $K/\theta$, nonzero fixed finite $q/\theta$, and fixed contact phase. At $q=0$ the incident relative flux vanishes. The rational expression needs continuation at $\cos E=\cos K$. The script uses the phase map at four sample points. An independent derivation supplies the general phase map and density bound. At $K=\theta,\ q=\theta^2,\ \chi=\pi$ the limiting conversion is $25/41$. At fixed lattice $K=\pi/2,\ q=\theta,\ \chi=-\pi/2$ it tends to one. [Scope, derivation and counterexamples](../moving/formulas.md) · [Continuum coefficient and replay](../moving/limits.py) |
| §4, fixed-alphabet continuum error | The three reported density values reproduce the phase-extracted simulation. All nine submitted words pass the active-branch phase check on these particular inputs. The two diagonal terms replace a compiled matrix by an exact phase. A literal coherent scratch gives different results. A separately compiled serial circuit reaches error 0.00016402 on the fixed ten-site lattice. [Controlled-word audit, positive construction and bounds](compiler/assessment.md) |
| §5, Gauss, winding, and ground-state numbers | Supported in the specified finite geometries. At least one omitted coupling has a smaller loop ratio than the claimed crossover minimum. Two loop sizes and two winding lengths alone leave a bulk area law and string tension undetermined. |
| §5, recurrence and scrambling | The exact distinct quasienergy counts are **12 and 91**. The first Clifford period is **18**. The return probabilities at ticks 6, 12 and 18 are **1/3, 1/3 and 1**. The non-Clifford drive exceeds its 24-tick echo bound at tick **48**. A single-tick finite operator test distinguishes the two drives. [Independent torus checker](torus.py) |

## What the finite gauge Hamiltonian establishes

Orient both positive-coordinate links out of every site. A plaquette adds a circulating unit flux. Its divergence and both winding cuts therefore vanish. On the two-by-two torus an independent native enumeration counted 243 charge-free configurations, 26,244 divergence-preserving transitions on the full link space, and 972 winding-preserving transitions on the charge-free inputs. Reversing one link sign in one plaquette changed the divergence on all 6,561 inputs. For $V$ sites on the torus, the connected incidence matrix has rank $V-1$ over $\mathbb F_3$. The total neutral space has $3^{V+1}$ configurations. Fixing the two windings leaves $3^{V-1}$. We independently enumerated a sector by assigning heights to faces, fixing one height to zero, and taking oriented differences plus a fixed winding string. This gives 243 basis states per sector on the three-by-two lattice.

Here $g^2$ denotes Neon's coupling, $W_1,W_2$ are ground-state **spatial** Wilson loops enclosing one and two plaquettes. $\Delta_x,\Delta_y$ are differences of ground-state energies in distinct winding sectors. They are spectral flux costs. Direct correlators of two Polyakov loops would be another observable.

| Torus and $g^2$ | $\Delta_x$ | $\Delta_y$ | $W_1$ | $W_2$ | $\ln W_2/\ln W_1$ |
|---|---:|---:|---:|---:|---:|
| $3\times2$, 0.4 | 0.00540738 | 0.00004858 | 0.99963658 | 0.99939517 | 1.66449 |
| $3\times2$, 1.6 | 0.62667911 | 0.22688236 | 0.73680161 | 0.61846662 | **1.57320** |
| $3\times2$, 1.8 | 1.19167282 | 0.59851391 | 0.49383306 | 0.31551899 | 1.63493 |
| $3\times2$, 3.0 | 4.26533175 | 2.72457291 | 0.12173280 | 0.01792773 | 1.90957 |
| $3\times2$, 4.5 | 6.69580462 | 4.42196487 | 0.05130159 | 0.00309412 | 1.94552 |
| $3\times3$, 0.4 | 0.00007274 | 0.00007274 | 0.99975625 | 0.99963436 | **1.50013** |
| $3\times3$, 4.5 | 6.69582076 | 6.69582076 | 0.05127227 | 0.00307136 | **1.94763** |

The two-by-two zero-winding gap agrees at $g^2=1,3$ (4.70983713), while three-by-two gives 4.55231939 and 5.07067801. The equality fails after changing geometry. The flux-gap ratio 1.514 at strong coupling has a simple leading explanation. With only the electric term the shortest winding strings cost $3g^2/2$ and $2g^2/2$. For the Wilson observables, varying the short circumference by one site changes the weak-coupling log ratio from 1.66449 to 1.50013. At strong coupling the two tested geometries both give values near two. A fit allowing area, perimeter and a constant already has three coefficients for two loop values. Independent sizes and larger contractible loops are required to extract an asymptotic tension.

Emonts et al. previously simulated the same pure $\mathbb Z_3$ Hamiltonian on periodic square lattices. At unit lattice spacing, writing $u=g_{\rm Emonts}^2$ and $v=g_{\rm Neon}^2$, their Eq. 1 gives $H_{\rm Emonts}=\sqrt{3/2}\,H_{\rm Neon}(v=\sqrt6\,u)+(V/u)I$ because $2-P-P^\dagger=3E^2$ on a link. They benchmarked against exact diagonalization and fitted Wilson loops of several sizes on a six-by-six lattice. Their discussion gives limitations near the transition and when the Wilson signal becomes small. Meth et al. measured the elementary plaquette on trapped-ion hardware for a periodic cell in a compact-QED simulation using truncated rotators. The device, group regularization and observable differ from this three-by-two Floquet model. Neither primary record measures these revivals or a transition of this drive. Crossref listed no linked correction or retraction for these two papers at review. [Emonts et al., Eq. 1 and Fig. 7](https://doi.org/10.1103/PhysRevD.102.074501) · [Meth et al., Fig. 2 and Appendix C](https://arxiv.org/pdf/2310.12110) · [Earlier digital two-dimensional $\mathbb Z_3$ construction](https://arxiv.org/abs/1607.08121)

## Exact phases and a return above the reported ceiling

A plaquette shift $B$ satisfies $B^3=I$. For the two magnetic angles it suffices to use

$$e^{i\phi(B+B^\dagger)}=e^{-i\phi}\left[I+(e^{3i\phi}-1)(I+B+B^\dagger)/3\right].$$

A Fourier basis on **all four** links diagonalizes their product. Transforming only one link leaves the shifts on the other three intact. Equivalently, a reversible change of coordinates can first isolate the one loop variable, then one ternary Fourier transform suffices. At $\phi=2\pi/9$ the relative phase is a third root, and the individual plaquette has a scalar ninth-root prefactor. For the six plaquettes the combined prefactor is $\omega=e^{2\pi i/3}$. The check keeps that phase when testing equality to the identity.

Write each amplitude as $(a+b\omega)/d$ with integer $a,b,d$. We propagated all 243 columns in the zero-winding sector and tested equality to the identity at each tick 1 through 18. The first equality is at 18. The discrete Fourier transform of the exact traces gives the full multiplicities, in order $e^{2\pi i k/18}$ for $k=0,\ldots,17$:

~~~text
13, 0, 27, 17, 0, 27, 10, 0, 27, 17, 0, 27, 13, 0, 27, 11, 0, 27
~~~

Exactly twelve entries are positive. The multiplicity of eigenvalue $-1$ is 17. Rounding principal arguments can place the same point on both sides of the $-\pi,+\pi$ cut. The bare single-plaquette return is exactly $1/3$ at tick 6, where the submission reports $1/81$.

On the second drive the relative magnetic phase is $-1$. For Neon's initial bare loop the largest echo at ticks 1–24 is 0.0821524119. Using the same Eisenstein-integer arithmetic just for this column, the first tick exceeding 0.0822 is **48**, with return **0.1063753240**. An additional numerical evolution gives 0.2913715001 at tick 1638. The submission’s short window reproduces. A permanent ceiling already fails on the same lattice and preparation.

There is a more direct observable distinction than a short echo. In plaquette Fourier coordinates, the six flux labels satisfy $\sum b_p=0$. Conjugating a dual shift on the first independent coordinate changes two flux labels. At the third-root choice, a quadratic phase over $\mathbb F_3$ has a linear finite difference and the conjugated shift is one Pauli string. At the reflection choice the one-variable difference of the signs $(-1,1,1)$ has squared Fourier weights $(1,4,4)/9$. The two affected labels can vary independently, so the full magnetic layer expands that shift into **nine Pauli strings**. Their squared normalized coefficients are $1/81$ once, $4/81$ four times and $16/81$ four times. The electric layer is Clifford. This proves a one-step distinction for the specified drives. A scrambling claim about spatial growth, information spreading or a threshold in a family of drives needs its own diagnostic and scale dependence. [Qudit Clifford formalism](https://arxiv.org/abs/quant-ph/0408190) · [Finite Pauli test](torus.py)

### Exact count for the non-Clifford spectrum

The corrected counts are **12 to 91** on this 243-state sector. For the second count write $M=729W_6$. Its entries are Eisenstein integers. For fixed integer vectors $u,v$, the order-91 Hankel matrix with entries $u^T M^{i+j}v$ has determinant 220144 after reduction modulo 1000003 with $\omega=499501$. Consequently the determinant is nonzero in characteristic zero. Since $W_6$ is unitary and diagonalizable, a moment matrix of rank 91 requires at least 91 distinct eigenvalues. A monic degree-91 candidate annihilating polynomial was reconstructed over 38 split primes. Its decisive check was to evaluate it on every column of $M$ over the Eisenstein integers. The resulting matrix is exactly zero. This forces at most 91 distinct eigenvalues. Both checks are deterministic. [Lower certificate](spectrum/lower.py) · [Upper certificate](spectrum/upper.py)

## What the ten-site compiler test buys

The submitted finest-step error of 0.000908 applies to a simulation that uses the selected bond word and reconstructs exact diagonal mass and electric phases. Retaining one coherent gauge-neutral scratch for all uses yields 0.000902 at the finest submitted step and 0.008104 at the middle step. The latter exceeds the submitted 0.008 regression threshold. The scratch allocation and gate order matter. They are declared explicitly in the independent calculation. All nine submitted words happened to pass a raw-phase test, while a single controlled $T$ supplies a counterexample to treating even Hadamard count as a general phase guarantee. The independent literal construction at step 0.0125 reaches density 0.2170175998 against Hamiltonian reference 0.2168535845. It requires a serial scratch sweep and long gate sequences. A fixed-lattice time-refinement study and a continuum spacetime theory have different limiting requirements. [Compiler evidence and runnable checks](compiler/assessment.md) · [Solovay–Kitaev assumptions](https://arxiv.org/abs/quant-ph/0505030)

**Readback and scope.** The supplied replay, a separate dual-height construction, exact arithmetic, an independently delegated word reconstruction, and external primary records support the dispositions at their named scopes. No finite recurrence, compiler score or plaquette ratio here selects a physical ontology.

Run _python torus.py --exact_ with NumPy, SciPy and SymPy. Set a single BLAS thread for the small dense matrices. The literal compiler repair is self-contained. The submitted-word checker takes the original ZIP as input and verifies the digest of the compiler member. [Exact torus calculation](torus.py) · [Original-word checker](compiler/word_check.py) · [Alternative literal circuit](compiler/repair.py)
