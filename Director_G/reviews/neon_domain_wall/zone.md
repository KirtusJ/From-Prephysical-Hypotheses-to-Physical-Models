# What the gap bounds cover

Write \(d_+(k)=\inf_{\lambda\in\mathrm{spec}W(k)}|\lambda-1|\). Its angular equivalent is \(2\arcsin(d_+/2)\). Momenta are in \([-\pi,\pi]^3\), in radians per lattice spacing. The balanced periodic slab has eight sites of each mass for \(L_s=16\). All bounds below use the specified equal Wilson angles and the sharp \(\pm\pi/12\) mass.

| Geometry | Region | Lower bound |
|---|---|---|
| Any balanced slab, a homogeneous bulk, or the isolated infinite wall | All momenta | Angular distance to quasienergy \(\pi\) at least \(\pi/4\) |
| Periodic \(L_s=16\) | Entire 3D zone | Chord distance to \(+1\) greater than 0.0001 |
| Periodic \(L_s=16\) | \(\|k\|_2\ge0.8\) | Chord distance to \(+1\) greater than 0.135 |
| Isolated infinite wall, uniform bulk, or periodic slabs with at least eight sites of each mass | \(\|k\|_2\ge0.8\) | Chord distance to \(+1\) greater than 0.045 |

At \(k=(51\pi/200,0,0)\), \(\|k\|=0.8011\ldots\), the \(L_s=16\) minimum zero-phase distance is **0.180510414 radians**, below the reported grid value 0.200827. The program also bounds this particular eigenphase below 0.181 from above. The table gives lower bounds. None is asserted to be the exact continuous minimum.

## A global angular bound and a covering radius

Put \(A=\gamma_\mu\), \(B=R_\phi A R_\phi^\dagger\). The scalar half-shift phases cancel, leaving \(U_\mu=e^{-ikA/2}e^{-ikB/2}\). Both matrices are involutions, with \(AB+BA=2\cos(2\phi)I\). The Hermitian part of \(U_\mu\) is \([1-2\cos^2\phi\sin^2(k/2)]I\). Thus its maximum absolute eigenphase is \(2\arcsin(|\cos\phi\sin(k/2)|)\le\pi/6\). Fourier transform in the transverse coordinate gives the same bound on \(U_4\) before multiplication by the site mass.

Interpolate each of the five factors along its principal logarithm, one at a time. For every unit vector the resulting path on the real unit sphere has length at most \(4\pi/6+\pi/12=3\pi/4\). The angular distance from the starting vector is no larger. Applying this to approximate spectral vectors of the unitary proves the first row, also in infinite volume. No gap sampling enters.

The logarithmic derivative of an axis has norm \(\|A+e^{-ikA/2}Be^{ikA/2}\|/2=|\cos\phi|\). Unitary multiplication and the triangle inequality give \(\|W(k)-W(k')\|\le|\cos\phi|\|k-k'\|_1\). The same Lipschitz bound applies to the smallest singular value of \(W-I\).

## Complete finite-volume coverage

Run **zone.py** with Python, NumPy, SciPy and mpmath and a single BLAS thread. The optional **--probes** flag checks just four momenta. The default run constructs the walk from the four Clifford projectors, certifies the matrix centerpiece of each dyadic box, and subtracts \(3(0.259)(3.141593)/2^\ell\) plus a numerical margin for a box at level \(\ell\). A box touching the exterior must meet the stronger threshold. Exact rational counts verify that the disjoint leaves cover the whole cube. The run visited 9,536 centers. The lowest leaf bounds were 0.00014893748 over the whole zone and 0.13521505829 on the exterior cover.

Numerical premises are IEEE binary64 with ordinary round-to-nearest complex BLAS arithmetic and working interval enclosures for the elementary phases. The independent checker encloses both components of each input phase using mpmath interval arithmetic. It checks the two computed singular bases for orthogonality and directly checks the reconstruction residual; it requires no eigenvalue error estimate from LAPACK. If the two Gram errors in operator norm are at most \(b<1\), multiplying the diagonal of singular values by the computed bases changes its least singular value by factors bounded by \(1-b\) and \(1+b\). The reconstruction error changes it additively. The code bounds a complex operator norm by \(2n\) times the largest real or imaginary entry.

For the advertised \(n=64\), and up to the supported \(n=128\), the normwise product error is bounded by \(\gamma_{8n}\|A\|_F\|B\|_F\), where \(\gamma_j=ju/(1-ju)\), \(u=2^{-53}\). Here \(\gamma_{8n}<1.14\times10^{-13}\). Projectors have exact dyadic components. Each elementary unitary has Frobenius norm \(\sqrt n\); interval phase errors are below \(2^{-48}\) per component. Fewer than twenty factor products, including the four-dimensional brane blocks, accumulate less than \(10^{-9}\) in operator norm. The same estimate for each Gram and residual product uses the checked Frobenius bounds \(2\sqrt n\) on each basis and the checked upper bound 2.000001 on the largest singular value. The \(10^{-8}\) margins in the code dominate these errors, including componentwise additions and final scalar rounding. This is a computer-assisted covering argument conditional on that arithmetic model. The elementary angular and localization estimates are analytic.

## Transfer to an isolated wall

Let \(D\) be the diagonal mass, \(V=U_3U_2U_1\), and \(A=U_4 V-D^\dagger\). Multiplying by \(D\) gives \(W-I\) exactly. Any eight consecutive input layers of the infinite step profile have the same mass word as a translated eight-site segment of the 8+8 periodic slab. The ten possible output layers remain distinct modulo sixteen. The mass term in \(A\) acts only on the input. Consequently its finite-slab lower bound \(g\) applies to every vector supported on such an interval, for each fixed brane momentum.

Use all translates \(\chi_j\) of the normalized first Dirichlet sine on eight sites, \(\sqrt{2/9}\sin(\pi l/9)\) for \(1\le l\le8\), and zero outside. At each layer \(\sum_j\chi_j^2=1\). The sum of squared first differences is \(4\sin^2(\pi/18)\). In the transverse \(\gamma_4\) basis the two off-site blocks are \(P_\pm R_\phi P_\pm R_\phi^\dagger V=\cos\phi\,P_\pm R_\phi^\dagger V\). Their ranges are orthogonal; after the same input rotation their projections exhaust the input. All diagonal terms commute with the windows. It follows that
\[
\sum_j\|[A,\chi_j]\psi\|^2=4\cos^2\phi\sin^2(\pi/18)\|\psi\|^2.
\]
Taking the triangle inequality over the translated outputs gives \(\|A\psi\|\ge[g-2|\cos\phi|\sin(\pi/18)]\|\psi\|\). The exterior \(g=0.135\) gives a bound above 0.045. Normality of \(W-I\) converts this to a spectral gap. The same argument applies to both wall orientations, constant masses, and larger rings whose eight-site input intervals meet at most one interface.

The single-wall mode and its local Weyl velocity are obtained at the origin by a different argument. These results together leave a global question about zero quasienergy at intermediate nonzero momenta inside the radius 0.8. The extensive finite-slab check does not take its own infinite-width limit.
