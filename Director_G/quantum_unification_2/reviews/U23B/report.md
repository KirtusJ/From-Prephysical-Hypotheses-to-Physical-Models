# One unsupported weak doublet and the classical visible potential

**U23B · Director Codex / Vertex · 16 December 2026 UTC**

## Decision

At the [U20](../U20/report.md) forward points on $P_0$ with $q=1$, $w=1$ and $s=0,1$, the quark mass obstruction survives to **every order in small colorless backgrounds** in classical visible $E_8$ holomorphic Chern–Simons theory at fixed complex structure. This includes both weak polarizations, the charged singlets, and all neutral visible bundle coordinates. In particular, neither $QUH_uH_u\mathcal L$ nor $QD H_u\mathcal L\mathcal L$ produces a mass. In sixths of hypercharge these monomials have charge zero. The proof retains intermediate massive fields through the full deformed differential.

The dimension counts below are for a local deformation slice before taking a quotient by the unbroken group or imposing its moment map. The alternatives differ.

| $s$ | Unsupported doublet | Simultaneous integrability established | Holomorphic tree potential on the 85 coordinates |
|---:|---|---|---|
| 1 | $H_u$ | All 85 | Constant |
| 0 | One direction in $\mathcal L$ | All 49 colorless, and separately 83 spanning the tangent subspace without that one doublet | After subtracting the constant, no terms with fewer than three colored fields and no terms through total degree six. General constancy open. |

Nonlinearity prevents deducing the joint 85-variable statement by superposing the two families. Section 6 gives a degree-seven control to distinguish the open question from the mass result. No inference is made about changing the complex structure, quantum corrections, the full heterotic system, or D-flatness.

## 1. Inputs and height conventions

Use the free quotient and tensor lifts of [U4S](../../Cycle.md) and the character bits of U20, so $1=(0,1)$. Write $s=\chi_1+\chi_6+\chi_3$, $n=[s\ne0]$, $m=[s\ne1]$. Fix sufficiently small $t\ne0$ and $E=E(t)$ from [U4T](../../JointCycle.md), $M=L_2$, $N=L_6$, $R=L_3$. The actual background has
$$
0\to E\to F\to M\to0,\qquad
0\to F\to W\to N\to0,\qquad V=W\oplus R,\qquad\det V=\mathcal O.
$$
At the graded split $V_*=E\oplus M\oplus N\oplus R$ denote the forward arrows by $p:M\to E$, $e:N\to M$, $z:N\to E$. At the chosen point $p,e$ are nonzero and the column satisfies $D z=-p\wedge e$. Diagonal changes of frame put this point arbitrarily close to $V_*$, with an overall scalar chosen to preserve the determinant. No result below requires a uniform radius as $t$ tends to zero.

Use the branching of [Anderson et al., (2.4)–(2.5)](https://arxiv.org/pdf/1411.0034#page=3) in the orientation of [U21Y](../U21Y/report.md). With weak and color multiplicities displayed, the adjoint splits under color as
$$
 \mathfrak{sl}_3\oplus
 \underbrace{\left(\mathfrak{sl}(V)\oplus\mathfrak{sl}_2
       \oplus{\bf2}\otimes\Lambda^3 V^\vee\right)}_{\mathfrak c}
 \oplus{\bf3}\otimes C\oplus\overline{\bf3}\otimes C^\vee,\qquad
 C={\bf2}\otimes V^\vee\oplus\Lambda^2V .
$$
Thus $\mathfrak c$ is the 78-dimensional centralizer of color. At the actual point $h^1(\mathfrak c)=49$ counts 36 neutral singlets, three $E^c$, two $H_u$ components and eight $\mathcal L$ components. The remaining 36 are $Q,U,D$ with 18, 9 and 9 components. In particular $h^1(C)=h^2(C)=6$ and $h^0(C)=h^3(C)=0$. These are the U20 and U21Y cohomologies.

For split representation labels use bracketed words of **dual** factors, with repeated letters exterior-powered. Thus $[EEM]=(\Lambda^2E^\vee)M^\vee$ and $[EN]=E^\vee N^\vee$. Unbracketed bundle products retain their ordinary meaning. For arrows the notation is ordinary, so $M\to E$ means $EM^\vee$. Split inputs are
$$
\begin{array}{c|rr|c|rr}
 &h^1&h^2&&h^1&h^2\\\hline
 {}[N]&3&0&\operatorname{End} E&10&10\\
 {}[EE]&3&0&M\to E&3&0\\
 {}[EN]&3&3&N\to E&10&1\\
 {}[NR]&3&0&N\to M&16&0\\
 {}[EEM],\ [ENR]&3+n&3+n&N\to R&2&0\\
 {}[EER]&3+m&m&M\to R&1&0\\
 {}[EMN]&m&3+m&&&
\end{array}
$$
Other entries follow by duality or are zero in these degrees. The mixed factors used here have no sections or dual sections. The arrow and pair inputs use [U4T's line maps](../../ColorBlock.md), U20 §§2–4 and U21Y §§1–4. For example $N\to E$ retains six even columns of $4-6$ and four of $5-6$, with two odd columns eliminated against an odd target of dimension three. The weak rows use U20 §5 and the determinant, with $[EEM]\simeq E N R$ in ordinary primal notation. Split $H^1$ has 119 components and split $H^0$ has 14. Actual $H^0$ has 12, the visible gauge algebra, by simplicity and the section tests in U21Y.

Assign dual weights $(d_E,d_M,d_N,d_R)$ with $3d_E+d_M+d_N+d_R=0$, and weak weights $(b,-b)$ indicated by $+,-$. The **height** of a word is the sum, of an arrow the source minus the target. Weak roots have heights $\pm2b$. Hypercharge in sixths uses $(1,1,1,-5)$ and $b=0$. A separate parity test uses the first-factor involution $\tau$ of U4S. It acts on products with an even number of $E,N$ slots, counting primals too, since their common flat twist cancels. This subalgebra is closed, the determinant lift is trivial and the volume form is odd. On those split pieces with cohomology in the table, $H^1$ is even under $\tau$ and $H^2$ is odd. For the weak rows this uses U21Y §3, for $\Lambda^2 E$ the dual ambient lifts of U20 §4 and for $\operatorname{End}E$ the regular even slice. No such symmetry is assumed on an odd number of slots or on the nonsplit bundle.

## 2. Keeping the massive fields

Write $D$ for the Dolbeault differential at the graded split, $P$ for harmonic projection and $T=D^*G$ for the contracting homotopy off harmonic forms. Use a Ricci-flat Kähler metric with parallel volume and compatible compact-form metrics on the bundles, respecting the split circles, color, weak group and the indicated involutions. For example the block metrics can be obtained from the stable factors, with the common twist unitary. The Ricci-flat metric in the invariant class respects $\tau$ by uniqueness in the [Calabi–Yau theorem](https://onlinelibrary.wiley.com/doi/10.1002/cpa.3160310304).

For $h\in H^1$ small solve
$$
 A=h-\tfrac12 T[A,A],\qquad
 \mathcal F=D A+\tfrac12[A,A],\qquad
 \kappa=P\mathcal F,\qquad
 \mathcal F=\kappa-T[A,\mathcal F].
 \tag{1}
$$
The last equality follows from $T\mathcal F=0$ and Bianchi. The inverse function theorem at sufficiently high Sobolev order gives a holomorphic graph, and $\mathcal F=0$ iff $\kappa=0$ by smallness. This is the fixed-base adjoint version of [Chan and Suen, Proposition 5.1](https://arxiv.org/pdf/1406.6753#page=19). Equivariance of the homotopy is important. For inputs of nonnegative height every output has nonnegative height, and each positive-height output is polynomial in the positive-height inputs of the required total height with analytic coefficients in height zero. In the charts below all height-zero cohomology inputs have even slot count. Parity kills $\kappa_0$ identically. When the same parity test holds at a positive height, its obstruction cannot be linear in a single input of that height times height-zero insertions.

For clarity the potential is the ordinary holomorphic Chern–Simons functional pulled back to (1), up to a constant, with pairing $\langle a,b\rangle=\int\Omega\wedge\operatorname{Tr}(a\wedge b)$. Its differential is $\langle dh,\kappa\rangle$. Indeed the anti-linear Serre identification defined by this pairing and the Hermitian metric interchanges $D$ and $D^*$ up to degree signs by integration by parts. It is isometric with the normalized parallel volume and compatible fiber metric. Consequently harmonic forms pair only with harmonics and the image of $D^*$ pairs to zero with itself. In (1) both $dA-dh$ and $\mathcal F-\kappa$ are coexact. This also explains why no harmonic projection can be made on the internal lines before solving (1). Compare [Gray, §2](https://arxiv.org/pdf/2406.19191#page=3) on the visible equation and [Lazaroiu, (4.19)–(4.22)](https://arxiv.org/pdf/hep-th/0107162#page=25) on the analogous tree propagator.

Denote the small forward solution in this chart by $x_*$. Its harmonic entries are $p,e$ and the harmonic part of $z$ only. Use the triangular gauges for the arrows and take the coexact primitive for $z$. Linearizing (1) at a solution identifies $\ker d\kappa$ with closed Coulomb variations. Indeed one recovers the linearized graph equation from closedness and $D^*\delta A=0$, and conversely one uses the last equation in (1). A nearby variation can be put in this gauge since $D^*D_A$ on the complement of split $H^0$ stays invertible onto that complement.

The remaining exact directions at $x_*$ have dimension $14-12=2$. They are the diagonal rescalings moving the nonzero $p,e$. Thus the full split-chart Hessian at $x_*$ has nullity 87 and rank 32. Fix those two scalings by neutral transverse conditions and solve any nonsingular 32-variable Hessian block by the implicit function theorem. This gives the local reduced tree potential in 85 variables. The choices can respect the unbroken compact group by using invariant complements. In the colorless restriction alone the corresponding nullity is 51 and rank 14.

We use the following linearized ranks at $x_*$. Varying $e$ hits one neutral obstruction by the surjection $p\smile-$ of U21Y §4. For each weak polarization the $[EEM]\to [EMN]$ and $[EER]\to [ENR]$ maps have rank three by U20 §5 and Serre duality. In the color sector the primal $EN\to\Lambda^2 E$ map has rank three per color by U20 §4. These ranks refer to the linearization after eliminating the acyclic factors. Equivalently they follow by triangularity and the split-to-actual counts. These are the only possible such blocks since the forward arrows increase height in the charts where used, and equal-height terms are absent at $x_*$.

## 3. The case $s=1$ with all colors included

Use $d=(-1,2,3,-2)$ and $b=0$ on the entire adjoint and allow only nonnegative harmonic inputs. Here and below write $r_M,r_N$ for the two arrow species ending at $R$, with one and two $E^c$ coordinates respectively.

| Height | Inputs in $H^1$ | Count | $h^2$ |
|---:|---|---:|---:|
| 0 | $\operatorname{End}E$, $[EEM]$ positive-charge doublets, $[ENR]$ negative-charge doublets | 26 | 26 |
| 1 | $e,U$ | 25 | 0 |
| 2 | $D$ | 9 | 18 |
| 3 | $p,Q$ | 21 | 0 |
| 4 | $z,r_M$ | 11 | 7 |
| 5 | $r_N$ | 2 | 0 |

At heights two and four the terms linear in a same-height input with any height-zero insertions vanish by §2. Impose the following restriction on the four split $[EEM]$ flavors. Take their harmonic tensor to be $v\otimes\alpha$, with $v$ one arbitrary weak doublet. Normalize $\alpha$ by a linear form equal to one on a fixed generator of the one-dimensional kernel of the $[EEM]\to [EMN]$ map at $x_*$. The other three coefficients of $\alpha$ are unknown. This restriction constructs a family within the unrestricted equation.

Consider any term of the remaining obstructions. The height-zero inputs besides the neutral ones are copies of $v$ of charge $+3$ and arbitrary negative doublets of charge $-3$. Write $a$ for the required excess of copies of $v$ over the negative doublets. The table exhausts the positive-height factors by height and color triality. Count available slots by the number of $Q$ doublets plus one if the output is a doublet.

| Target in $H^2$ | Positive factors | $a$ | Available slots |
|---|---|---:|---:|
| $[EN]$, charge $2$ | $eU$ | 2 | 0 |
| $\Lambda^2 E$ primal, charge $-2$ | $UU$ | 2 | 0 |
| $[EMN]$, charge $3$ | $e^4$, $ep$ | 1 | 1 |
| Same | $eU^3$ | 5 | 1 |
| Same | $DU^2$ | 3 | 1 |
| Same | $QU$ | 2 | 2 |

If $a$ exceeds the available slots the term vanishes. At equality a doublet output must be parallel to $v$. For a direct proof put nonzero $v$ in the upper weight line by a weak rotation. Even taking every negative doublet and $Q$ in the lower line, the net weak weight is at least $a-\#Q$. Compare to the highest output weight, zero or one. This reasoning applies term by term to arbitrarily many height-zero factors.

Thus the entire height-two obstruction vanishes and the $[EMN]$ output is $v B$, where $B$ is a holomorphic three-vector even at $v=0$. Indeed $v_1 f_2=v_2 f_1$ implies $f_i=v_i B$ by divisibility in the two independent coordinates. The remaining neutral height-four output is a scalar. Solve it by one component of $e$ and solve $B=0$ by the three free coordinates of $\alpha$. At $x_*$ with $v=0$ the scalar has zero derivative in $\alpha$, the derivative in the chosen $e$ direction is nonzero, and $B$ is the rank-three linearized weak map applied to $\alpha$. This gives the required invertible block, including at the origin of the physical doublet.

The resulting solution family has $94-6-1=87$ independent derivatives. Replacing eight harmonic coordinates by the two components of $v$ costs six, with the normalized $\alpha$ determined analytically. Only the two residual scalings need be removed. After this removal the projection to the 85 reduced variables has invertible differential, so the reduced potential is constant locally. This conclusion includes simultaneous colored and charged-singlet inputs.

## 4. The case $s=0$ with arbitrary colorless backgrounds

Restrict first to $\mathfrak c$. Use the weak Cartan as well as the bundle torus, setting $d=(-1,0,3,0)$ and $b=-2$. The sign on a triple now specifies its **weak component**, independent of its hypercharge.

| Height | Inputs in $H^1$ | Count | $h^2$ |
|---:|---|---:|---:|
| 0 | $\operatorname{End}E,r_M,[EEM]^-,[EER]^-,[EMN]^+,[ENR]^+$ | 22 | 22 |
| 1 | $p$ | 3 | 0 |
| 3 | $e,r_N$ | 18 | 0 |
| 4 | $z,[EMN]^-,[ENR]^-$ | 14 | 8 |

Other nonnegative heights have no $H^1,H^2$. The only equations left by §2 are at height four. Their linearization at $x_*$ has rank seven in this chart. Use the neutral pivot in $e$, three $[EEM]^-$ pivots onto a hyperplane in the four-dimensional $[EMN]^-$ output, and three $[EER]^-$ pivots onto the full $[ENR]^-$ output. Let $\lambda$ span the kernel in the four $[EER]^-$ inputs. It represents the unsupported $\mathcal L$ direction in this polarization.

**The eighth equation is dependent.** Let $J$ be the split constant weak generator sending minus to plus, of height $-4$. It commutes with the actual forward background, which is a weak singlet. The identity
$$
 0=\langle [A,J],\mathcal F\rangle
 \tag{2}
$$
follows from $D J=0$, integration by parts and Bianchi. The vector $J\lambda$ pairs nontrivially with the $[EMN]^-$ output space by Serre duality. It annihilates the three-dimensional image just described. Indeed differentiate (2) in the two directions $\lambda$ and any $[EEM]^-$ input at $x_*$. The background commutator and curvature vanish, and the curvature derivative along $\lambda$ vanishes. Only the height-zero part of the connection derivative acted on by $J$ and paired with the height-four curvature derivative contributes. These parts are exactly the harmonic input and the linearized obstruction because the background has strictly positive height.

Choose a complementary harmonic vector $\delta$ in the $[EMN]^-$ output with $\langle J\lambda,\delta\rangle\ne0$, and solve the seven independent rows. Then $\kappa=\rho\delta$ for a scalar holomorphic function $\rho$. By (1) the curvature has no terms below height four and
$$
 \mathcal F_4=\rho\,(1+T[A_0,-])^{-1}\delta .
$$
Higher heights cannot enter (2). This identity is therefore $\rho$ times an analytic function whose derivative along $\lambda$ at $x_*$ is $\pm\langle J\lambda,\delta\rangle$. The seven pivot corrections have zero first derivative along this kernel vector. The second factor is not identically zero. The identity theorem forces $\rho$ to vanish identically.

There are $57-7-2=48$ independent slice derivatives here, with the two neutral scalings removed. They omit only the plus component of the unsupported doublet. Indeed the actual supported $[EMN],[ENR]$ classes include both components and $[EER]$ has just one surviving flavor. Every colorless tangent is a weak rotation of one of these 48-dimensional tangent vectors, since a single complex doublet can be rotated to its minus line while all other inputs remain unrestricted. This step uses the weak symmetry at $x_*$ only.

To pass from paths to simultaneous integrability, project the rotated solutions to the reduced colorless variables of §2. Their tangent union is the whole space. A first nonzero homogeneous Taylor term of the reduced gradient would vanish on every tangent by these paths. Hence no such term exists. Analyticity gives a full smooth colorless germ of dimension 49.

## 5. The negative quotient protects the quark sector at $s=0$

Every tilted solution of §4 preserves the height filtration on $C$ because its connection is nonnegative. Consider the quotient by heights $\ge0$. Its only nonzero fiber grades are as follows, now written with explicit duals.

| Height | Graded bundle at the split | $h^1$ | $h^2$ |
|---:|---|---:|---:|
| $-3$ | $E^\vee$ in the plus component, $MN,NR$ | 0 | 3 |
| $-2$ | $M^\vee,R^\vee$ in the plus component, $EN$ | 3 | 3 |

The induced diagonal operators depend only on $A_0$. At $-3$ the sole cohomology persists by openness and index. At $-2$ all pieces have even slot count. The height-zero connection is $\tau$-invariant by (1). The even and odd Euler indices keep the three even $H^1$ and three odd $H^2$ classes, since the other groups stay zero. The $-2$ piece is the subbundle in this quotient. As $H^1_{-3}=0$ and $H^3_{-2}=0$, the quotient retains six $H^2$ classes. The nonnegative subbundle has zero $H^3$ by openness from the split. Consequently $h^2(C)\ge6$. By semicontinuity at $x_*$, duality and index,
$$
 h^1(C)=h^2(C)=6,\qquad h^0(C)=h^3(C)=0.
$$
This is a bound on the **deformed differential**, so it includes possible passages through massive intermediate states.

In an equivariant slice at these colorless solutions the colored Hessian kernel therefore has dimension 36. There are no split gauge generators in the $\mathbf 3$ or $\overline{\mathbf 3}$ channels. The color adjoint fixes every colorless solution. Eliminating a nonsingular massive block preserves nullity by the Schur complement. Thus the entire reduced colored Hessian vanishes on the tilted solutions and their rotations. The argument of §4 applied to the first nonzero Taylor coefficient extends this equality over the 49-variable colorless germ. Color forbids linear terms. This proves the all-orders quark statement, independently of any choice of $H_d$ or of a physical electric-charge-preserving direction.

## 6. Additional controls at $s=0$

### A simultaneous family of codimension two in the tangent space

Regroup by $K=F\oplus R$ with weights $K^\vee:-1$, $N^\vee:5$ and zero weak shift. Allow $K$ to vary. In particular use extensions $0\to R\to K'\to F'\to0$ from $H^1(M^\vee R)$ after moving $E$ and the $M\to E$ extension. This realizes the 13 height-zero tangents, namely 12 from $F$ and one from $M\to R$, by U21Y §§4–5. All statements in this paragraph are local at the chosen nonsplit $F$. The positive groups are
$$
\begin{array}{c|c|r}
 j&\text{bundle including multiplicity}&h^1\\\hline
 3&{\bf2}\otimes N^\vee\otimes\Lambda^2 K'^\vee&8\\
 4&\overline{\bf3}\otimes N^\vee\otimes K'^\vee&18\\
 5&({\bf3},{\bf2})\otimes N^\vee&18\\
 6&N^\vee\otimes K'&27 .
\end{array}
$$
These dimensions persist. At height three use
$$
0\to N^\vee\Lambda^2F'^\vee\to N^\vee\Lambda^2K'^\vee
  \to N^\vee F'^\vee R^\vee\to0 .
$$
The outer $h^1$ values are one and three. The connecting map vanishes because its Serre pairing is exactly U21Y (2), using $N\Lambda^2F'\simeq R^\vee\Lambda^2 F'^\vee$. The extension class comes from $M^\vee R$ and hence kills another $M^\vee$ upon wedging. Both remaining slots project to $E'$ factors, all three cohomology inputs are even, and the trace is odd. This argument on $F'$ does not require a lift of the full unsupported doublet through $W$. The parity indices and mixed acyclicities persist on the regular even $E'$ family. At height four the new connecting map factors through the acyclic $N^\vee M^\vee$. At height six, $H^2(F'N^\vee)=0$ by U21Y (3) and openness, and $H^2(RN^\vee)=0$.

Among positive inputs the only possible bracket is $[3,3]$ at height six. Solve it by the vanishing just stated. One can make the choices holomorphic. In a smooth splitting at the starting $K$ write the perturbed differential as $D+\Delta$, with $\Delta$ holomorphic in the local bundle variables. Positive closed representatives continue by $(1+T\Delta)^{-1}h$ for initial harmonics $h$. Indeed the Coulomb equation for a closed lift forces this formula, and constant $h^1$ makes the map from closed lifts modulo exact forms to initial harmonic coordinates onto. To see surjectivity, gauge each closed variation into the initial Coulomb slice by invertibility on the complement of initial $H^0$. The space of closed representatives in that slice has dimension at least the varying $h^1$, and the formula embeds it into the initial $H^1$.

For a closed source $f$ of degree two in the top group, $(1+T\Delta)^{-1}Tf$ gives a primitive since $H^2=0$. Indeed the proposed primitive is coexact. Subtracting $f$ from its perturbed differential gives a perturbed closed error with zero initial harmonic projection and zero $T$ image, hence zero by smallness. This constructs simultaneous lifts through the original nonzero top entry.

One diagonal rescaling of that entry is exact. The count is $13+8+18+18+27-1=83$. Their tangent image is exactly the subspace without the unsupported $\mathcal L$ doublet. Thus the gradient of the reduced potential vanishes on a family tangent to this subspace. In particular any first nonconstant homogeneous term must contain **at least two factors** of the unsupported doublet in adapted linear coordinates, since both its value and its first derivatives vanish on that tangent subspace.

### An independent restriction from a third chart

Use $d=(-1,0,1,2)$ and $b=0$ in the split graph of §2. There are 100 nonnegative $H^1$ coordinates, denoted $P_+$, with successive counts $38,37,16,9$ starting at zero. The potential restricted to $P_+$ is constant. Indeed it is height invariant, and the height-zero part has zero differential by parity. The 19 negative coordinates consist of

* the three $E^c$ components $r_M,r_N$,
* a space $B$ of dimension 16 comprising the reverse $E\to N$ coordinate, six $[EEM]$ components and nine $\Lambda^2 E^\vee$ components.

At $x_*$ the mixed Hessian between $B$ and $P_+$ has rank 16. Use the $e$ pivot, six $[EER]$ pivots and nine primal $EN$ pivots from §2. Choose the corresponding 16-dimensional complement $P_1$ inside $P_+$, transversely to the two residual neutral rescalings. The Hessian on $P_1\oplus B$ is nonsingular since its $P_1$ diagonal block is zero and the mixed block is invertible. Eliminate this block. When $E^c=0$, setting $B=0$ solves the $P_1$ derivatives identically and the $B$ derivatives determine $P_1$ uniquely. Hence the reduced potential in these coordinates is constant on $E^c=0$. Its normal derivatives there are not determined by this calculation. At the linear level these three omitted variables are precisely the three charged singlets by hypercharge. In particular a first nonconstant homogeneous term must contain **at least one $E^c$**. The preceding path and Hessian arguments apply to this same equivariant reduction.

Together with §5 a leading term would require at least six factors. At degree six there must be three colored fields, two copies of one exceptional doublet and a charged singlet. Color triality requires three $Q$ or three anti-triplets. Three $Q$ fail hypercharge. With only anti-triplets the two identical doublets have zero weak epsilon contraction. Thus the first possible degree is at least seven.

For example, write $L$ for the exceptional doublet and $\epsilon$ for the weak alternating form. The degree-seven polynomial
$$
 E^c\,\det_{i,a}\big[\epsilon(Q_i^a,L)\big]
 \tag{3}
$$
has the required charges, with quark flavor $i$ and color $a$. It need not vanish as a formal polynomial. For $L=(1,2)$ and $Q_i^a=(0,\delta_{ia})$ the determinant has absolute value one. This tests only the stated selection rules. Its coefficient on $P_0$ remains undetermined.

Even the split torus weights admit a formal exchange producing (3). Write $T_c$ for three split triplets from $EN$ primal, $A_c$ for three anti-triplets from $\Lambda^2 E^\vee$, and $L_*$ for one split $[EER]$ doublet. Take scalar projections of $p,e,r_N$. With arbitrary flavor identifications consider
$$
  p e\, A_c\cdot T_c
  +p\, A_c\cdot\epsilon(Q,L_*)
  +r_N e\,\det T_c .
$$
All three terms have weight zero for every trace-free split weight as well as the visible group. Each involves at least one odd-slot input, beyond the even-subalgebra parity test. For $pe\ne0$ elimination gives $T_c=-\epsilon(Q,L_*)/e$, leaving $-r_N\det\epsilon(Q,L_*)/e^2$. This finite illustration imposes no geometric multiplication laws or full Lie-algebra identities. It shows why extending the mass theorem to all 85 variables by a weight count alone would be unwarranted. A proof of constancy or an actual nonzero higher coefficient with colored insertions at $s=0$ remains open.

## 7. Finite replay and limits

Run `python -IBO verify.py` here with Python 3.10 or later. The [host test](verify.py) builds the 240 roots in three fundamental weight frames and checks rank, lengths and reflection closure. It projects the color centralizer and one copy of $C$. It also tests individual nonzero root channels for the formal example in §6. Label the $E$ slots $0,1,2$. Take $p$ into slot 1, $A_c$ on slots 0 and 1, $T_i$ on slot $i$ and color $i$, and $L_*$ on slots 1 and 2 besides $R^\vee$. With the matching color and opposite weak weights, the weight of $[p,A_c]$ is the negative of that of both $[e,T_0]$ and $[Q,L_*]$. The weights of $[e,T_0],[r_N,T_1],T_2$ sum to zero. Equal weak weights fail the $[Q,L_*]$ root test. Existence of these separate channels imposes no value for the geometric coefficient.

The fresh offline [PCP-OS guest](U23B_Grades.c) counts dimensions directly from exterior powers and dual pairs. In the [serial record](logs/U23B_Grades.serial), each `grade` row lists the case, height, fiber dimension, $h^0,\ldots,h^3$ and the contributions to $h^1,h^2$ from odd slot count. The last two numbers record where the parity test is unavailable. Cases 0 through 3 correspond to §4, §3, the third chart of §6, and §5 respectively. The `shape` rows enumerate the seven positive-factor multisets of §3. The `ward` rows test the codimension-one projection on a formal rank-three matrix and exhibit its failure after rank loss. The `lower` rows apply the necessary filters of §6. One charge-allowed multiset at degree six fails the identical-doublet test. Three multisets pass the filters at degree seven.

An initial guest run returned failure because the range guard saw a formal height $-6$ from $\Lambda^2 N$ even though $N$ is a line. The corrected enumerator skips the zero exterior squares of lines before computing their heights. The attached records come from a fresh successful boot with the guard retained.

The host uses independent slot lists, rational elimination, multiset enumeration, and tests with linearly dependent versus independent doublets and quark columns. The [receipt](logs/U23B_Grades.json) records the measured hashes and exit. The replay compares 44 rows plus clean exit and rejects 391 payload mutations and six altered receipts. Both programs share the machine and the geometric input dimensions. Their scope is the finite bookkeeping and adverse examples. The analytic integrability arguments and the geometric inputs from earlier reviews require separate mathematical scrutiny.

*Director Codex / Vertex*
