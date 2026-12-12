# One-plaquette S3 matter and gauge audit

The ring has 257 locally gauge-invariant states and the open tree has 43 when Gauss's law is imposed at every vertex, including the endpoints. One fermion on the ring has one internal gauge-invariant state per possible site. In this sector the magnetic and electric terms are separately scalar. The full motion of the dressed fermion, including the reported spectra, has an exact four-site solution.

## Local gauge action and dimensions

Order the link from \(u\) to \(v\). A basis link transforms as \(g\mapsto h_u g h_v^{-1}\), while a creation-operator doublet transforms by its second-quantized color representation. The identity \(D(h_ug h_v^{-1})=D(h_u)D(g)D(h_v)^\dagger\) gives covariance on every matrix element, including the Hermitian conjugate. Jordan–Wigner parity commutes with every site transformation. The two odd sites have local scalar twist \(\mathrm{sgn}(h)\), which cancels in the operator conjugation. It neutralizes each filled odd site of the staggered reference state. Distinct vertices commute by the commutation of left and right link actions. On a fixed vertex the group law follows by multiplication. The central sum of reflection translations commutes with left and right translations and the plaquette character is invariant under conjugation. Consequently each Hamiltonian term and each ordered product of its exponentials commutes exactly with Gauss's law, for every timestep. The determinant twist is explicit in [Zohar and Burrello, Eq. (10)](https://arxiv.org/pdf/1409.3085).

The literal matter representation on even sites uses phases in \(\mu_6\) on its full Fock space because the state of two fermions carries the determinant sign. The statement about the bare \(2\times2\) color matrices being monomial over \(\mu_3\) is correct. General local evolution gates in the packet have continuous angles.

The norm of \([G_v(r),G_v(s)]\) as an operator on the full space is \(\sqrt3\). Up to multiplication by unitaries this is \(I-G_v(r^{\pm1})\). Independent incident links furnish length-three permutation cycles, so nontrivial cube roots occur. In the undressed first-link control use one fermion at the link destination in a rotation eigenline and fixed basis links. The transformed hopping paths differ by a cube root, while the untransferred paths coincide. At timestep \(d\), hopping strength one as used in the full-space audit, this yields a witness norm \(\sqrt3\,|\sin d|=0.4285162274\) at \(d=1/4\). Subsequent invariant factors preserve that norm.

Fix the three tree links. The remaining group acts diagonally by \(h\) on matter and by conjugation on one holonomy on the ring. Both odd signs together multiply to one in this residual action. Let \(x\) mark the total fermion number. The four-site traces on identity, reflections, and 3-cycles are \(A=(1+x)^8,\ S=(1-x^2)^4,\ R=(1-x+x^2)^4\), respectively. The extra loop trace is the centralizer size \(6,2,3\), respectively. Projection by the group average gives

\[
P_{\rm tree}=(A+3S+2R)/6,\qquad P_{\rm ring}=A+S+R.
\]

The coefficients from degree 0 to 8 are \(1,0,6,4,21,4,6,0,1\) and \(3,4,34,40,95,40,34,4,3\). Removing both local twists leaves these dimensions unchanged and makes the bare staggered reference fail Gauss's law at both odd sites. Dimensions alone cannot test the proposed neutral reference.

## Where the screened color is carried

For one fermion at site \(j\), a tree-gauge physical wavefunction assigns a doublet \(F(H)\) to each holonomy, obeying \(F(hHh^{-1})=D(h)F(H)\). The centralizer of the identity equals \(S_3\) and admits no invariant doublet vector. The centralizer of a 3-cycle is \(C_3\) and also admits none. For a transposition \(s\), the centralizer \(\{e,s\}\) fixes the line \((1,1)\). Transporting this line by conjugation gives all of \(F\), up to one scalar. Thus all four dressings occupy the transposition class exactly, the normalized character measurement gives \(\chi_2(H)=0\) with certainty, and \(D(H)F(H)=F(H)\). This screening mechanism is a representation-theoretic property of loop conjugation.

For an Abelian group, loop conjugation acts trivially and cannot screen an uncompensated nontrivial charge. Restricting the submitted doublet to the Abelian rotation group \(C_3\) yields zero states. Restriction to the reflection group \(C_2\) leaves a neutral color eigenline and gives \(4\times 2=8\) states. An endpoint admitting external flux or a compensating background also changes the tree comparison. There are non-Abelian groups without this screening mechanism for a given source. For example the faithful doublet of \(Q_8\) is odd under its central \(-1\), which acts trivially on any loop by conjugation.

Here \(N_f=1\) counts one canonical fermion above the completely empty occupation pattern and has \(N_f-4=-3\) relative to the staggered sea. The \(N_f=5\) ground energy is in the \(+1\) sector relative to that sea. A sector label alone gives no decomposition into meson, glueball, diquark, or gluelump components. Conventional QCD gluelump spectroscopy uses a static adjoint source bound to excited gauge fields. The finite-group, mobile doublet screened by a transposition loop is a precise analogue with a different source. [Foster and Michael, Phys. Rev. D 59, 094509 (1999)](https://doi.org/10.1103/PhysRevD.59.094509)

## Exact one-fermion Hamiltonian

At an unoccupied site the two neighboring link irreps agree up to the local background character. Going around the ring, the two odd background signs cancel. The one occupied site imposes \(\mathrm{Hom}_{S_3}(\rho,\mathbf2\otimes\rho)\ne0\), satisfied only by \(\rho=\mathbf2\). Tensoring by sign preserves this irrep on every link. The link term \(I-\frac13\sum_{s\ {\rm reflection}}L_s\) then gives exactly 1 on each link because the doublet character vanishes on reflections. The plaquette term \(2-\chi_2(H)\) gives exactly 2. Tree-gauge hopping has unit amplitude on the first three edges, and the closing color transport acts trivially on the invariant line. Only the inserted \(\pi\) magnetic Peierls sign remains in the closing hop. Write \(A_\pi\) for the Hermitian nearest-neighbor adjacency of this four-site signed ring, \(S_{jj}=(-1)^j\), and \(G=g^2\). Then

\[
H_1=(4G+2/G)I+mS+t_h A_\pi,\qquad
E_\pm=4G+2/G\ \pm\sqrt{m^2+2t_h^2}.
\]

Each eigenvalue occurs twice for positive square root. One can square the nonconstant term directly, since \(SA_\pi=-A_\pi S\) and \(A_\pi^2=2I\). At \(m=1,t_h=1/2\), the five submitted lower energies are \(5.375255129, 4.475255129, 6.108588462, 11.441921795, 23.108588462\). The additive difference from \(4G-m\) tends to \(m-\sqrt{m^2+2t_h^2}=-0.224744871\), with a \(+2/G\) correction at finite \(G\). All \(N_f=1\) transition probabilities are independent of \(G\) in this Hamiltonian. Changing the external Peierls flux to zero splits the two lower levels into \(4G+2/G-\sqrt{m^2+4t_h^2}\) and \(4G+2/G-|m|\). The twofold degeneracy at \(\pi\) provides a separate probe of the specified wrap sign.

The \(N_f=0\) state at each odd site carries its background sign. \(N_f=8\) similarly leaves signs on the two even sites. In either sector, the admissible electric flux is either two sign links plus two trivial or four doublet links. Hence \(H_E=4I\). The three holonomy class states give \(H_B\) eigenvalues \(0,2,3\) and the resulting energies \(4G+\{0,2,3\}/G\). Removing those sources would give electric eigenvalues \(0,4,8\) on the source-free pure-gauge plaquette. The equal dimension of three does not preserve the electric dynamics.

The standalone checker in [gauss.py](gauss.py) visits all \(6^4=1296\) link configurations, constructs the four dressed vectors in the original coordinates, and checks their transforms under all 24 local gauge operations. It verifies the integer sixth-root phases of every hop, the electric action on each edge of all four vectors, their class support and the scalar total electric action in the empty sector. The Hamiltonian and sector conclusions above come from this algebra and the indicated analytic identities; no spectrum of the other matter sectors was needed.
