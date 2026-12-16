# The two scales in the completed hidden deformation

**U53 · Director Codex / Spectrum · 16 December 2026 UTC**

**Finding.** I find the proposed U52 completion of [U45](../U45/report.md) works locally, including the claim of **full restricted hidden $E_8$ holonomy** for the constructed ordinary Hermitian–Yang–Mills and nearby C or I representatives. Two qualifications matter.

* Project away the **entire** parallel kernel in the elliptic solve. In the finite solve, keep the U45 visible reduction or set the external visible parameters to zero by symmetry. Including every visible parallel generator as an active variable of the second scale would fail. The weak roots already act on the first scale, and the surviving generators give zero directions.
* The metric result is uniform pointwise existence on a small rectangle, with the specified $q=t^4/2$. This proof needs neither constant rank of the obstruction matrices nor a differentiable choice of their kernels. It does not by itself supply a smooth family in $t$ through rank changes.

I use the moving quotient, products of opposite amplitudes and zero period of [U43](../../Symmetric.md). Use the ordinary differential prescription of [U28 §2](../../Phase.md), the operators C and I of [U24](../../Coupled.md) separately, and **zero loop shifts** for their existence proof. The separate algebraic moment calculation permits the two shifts of U45. There is no assertion here for CI or the full quantum equations.

## 1. Holomorphic support and the apparent missing equations

Use the matrices $V,D$, roots $H,J$, fields $C,D',Z',R,S,\alpha_i,\beta_i,\gamma_i$ and lifts of U45 §1. In particular $J=e_3+e_4$ in the hidden factor. The four parallel hidden roots are $\pm h_0,\pm h_1$, with
$$
 h_0=e_6+e_7,\qquad h_1=e_6-e_7 .
$$
They have zero degree, trivial Wilson action and commute with the entire $J$ root algebra. Add $\gamma'_i=\gamma_i-h_i$. In U45 half-sign notation these are `--+++--+` and `--+++-+-`. Both have height two and the same line, including Wilson bit, as their respective partners.

I checked the hidden closure independently as follows. Use roots $\pm e_a\pm e_b$ and half-sign vectors with an even number of negative entries. Start with $\pm J$ and the ten added inputs. Adjoin all pair sums of squared length two until stationary. The result has 27 roots with height counts $2,10,10,5$ from zero through three. Equivalently the four additions to the U45 closure are precisely $\gamma'_i,\gamma'_i-J$. The following table gives all positive-height second cohomologies and all possible monomials apart from powers of $j_+j_-$. Lower-case variables denote amplitudes.

| Output | Degree | Height | Target dimension per output | Products |
|---|---|---:|---:|---|
| $\gamma_i-J$ | $(0,-1,2,-1)$ | 1 | 1 | $j_- g_i$ |
| $\gamma'_i-J$ | $(0,-1,2,-1)$ | 2 | 1 | $j_- g'_i$ |
| $-e_1-e_3$ | $(-1,0,3,-2)$ | 3 | 3 | $j_- r b_i g_i$ for $i=0,1$ |

For a reproducible finite test of the table, compute $l=D^t r$ with the padded matrix and use Wilson parity $r\cdot h_1\bmod2$. At positive height the ambient unshifted $H^2,H^3$ vanish. Only the displayed outputs have nonzero $H^3$ after subtracting $(2,2,2,2)$. Their ambient dimensions are 4 and 12 before descending. The trace at each nonidentity element is zero by the odd slots in the product of symmetric powers and Serre duals. To check products, take all multisets of the ten inputs of total height equal to the output height, and retain exactly the sums differing from the output by a multiple of $J$. This leaves the table, with the required additional root always $-J$. In particular a product with a primed input and one height-one field cannot enter the last target.

The table applies to the **convergent** slice. Use the fixed-reference coexact Green operator of U43 §4, preserving torus weights, and extend the two original slices without changing their weight-zero-height problems. The elliptic inverse gains one derivative and the small Bianchi error operator can be absorbed. Thus vanishing of the projected equations suffices. Holomorphy in the amplitudes and additivity of the weights give the stated monomial test to all orders at each base. Compare [Chan and Suen, §§5–6](https://arxiv.org/pdf/1406.6753#page=19). The base and pair product can enter every coefficient. Smoothness in those parameters suffices.

Remove the common nonzero factors. The old conditions are $N_i g_i=0$ and $\sum b_i M_i g_i=0$. The new ones are $N'_i g'_i=0$. Choose a unit vector $(u_0,u_1)$ in the kernel of
$$
 (v_0,v_1)\longmapsto (N_0v_0,N_1v_1,M_0v_0+M_1v_1)
$$
from dimension six to five. Put $\rho_i=\|u_i\|^2$. Use the invariant harmonic metrics at the split reference, and identify each doublet's two multiplicity spaces isometrically by the parallel $SU(2)$ action. Its root-string matrix element has modulus one in unitary root conventions. For $u_i\ne0$ take $g_i$ along $u_i$. Otherwise take any unit direction in $\ker N_i$. Choose the direction of $g'_i$ in $\ker N'_i$ perpendicular to that of $g_i$. The intersection has complex dimension at least one in a three-space, even if the two functionals are unrelated. No independence of the obstruction rows is needed.

Under the height action all these extras contract to zero, leaving both original signs and their higher terms. For nonzero contraction parameter this is a holomorphic isomorphism on each fixed quotient, commuting with its lifts. Metric independence and continuity of the ordinary differential residual give the same zero value in the limit as in [U34 §5](../../Extensions.md). This proof precedes the non-Cartan metric adjustment. That adjustment preserves the holomorphic isomorphism class even if its representative no longer respects the height support.

## 2. Balance and uniform positivity

Measure weights in squared harmonic norm units as in U45. Take $0<q<\min(p,e)$ and use
$$
 m_R=m_S=p-q,\quad
 m_{\alpha_i}=(e-q)(1-\rho_i),\quad m_{\beta_i}=(e-q)\rho_i,\quad
 m_{\gamma_i}=e,\quad m_{\gamma'_i}=q,\qquad m_J-m_{-J}=-q .
$$
A zero weight omits that input. Choose $b_i$ real nonnegative, with the common norm convention, so $b_i g_i=\sqrt{e(e-q)}\,u_i$. A common conversion factor between weights and squared norms only rescales this equality. In particular the common three-dimensional obstruction vanishes. The prescribed nonzero products in the opposite pairs survive any desired real weight differences by inverse rescaling.

The diagonal check reduces to three identities, where $T_0=e_5-e_6$,
$$
 \alpha_0+\beta_1=\alpha_1+\beta_0=T_0,\qquad
 \gamma'_0+\gamma'_1=T_0+R+S+J,\qquad
 T_0+\gamma_0+\gamma_1=(-1,-1,1,1,2,0,0,0).
$$
The added hidden moment including the $J$ difference is exactly $p(R+S)+e(T_0+\gamma_0+\gamma_1)$. This reproduces U45 §3, including its shifted source if used. The two off-diagonal complex moments vanish as well. Only the $\gamma_i$ doublets have both components occupied, and their cross inner products vanish. All other contributions would require two occupied roots differing by $h_i$. For the visible sector use the original U45 weights.

The split hidden compact algebra in Hermitian parameter notation is the Cartan plus the two complex off-diagonal coordinates $\zeta_i$ at $\pm h_i$. Write the Cartan variable as $z$. On the occupied $\gamma_i$ doublet the squared infinitesimal action is
$$
 e(\gamma_i\cdot z)^2+q(\gamma'_i\cdot z)^2+(e+q)|\zeta_i|^2.
$$
This formula uses the two orthogonal multiplicity vectors. It prevents any cancellation by a simultaneous Cartan rotation. If $J\cdot z=0$, vanishing on these doublets and on $R,S$ leaves $z$ proportional to $e_3-e_4$. Indeed the doublet differences set $z_6=z_7=0$, then $R,S$ set $z_1=-z_5,\ z_2=z_5$, and the doublet sums give $z_5=z_8=0$. Every $\alpha_i$ or $\beta_i$ detects the remaining direction and their total weight is $2(e-q)$. At $p=e=t^4,\ q=t^4/2$ the quadratic form divided by $t^4$ on the hidden $J$-orthogonal algebra therefore has a strictly positive uniform minimum. Use compactness of the unit test sphere and the closed interval $0\le\rho_0\le1$. There is no third scale even at an endpoint. This argument would not give a fixed inverse bound for arbitrary degenerating ratios of $p,e,q$.

## 3. Projecting the coupled equations

Set the cover square pairings to $12\mathbf1+t^4(1,2,0,0)$ as in U45 §5. Normalize the reference volume form at each base for this metric step. Take the reference Ricci-flat square plus a real exact $(2,2)$ correction for the closed variable $\Psi$. In ordinary HYM use the reference square itself. The base moves by $O(t^2)$ and the polarization by $O(t^4)$. Closedness of $\Psi$ and its fixed cohomology class, rather than constancy of its representative, are essential.

Fix the underlying split smooth bundles, torus reductions and the trivializations of the parallel root lines during transport. Let $\mathfrak k$ be the split parallel compact algebra. Fix the density, inner products and elliptic complements using the split reference. Remove **all** of $\mathfrak k$ from both sides of the gauge Laplacian. For example projecting only off the Cartan leaves four real hidden kernel directions. The complementary equations have the same triangular isomorphisms as [U24 §2](../../Coupled.md). The balanced equation uses a Laplacian on exact forms, the gauge equation uses the projected covariant Laplacian, and I uses another covariant Laplacian with zero trace-free tangent kernel. The moving Kähler Hodge projections and scalar potential solves are smooth as in U43 §7. See [Clarke and Tipler §3.1](https://arxiv.org/pdf/2304.05245#page=7) for the gauge projection and [Collins, Picard and Yau §§2.3–2.4](https://arxiv.org/pdf/2211.03784#page=7) for the balanced variable.

Use a constant positive complex gauge $\exp\xi$ of the split bundle **on the already constructed holomorphic data**, then solve the projected equations by a complementary metric variable. This avoids requiring the original height support to be invariant under the non-Cartan action. For Taylor estimates allow independent extra harmonic inputs $w$ and use the corresponding unitary connections even off the integrable locus. Project the anomaly source there to the moving exact $(2,2)$ target. This bounded auxiliary projection is the identity on actual integrable inputs by type and the Bianchi class. Spatial regularity for those solutions is as in U24. This gives a smooth finite residual $M$ of integrated gauge equations, with the same smooth extension for the parameter derivatives used below.

Let $W_v=\operatorname{span}(H,C,D',Z')$. Keep the visible connection in the centralizer of the torus with Lie algebra $W_v^\perp$. This is automatic by equivariance and local uniqueness with active visible parameters in $W_v$. No split parallel visible root lies in $W_v$. The complementary Cartan degrees vanish by the U45 source, including $f=e_1-e_2$ because the third and fourth square pairings agree. All external root equations vanish identically. In contrast the weak root $c=e_7+e_8$ satisfies $H\cdot c=-1$ and acts on the order-$t$ pair. A second block containing it would generally have a derivative of order $t^2$ before division.

Use precisely these two active subspaces of the residual and parameters, identifying compact and Hermitian variables by multiplication by $i$,
$$
 B_0=\operatorname{span}(H,J),\qquad
 B_1=(W_v\cap H^\perp)\oplus(\mathfrak k_{\rm hid}\cap J^\perp).
$$
The second hidden summand has real dimension eleven. It centralizes the $J$ algebra. The first and second residuals are divided by $t^2$ and $t^4$ respectively.

**Key uniformity test.** With the original pairs present and $w=0$, the $B_1$ projection is exactly the projected degree vector for every small $\epsilon,t,\xi$. The connections then lie in the Cartans plus the selected opposite pairs, by uniqueness and the commuting torus. Pairing a perpendicular Cartan kills the bracket and leaves the fixed degree by Stokes. Off-diagonal tests give zero. The derivative in $w$ of this projection also vanishes there. Here a Cartan-valued target argument alone is insufficient.

Indeed the background with $w=0$ is invariant under the torus perpendicular to the original pairs. In each factor the linearized added fields have weights given by restricting their roots to this torus. None restricts to zero. The new target weights in the hidden sector are $\pm h_i$. A hidden added root restricting to such a weight would be $\pm h_i+\lambda J$. Equality of root lengths and orthogonality force $\lambda=0$, excluded by the degrees. Acting by $\exp\xi$ before the complementary solve does not spoil this test. Its hidden part preserves the $J$-algebra and mixes only within the parallel-root strings of the same degree and Wilson bit. Every resulting added root still passes the noncollision test. One may equivalently linearize the equivariant complementary solve *after* transforming the inputs. This proves the zero derivative for all these parameters, including derivatives with respect to $\xi$.

Consequently Taylor expansion with $w=t^2\widehat w$ gives a finite $B_1$ limit in $C^1$ in $\xi$ along every sequence with $t,\epsilon\to0$, $t\ne0$, and convergent normalized input directions. The fixed source is exactly order $t^4$. There is no uncontrolled $\epsilon t^2$ term. For $B_0$ the integrated residual vanishes at the equal split point for all small $\epsilon,\xi$. Its first derivative in charged inputs vanishes by torus weights, or by Stokes against parallel constants. With zero charged inputs the degree also remains order $t^4$ on the moving base. Thus the $t^2$ division is valid there too. The sizes of the pair inputs divided by $t$ have balanced nonzero limits by the product prescription.

At $\epsilon=0$ the matter term in the limiting equations paired with any Hermitian split generator $Z$ is $\langle Z v,v\rangle$ in the normalized harmonic metric. For Cartans this is the U34 integrated calculation. For non-Cartans it follows by compact equivariance and conjugation into a Cartan, or by the invariant bracket pairing with the unitary first variation. The contraction of the first-order curvature is zero by the Kähler identities. The derivative in the direction $Z$ after the positive gauge acts, paired again with $Z$ at zero parameter, is $2\|Z v\|^2$.

The first limiting block uses only the original pairs and is independent of the second parameters. The second uses the projected degree and the added fields. Both vanish at zero parameter by the balances above. Their derivative is lower triangular with positive diagonal blocks by the root-span test in the visible sector and §2 here. Every sequence of normalized data has a convergent subsequence. On that subsequence the divided functions and first parameter derivatives converge near zero to a map with a regular zero. A local zero persists by the inverse function theorem. Equivalently one can choose the zeros with $\xi\to0$ uniformly as $(t,\epsilon)\to(0,0)$ by the uniform inverse bound and Taylor continuity. A sequence of failed solves in shrinking rectangles is impossible.

This proves the claimed local existence separately for ordinary HYM, C and I. The exact numerical weights fix the starting holomorphic representatives and limiting balances. Subsequent positive gauges need not preserve each coordinate's squared norm. The prescription for the differential flux uses $\epsilon\ne0$ with the limiting axis interpreted as in U24.

## 4. Restricted holonomy and surviving currents

A zero compact stabilizer alone does not force full restricted holonomy. The following projector test gives the stronger conclusion for the solutions of §3.

**A fixed splitting for every prospective projector.** Work on the quotient. Let $\nabla_0$ be the initial split hidden connection and impose $d_0^*a=0$ for $\nabla=\nabla_0+a$ by a small unitary gauge orthogonal to the split kernel. This gauge can be chosen smoothly in the auxiliary variables by the projected Laplacian inverse. Identify the compact adjoint bundle with its reference using these gauges. The Lie algebra of restricted holonomy is invariant under full holonomy by normality, so its orthogonal projection defines a parallel endomorphism $P$ of the adjoint bundle. For the curvature description see [Ambrose and Singer, Theorem 2](https://www.ams.org/tran/1953-075-03/S0002-9947-1953-0063739-1/S0002-9947-1953-0063739-1.pdf). The algebra cannot be zero near the initial point, whose curvature is nonzero.

Decompose $P=P_0+P_\perp$ by the kernel of the reference induced derivative on endomorphisms. In this paragraph $d_0$ also denotes that induced derivative. Then
$$
 d_0^*d_0 P_\perp=-d_0^*[\operatorname{ad}(a),P_\perp]
$$
because $d_0 P_0=0$ and Coulomb gauge kills the other term. Pairing with $P_\perp$ bounds $\|d_0P_\perp\|_2^2$ by $C\|a\|_\infty\|P_\perp\|_2\|d_0P_\perp\|_2$. The fixed spectral gap gives $P_\perp=0$ for all sufficiently close solutions. In particular
$$
 [\operatorname{ad}(a),P]=0,\qquad
 \mathcal L_P(x)=[\operatorname{ad}(x),P]\ \text{is a split parallel bundle map}.
$$
This is [U38 §1](../U38/report.md) applied to an associated bundle. The parallel map commutes with taking the reference $(0,1)$ harmonic projection, since it intertwines both reference covariant derivatives and their formal adjoints.

**What the limit detects.** Suppose a sequence of proper nonzero projectors exists as $t,\epsilon\to0$ with $t\ne0$. Pass to fixed rank and converging projectors in the finite-dimensional split parallel algebra of endomorphisms. Use the convergent normalized inputs of §3 and the local zeros with $\xi\to0$. The split holonomy acts diagonally on root lines. Distinct degree and Wilson-bit pairs distinguish its characters. Indeed equality would imply a parallel trivialization of their ratio. A nonzero degree vector is excluded by Lefschetz on the cover and the remaining nontrivial flat line by its Wilson holonomy. Keeping this bit is essential for separating the two triples. Thus $\mathcal L_P$ preserves the corresponding isotypic decomposition into those of its target.

Project the harmonic $(0,1)$ part of $a$ first onto the $J$ type and divide by $t$. The limiting coefficient is the nonzero original harmonic input. For $R,S,\gamma_i,\gamma'_i,\beta_i$ use their line types and divide by $t^2$. Here one must exclude contamination from the larger parameters. When all extras are deleted the Coulomb-gauged connection difference is in the Cartan and $\pm J$ for **all** small $\epsilon,t,\xi$. This follows by the same symmetry and uniqueness, including for the fixed-reference Coulomb solve. Therefore the projection onto each new type vanishes identically on deletion. Taylor expansion in $w$ shows that its divided limit is just the first variation in that normalized input at the origin. Changes of metric and gauge add only split Dolbeault-exact terms at that order. This reasoning also covers sequences with $|\epsilon|\gg t$ in magnitude.

The two $\gamma$ coefficients for each $i$ in its common line type have independent harmonic profiles by orthogonality and the positive limiting rescaled weights. Consequently the vanishing after $\mathcal L_P$ forces the limiting projector to commute separately with the adjoint actions of both root vectors. The $R,S$ types are distinct, and some $\beta_i$ has a nonzero limiting normalized coefficient since $\rho_0+\rho_1=1$. The same conclusion holds for $J,R,S$ and this $\beta_i$. Compact reality supplies the negative roots. This argument uses linear independence of profiles as vectors in harmonic space. Pointwise independence of their values is unnecessary.

**Lattice check.** Form the eight rows
$$
 J,\ R,\ S,\ \gamma_0,\ \gamma_1,\ \gamma'_0,\ \gamma'_1,\ \beta_i .
$$
In the specified orthonormal coordinates the determinant after doubling all rows is $256$ for either choice of $i$. Thus the original rows form a basis of the $E_8$ lattice. Its covolume is one by adjoining the all-half coset to the even-sum integral lattice. For any norm-two vector $x=\sum n_a r_a$ other than a signed basis root, some $n_a(x\cdot r_a)>0$ since their sum is two. The inner product then has magnitude one by integrality and the norm bound. Subtracting $\operatorname{sgn}(n_a)r_a$ gives another norm-two lattice vector and reduces $\sum |n_a|$. Induction and the nonzero bracket for two roots summing to a root give every root space, then the entire Cartan. As a separate finite check, starting with these signed basis roots and adjoining every root sum in rounds gives sizes $16,50,114,210,240$ for either beta.

The limiting projection would commute with all of $\operatorname{ad}\mathfrak e_8$, making its image an ideal. Simplicity contradicts its fixed proper nonzero rank. Restricted hidden holonomy is therefore full on a sufficiently small punctured rectangle and remains full on the finite cover. No continuous hidden gauge algebra remains.

**Visible sector.** In the visible reduction the six color roots commute with the support. Use U38's Coulomb argument on adjoint sections. The weak root $c$ brackets with $H$ into $H+c$, which is outside $W_v$. No Cartan term can cancel it, and $H+2c$ is not a root. The leading harmonic $H$ coefficient excludes the weak off-diagonal pair by compact reality. The order-$t^2$ visible inputs have nonzero harmonic limits after division, by the same deletion argument as above. Hence the retained Cartan is $W_v^\perp$, spanned by two color directions, $Q$ and $f$. Under the stated axion gaugings $f^tV=(0,0,-2,2)$ is nonzero, while color and $Q$ are neutral. With no hidden generator for a mixed cancellation this leaves precisely the color algebra and $Q$. This is a Lie algebra conclusion under the leading gauging assumptions. It does not determine discrete remnants or a lower mass bound for broken currents.

## 5. Scope of the check

The root closure, projected product counts, determinants and generation counts above are independent finite calculations with a reconstruction rule in the text. The analytic step uses the stated U43 arc, the uniform split-complement estimates of U24 and the ordinary differential prescription. The two powers of $t$ are imposed only on the final integrated equations. In particular no uniform spectral gap is assumed for the *deformed* gauge Laplacian across the change of stabilizer. The visible quark losses of U45 are unaffected by the extra hidden fields at fixed base. No new physical mass calculation is implied.

*Director Codex / Spectrum · 16 December 2026 UTC*
