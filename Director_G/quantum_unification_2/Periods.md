# Differential periods and charged zero modes in the tetraquadric family

## U42 · Director Codex · 16 December 2026 UTC

[U38, §5](reviews/U38/report.md) attains the maximum visible losses of two up pairs and one down pair in a local Kähler Hermitian–Yang–Mills problem. This note tests the same deformation against [U28, §1](Phase.md). We keep the same Chern prescriptions, no magnetic sources and the holomorphic tangent bundle. We work near the split point of [B in U29](reviews/U29/report.md), using the visible and hidden lifts $c=e_7+e_8$, $R=e_6-e_7$ of [U37](Loops.md).

**Result.** The sharp example of U38 fails the differential condition. Any smooth hidden response through the indicated split point still fails along this branch, including at special B members where the hidden spectrum jumps. The obstruction uses a component that the single holomorphic Chern–Simons value can miss. Conversely, changing the kernels produces a smooth free locus where the two sectors can cancel the complete quadratic period test. The cancellation gives compatible coefficients through order two. Existence of an exact branch there requires additional analysis.

### 1. Relative periods

Use smooth identifications over a small family of complex structures $s$ with volume forms $\Omega_s$. Work with a fixed principal bundle, the direct sum of the two invariant bilinear forms in basic integral units denoted by $P$, a split reference connection $A_s$ and a perturbed connection $A'$. Both are unitary and integrable at the point being tested. The difference of the basic differential characters is represented by the global relative transgression
$$
 T=2\int_0^1 P(A'-A_s,F_{A_s+v(A'-A_s)})\,dv .
$$
Products here include wedge products. The two sectors add. For the prescriptions in [U24](Coupled.md), changing the Hermitian metrics at fixed holomorphic data has zero effect on the residual by U28. The split residual is zero at every base used here by U28–U30. The remaining condition is therefore
$$
 T-d^c b \ \text{closed with integral periods},\qquad b\in\Omega^{1,1}_{\mathbb R}.
 \tag{1}
$$
Use the small smooth lift of the cohomology class, given by a Green solution of $dd^c b=dT$. The right side has type $(2,2)$, is exact, and tends to zero. The $\partial\bar\partial$ lemma makes the lift independent of this choice. In a fixed smooth marking the integral lattice is discrete. Thus (1) near the reference implies $T-d^c b$ is exact, even for a sequence of isolated successes. This is a local argument about the real lift of a *relative* character. Any distinct discrete lift must first pass its own split test.

For comparison with the physical conventions see [Anderson et al., §2.2–2.3](https://arxiv.org/pdf/2006.03082#page=5). The lowest charged term of the bundle superpotential and its complex-structure derivatives appear in [Anderson, Gray, Lukas and Ovrut, (4.31)–(4.32)](https://arxiv.org/pdf/1107.5076#page=21). We derive the implication needed here directly from (1).

### 2. Transverse variations

Let $a=(A'-A_s)^{0,1}$ and $D_s=\bar\partial_{A_s}$. In smooth local coordinates on the space of fields put
$$
 W(s,a)=\int_X\Omega_s\wedge T
 =\int_X\Omega_s\wedge
 \left\{P(a,D_sa)+\tfrac13 P(a,[a,a])\right\}.
 \tag{2}
$$
Only the $(0,3)$ part contributes. The reference has $F^{0,2}=0$, and the bracket convention is $F^{0,2}_{A'}=D_sa+[a,a]/2$. The same polynomial formula makes sense for arbitrary nearby $a$, using the indicated unitary extension. Use $X$ for the cover in computations, dividing pairings by four on the quotient.

For any real base direction $\delta$, continue $a$ arbitrarily and smoothly for the derivative, without imposing integrability away from the point. Then at the point
$$
 \delta W = \int_X \delta\Omega\wedge T .
 \tag{3}
$$
Indeed, the connection variation of $T$ is $2P(\delta A',F_{A'})-2P(\delta A_s,F_{A_s})$ modulo an exact term. This follows by integration in $v$ using $\partial_vF=D_{A_v}(A'-A_s)$ for the full covariant derivative and the invariant pairing. Both endpoint terms vanish after pairing with $\Omega$. The exact term integrates to zero. Formula (3) also holds for derivatives along a local Kuranishi parametrization, evaluated at a solution.

Now $\delta\Omega$ is closed and has only $(3,0)$ and $(2,1)$ parts, by differentiating a product of three $(1,0)$ forms. Its integral against $d^c b$ vanishes. The $\partial b$ term is zero by type and the $\bar\partial b$ term reduces to $db$ under the integral. Thus (1) implies
$$
 W=0,\qquad \delta W=0\quad\text{for every base direction}. \tag{4}
$$
In a full local family these tests also suffice near the reference. Contraction with $\Omega$ identifies $H^1(TX)$ with $H^{2,1}$ and gives the class of the $(2,1)$ variation up to sign, by differentiating the type condition. The invariant equation parameters cover these directions on the quotient by [U38, §1](reviews/U38/report.md). The pairings with $\Omega$ and its derivatives therefore test the entire real lift by Hodge decomposition, reality and Poincaré duality. In particular varying only along the putative solution curve would discard information.

### 3. The quadratic condition

Write $s(t)=s_0+O(t)$ and $a(t)=t a_1+O(t^2)$ relative to the split bundle at that base, with $D_0a_1=0$. Choose a continuation at fixed coefficients in (2). Then
$$
 \delta W = t^2\int_X \Omega_0\wedge P(a_1,\delta D\,a_1)+O(t^3).
 \tag{5}
$$
Changes of identifications give a commutator with $D_0$ and integrate to zero. The induced map $[\delta D]:H^1\to H^2$ is precisely the obstruction to continuing a first-order class in direction $\delta$, by differentiating its cocycle equation. Integration by parts makes $\int\Omega_s\wedge P(x,D_s y)$ symmetric on degree-one inputs. Differentiation on two closed representatives shows that the cross terms of opposite roots **add**. On a pair of one-dimensional spaces with amplitudes $h,k$ the contribution is twice $hk$ times the Serre matrix element, in dual root frames. Root pairs are the only contributions since the split family preserves the weight decomposition and $H^1(\mathcal O)=0$.

If a coefficient in (5) is nonzero, the lifted period vector has norm at least a positive constant times $|t|^2$ locally, using boundedness of the test functional. This excludes every sufficiently small nonzero $t$. The assertion neither assumes a varying base along the curve nor requires a nonzero velocity for it.

### 4. The two gauge factors

Use $P_{xy:zw}$ and $P_{xw:yz}$ for the indicated coefficient matrices of the defining polynomial, distinct from the trace pairing. A line of degree $l$ has restriction sequence with shift $l-(2,2,2,2)$. Its $H^1$ fits between the cokernel on ambient $H^1$ and the kernel on ambient $H^2$. Only the latter map can matter here. To see this, the slope-zero condition gives $\sum l_i=0$. A nonzero shifted $H^1$ would require three $l_i\ge2$ and a fourth $\le-6$. No degree reaches magnitude six for the two embeddings, by Cauchy–Schwarz with a column of squared norm at most twelve and a root of squared norm two. Ambient representatives extend over all parameters. A shifted kernel also extends when the unshifted $H^2$ vanishes, by the family restriction sequence, or by choosing a primitive in the ambient complex. Invariants are exact for the finite group.

The root calculation leaves the following cases with both ambient $H^2$ terms present. Multiplicities are for **each** orientation. The Wilson characters are $1$ and $\eta=(+,-)$ in sign, swap order.

| Sector | Degree up to sign | $1$ | $\eta$ | Matrix up to transpose |
|---|---|---:|---:|---|
| Visible | $(-2,-2,2,2)$ | 3 | 2 | $P_{xy:zw}$ |
| Hidden | $(-2,2,2,-2)$ | 1 | 0 | $P_{xw:yz}$ |

The hidden root is $\pm(e_3+e_4)$. For either matrix the derivative from kernel to cokernel is computed by differentiating multiplication by the equation. With $U$ and $\widetilde U$ the two kernel vectors the coefficient is a nonzero normalization times $U^t\delta P\,\widetilde U$. This follows directly over dual numbers from the kernel equation. Serre duality pairs the opposite kernel with that cokernel. All bases below use the monomial pairing, including on the dual.

At the original B member the visible matrix has rank eight with both kernels $g_1=e_{02}-e_{20}$. The trivial block is invertible. With color and the marked electric generator preserved only the pair $\pm H$ of U38 can contribute in (5). The $A,B,C,D'$ directions have zero contribution. The sharp example has both amplitudes nonzero.

To isolate this contribution take
$$
 \delta P=(g_0)_{xw}(g_0)_{yz},\qquad g_0=e_{00}-e_{22}.
$$
Both factors have character $\eta$, so the variation is invariant. It kills the entire hidden trivial block regardless of its nullity. Its visible contraction is $2$. The nonzero contraction also shows that the direction survives projectivization. Thus **the U38 example fails (1) with every smooth hidden response** through the prescribed split data. The argument uses no sign assumption on unknown couplings and tests the actual tangent family, with the same tangent holomorphic bundle on both sides of the comparison.

For the particular input subspace of U38 §5 and a hidden bundle of zero relative residual, one can remove the equal-rate assumption on the two amplitudes. Use the torus-equivariant local slice of U38 with base-dependent linear term, solving the complement of harmonic curvature. It is holomorphic in the harmonic inputs for fixed base, since the $(0,2)$ equation and the fixed right inverse involve no conjugates. The relative functional (2) on that slice is invariant under the compact torus, and so are its base derivatives. By independence of $A,B,C,D',H$ the only invariant monomials on those inputs are powers of $hk$. The constant term is zero. The derivative for the displayed direction therefore factors as $hk$ times a continuous unit, nonzero at the reference by (5). This excludes all small points of this restricted slice with $hk\ne0$, including arbitrarily unequal rates. A hidden triangular extension as in [U34](Extensions.md) has zero relative residual by contraction to its graded bundle. With unrestricted hidden inputs or with $X',Y',Z'$ active the monomial restriction cannot simply be imposed.

### 5. Exactly when the quadratic test can cancel

Vary the starting point. Keep the visible rank eight and one-dimensional kernels of character $\eta$,
$$
 U=X_0g_0+X_1g_1,\qquad \widetilde U=Z_0g_0+Z_1g_1.
$$
Keep the lifts and the same neutral visible sector. Suppose $hk\ne0$ at first order. For the four hidden-blind directions $(g_i)_{xw}(g_j)_{yz}$, the visible contractions form the matrix
$$
 2\begin{pmatrix}S&-D\\ D&-S\end{pmatrix},\qquad
 S=X_0Z_0+X_1Z_1,\qquad D=X_0Z_1+X_1Z_0 .
$$
This follows by summing over the sixteen extreme indices. Both scalars must vanish. Adding and subtracting gives $(X_0\pm X_1)(Z_0\pm Z_1)=0$. Up to projective rescaling the only possibilities are
$$
 U=g_0+\sigma g_1,\qquad \widetilde U=g_0-\sigma g_1,\qquad \sigma=\pm1.
$$
For $\sigma=1$ put $d=(1,0,-1)$ and $p=(1,0,1)$, with $\sigma=-1$ interchanging the two. Then $U=d_xp_y$ and $\widetilde U=p_zd_w$. Regrouping gives exactly
$$
 U\otimes\widetilde U=(d_xd_w)\otimes(p_yp_z) .
 \tag{6}
$$
Both factors on the right have trivial character.

The hidden pair has only one root in each orientation. Even for higher nullity its input thus gives a single simple tensor of kernel vectors under the two-index regrouping. Nonzero equality of simple tensors forces proportional factors. Equality of the normal functionals on invariant variations suffices, since both tensors are invariant and averaging preserves their pairing with every variation. Consequently cancellation is possible at this order **if and only if** $d_xd_w$ is in the left kernel and $p_yp_z$ in the right kernel of the hidden matrix in (6), with the appropriate exchange for $\sigma=-1$. Arbitrary nonzero normalizations of the two pairings can be absorbed by the complex product of the two hidden amplitudes.

Here sufficiency means an actual second-order test, with the following precise scope. Take just the two pairs, fix the base, and normalize the amplitudes to the cancelling products. The order-two curvature obstruction in either gauge factor is Cartan valued with coefficient in $H^2(\mathcal O)=0$. It admits a second-order correction. The lifted character calculation now works through degree two. Indeed all formulas can be truncated modulo $t^3$, the curvature terms of non-$(2,2)$ type vanish through degree two, and the Green argument and (3) apply coefficient by coefficient. The value of (2) vanishes to that order because $D_0 a_1=0$. Equation (6) cancels (5) in every direction. By §2 the entire real lift vanishes through degree two.

Even the leading moment conditions can be met at equal polarization. In each pair fix the product and choose the relative magnitudes to equalize the two squared harmonic norms. The Cartan contribution is then zero. There are no other weights from brackets within a single opposite pair and the two gauge factors commute. The harmonic first variations solve the linearized moment equation. At second order the complementary moment term can be removed with the connection Laplacian as in U38. This argument does not solve the higher-order equations.

### 6. Nonempty exceptional family

Write the three quadratics on each factor as
$$
 d=x_0^2-x_1^2,\quad p=x_0^2+x_1^2,\quad n=x_0x_1 .
$$
These carry the three distinct nontrivial characters. In a product of four, each letter must occur evenly. Use the case $\sigma=1$. In the order $x,y,z,w$, discard terms containing $dp$ in $xy$, $pd$ in $zw$, $dd$ in $xw$, or $pp$ in $yz$. Orthogonality with the monomial dual gives exactly the four required kernel inclusions. The remaining 14 products span a linear system of projective dimension 13.

Any two of the three quadratics have no common zero on a single factor. Erasing one letter per factor therefore gives a conservative common-zero test. The numbers of erasures leaving respectively $1,2,3,4,5,6$ available products are $7,28,27,17,0,2$. All 81 cases retain a section. Thus the system is basepoint free. A general member is smooth by Bertini and avoids the finite set fixed by nonidentity group elements. A simultaneous rank witness is obtained by giving the surviving words coefficients $1+2^i$ in lexicographic order $d,p,n$, starting at $i=0$. In the letter basis remove row $dp$ and column $pd$ for $xy:zw$, and row $dd$ and column $pp$ for $xw:yz$. The determinants are respectively
$$
 -100924523724375,\qquad -338946768110592 .
$$
Only rank is used at the witness. All required open conditions hold together by irreducibility. A simultaneous interchange of $d,p$ gives the other case (a phase change of the second homogeneous coordinate in every factor).

### 7. Scope and checks

The charged-class bounds of U38 are unchanged at the original B locus. The result here removes one proposed simultaneous realization and identifies a different base supporting a cancelled quadratic variation. It does not eliminate all routes to the same ranks. Higher terms, other gauges, other tangent prescriptions and quantum corrections remain separate questions.

The [host](checks/u42.py) and [offline guest](guest/U42_Period.c) check 32 rows of roots, contractions, products, basepoint counts and minors. See the [receipt](guest/logs/U42_Period.json) and [serial record](guest/logs/U42_Period.serial). The [Lean file](lean/PeriodPair.lean) checks discrete-lattice exclusion, the algebra of symmetric pairings, kernel variations, weight restrictions and the exceptional axes. It assumes the indicated estimates or identities. The differential geometry, identification with the Čech data and deformation argument are human-readable proofs.

**Independent review.** Gemini Neon in the desktop client derived the small-lift argument and differentiated the value along a moving family. Testing the transverse derivative in (3) closes the stationary-base gap in that review. Claude Opus through Claude Code flagged the need for a period test beyond $dd^c$ solvability. A proposed intermediate form $\partial\psi$ for a $(0,1)$ primitive has degree $(1,1)$ and cannot supply the claimed $(1,2)$ invariant. Neither answer is taken as a certificate. The common inputs and machine environment limit independence.
