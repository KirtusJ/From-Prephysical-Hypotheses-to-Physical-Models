# The finite $S_3$ torus

The six spectral rows in Neon's packet reproduce. At every positive finite $x=g^2$ the finite ground state is unique, including the weak-coupling end of the table. The eight low levels there descend from the eight exactly flat ground states of the rescaled pure magnetic model. Their splitting depends on the torus size. The calculation resolves a crossover on $2\times2$; a thermodynamic transition and its location need additional evidence. These are eigenvalues of the Hamiltonian, distinct from quasienergies of a fixed-angle Floquet step. [Independent replay](check_torus.py)

## Counting states and proving simplicity

On a connected graph with $E$ oriented edges and $V$ vertices, tree fixing leaves $E-V+1$ group variables modulo simultaneous conjugation. On the $2\times2$ torus this gives

$$
\dim\mathcal H_{\rm phys}=\frac{6^5+3\cdot 2^5+2\cdot 3^5}{6}=1393.
$$

Flat configurations on a torus are commuting winding holonomies modulo simultaneous conjugation. For the first winding, choose one representative of each conjugacy class. The second winding then runs over conjugacy classes of its centralizer. The three counts are $3,2,3$, giving eight in total. This is the gauge-invariant flat ground space of the $D(S_3)$ fixed point. Neon's magnetic penalty has energies $0,2,3$ per plaquette, so its excited spectrum depends on that chosen penalty. [Kitaev's quantum double construction](https://arxiv.org/abs/quant-ph/9707021) · [Mariani, Pradhan and Ercolessi on finite-group Hamiltonians and the physical Hilbert space](https://arxiv.org/abs/2301.12224)

Write $H=xH_E+B/x$, with $B=\sum_p(2-\chi_{\mathbf 2}(U_p))$. All off-diagonal entries of $H$ in the configuration basis are nonpositive. One electric move left-multiplies one link by a transposition. These moves generate all of $S_3$ independently on every link, so their graph is connected. For sufficiently large $c$, $cI-H$ is entrywise nonnegative and irreducible. Perron–Frobenius gives a simple ground eigenvalue and a strictly positive ground vector. Gauge transformations permute the coordinates and commute with $H$, so this vector is gauge invariant. Simplicity and analytic dependence of the finite matrix on $x>0$ give analytic dependence of its ground energy throughout that interval. On a sequence of growing tori, an increasingly narrow band can coexist with topological order; the underlying stability theorem has its own small-perturbation and locality hypotheses. [Bravyi, Hastings and Michalakis](https://arxiv.org/abs/1001.0344)

## Which excitation does each level represent?

The replay enumerates all $6^8$ edge assignments. It finds each orbit minimum by successively minimizing over the six transformations at each vertex; different vertices' actions commute. It constructs the normalized orbit-basis electric matrix from transposition moves out of each orbit representative. This spectrum calculation uses no spanning tree and imports no submitted code.

The exact bare magnetic energies and physical multiplicities are

| $B$ | 0 | 3 | 4 | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dimension | 8 | 12 | 120 | 90 | 432 | 164 | 84 | 432 | 51 |

The number of transposition-flux plaquettes is even since every link's sign occurs twice in the product of all plaquette signs. A cost-three configuration has precisely one plaquette carrying a three-cycle. Noncommuting winding holonomies allow this single rotation flux on the torus. A pair of transposition plaquettes instead costs four. This distinguishes the weak-coupling flux class without assigning a braiding statistic from energies.

| $x$ | $E_1-E_0$ | $E_7-E_0$ | $E_8-E_7$ | Ground flat weight | Level-8 weight on $B=3$ |
|---:|---:|---:|---:|---:|---:|
| 0.15 | 0.000485 | 0.002807 | 19.986209 | 0.999863 | 0.997961 |
| 0.40 | 0.009337 | 0.053543 | 7.234566 | 0.992984 | 0.897518 |
| 0.80 | 0.102208 | 0.479651 | 1.795800 | 0.856654 | 0.272748 |
| 1.20 | 1.518479 | 2.570794 | 0.069381 | 0.063023 | 0.016395 |
| 2.00 | 3.861967 | 7.201314 | 0.252611 | 0.006636 | 0.068443 |
| 5.00 | 9.992442 | 19.784803 | 0.012567 | 0.002720 | 0.025320 |

At $x=0.15$, $E_8-E_0=19.989015$ is close to $3/x=20$ and the projection identifies the three-cycle sector. $E_8-E_7$ measures the gap above the entire eight-level band. By $x=1.2$ the bare three-cycle weight at level 8 is only $1.64\%$. The energy index alone cannot track a fixed magnetic excitation across the table. The mean plaquette character is a local observable; a confinement test involving asymptotic Wilson-loop scaling requires a family of loops and system sizes.

At the electric endpoint the four shortest closed two-link loops each give a normalized wavefunction proportional to the standard character of their winding holonomy. The four are orthonormal and have $H_E=2$. The exact lowest electric energies are $0,2,2,2,2,4,\ldots$. At $x=5$ the lowest two excitations have projection weight $0.998698$ onto this four-dimensional winding space, and the next two have weight $0.999543$. This supports the packet's strong-coupling interpretation and leaves the individual loop orientation unresolved.

## Size control at weak coupling

The normalized ground-band width is computed perturbatively on three distinct tori, using local integer path counts in a second construction. Set $T=\tfrac13\sum_{\ell,s}L_s^{(\ell)}$, where $s$ runs over the three transpositions. Then $xH=B+x^2(EI-T)$. From a flat configuration on each of these geometries any single flip excites exactly two transposition plaquettes, at bare cost four. Let $F$ and $G$ be the integer transition-count matrices from flat orbits to their one-flip neighbors and back, with rows indexed by the starting representative. Let $J$ be the corresponding neighbor-to-neighbor move count. The row representation is similar to the normalized orbit-basis representation. On the eight flat classes, $-FG/36$ gives the coefficient of $x^3$ in $H$. When this is a scalar, $-FJG/432$ gives the next coefficient, of $x^5$. Only one-flip neighbors can be the first and last intermediate state of such a three-move process. The common $Ex$ shift has been removed.

| Torus | One-flip neighbor orbits | First splitting of $E_7-E_0$ as $x\to0^+$ |
|---|---:|---:|
| $2\times2$ | 64 | $(2\sqrt{14}/9)x^3+O(x^5)$ |
| $2\times3$ | 114 | $x^3+O(x^5)$ |
| $3\times3$ | 198 | $(\sqrt{14}/12)x^5+O(x^7)$ |

On $3\times3$ the second-order coefficient is exactly $-3I/2$. The cubic matrix in the perturbation parameter $x^2$ has characteristic polynomial proportional to $\lambda^4(96\lambda^2-1)(288\lambda^2-7)$. Its largest and smallest eigenvalues give the displayed width. The checker prints the exact characteristic polynomials for all three sizes. These are finite-size weak-coupling statements and do not extrapolate the crossover near $x=1$.

Run **python -B check_torus.py** with NumPy, SciPy and SymPy. Ground states, energy differences, plaquette means, projector weights and exact perturbative polynomials are printed. The complete $2\times2$ spectra use double precision; the perturbative matrices and characteristic polynomials use integer and rational arithmetic.
