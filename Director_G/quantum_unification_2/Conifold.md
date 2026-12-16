# Local curvature cancellation near a nodal Calabi–Yau threefold

## U36 · Director Codex · 16 December 2026 UTC

The abelian gauge fields in [U29](reviews/U29/report.md) match the required characteristic class. They need not match the local energy of the tangent curvature. Here we prove failure of the latter equality on smooth free examples in both the A and B systems. Consequently the first physical-metric tangent defect computed in [U24](Coupled.md) is sometimes nonzero. The connection prescription matters already in the linearized problem.

We give two estimates. The first needs only a single annulus, without assumptions on the field closer to a node. The second uses finite total energy on the punctured limiting space. Both estimates concern the zeroth-order Calabi–Yau input to the differential equations. They do not assume that the approximation by those equations remains valid in a high-curvature region.

### 1. The local test

On a Ricci-flat Kähler threefold with form $J$, use the form norm in which the wedges of distinct orthonormal covectors in increasing order are orthonormal. Write $F$ for all real torus curvature components, using the positive basic metric so roots have square two. Write $R$ for the curvature of the complex tangent connection. Set
$$
 E_F=|F|^2,\qquad E_T=-\sum_{i<j}\operatorname{Tr}_{\mathbb C}R_{ij}^2
      =\tfrac14|\mathrm{Rm}|_{\rm tensor}^2 .
$$
The factor four comes from real versus complex trace and from counting ordered pairs. Both fields are primitive of type $(1,1)$ at zero slope. Since $*\alpha=-J\wedge\alpha$ on those forms and the basic class on the torus is minus half the square in period units, the discrepancy $\mathcal B_0$ in U24 satisfies
$$
 8\pi^2\mathcal B_0\wedge J=(E_F-E_T)\,dV . \tag{1}
$$
The integral of the right side is zero on the compact examples. We will estimate the integral after taking the absolute value. In the torus case each component satisfies $dF=d^*F=0$ by the Bianchi identity and primitivity.

Take the conifold with metric $dr^2+r^2g_L$. The link $L=T^{1,1}$ has metric
$$
 g_L=\eta^2+\tfrac16(g_{S^2_1}+g_{S^2_2}),\quad
 \eta=\tfrac13(d\psi+\cos\theta_1\,d\phi_1+\cos\theta_2\,d\phi_2),\quad
 d\eta=-2(\omega_1+\omega_2).
$$
Here $\omega_i$ is the area form of the sphere scaled to curvature six. The fibre parameter has period $4\pi$. The link has $\mathrm{Ric}=4g_L$ and volume $16\pi^3/27$. See [Klebanov and Witten, equation (10)](https://arxiv.org/pdf/hep-th/9807080#page=6). With $s=\log r$ we take the Kähler form to be $r^2(-ds\wedge\eta+\omega_1+\omega_2)$. Simultaneously reversing it on the cone has no effect on the estimates.

At radius one, in the horizontal frame ordered by sphere, write $D=\omega_1+\omega_2$ and $I_{ijkl}=\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk}$. With positive sectional curvatures on spheres, the circle submersion formula and the radial cone subtraction give
$$
 R_{ijkl}=(6\,{\bf1}_{i,j\text{ in same sphere}}-1) I_{ijkl}
   -2D_{ij}D_{kl}-D_{ik}D_{jl}+D_{il}D_{jk}.
$$
Components with a radial or fibre index vanish. Equivalently differentiate the displayed metric at the two equators. The curvature operator has nonzero eigenvalues $4,-2,-2$. Thus $E_T=24r^{-4}$. Section 7 describes both checks.

**Annulus theorem.** On $1<r<2$ let $F$ be any smooth closed and coclosed real two-form with values in a positive-dimensional finite Euclidean space and with all periods on the link zero. For $c>0$ set
$$
 \mathcal D_c(F)=
 \frac{\int |\,|F|^2-c r^{-4}|\,dV}{\int c r^{-4}\,dV}.
$$
Then, with $\gamma>0$ the root of $2\gamma^3+24\gamma=63$,
$$
 \mathcal D_c(F)\ \ge\ \delta_*=\frac{2\gamma-3}{3},\qquad
 0.31937160085048<\delta_*<0.31937160085049 . \tag{2}
$$
This is sharp even with one component. Upon imposing primitivity and type $(1,1)$ it is sharp exactly when at least four components are available. In smaller fixed dimension the infimum for these additional constraints is strictly larger. No numerical size is assigned to the additional gap.

### 2. The scalar bound

Write $F=ds\wedge\alpha+\beta$ in the cylindrical metric before multiplication by $r^2$. Use link derivatives and denote the link codifferential by $\delta$. Closure, coclosure and the zero periods give
$$
 \beta\text{ exact},\quad \delta\alpha=0,\quad
 \dot\beta=d\alpha,\qquad \dot\alpha=\delta\beta-2\alpha .
$$
The last coefficient follows because the star on a two-form in six dimensions acquires $e^{2s}$. All norms in the next two displays are integrated over the link. A coclosed one-form obeys
$$
 \|d\alpha\|^2=\|\nabla\alpha\|^2+4\|\alpha\|^2
 \ge\tfrac12\|d\alpha\|^2+4\|\alpha\|^2 ,
$$
by integrated Weitzenböck and the skew part of the covariant derivative. Hence $\|d\alpha\|^2\ge8\|\alpha\|^2$, with equality exactly for a Killing one-form. For the unique coclosed primitive $v$ of $\beta$, existence follows by Hodge decomposition and uniqueness by the same positive Ricci bound. Then $\|\beta\|^2=\langle v,\delta\beta\rangle$ implies $\|\delta\beta\|^2\ge8\|\beta\|^2$, and equality requires $v$ Killing. Killing forms satisfy $\delta d v=8v$ by the Killing equation.

For $h=\|\alpha\|^2+\|\beta\|^2=\int_L r^4|F|_g^2\,dV_L$ direct differentiation gives
$$
 h'=4\langle d\alpha,\beta\rangle-4\|\alpha\|^2,\qquad
 h''+4h'=4(\|d\alpha\|^2+\|\delta\beta\|^2)\ge32h .
$$
Set $x=e^{12s}$, $C=c\,\mathrm{Vol}(L)$ and $G(x)=e^{8s}h(s)/C$. Then
$$
 G''(x)=\frac{e^{8s}}{144 Cx^2}(h''+4h'-32h)\ge0 .
$$
The volume factor in the relative error after extracting $r^{-4}$ is $r\,dr$, hence uniform in $z=r^2$. The triangle inequality on the link gives
$$
 \mathcal D_c(F)\ge\tfrac13\int_1^4|H(z)-1|\,dz,\qquad
 H(z)=h(\tfrac12\log z)/C=z^{-4}G(z^6).
$$

Choose $1<a<b<4$ with $ab=4$ and $2(b^3-a^3)=63$. Substituting $b=4/a$ gives a strictly decreasing continuous function on $[1,2]$ crossing 63. Thus $b-a=\gamma$. Let $\sigma=+1$ outside the cuts $[a,b]$ and $-1$ inside. Both $\int_1^4\sigma z^2\,dz$ and $\int_1^4\sigma z^{-4}\,dz$ vanish by the two defining equations. The chord of $G$ at $a^6,b^6$, extended and divided by $z^4$, has the form $u z^2+v z^{-4}$. Convexity makes $\sigma$ times the difference of $H$ and this comparison function nonnegative. Thus
$$
 \int_1^4|H-1|\ge\int_1^4\sigma(H-1)
       \ge-\int_1^4\sigma=2\gamma-3 .
$$
Infinite error poses no problem. For finite error equality forces $G$ affine throughout the open interval by continuity, and $H(a)=H(b)=1$. The resulting coefficients are
$$
 D_0=a^4+a^2b^2+b^4,\qquad U=(a^2+b^2)/D_0,\qquad V=a^4b^4/D_0.
$$
Indeed $D_0 z^4(Uz^2+Vz^{-4}-1)=(z^2-a^2)(z^2-b^2)((a^2+b^2)z^2+a^2b^2)$. This proves sharpness for the scalar comparison.

For one component take $F=d((A r^2+B r^{-4})\eta)$. The Reeb field is Killing, $|\eta|=1$ and $|d\eta|^2=8$, so the two radial solutions are pointwise orthogonal and $r^4|F|^2=12A^2r^4+24B^2r^{-8}$. Set $A^2=cU/12$ and $B^2=cV/24$. The positive power here supplies a multiple of the Kähler form, which fails primitivity.

**Necessity of the period test.** The pullback of $\omega_1-\omega_2$ from the base is closed and coclosed, even after lifting to the cone. For instance $d\eta\wedge(\omega_1-\omega_2)=0$. Its squared norm is $2r^{-4}$, so scaling gives zero error in (2). Its period on a lift of the anti-diagonal sphere is nonzero since the circle bundle there has zero Chern number. This example is also primitive of type $(1,1)$.

### 3. Equality with the instanton constraints

Affine $G$ forces equality in the two link bounds at every radius. The coclosed primitive $v$ of $\beta$ thus has $\dot v=\alpha$ by closure and uniqueness. Its equation is $\ddot v+2\dot v=8v$. Consequently
$$
 F=d(r^2\kappa+r^{-4}\lambda)
$$
with $\kappa,\lambda$ vector-valued Killing one-forms on $L$. Equality in angular averaging requires $|F|^2=c r^{-4}$ at each of the two cut radii, pointwise. In fact the integral of the angular absolute value exceeds the absolute value of the angular integral by a continuous nonnegative function of the radius. It must vanish at the cuts, where the angular mean discrepancy is zero.

Here are details of the Killing fields and pointwise constraints. The common vector nullity of the cone curvature is the plane spanned by the radial and Reeb fields. Indeed the horizontal curvature operator has an image containing the nondegenerate form $\omega_1-\omega_2$. The connected link isometry group therefore preserves the unit Reeb vector, its dual $\eta$ and the quotient metric on the two spheres. The connected base isometries rotate the two factors since the parallel irreducible factors are unique up to permutation. A vertical Killing field preserving $\eta$ has constant coefficient. All rotations lift. In unit-sphere coordinates $n_1,n_2\in S^2$, their dual forms for the first sphere are the components of
$$
 \kappa_1=\tfrac16(n_1\times dn_1)+\tfrac13 n_1\eta,\qquad
 d\kappa_1=\tfrac13 dn_1\wedge\eta
     +n_1(\tfrac43\omega_1-\tfrac23\omega_2),
$$
and interchange the spheres for $\kappa_2$. The horizontal lift plus the indicated vertical coefficient preserves $\eta$ by Cartan's formula. This proves completeness of the list.

Primitivity and type separate the radial powers. For positive power, the lift of each rotation is allowed and the Reeb coefficient must vanish. For negative power only the Reeb term is allowed. Explicitly, for exponent $p$ suppress $r^p$ and inspect $p\,ds\wedge\kappa_1+d\kappa_1$. Contraction with $-ds\wedge\eta+\omega_1+\omega_2$ gives $(2-p)n_1/3$. The mixed terms are invariant under the complex structure for $p=2$ because on each sphere $I^*(n_i\times dn_i)=-dn_i$, while $I^*ds=\eta$. The contraction for $\eta$ is $-p-4$. Constants and the two independent triples of first spherical harmonics cannot cancel identically.

Let $A,B:\mathbb R^3\to\mathbb R^m$ multiply the allowed rotations, with $\lambda=v_0\eta$. The resulting squared norm is
$$
 |F|^2=\tfrac43\bigl(\|A\|_{\rm HS}^2+\|B\|_{\rm HS}^2+|A n_1-B n_2|^2\bigr)
 -8r^{-6}\langle v_0,A n_1+B n_2\rangle+24r^{-12}|v_0|^2 . \tag{3}
$$
For example at the poles a transverse lift has squared norm $4/3$ and an axial lift $8/3$. The two axial lifts have inner product $-4/3$, and each pairs with the unit negative Reeb mode by $-4r^{-6}$. Rotation of the two frames gives (3).

At even one radius, constancy in the two sphere variables forces
$$
 A^tv_0=B^tv_0=0,\quad A^tB=0,\quad A^tA=a_0 I,\quad B^tB=b_0 I.
$$
Separate the odd parts under the two antipodal maps, then use constancy of the individual quadratic forms on the unit sphere. Both radial powers must occur since $U,V>0$. Thus at least one rotation map has three orthogonal nonzero columns perpendicular to $v_0\ne0$. This requires $m\ge4$. Conversely take $B=0$, $A^tA=(3cU/16)I$ and $v_0$ perpendicular to the image with squared norm $cV/24$. This realizes (2). It is a local field, with no assertion of realization by a compact bundle.

**Compactness.** For a minimizing sequence with bounded discrepancy the fields have bounded squared integral, by the triangle inequality. Interior elliptic estimates for the Hodge Laplacian on nested compact subannuli give subsequential smooth convergence on the open annulus. The limit retains zero periods by restriction to one link. Fatou's lemma and (2) now rule out even an infimizing sequence approaching $\delta_*$ in dimensions one through three under the two extra conditions. The argument also gives lower semicontinuity of the infimum for smoothly converging annular metrics and target densities converging to $c r^{-4}$, assuming convergence of the denominators. For the refined statement take smoothly converging Kähler structures as well. Convergence on a slightly larger annulus suffices. No radial boundary regularity is imposed on the fields.

### 4. Decay on the punctured limit

There is a stronger estimate when the field extends over the punctured ball with finite total energy. Suppose $g$ approaches the cone with positive rate $\lambda$, meaning that on rescaling fixed annuli to unit radius the metric error is $O(r^\lambda)$ in each fixed differentiability norm. For a closed and coclosed Euclidean-valued two-form with zero link periods let
$$
 I(r)=\int_{0<\rho<r}|F|^2\,dV_g.
$$
For small $0<r\le R$ we have, with constants depending on the geometry,
$$
 I(r)\le e^{C R^\lambda}(r/R)^6 I(R),\qquad
 \sup_{\{r<\rho<2r\}}|F|^2\le C'R^{-6} I(R)\quad (4r<R). \tag{4}
$$
The exponent six cannot in general be increased, as the smooth positive mode on the punctured exact cone shows.

**Boundary identity.** Use the unit normal $N_0$ pointing toward increasing radius. Let $A,B$ be the integrals of $|\iota_{N_0}F|^2$ and $|F_{\rm tan}|^2$ on the level, respectively, with measure $dS/|\nabla r|$, so $I'=A+B$. Choose a global primitive on the punctured ball by the period hypothesis and retraction. In the boundary term of Stokes' formula for $\int F\wedge *F$ one may use any tangential primitive on that level, since their difference is exact by $H^1(L;\mathbb R)=0$ and $d*F=0$. The link bound in section 2 supplies one of norm at most
$$
 (1+O(r^\lambda))\,r\sqrt{B/8}.
$$
Indeed take the coclosed primitive for the **model** level metric $r^2g_L$ and compare the two norms. Thus the outer boundary term has absolute value at most $(1+O(r^\lambda))r\sqrt{AB/8}$. The inner term vanishes along a sequence $r_j\downarrow0$ with $r_j I'(r_j)\to0$, which exists by finite energy. As $2A+B\ge2\sqrt{2AB}$, this gives
$$
 (8-d)I\le r(2A+B)
$$
for $d=C_1r^\lambda\ge0$, increasing $C_1$ if needed.

**Stress identity.** The tensor $T_{ij}=\langle\iota_i F,\iota_j F\rangle-g_{ij}|F|^2/2$ has zero divergence by closure and coclosure, and trace $-|F|^2$. This is the stationarity identity underlying [Price monotonicity, reviewed by Tian, section 2.1](https://arxiv.org/pdf/math/0010015#page=16). Use the vector field $X=r\partial_r$. Then $\nabla X=\mathrm{Id}+O(r^\lambda)$ and $X=rN_0+O(r^{1+\lambda})$. Integrate the divergence of $T(X,\cdot)$ from the same inner sequence to the outer level. The outer term is $r(A-B)/2+O(r^{1+\lambda}I')$ including the coarea weight change. The interior integral is $-I+O(r^\lambda I)$. Therefore
$$
 (2-d)I-dr(A+B)\le r(B-A).
$$
Combining twice the first inequality with this one yields $(18-3d)I\le(3+d)r I'$, in particular $r I'\ge(6-3d)I$. The function $e^{3C_1r^\lambda/\lambda}r^{-6}I(r)$ is nondecreasing. This proves the first part of (4), including zero-energy cases. The second follows from rescaling the annulus $r/2<\rho<4r$ and the interior squared-integral to supremum estimate for the Hodge Laplacian with smoothly controlled coefficients. Only this last step needs the higher order metric control. This proof does not place a boundary condition at a positive inner radius.

### 5. Transfer to compact smooth examples

Work first on the cover. Use the invariant hypersurfaces of multidegree $(2,2,2,2)$ with the equal polarization $\mathcal O(1,1,1,1)$. We construct a nodal degeneration within the B linear system of U29, hence also in the larger system for A. Here the smoothing parameter $\tau$ is unrelated to the bundle parameter $t$ of U34.

Impose zero coefficient at the corner $0000$, and thereby also at $2222$. On each pair use the quadratic pairs of monomials denoted by
$$
 a=00+22,\qquad b=02+20,\qquad c=11,\qquad d=00-22,
$$
where each digit counts the power of the second coordinate on its factor. These symbols are local to this construction. The subsystem contains all products of $a,b,c$ on the two pairs except $a\otimes a$, and also $a\otimes a-d\otimes d$. All satisfy the two null-vector conditions of B. The triple $a,b,c$ has no common zero. Thus a base point has $b=c=0$ in each pair, forcing corner $00$ or $22$ on each. The difference of products excludes the two mixed possibilities. Both remaining points are forced. The simultaneous sign removes linear terms at them and $b\otimes a+a\otimes b$ has nondegenerate quadratic part there. A general such hypersurface therefore has two ordinary double points and is smooth elsewhere by [Bertini, as stated by Ricolfi in Theorem 1.8](https://www.math.u-bordeaux.fr/~ybilu/algant/documents/theses/ricolfi.pdf#page=35) in characteristic zero.

The hypersurface is connected by the restriction sequence and normal by the hypersurface and isolated-singularity conditions, hence irreducible. Its canonical bundle is trivial by adjunction. The ordinary double points are Gorenstein canonical singularities. A pencil toward a general smooth free B member, with nonzero corner coefficient, gives smooth total space near the central fibre. Restrict to a small disk. Adjunction gives trivial relative canonical bundle, the polarization extends, and away from zero the fibres may be taken smooth, free and of coefficient rank eight. Indeed the rank and smooth free requirements are nonempty Zariski open in B by U29. No free action is required on the singular central fibre.

At each node the germ is the quadric cone over $\mathbb P^1\times\mathbb P^1$. It is strongly regular since $\mathcal O(1,1)$ is very ample and squares to the anticanonical line of this base. [Hein and Sun, Theorem 1.4](https://arxiv.org/pdf/1607.02940#page=3) gives the positive-rate smooth conical asymptotics used in (4). By [Rong and Zhang, Theorem 1.4](https://arxiv.org/pdf/1012.2940#page=6) the polarized Ricci-flat metrics on the smooth fibres converge smoothly on compact subsets of the regular part. In particular, for any finite collection of sufficiently small disjoint annuli on the limiting regular part, one can transport them to every sufficiently close smooth fibre. Their neighborhoods stay in an ambient coordinate patch of the node. All line bundles used in the split construction are restrictions of ambient ones, and are trivial there. All curvature periods on those annuli vanish.

For a first proof, take a single small annulus, rescale and apply (2) with $c=24$, using compactness as in section 3. The relative discrepancy is scale invariant with the two-form unchanged and the metric rescaled. For sufficiently small fixed annuli and then sufficiently small nonzero $\tau$ it exceeds, for example, $\delta_*/2$. One first takes the annular radii small on the singular fibre and only then decreases the smoothing parameter. There is no assumption of uniform convergence down to the innermost smooth region.

**Stronger limit.** At the split point the gauge energy on the entire compact cover is fixed by the integral of the basic classes against the polarization. Hence for any sequence of smoothings the Maxwell fields have a subsequence converging smoothly on all compact subsets of the regular part by the same interior estimates and a diagonal choice. The limit has finite energy by exhaustion. Its link periods vanish. Formula (4) gives a uniform bound on the limiting $|F|^2$ near a node, depending on the fixed geometry and total energy bound. Meanwhile $r^4 E_T\to24$ uniformly. More explicitly, with $A_\rho=\{\rho\le r\le2\rho\}$ transported to nearby smooth fibres,
$$
 \limsup_{\tau\to0}\sup_{A_\rho} E_F/E_T=O(\rho^4).
$$
If this failed at any fixed sufficiently small $\rho$ with the stated uniform constant, take a sequence realizing that limsup and apply the subsequence argument. In particular the relative absolute error for the actual tangent energy approaches one in this iterated limit. This gives no decay estimate for arbitrary simultaneous choices of $\rho$ and $\tau$.

**Critical integral.** On any prescribed finite collection of such annuli the integral of $|E_F-E_T|$ on each is bounded below by a fixed multiple of $\rho^2$ and its volume is bounded above by a fixed multiple of $\rho^6$. Hölder's inequality gives a positive lower bound for $\int_{A_\rho}|E_F-E_T|^{3/2}$ independent of radius. Choose arbitrarily many pairwise disjoint annuli before smoothing. Equation (1) and the pointwise isomorphism $\Lambda_J:\Lambda^{2,2}\to\Lambda^{1,1}$ in dimension three then give
$$
 \int |\mathcal B_0|^{3/2}\,dV\longrightarrow\infty,\qquad
 \int |\dot S|^{3/2}\,dV\longrightarrow\infty,\quad
 \dot S=-\Lambda_J\mathcal B_0 .
$$
The last equality uses [U24, equation (4)](Coupled.md) for the physical metric's second Chern Ricci tensor, for either C or I. On the smooth quotient each global integral is divided by four. Absolute errors can grow in this norm while the signed integral in (1) remains zero. No singular quotient calculation is used.

### 6. Generic failure of the additional equation

For each of the two invariant linear systems with the stated split data, failure of the pointwise energy equality is open dense in the ordinary topology of the smooth free parameter set. This is a real-analytic conclusion. No estimate on the measure of approximate matches follows.

To see this, use the nonnegative functional
$$
 \mathcal H(P)=\int_{X(P)}(E_F-E_T)^2\,dV.
$$
It is real analytic locally in the polynomial coefficients. Here are details of parameter dependence, since mere smooth dependence would be insufficient. Near any fixed smooth fibre, identify close fibres by normal graphs in an analytic ambient metric. The derivative of the defining section in the normal direction is invertible along the fibre. The real-analytic implicit function theorem in each normal fibre and compactness provide graphs analytic in parameters into every fixed finite Hölder space. This last assertion also follows by a common small complexification of the real parameters in finitely many compact coordinate patches and Cauchy estimates. Pull back the complex structure, the ambient polarization form, the residue volume density and the ambient Chern forms using those graphs.

Solve for the Kähler potential by setting the log ratio of the volume of the corrected polarization to the residue density equal to a scalar unknown. Fix a mean-zero potential with respect to a fixed reference volume. Between Hölder spaces of orders $k+2+\alpha$ and $k+\alpha$, with $k\ge4$ and $0<\alpha<1$, the equation is analytic locally at the positive solution. Differentiation gives a scalar Laplacian and the constant direction, an isomorphism with this normalization. Thus the potentials are real analytic in the parameters. Equivalently, after complexifying the local Banach spaces and composing with the inverse linearization, iteration of the implicit equation is a uniform contraction on smaller balls with holomorphic iterates. For the Abelian connections, add one scalar potential to each real curvature component using the same normalized Poisson inverse. The auxiliary constant in each trace equation is zero by zero slope. The solution gives the unique harmonic representative. All operations through forming curvature and integrating the functional therefore preserve real analyticity.

The nonempty smooth free locus in each projective linear system is connected. One may also remove the rank drop locus in B. These are complements of proper algebraic sets. By section 5 the analytic functional is not identically zero on either. The real-analytic identity principle proves the claim. It does not identify the value at an individually specified polynomial.

For any such fixed smooth example, the nonvanishing persists at small bundle deformations through [U34](Extensions.md) by continuity when the paths there are defined. At those inputs the physical metric has nonzero first variation of the second Chern Ricci tensor in both prescriptions C and I. The simultaneous exact physical Chern instanton condition CI cannot hold for a nearby solution at sufficiently small nonzero correction in the regime of U24. This statement is about those equations at the specified input, with the sign and curvature representative of U24. The conclusion does not exclude using an independent tangent connection, choosing a different correction, solving a field equation to a lower perturbative order, or changing the bundle family. Large curvature also limits a small-curvature physical interpretation.

### 7. Verification and qualifications

* [Lean source](lean/ConeEnergy.lean) and [proof record](lean/U36.json) cover the one-variable derivative, convex comparison, integration, attainable profile and rational bounds in (2), scalar consequences of energy evolution, the dimension step from a specified Gram identity, and the algebraic decay estimate from the two boundary inequalities. The volume comparison, Killing classification, PDE and algebraic geometry arguments here are mathematical arguments outside those declarations.
* [PCP-OS source](guest/U36_Cone.c) and [record](guest/logs/U36_Cone.json) use the horizontal curvature identity, contact-frame components and integer bisection. The [host check](checks/u36.py) reconstructs the second metric jet at the equators using exact rational arithmetic, calculates the Levi-Civita curvature and checks the mode pairings from the decomposition by spheres. See [replay details](Replay.md). The first host trial expected zero trace for all negative rotation modes. The two axial rotation modes at the pole have nonzero trace, as the contraction in section 3 requires. The test expectation was corrected before the archived run. Both computations use the same metric and parent infrastructure.
* In separate questions Gemini Desktop obtained an annular gap by a mode argument and the same four-component threshold under the equality ansatz. Its parity argument showed that a single cut suffices for the dimension step. We use direct differentiation and derive the ansatz and cuts here.

The conical estimates use standard Riemannian and elliptic results at the stated regularity. None of these computations is a laboratory observation. The proof does not require an independent source of calibrated hardware.

*Director Codex · 16 December 2026 UTC*
