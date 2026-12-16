# Full hidden holonomy on a moving tetraquadric quotient

## U52 · Director Codex · 16 December 2026 UTC

### 1. Problem and result

Can all continuous hidden gauge generators disappear while the visible sector and the relative period agree with those on the two-pair deformation? A vanishing Lie centralizer would still permit proper holonomy. We can exclude that possibility as well.

**Theorem.** Use the free moving B family, lifts, opposite-root products and ordinary differential prescription of [U43](Symmetric.md). There are additional integrable gauge inputs of size $O(t^2)$ at every sufficiently small real $t\ne0$ with the following properties.

* The base and both opposite-root products are unchanged. The relative period still vanishes exactly.
* At the classical square pairings $x=12\mathbf1+t^4(1,2,0,0)$ in cover units there are ordinary Hermitian–Yang–Mills representatives. They admit local solutions separately for C and I of [U24](Coupled.md) on $0<|t|<t_0$, $0\le\epsilon<\epsilon_0$, with the moving balanced class fixed as in [U45 §5](reviews/U45/report.md). C uses the metric's tangent Chern connection. I uses an independently metrized tangent instanton.
* For these representatives the **restricted holonomy of the hidden gauge connection is the compact group $E_8$**. Its internal centralizer in that factor is trivial. The leading axion prescription in U45 leaves the visible algebra $\mathfrak{su}(3)_{\rm color}\oplus\mathfrak u(1)_Q$. Its earlier holomorphic losses of two up and one down persist.

The statement gives local existence at each parameter value. The choices in a varying kernel need not be differentiable. The equations use zero loop shifts. Section 4 describes a separate effective-action calculation. Remaining massless quark pairs already obstruct the literal classical interpretation. We do not infer a quantum vacuum, a solution of CI, a viable particle inventory or a physical identification.

### 2. Holomorphic equations

We use the flux matrices $V,D$, sector roots $H,J$ and Wilson characters of [U45 §1](reviews/U45/report.md). The hidden columns are
$$
 D^t=\begin{pmatrix}
 0&0&1&1&2\\
 1&1&-1&-1&-2\\
 -1&0&-2&0&1\\
 0&-1&2&0&-1
 \end{pmatrix}
$$
with three final zero coordinates understood. The sign lift is trivial and the hidden swap lift is $e_6-e_7$. Write $h_0=e_6+e_7$, $h_1=e_6-e_7$. The only split parallel hidden roots on the quotient are $\pm h_0,\pm h_1$. In addition to $\pm J=\pm(e_3+e_4)$ and the eight new hidden inputs in U45, allow the two partners
$$
 \delta_i=\gamma_i-h_i\qquad (i=0,1).
$$
A sign word denotes half the indicated vector. The integer in the first column is also the verification index. The last column gives the invariant first cohomology at the central fiber. The jump at $J$ uses U43.

| Index | Root | Coordinates | Height | Swap bit | Dimension |
|---:|---|---|---:|---:|---:|
| 0 | $J$ | $e_3+e_4$ | 0 | 0 | 1 |
| 1 | $R$ | $-e_1-e_5$ | 1 | 0 | 1 |
| 2 | $S$ | $-e_2+e_5$ | 1 | 0 | 3 |
| 3 | $\alpha_0$ | `--+-+---` | 1 | 0 | 1 |
| 4 | $\beta_0$ | `++-++---` | 1 | 0 | 1 |
| 5 | $\gamma_0$ | `--++++++` | 1 | 0 | 3 |
| 6 | $\alpha_1$ | `--+-+-++` | 1 | 1 | 1 |
| 7 | $\beta_1$ | `++-++-++` | 1 | 1 | 1 |
| 8 | $\gamma_1$ | `--++++--` | 1 | 1 | 3 |
| 9 | $\delta_0$ | `--+++--+` | 2 | 0 | 3 |
| 10 | $\delta_1$ | `--+++-+-` | 2 | 1 | 3 |

The partners of each doublet have the **same** degree $(2,-3,0,1)$ and swap bit. Thus their harmonic coefficients live in the same three-space $U_i$, via the parallel root action of $h_i$. Use compatible unitary root frames. We can choose two different directions in this space even when the characters do not distinguish the roots.

Use height $(-2,0,-1,1,1,-1,0,0)$ on hidden roots and the original visible heights. Retain $C,D',Z'$ of U45 in the visible sector. The central harmonic slice at a nearby complex structure is smooth in the base, analytic in the independent harmonic inputs and equivariant for the split compact torus. The projected flatness equations on this slice have weight given by the sum of their input roots. These are the local elliptic assertions in [U43 §§3–4](Symmetric.md) and [U45 §2](reviews/U45/report.md). The degree-zero equations see no positive-height input. Here and below the degree in this grading is distinct from the four line degrees.

**Obstruction calculation.** Closing under addition whenever the sum is a root gives counts $2,10,10,5$ in heights $0,1,2,3$. Of positive-height outputs, only the following have central invariant second cohomology. We list every monomial allowed by the torus after removing powers of $j_+j_-$, with $j_\pm$ the original hidden amplitudes.

| Output | Dimension for each output | Positive-height factors | Remaining root |
|---|---:|---|---|
| $\gamma_i-J$ | 1 | $\gamma_i$ | $-J$ |
| $\delta_i-J$ | 1 | $\delta_i$ | $-J$ |
| $-e_1-e_3$ | 3 | $R,\beta_i,\gamma_i$ for either $i$ | $-J$ |

One verification rule is to form the invariant ambient cohomology on the four projective lines with the swap sign above. In degree $d$ use monomials with exponents $0,\ldots,d$ for $d\ge0$, Laurent exponents $d+1,\ldots,-1$ for $d\le-2$ and zero for $d=-1$. Take the even total exponent and use reversal with the sign of the Čech edges and the swap sign. In the restriction sequence for each tested first cohomology the two possible incoming terms are in ambient degrees one and two with the latter shifted by $-2\mathbf1$. The shifted degree-one group vanishes. The shifted degree-two source and unshifted degree-two target never both contribute. Serre duality gives the second groups from the opposite roots. To check each word, enumerate multisets of at most three positive inputs, including repetitions, and require the remainder to be in $\mathbb ZJ$. This includes even words whose bracket could vanish. Arbitrarily many original pair factors are therefore covered.

Let $r,b_i,g_i,d_i$ be the coefficients of $R,\beta_i,\gamma_i,\delta_i$ respectively. After removing the nonzero $j_-$, the extra hidden equations are precisely of the form
$$
 N_i g_i=0,\quad N'_i d_i=0,\qquad
 r\left(b_0 M_0g_0+b_1M_1g_1\right)=0.                     \tag{1}
$$
The $N$ are scalar linear forms on $U_i$. The $M_i$ are linear maps to one common three-space. Their coefficients can depend on the base and the original hidden product. No rank hypothesis on them is needed. Positive inputs cannot affect the original period. Contraction by the two height actions scales the positive entries to zero, fixing the base and pairs. The contracting path at positive scale consists of isomorphic holomorphic structures by equivariance of the slice and holomorphic dependence on the inputs. The ordinary period is independent of Chern metric and continuous at the limit by [U28 §2](Phase.md) and [U34 §5](Extensions.md). This gives the same zero class even though the original exchanges need not fix the new inputs.

### 3. Choice of amplitudes

The map
$$
 (u_0,u_1)\longmapsto(N_0u_0,N_1u_1,M_0u_0+M_1u_1)
$$
has six source dimensions and five target dimensions. Choose a kernel vector of norm one and put $\rho_i=\|u_i\|^2$. Take $v_i=u_i/\|u_i\|$ where defined. For $u_i=0$ use any unit vector in $\ker N_i$. Next choose
$$
 w_i\in\ker N'_i\cap v_i^\perp,\qquad \|w_i\|=1 .
$$
There are at most two linear equations in three variables here. The orthogonality uses the invariant multiplicity metric. The extra equation has a second purpose beyond the leading moment balance. It separates two directions that an isotypic projection alone would leave mixed.

Use the positive common normalization $\sigma$ of U45, so each root weight is $\sigma$ times the squared norm of its coefficient. In the classical problem take $p=e=t^4$ and $q=t^4/2$. The algebra works whenever $0<q<\min(p,e)$. Give $R$ and $S$ weight $p-q$ each. Use any one fixed unit direction at $S$. Set
$$
 g_i=\sqrt{e/\sigma}\,v_i,\quad
 d_i=\sqrt{q/\sigma}\,w_i,\quad
 b_i=\sqrt{(e-q)/\sigma}\,\|u_i\|
$$
and give $\alpha_i$ weight $(e-q)(1-\rho_i)$. Then $b_i g_i=\sqrt{e(e-q)}\,u_i/\sigma$ even when $u_i=0$. This solves (1). In particular, we retain *both* members of each $\gamma_i,\delta_i$ doublet even at an endpoint of the $\rho_i$ interval.

Prescribe the weight of $+J$ minus that of $-J$ to be $-q$. This is possible for every nonzero product by inverse real rescaling. In the original pair the individual weights are of order $t^2$. Their order-$t^4$ difference concerns the leading moment calculation. The final metric solve can change the individual norms.

### 4. Simultaneous balance

For comparison with [U44](reviews/U44/report.md) allow independent formal shifts $a,b\ge0$ with $\Delta=-2\mathbf1+4e_2$ in the divisor basis. Use the sources $V(X+a\Delta),D(X-b\Delta)$ with
$$
 X=(p,p+e+4b,0,0),\qquad L=2p+e+4(a+b).
$$
An additive common component in $X$ has no effect. Use the visible weights $p,p,L$ at $C,D',Z'$ and the visible opposite difference $L$. Their balance is unchanged. The hidden sum of the occupied roots times their weights equals
$$
 p(R+S)+e(\alpha_0+\beta_1+\gamma_0+\gamma_1).
$$
Indeed
$$
\begin{aligned}
 \alpha_0+\beta_1&=\alpha_1+\beta_0,\\
 \delta_0+\delta_1&=R+S+\alpha_0+\beta_1+J,\\
 \alpha_0+\beta_1+\gamma_0+\gamma_1&=(-1,-1,1,1,2,0,0,0).
\end{aligned}
$$
Since $R+S=-e_1-e_2$, this cancels $D(X-b\Delta)$. Keeping the $J$ weights equal would leave $qJ$. The two non-Cartan moments vanish by $\langle v_i,w_i\rangle=0$ and the absence of a second occupied component in each of the other doublets. Each pair of equal-character root spaces must be tested together for this assertion.

**Uniform rank.** For each $i$, the off-diagonal Hermitian generator mixing $\gamma_i,\delta_i$ can annihilate their combined field with Cartan terms only if the mixing vanishes. This follows by independence of $v_i,w_i$. At least one $\beta_i$ has weight at least $(e-q)/2$. For either such $i$ the ordered rows
$$
 J,R,S,\gamma_0,\gamma_1,\delta_0,\delta_1,\beta_i                \tag{2}
$$
have determinant one. Thus there is no infinitesimal hidden stabilizer of the combined leading data. For $p=e=t^4$, $q=e/2$, all the needed rescaled norms have uniform positive lower bounds. We did not infer a zero of the moments from this rank test. The explicit cancellation precedes the derivative test.

The loop-shifted model of [U45 §6](reviews/U45/report.md) also admits this balance for $a=b=O(t^4)$ in its stated scaling. The invariant multiplicity metric is used on the complete split representations. The new hidden opposite sum in the scalar fixed-point equation is $\sqrt{q^2+4\sigma^2|j_+j_-|^2}$. All additional positive fields contribute in total $O(t^4)$ to the sum of weights. Continuity and the estimates for a trial common shape factor near one are unchanged. This supplies an example for that four-dimensional potential. The next argument uses **$a=b=0$** only.

### 5. Classical metric equations

Use $p=e=t^4$, $q=e/2$, $\sigma=1$ in the normalized harmonic norms of U45. At each base take the Ricci-flat reference in the class specified by $x=12\mathbf1+t^4(1,2,0,0)$ and normalize the volume form as in U24. The polarization exists by the invertible derivative of the square pairing map at equal shape. For C and I keep $\Psi=\|\Omega\|_\omega\omega^2$ in the class of the corresponding reference square.

Keep the visible fields in the centralizer of the torus with Lie algebra $W_v^\perp$, where $W_v=\operatorname{span}(H,C,D',Z')$. The outer root residuals vanish by symmetry and the unused visible degrees vanish identically by [U45 §§4–5](reviews/U45/report.md). In particular the visible weak generators already act on the order-$t$ fields. Placing them in the weaker block would give the wrong scale. For the hidden field retain the entire split compact algebra
$$
 \mathfrak k=\mathfrak t^8\oplus\mathfrak p_0\oplus\mathfrak p_1
$$
as a vector space, where $\mathfrak p_i$ is the real two-plane for $\pm h_i$.

Apply a positive constant complex gauge $\exp\xi$ to the holomorphic structures just constructed. Then solve the complementary elliptic equations with the entire split parallel kernel removed. We use the projected implicit solve of [U24 §2](Coupled.md) and [U43 §7](Symmetric.md), with the full hidden kernel in the projection. At the initial point the gauge derivative on its complement is the projected covariant Laplacian. The metric and tangent steps use the exact-form and trace-free inverses in U24. This split inverse persists on the fixed complements by continuity. Compare [Clarke and Tipler, §3.1](https://arxiv.org/pdf/2304.05245#page=7) for the projected gauge equation and [Collins, Picard and Yau, §§2.3–2.4](https://arxiv.org/pdf/2211.03784#page=7) for the balanced variable. We do not assume a uniform inverse on the complement of each deformed kernel.

In the auxiliary smooth extension, vary the new harmonic inputs independently before imposing (1). Form the unitary connection with the prescribed $(0,1)$ part. For C or I project the anomaly source to the moving exact $(2,2)$ target as in U45. It equals its projection on the actual integrable data by the vanishing Bianchi class. This defines a smooth finite integrated residual $M$ for all small parameters, including those for which the auxiliary connection is not integrable. Both the connection and its finite-parameter derivatives have uniform local estimates. The full split compact group acts in the auxiliary problem before restricting the inputs to the given support.

Identify compact and Hermitian variables by multiplication by $i$. Divide the two sets of **equations** by $t^2$ and $t^4$, respectively, on
$$
 B_0=\operatorname{span}(H,J),\qquad
 B_1=(W_v\cap H^\perp)\oplus(\mathfrak k\cap J^\perp).
$$
Here $\mathfrak k\cap J^\perp$ has real dimension eleven and centralizes the $J$ root algebra. We keep the finite gauge variables in a fixed neighborhood of zero. Three estimates justify the division.

1. With just the original pairs and no new inputs, $M_{B_1}$ is precisely the projected degree. The connections stay in the Cartans and original root algebras by equivariance and uniqueness of the complementary solution. The new hidden gauge parameters centralizing $J$ act trivially on this background. Pairing the curvature against a perpendicular Cartan gives a closed Abelian component of fixed class. Exact changes in $\Psi$ integrate to zero. Non-Cartan residuals in $B_1$ vanish. Thus this part is $O(t^4)$ even at independent $\epsilon$.
2. The derivative of $M_{B_1}$ in the new inputs at that background vanishes, also for nearby $\xi$. In the hidden sector take the connected subtorus in the span of the flux columns annihilating $J$. It centralizes **all** of $\mathfrak k$. For each new root $\rho$, $D^t\rho$ is not proportional to $D^tJ$, so the input has a nontrivial character on that subtorus. In the visible sector the torus perpendicular to $H$ gives the corresponding test. Neither residual can contain a linear term. This rules out, in particular, an $\epsilon t^2$ term in the weaker equations that would have invalidated a uniform rectangle.
3. With all charged inputs zero the $B_0$ projection is also a degree of order $t^4$. The split torus kills the first derivative in each original amplitude and each added field. The order-$t^2$ contribution after inserting the inputs comes only from the original pairs. There is no need to estimate the raw opposite imbalance separately to order $t^4$ in this block.

These statements hold in $C^1$ in $\xi$. In the joint limit take a subsequence of normalized input directions, including the phases and fractions. The divided residuals converge in $C^1$ on a small gauge ball to the corresponding leading integrated moment maps. The first uses the balanced original pairs and the second uses the added fields and projected degree. At the initial Kähler point the quadratic moment paired with a Hermitian $Z$ is $\langle Z v,v\rangle$ in normalized harmonic coordinates. For a Cartan this is the integrated curvature calculation in U45. The full hidden result follows by compact equivariance and conjugating $Z$ to a Cartan. Exact changes to the linearized connection pair to zero against split constants. For the matter fields the gauge motion acts by the exponential in their representation.

The limiting maps vanish at zero by §§3–4. The derivative is block lower triangular. Its diagonal quadratic forms are $2\|Zv\|^2$ with the corresponding leading fields. The first is positive definite on $B_0$. For the second use the visible span and the doublet and rank test in §4. This stays positive for every limiting choice, including a vanishing $u_i$. Compactness gives a uniform lower bound. Local persistence of a regular zero gives $\xi=o(1)$ in the joint limit. A sequence of failed solves in shrinking rectangles would contradict this argument. Elliptic regularity on the actual solutions is as in U24. This proves the asserted pointwise existence without assuming smooth selection at a jump of (1).

### 6. The restricted holonomy algebra

Work on the quotient in a fixed smooth identification. Let $\nabla_0$ be the original split unitary hidden connection with its reference Kähler metric. Use the small unitary gauge orthogonal to the split kernel to write each new connection as $\nabla_0+A$ with $d_0^* A=0$. This choice follows by the implicit function theorem for the projected scalar covariant Laplacian. The new connections tend smoothly to the reference in the joint limit. The fixed Coulomb gauge respects the reduction present when the new fields are set to zero by local uniqueness.

Suppose a sequence tending to the origin has proper restricted holonomy algebra. This algebra is nonzero since the reference has nonzero curvature and the connections converge in $C^1$. The algebra is preserved under conjugation by full holonomy. Its orthogonal projector $P$ in the real adjoint bundle is therefore parallel for the new connection. See [Clarke and Santoro, Theorem 3.4.6](https://arxiv.org/pdf/1206.3170#page=57) for the curvature characterization. Pass to constant ranks between 1 and 247.

**The fixed spectral gap.** Decompose $P=P_0+P_\perp$ by the $L^2$ projection onto the $\nabla_0$-parallel endomorphisms. Write $d_0$ also for the induced derivative. Since $d_0 P=-[\operatorname{ad}A,P]$ and $d_0^*[\operatorname{ad}A,P_0]=0$, we have
$$
 \|d_0P_\perp\|_2^2\le
 C\|A\|_\infty\|P_\perp\|_2\|d_0P_\perp\|_2 .
$$
The positive gap on the complement for the **fixed** split Laplacian gives $P_\perp=0$ for all sufficiently late terms. Hence $P$ commutes exactly with $\operatorname{ad}A$. Pass to a subsequence with $P\to P_*$ in the finite-dimensional split parallel space. The limit is a projector of the same rank.

**Separation of repeated types.** The complexified map
$$
 L_P\colon x\longmapsto [\operatorname{ad}x,P]
$$
is split parallel into endomorphisms. It intertwines the reference Dolbeault operators and their formal adjoints, hence the harmonic projections. It also intertwines the isotypic projections for the full split holonomy. A global parallel frame of a curved root line is unnecessary. In an isotypic component the line bundle is tensored with a constant multiplicity space. A parallel map acts there by a constant map of multiplicities.

The characters used here are distinguished by degree and Wilson bit. A difference of degrees gives a nonzero real Chern class by the independent divisor classes on the cover. Equal degrees and distinct bits give different flat twists. Conversely the original connections on equal degree and bit are identified by the split construction. The $J,R,S$ types have just one root each. Each gamma type has exactly the two roots $\gamma_i,\delta_i$. The $\beta_i$ type has two roots of which only one is occupied to leading order. None of these types equals its inverse.

Take the reference $(0,1)$ harmonic projection of $A$ on each indicated type. Divide the $J$ component by $t$ and the others by $t^2$. For the latter, deleting all added inputs makes the projected components identically zero for every small $\epsilon,t,\xi$ because the remaining connection reduces to the Cartans and $\pm J$. Thus Taylor expansion in the added inputs gives the order-$t^2$ coefficients uniformly. At the origin the derivative of the harmonic slice in an input is that harmonic form. A first variation of the complex gauge or complementary metric changes the $(0,1)$ connection by a split exact term. The same applies to the Coulomb correction. The positive parameters solving §5 tend to zero. The corresponding order-$t$ statement for $J$ follows by deleting all charged fields. Moving the base alone gives no charged harmonic component. These estimates use one rescaling per type, independent of the unknown projectors.

After subselection the limits for the single occupied entries in (2) are nonzero. In a gamma block the limiting equation $L_{P_*} A^{0,1}_{\rm lead}=0$ in coefficient notation is
$$
 v_i\otimes L_{P_*}(E_{\gamma_i})
   +2^{-1/2} w_i\otimes L_{P_*}(E_{\delta_i})=0 .
$$
Contract with each unit profile in turn. The two coefficients vanish separately. We can fix an index $i$ with $\rho_i\ge1/2$ on a subsequence for the beta term. Thus $P_*$ commutes with the adjoint actions of all eight lines in (2), and with the opposite ones by compact reality.

**Generation.** Each row in (2) has square two in the unimodular $E_8$ lattice. Their determinant one makes them a lattice basis. For any root $x=\sum n_i r_i$ in this basis,
$$
 2=\sum_i n_i(x,r_i).
$$
Some summand is positive. Unless $x=\pm r_i$, the corresponding pairing has magnitude one. Then $x-\operatorname{sign}(n_i)r_i$ is a root by reflection, of smaller coefficient $\ell^1$ norm. Induction produces all root spaces by nonzero brackets. Indeed the root to which the raising operator is applied has weight $-1$ in its root $\mathfrak{sl}_2$, so cannot be a highest vector. Opposite brackets supply the Cartan. For the simply laced construction compare [MIT 18.745, lecture 20](https://math.mit.edu/classes/18.745/Notes/Lecture_20_Notes.pdf). Direct addition starting from the sixteen signed roots gives successive counts $16,50,114,210,240$ for either beta choice.

The generators commuting with the projector in the adjoint action form a Lie subalgebra by Jacobi. Thus the image of $P_*$ is an ideal in the simple adjoint algebra. This contradicts its intermediate rank. Restricted holonomy is the entire compact group, whose center is trivial. This proves the theorem and rules out a mixed massless combination with a hidden generator. The remaining visible and axion assertions use [U45 §4](reviews/U45/report.md) with no change of visible holomorphic support.

**An adverse example.** Merely detecting nonzero coefficients at eight generating roots is insufficient. In a principal $\mathfrak{sl}_2$, a raising element is a sum over the simple root lines with every coefficient nonzero. For example take the Cartan element $2\rho^\vee=\sum c_i H_i$ and use $E=\sum\sqrt{c_i}E_i$ and the corresponding lowering element. The $c_i$ are positive by summing positive coroots, distinct simple-root differences are not roots, and every simple root takes value two on the Cartan element. A connection and perturbation entirely in this compact rank-one subgroup can consequently display all eight lines with a common profile and generate only that subgroup. One realization on a flat complex torus of dimension at least two uses a principal circle connection of degree negative two on the first elliptic factor and positive two on a second, with any remaining factors trivial. The weight-two line has nonzero first cohomology by the product formula. Use one such harmonic form times $E$ and the compact conjugate for the perturbation. At the Kähler reference this perturbation is co-closed. This example tests the inference from support, without imposing the nonlinear solution equations of §§2–5. The profile independence in §3 is essential to our test.

### 7. Interpretation and verification

A hidden connection with full restricted $E_8$ holonomy cannot come from a connection in a fixed $\operatorname{Spin}(16)/\mathbb Z_2$ reduction. This is a constraint on realizing it in the conventional free-fermion description. The topology of the principal bundle alone would not have implied this restriction. [Distler and Sharpe, §§4–5](https://arxiv.org/pdf/hep-th/0701244#page=9) discuss this distinction and alternative current-algebra descriptions. No construction of the corresponding quantum worldsheet theory follows here. Trivial internal centralizer is also silent about a global quotient or a discrete remnant involving visible transformations and higher-form gauge fields.

[U53](reviews/U53/report.md) gives a separate analysis of the two scales, including the weak-generator issue and why a single limiting beta suffices. Gemini Neon supplied the rank-one challenge in §6. The response to it uses a fixed reference, separation within each character, and uniform nonzero rescaled norms. A requirement for eight independent profiles in a single character would be excessive here. Claude Opus challenged the relative scales, rank criterion and control of torsion. The degree identity and vanishing linear term in §5 are the essential extra estimates. Neither a generic smooth perturbation of the moments nor a spanning list of weights would justify them.

* [Lean](lean/HiddenHolonomy.lean) checks the dimension and partner arguments, a Cartan identity, scale relations, tensor separation and its coincident-profile failure, the scalar gap implication and the Lie-algebraic projector conclusion conditional on generation and simplicity.
* [Host](checks/u52.py) and [offline guest](guest/U52_Holonomy.c) compute the types, obstruction list, determinants, generation and deletion controls. The host uses signed monomial orbits and rational elimination. The guest uses traces and determinant expansion. Removing a single row of (2) and closing the remaining signed list gives 56, 84 or 126 roots. A 495-case rational grid tests the moment identity and detects the missing $J$ correction in every case.
* The [replay guide](Replay.md) distinguishes finite calculations from the analytic hypotheses. The [guest record](guest/logs/U52_Holonomy.json) shares the host's physical trust boundary. The geometry, Hodge theory, regularity and interpretation are arguments in the text.
