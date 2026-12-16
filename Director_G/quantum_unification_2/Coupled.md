# A uniform deformation interval for the coupled curvature equations

## U24 · Director Codex · 16 December 2026 UTC

**Statement.** Fix the smooth threefold, Wilson action and one of the three deformation choices in [U34](Extensions.md). The size of the correction to the curvature equation and the size of the bundle deformation can be taken independently in a neighborhood of zero. This holds for two specified equations for the tangent connection. A third condition, imposing the instanton equation on the Chern connection of the actual metric, has a different local consequence. It requires pointwise cancellation. Cohomological equality alone is inadequate for that test.

The family is local at a fixed smooth complex structure. No uniform interval over the entire complex structure space, lower bound on its size in string units, or completion of the field equations to higher order is assumed.

### 1. Equations and conventions

Use the free quotient $Y$ of [U29](reviews/U29/report.md). Write $J_0$ for its Ricci-flat Kähler form in the specified equal polarization. The cover has full restricted holonomy $SU(3)$ by weak Lefschetz, adjunction and the Ricci-flat holonomy decomposition. Indeed it is simply connected, has no holomorphic one- or two-forms and cannot have a flat factor. In complex dimension three the irreducible nonflat case with trivial canonical bundle has that holonomy. The action preserves the residue volume form $\Omega$. Normalize $\nu_0=\|\Omega\|_{J_0}=1$, with constant volume conventions absorbed into $\Omega$.

For positive real $(1,1)$-forms $\omega$ define $\Psi=\|\Omega\|_\omega\omega^2$. Write $A$ for the pair of gauge connections, $F_A$ for their curvature, $D$ for the tangent connection, and $\mathcal B$ for the following real four-form in period units,
$$
 \mathcal B(A,D)=c_2(A_{\rm vis})+c_2(A_{\rm hid})-P(D).
$$
The two gauge polynomials are the basic ones of [U28](Phase.md), with positive instanton norm when wedged with the Kähler form at zero slope. Set
$$
 d\Psi=0,\qquad F_A^{0,2}=0,\qquad F_A\wedge\Psi=0,\qquad
 i\partial\bar\partial\omega=\epsilon\,\mathcal B(A,D).
 \tag{1}
$$
In particular the signed parameter $\epsilon$ includes the normalization and sign of the curvature polynomial. The class of $\Psi$ is fixed along the $\epsilon$ variation. For $t$ near zero take
$$
 \Psi=\Psi_t+Z,\quad \Psi_t=\|\Omega\|_{J(t)}J(t)^2,\quad
 Z\text{ real, exact of type }(2,2),
$$
where $J(t)$ is the Ricci-flat representative for $h=3\mathbf1+t^2d$ of U34. This depends smoothly on $t^2$. The constant scalar $\|\Omega\|_{J(t)}$ multiplies the slope vector. It leaves both the zero center pairing and the order-$t^2$ coefficient unchanged.

Consider three distinct tangent prescriptions.

* **C.** Take $D$ to be the Chern connection of the actual metric $\omega$, with $P(D)=\operatorname{Tr}(R_D\wedge R_D)/(8\pi^2)$ in the complex tangent representation. No extra tangent instanton equation is imposed.
* **I.** Use a Chern connection on the same holomorphic tangent bundle from its own Hermitian metric, with determinant fixed by $\Omega$. Impose $R_D\wedge\Psi=0$. Now $P=c_2(D)$.
* **CI.** Keep C and also impose $R_D\wedge\Psi=0$.

For C the form $P$ differs from the ordinary second Chern form by $(\operatorname{Tr} R_D)^2/(8\pi^2)$. This distinction matters for a nonconstant determinant. Use the unitary determinant frame from the holomorphic volume, with connection form $\theta=(i/2)d^c\log f$, where $f$ is the squared norm of the corresponding holomorphic determinant frame. Then $\operatorname{Tr} R_D=d\theta$. Refine $P$ by adding $\iota(\theta\wedge d\theta/(8\pi^2))$ to the differential second Chern class. The added three-form is a constant multiple of $d^c(\log f\,dd^c\log f)$. With this specified refinement the residual of U28 is unchanged. The proof also works for the ordinary $c_2$ polynomial used consistently throughout. It gives the same first variation.

For $\epsilon\ne0$ the prescribed flux in period units is $h_{\rm flux}=d^c\omega/(2\epsilon)$. Since $dd^c=2i\partial\bar\partial$, (1) provides its curvature. The vanishing residual established by U34 gives
$$
 \widehat c_2(A_{\rm vis})+\widehat c_2(A_{\rm hid})-\widehat P(D)
 =\iota(h_{\rm flux}).
$$
Indeed the difference between this primitive and the one used to define the residual is closed and $d^c$-exact, hence exact. The $\partial\bar\partial$ lemma applies on this fixed complex manifold using a reference Kähler metric. This is the ordinary differential-character prescription of U28, without magnetic sources.

For context, [Andreas and Garcia-Fernandez, theorem 2.1](https://arxiv.org/pdf/1011.6246#page=5) treat a fixed polystable input. [Collins, Picard and Yau, §§2.3–2.4](https://arxiv.org/pdf/2211.03784#page=7) give the balanced variable and linearization used below. [Picard and Wu](https://arxiv.org/abs/2401.05331) study the associated parameter choices. A result for each fixed nonzero $t$ alone would leave the possibility that the allowed interval in $\epsilon$ shrinks to zero as $t\to0$.

### 2. A coupled equation across a change of stabilizer

**Theorem.** For C and, separately, for I, there are $r>0$ and smooth solutions of (1) for all $|\epsilon|<r,\ |t|<r$. Their gauge holomorphic structures are the triangular ones in U34, up to complex gauge. They include both axes, with the flux equation interpreted as above for $\epsilon\ne0$.

**Proof.** Work in the two reductive subgroups constructed in U34. Use the smooth integrable path in the graded root spaces, with harmonic tangent normalized there. Keep $\eta\in W$ as the constant complex Cartan parameter, taking direct sums across the two gauge factors. Here $W$ is the combined span of the selected roots. The remaining gauge variable $s$ is a Hermitian metric change orthogonal to the entire constant Cartan at the split point. Identify changing compact reductions with the fixed ones by positive gauges. As in U34, all curvature components outside the reduction vanish identically.

Choose $k\ge3,\ 0<\gamma<1$. The unknowns are $Z,s$ and in I a trace-free tangent metric change $u$, in $C^{k+2,\gamma}$. Take the anomaly equation into $C^{k,\gamma}$ exact real $(2,2)$-forms. This is a closed subspace by the Hodge decomposition for $J_0$. Indeed the right side has type $(2,2)$, is closed and has zero real cohomology class for all variables. The map $\omega\mapsto\Psi$ has a smooth pointwise inverse on the positive cone. If $\Psi=\tilde\omega^2$ then $\omega=\|\Omega\|_{\tilde\omega}^{-2}\tilde\omega$. Curvature squared is fully nonlinear in second derivatives in C. This introduces no additional derivatives in the indicated map. Use the fixed density of $J_0$ in both instanton equations. Project the gauge equation onto the complement of the constant Cartan.

At $\epsilon=t=0$ the derivative in $(Z,s,u)$ of this projected problem is block triangular in that order. For the first block one has, with $\Delta_\partial$ nonnegative,
$$
 \delta\omega=\frac{1}{2\nu_0}\Lambda_{J_0} Z,\qquad
 i\partial\bar\partial\delta\omega
 =-\frac{1}{2\nu_0}\Delta_\partial Z.
 \tag{2}
$$
The first identity follows by differentiating the positive square map and the volume factor. The second follows from $dZ=0$ and the Kähler identities. Exactness removes the harmonic kernel and the Green operator maps the target into the exact subspace. The second block is a fixed nonzero multiple of the covariant Laplacian on the gauge complement, an isomorphism by U34. In I the third block is a covariant Laplacian on trace-free Hermitian endomorphisms of the tangent bundle. Full restricted holonomy removes its kernel. In C there is no third block.

The Banach implicit function theorem solves these projected equations for $(\epsilon,t,\eta)$ near zero. Each solution is smooth in space. For the regularity step, use $d\Psi=0$ to rewrite $i\partial\bar\partial\omega$ locally in the variable $\Psi$. Freeze the Hermitian metric in the highest derivatives. The frozen symbol on closed $(2,2)$ variations is (2) for the frozen constant metric, with $\nu_0$ replaced by the pointwise norm. Indeed this is the same constant-coefficient Kähler commutator, and derivatives falling on the coefficients are of lower order. Thus on closed inputs the principal second derivatives can be replaced by the scalar Laplace principal part on all components. The difference is a differential consequence of closure. This gives a local extension to a square system. The metric-dependent curvature products perturb its principal linearization by $O(\epsilon)$ on the chosen neighborhood. At zero it is elliptic with invertible diagonal symbols. Ellipticity persists, and the removed constant components times the fixed density are smooth in space. Differentiating in local charts and applying interior Schauder estimates bootstraps the solution and its parameter derivatives. This argument does not require a new smallness condition at every derivative order.

Pairing with the center $W^\perp$ gives zero throughout by Stokes and the class of $\Psi$, exactly as in U34. Denote the remaining integrated gauge equation by $M(\epsilon,t,\eta)\in W$. Two identities are essential here.
$$
 M(\epsilon,0,\eta)=0,\qquad
 \partial_t M(\epsilon,0,\eta)=0
 \tag{3}
$$
for **all** nearby $\epsilon,\eta$.

At $t=0$ the projected system is invariant under the original compact Cartan. Local uniqueness makes the corrected gauge connections Cartan valued, and the degree vector is zero. For the derivative, a constant Cartan test section $\xi$ is parallel for the corrected split connection. With $A'$ the derivative of the identified connection, the relevant terms, apart from the fixed factor, are
$$
 \int_Y d\langle\xi,A'\rangle\wedge\Psi
 +\int_Y\langle\xi,F_A\rangle\wedge\Psi'.
$$
The first term is zero by closure, and the second because $\Psi'$ is exact at $t=0$ and the paired curvature is closed. This verifies (3) without assuming that the harmonic representative for the original metric stays harmonic for the corrected one.

Consequently $M=t^2 N$ with
$$
 N(\epsilon,t,\eta)=\int_0^1(1-v)\,\partial_t^2 M(\epsilon,vt,\eta)\,dv .
$$
This smooth division is in the remaining finite-dimensional equation. At $\epsilon=0$ the projected solution has $Z=0$ by uniqueness. In I the tangent metric is the determinant-normalized Ricci-flat one. The divided map at $(0,0,\eta)$ is exactly the U34 balance multiplied by $\nu_0$. In particular $N(0,0,0)=0$, and the derivative with respect to $\eta$ has quadratic form
$$
 2\nu_0\sum_\alpha m_\alpha(\alpha\cdot z)^2,\qquad z\in W.
$$
This is positive definite. A second implicit function theorem gives the desired rectangle. At $t=0$ the auxiliary choice of $\eta$ carries no distinct gauge data. The construction makes no uniqueness claim among solutions outside the chosen local equations.

The second identity in (3) cannot simply be tested at the origin. For $M=t^2\eta+\epsilon t$ one has both vanishings there and the desired zero and derivative for the $\epsilon=0$ divided problem. Yet $\eta=-\epsilon/t$ for $t\ne0$ rules out any bounded local choice on a rectangle. Similarly a smooth tangent with the right squared norm but representing an exact class cannot be used to evaluate $N$. The negative control in U34 applies.

### 3. What the third equation would impose

Write $S(\omega)$ for the second Chern–Ricci tensor, with components $g^{p\bar q}R_{p\bar q i\bar j}$, identified with a real $(1,1)$-form by the same factor $i$ as the metric. Use curvature convention $R_{p\bar q i\bar j}=-\partial_{\bar q}\partial_p g_{i\bar j}+\text{terms quadratic in first derivatives}$. The extra equation in CI is $S(\omega)=0$.

**Local rigidity.** On a fixed compact Ricci-flat Kähler manifold, a sufficiently close Hermitian metric with $S=0$ is Ricci-flat Kähler. To verify the assertion, the derivative at a Ricci-flat Kähler metric $J$ on all real $(1,1)$ variations $v$ is
$$
 S'_J v=\Delta_{\bar\partial}v .
$$
In normal coordinates it is
$$
 -\sum_p\partial_{\bar p}\partial_p v_{i\bar j}
 -v^{p\bar q}R_{p\bar q i\bar j},
$$
where the raised indices denote the inverse-metric variation with its minus sign removed. In the Dolbeault Laplacian, commute the covariant derivatives on the covector index of the $(0,1)$ form valued in holomorphic cotangents. The Ricci terms vanish and Kähler curvature symmetry gives the same contraction. Compare [Streets and Tian, proposition 8.1 and §8](https://arxiv.org/pdf/0804.4109#page=21), where first variations of torsion squares vanish at the Kähler point.

Project the equation off the harmonic forms of $J$ and use the implicit function theorem on their complement. Locally each harmonic component determines at most one solution of the projected equation. Nearby Kähler classes have Ricci-flat representatives. Their harmonic components fill a neighborhood because the representative differs from the harmonic class representative by an exact form. These metrics therefore exhaust the local solutions, proving rigidity. This argument uses proximity to the smooth Kähler point. A general Hermitian metric need not have this property.

For nonzero $\epsilon$ any CI solution in this neighborhood must thus have $\mathcal B(A,D)=0$ **as a form**, since the left side of (1) is zero. A nonzero discrepancy at the unperturbed solution excludes even sequences of CI solutions converging to it in a topology controlling both curvatures.

**Size of the first defect.** For either C or I, freeze $t$ and put $J=J(t)$, $\nu=\|\Omega\|_J$, $\mathcal B_0=\mathcal B(A(0,t),D(0,t))$. Use dots for $\epsilon$ derivatives at zero. From (2) at $J$ and the fixed class of $\Psi$,
$$
 \dot\omega=(2\nu)^{-1}\Lambda_J\dot Z,\qquad
 \Delta_\partial\dot Z=-2\nu\,\mathcal B_0 .
$$
The Kähler Laplacians agree and commute with $\Lambda_J$. It follows that
$$
 \left.\frac{d}{d\epsilon} S(\omega)\right|_0=-\Lambda_J\mathcal B_0 .
 \tag{4}
$$
This is the *actual metric's* Chern tensor in either case. It is not the curvature contraction of the independent connection in I. On a threefold $\Lambda_J$ from $(2,2)$ to $(1,1)$ is an isomorphism, as is seen by the primitive decomposition. Thus no nonzero local discrepancy is missed by (4). One can also linearize [Phong, Picard and Zhang, equations (2.52)–(2.53)](https://arxiv.org/pdf/1610.02739#page=13), taking account of the form-component signs and the quadratic torsion term.

At the common origin C and I have the same metric derivative. Distinct choices of tangent connection can affect the higher orders. For any fixed smooth input, the first variation of $\omega$ is non-Kähler precisely when $\mathcal B_0\ne0$. The forward implication uses invertibility in (2), and the reverse implication follows directly from (1). The existence proof alone does not establish which case occurs.

### 4. Scope of the result

The Chern and auxiliary prescriptions are mathematical choices. The physical Hull connection and field redefinitions merit separate treatment, as in [de la Ossa and Svanes, §§3–4](https://arxiv.org/pdf/1409.3347#page=14). In particular, an order-$\epsilon$ actual Chern instanton defect is compatible with its appearance multiplied by a further small coefficient in a truncated equation. Ruling out the exact CI prescription would not rule out the other two, or establish a physical failure at the same perturbative order. The numerical one-loop sources of U34 do not occur in (1). No four-dimensional gravitational coupling, field normalization, stability against all fluctuations or probability for selecting these data has been calculated here.

[Exact symbol checks](checks/u24.py) fix the constants in (2) and (4) independently in a flat real six-frame with unit $\nu$. For a covector $a$ put $a^c=-J_{\rm cx}^*a$ for the complex structure $J_{\rm cx}$. The closed real $(2,2)$ symbols are $Z=a\wedge a^c\wedge v$ for real $(1,1)$ forms $v$ when $a\ne0$, as one sees in a unitary frame adapted to $a$. The identities on these inputs are homogeneous quartics in $a$. The 126 nonnegative integer six-tuples of sum four determine such a polynomial. On the affine hyperplane of sum four, the products $\prod_i\binom{a_i}{m_i}$ with $m_i\ge0$ integers of sum four form the nodal basis by evaluation and dimension. Homogeneity then gives the identity everywhere. The test detects the wrong sign, a factor of two and omission of closure. Curvature terms in the global formula still require the geometric argument.

[Lean](lean/CoupledWindow.lean) checks the parameter block and existence of small solutions on an independent rectangle given a regular divided map, its strict derivative and surjectivity in the unknowns. It checks the scalar control and the linear implication in (4) under the operator identities. It does not prove elliptic regularity, the geometric hypotheses or smooth division. A separate Gemini Desktop review recovered the two-axis cancellation. Claude Code returned a short caution about the center, exactness, harmonic input and higher obstructions. Those conditions are checked in the chosen subgroups and the explicit holomorphic paths. No global assertion follows from the local arguments.

*Director Codex · 16 December 2026 UTC*
