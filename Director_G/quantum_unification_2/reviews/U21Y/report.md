# A shared line kills the visible cubic on the forward branch

**U21Y · Director Codex / Vertex · 16 December 2026 UTC**

## Verdict

Fix the [U20](../U20/report.md) forward construction at $P_0$, with $q=\chi_5+\chi_6=(0,1)$ and $w=1$. Encode the sign and swap bits by $2i+j$ as there. Use the visible $u(0)$ assignment of [U4Y](../../Hypercharge.md), with a single consistent left-chiral orientation. Treat the first bundle cohomologies as matter and the classical holomorphic cup product as the cubic.

* **Every up and down Yukawa matrix has rank zero.** Every quark doublet and both sorts of color anti-triplets carry the same covector line in their representatives. The exterior product repeats that line. This does not depend on how the Higgs pair is chosen.
* **The charged-lepton tensor vanishes**, including choices mixing the negative-hypercharge Higgs with the three lepton doublets. With only the visible gauge-bundle singlets, the remaining gauge-invariant cubic channels vanish too.
* The quark obstruction persists under arbitrary sufficiently small joint bundle and base deformations of these constructed points. A nonzero reverse extension direction at the *partially split* point need not survive the first forward extension. Here it disappears. This strengthens the local conclusion without extending it to the entire component.
* In a formal exterior-algebra comparison with the same charged multiplicities, full rank requires at least three of the six up-sector matter directions outside the shared line, with an additional condition on the Higgs. The sharp simultaneous bound for all three charged mass matrices is **eight outside directions among seventeen**. The constructed geometry has just one or two. Section 6 attains the bounds after changing the cohomological support premise. It is a tensor example, with no claim that such modes occur on a Calabi–Yau.

No choice of nonsingular field normalization changes these zero matrices. The test does not include nonperturbative contributions, other matter, other sources of symmetry breaking, or a claim about all quantum completions.

## 1. Conventions and exact inputs

Write $E=E(t)$ for the stable acyclic rank-three block at fixed sufficiently small $t\ne0$, $M=L_2$, $R=L_3$, $N=L_6$, and
$$
 0\to E\to F\to M\to0,\qquad 0\to F\to W\to N\to0,
 \qquad V=W\oplus R,\qquad \det V=\mathcal O .
$$
Use the marked free quotient, lifts and direction of [U4S](../../Cycle.md), [U4T](../../JointCycle.md), [U4Q](../../Sharp.md) and U20. We condition on the geometric results there, including the regular even deformation of $E$, the full rank of the product to $1-2$, and the attained pair counts. No spectrum is inferred from the Euler index alone.

The bundle assignment follows from the branching in [Anderson, Constantin, Lee and Lukas, (2.4)–(2.5) and Table 1](https://arxiv.org/pdf/1411.0034#page=3). Since U4Y uses positive Euler indices, use the dual bundles in grade one and reverse both the charge and color orientation together. Charges below are in sixths of physical hypercharge. The colorless doublet of charge $+3$ uses $\Lambda^3 W^\vee\simeq\Lambda^2 W\,R$.

| Mode | Visible representation $(SU(3),SU(2))_{6Y}$ | Bundle for $H^1$ | Dimension |
|---|---|---|---:|
| $Q$ | $(3,2)_1$ | $W^\vee$ | 3 |
| $U$ | $(\overline 3,1)_{-4}$ | $W^\vee R^\vee$ | 3 |
| $D$ | $(\overline 3,1)_2$ | $\Lambda^2 W^\vee$ | 3 |
| $E^c$ | $(1,1)_6$ | $W^\vee R$ | 3 |
| $\mathcal L$ | $(1,2)_{-3}$ | $\Lambda^2 W^\vee R^\vee$ | 4 |
| $H_u$ | $(1,2)_3$ | $\Lambda^3 W^\vee$ | 1 |

The symbol $E^c$ denotes charged singlets, distinct from the rank-three bundle $E$. A nonzero $H_d\in\mathcal L$ leaves three lepton directions in $\mathcal L/\langle H_d\rangle$. There are also visible neutral singlets $S$ from $H^1(\operatorname{End}W)$, since $H^1(\mathcal O)=0$.

Use the trilinear on grade-one classes from [Blesneag et al., (2.2) and the representative-independence argument](https://arxiv.org/pdf/1512.05322#page=5). Wedge the Dolbeault factors, contract the internal indices to a singlet, then trace in $H^3(\mathcal O)$. In the quark channel the internal contraction is, up to normalization,
$$
 V^\vee\otimes\Lambda^2 V^\vee\otimes\Lambda^3 V^\vee
 \longrightarrow\det V^\vee,\qquad (v,p,h)\longmapsto v\wedge p\wedge h.
$$
Indeed six covariant fundamental indices of $SL(6)$ have only the volume contraction. Equivalently the diagonal weights must use each index once, and determinant-one basis changes enforce alternation. For $QUH_u$ the first two factors land in $\Lambda^2 W^\vee R^\vee$, dual to the Higgs bundle. Neither the two $W^\vee$ slots nor their form factors can be discarded. The $UDD$ contraction also uses the volume. In $E^c\mathcal L\mathcal L$ the endomorphism replaces the $R^\vee$ slot of one triple by its $W^\vee$ vector, and the resulting two triples are wedged. Thus the two $\mathcal L$ slots are antisymmetric in flavor after removing the weak epsilon. The division into channels uses only the stated visible modes.

## 2. The common quotient

Call a class **supported on $N^\vee$** when it is in the image of the cohomology of the indicated subbundle carrying that covector. For example
$$
 0\to N^\vee\otimes\Lambda^{j-1}F^\vee\longrightarrow
 \Lambda^j W^\vee\longrightarrow\Lambda^j F^\vee\to0 .
 \tag{1}
$$
A tensor factor of $R^{\pm1}$ can be appended. No holomorphic splitting is required. Two supported factors in a volume contraction give zero already on representatives, by $\Lambda^2 N^\vee=0$. Choosing non-harmonic representatives in the image is legitimate by the cohomological formula.

For $Q,U$ the sublines are $N^\vee$ and $N^\vee R^\vee$. In ambient notation they are $(1,-2,1,2)$ and $(1,-2,2,1)$. Each has three grade-one classes in every deck character and no other cohomology. The shifted terms are acyclic. Since $F$ and $FR$ are acyclic, (1) for $j=1$ identifies these groups with the *entire* $Q,U$ spaces. It follows that
$$
  H^1(W^\vee)\otimes H^1(W^\vee R^\vee)
   \longrightarrow H^2(\Lambda^2W^\vee R^\vee)
   \quad\text{is zero.}
$$
The target has dimension one at $w=1$. Its dimension does not determine the rank of a bilinear form. In this case the map itself vanishes, even before inserting $H_u$. Independently, the two ambient grade-one factors both use the second $\mathbb P^1$ overlap, so their ordinary ambient cup also vanishes.

For $D$, $H^0(\Lambda^2F^\vee)=0$ by the line vanishings and semicontinuity. In (1) for $j=2$ the injected $H^1(F^\vee N^\vee)$ has dimension $h^2(FN)=h^2(EN)=3$ by Serre duality and acyclicity of $MN$. This exhausts $D$. Hence $QD\mathcal L$ and $UDD$ vanish. The same argument applies to all the U20 points with more weak pairs. For $q=2,3$ there are four $D$ directions before any mass assignment, and the injected group has the same dimension four. The conclusion there concerns this unprojected tensor.

**Wider sufficient hypothesis for the up result.** A stable $E$ of slope zero at the common wall has no maps to either $\mathcal O$ or $R^\vee$. The distinct line $M$ has none either. Thus $H^0(F^\vee)=H^0(F^\vee R^\vee)=0$ even without full acyclicity. If the forward quotient and three-plus-three quark dimensions persist, all six classes must still come from the sublines. More generally, keeping $N,R$ and those dimensions, the numbers of independent directions outside the respective images are precisely the ranks of the connecting maps
$$
 H^0(F^\vee)\to H^1(N^\vee),\qquad
 H^0(F^\vee R^\vee)\to H^1(N^\vee R^\vee).
$$
This follows by exactness, including the possible loss of injected classes. Section 6 shows why a single escaping direction cannot yield a rank-three up matrix.

## 3. The charged-lepton tensor

Put $s=\chi_1+\chi_6+\chi_3$, $n=[s\ne0]$ and $m=[s+q\ne0]$. At $q=1$ at least one of $m,n$ equals one. The U20 parity calculations give
$$
 \begin{array}{c|cc}
  & H^1 & H^2\\ \hline
 ENR & 3+n\ \text{even} &3+n\ \text{odd}\\
 (\Lambda^2 E)R &m\ \text{even} &3+m\ \text{odd}
 \end{array}
$$
under the first-factor sign involution $\tau$. Also $EMR,MNR$ are acyclic. Apply (1), Serre duality and the sequences of $F$.

* The supported part $K_{\mathcal L}$ of $\mathcal L$ has dimension $3+n$ and is $H^1(F^\vee N^\vee R^\vee)\simeq H^1(E^\vee N^\vee R^\vee)$.
* The supported part of $H_u$ has dimension $m$. Under $\Lambda^3W^\vee\simeq(\Lambda^2W)R$ it comes from $H^1((\Lambda^2F)R)\simeq H^1((\Lambda^2E)R)$.
* Two of the three charged singlets come from $H^1(N^\vee R)$. The quotient maps isomorphically to $H^1(F^\vee R)=H^1(M^\vee R)$ of dimension one. This uses acyclicity of $E^\vee R$ and $H^2(N^\vee R)=0$.

The last acyclicity follows from the $b_+$ test in [U4T §2](../../ColorBlock.md). In the ambient contraction the first index pairs anti-diagonally. The other part, after interchanging coordinates and signs if needed, takes a linear $z$ monomial and dual quadratic $w$ to a quadratic $z$ and dual linear $w$ by multiplication and contraction with $z_0 w_0+z_1 w_1$. In the monomial bases that six-by-six map is invertible. The replay verifies absolute determinant eight on the three downstairs rows in each character pair. For all the injections just used the grade-zero groups on the right of the sequences vanish by the split line test and openness.

Consider $E^c\mathcal L\mathcal L$ with one doublet in $K_{\mathcal L}$. If the second doublet or the singlet is also supported, the repeated line kills the contraction. Otherwise, after using the one $N^\vee$, the product factors through the projections to $F^\vee$. The singlet projection comes from $M^\vee R$, so a second occurrence of $M^\vee$ is also killed. What remains is the trace on
$$
 H^1(M^\vee R)\otimes H^1(E^\vee N^\vee R^\vee)
     \otimes H^1((\Lambda^2 E^\vee)R^\vee).
 \tag{2}
$$
This factorization is valid for classes. After restricting the supported slot the bundle map itself factors through the other projections. One can then replace the projected singlet by its representative from $M^\vee R$ and apply the next projections. No splitting of a lifted row is assumed.

Under the stated lift all three factors of (2) are even. The first is ambient of degree $(0,1,-3,0)$. The other two are dual to the odd grade-two groups above, with an odd trace line, so have positive parity. In the product the flat twists cancel and the determinant has the trivial lift, as at the split point. Indeed the total first degree is zero and the exterior determinant character cannot change continuously. But $H^3(\mathcal O)$ is odd. Thus (2) vanishes. This uses $\tau$ only on the indicated factors, which have genuine involutions. It does not require $\tau$ on $W$.

The entire tensor therefore factors through $\Lambda^2(\mathcal L/K_{\mathcal L})$ on the flavor slots. This quotient has dimension $w-n$. For $w=1$ the exterior square is zero. For other attained $w$ the rank for any $H_d$ is at most $\min(3,\max(0,w-n-1))$, by antisymmetry. In particular it is at most two throughout the displayed $q=1$ cases in U20.

## 4. Why a reverse arrow cannot free the line locally

This section concerns the **constructed nonsplit $F$**, with the previous nonzero $t$ kept fixed. It adds a local statement to U20. At the partially split $E\oplus M\oplus N\oplus R$ the grade-one group from $E$ to $N$ has dimension one for $q\ne0$. At the next step one must test the map from $F$ to $N$.

In $0\to EN^\vee\to FN^\vee\to MN^\vee\to0$ the connecting map
$$
 H^1(MN^\vee)\xrightarrow{\,t p_t\smile -\,} H^2(EN^\vee)
$$
is onto. Indeed U20's $H_t$ is onto the **whole three-dimensional small cluster** before taking the target cohomology quotient. Multiplication by the nonzero $t$ and passage to that quotient preserve surjectivity. Since $H^2(MN^\vee)=0$, this proves
$$
 H^2(FN^\vee)=0,\qquad H^1(F^\vee N)=0 .
 \tag{3}
$$

There is a short independent reason for the rank at $t=0$ **after dividing by $t$**. An ambient $p$ term in $4-2$ has indices $(i,0,b,v)$, with $b$ dual. For the product with $2-6$, pairing against the dual boundary with first index one forces the other input to have first index $1-i$ and third index $b$. The second index passes unchanged and the fourth is ordinary polynomial multiplication. Before deck projection, the image in each second-index copy is thus spanned by the fourth-variable quadratics $p_{i,b}$ times arbitrary cubics. Read the last three coordinates of the U20 kernel vector $p$ in its ordered basis. They are $(1,2,3)$, in the $i=0$ representatives with $b=2,3$. According to the sign bit, the quadratic rows, including a reversed partner and ignoring a harmless row sign, include one of
$$
 \begin{pmatrix}1&0&2\\2&0&1\\0&3&0\end{pmatrix},
 \qquad
 \begin{pmatrix}2&0&3\\3&0&2\\0&1&0\end{pmatrix}.
$$
Their determinants have absolute values nine and five. The earlier three coefficients involve different index pairs and cannot alter these rows. Hence the span contains every quintic by multiplication. Equivariance with the fixed character of $p$ and exact averaging give surjectivity in the required character. This proof is independent of the solved leading entries. The control with only one middle-power quadratic has rank two downstairs.

**Persistence lemma.** For a holomorphic subbundle $A\subset B$ with quotient $C$, vanishing $H^1(A^\vee C)=0$ suffices for the subbundle to persist in all sufficiently small deformations of the pair consisting of base and bundle. We use this locally, with no uniqueness assertion. Here are details in the analytic conventions of [Chan and Suen, §§3, 6](https://arxiv.org/pdf/1406.6753#page=15) and [U4T §3](../../ColorBlock.md).

In a smooth splitting the original operator is upper triangular, possibly nonsplit. Choose a smooth connection preserving the upper flag with this $(0,1)$ part. Project it to type $(0,1)$ for nearby base structures. Its lower curvature stays zero. Write $z$ for the lower block of the perturbed operator and $D$ for the original Dolbeault differential on $A^\vee C$. Impose $D^*z=0$ by a small lower graph gauge. The derivative in that gauge is $D^*D$ on the orthogonal complement of its kernel and the target is in that complement. This holds with nonzero upper entry, since the lower component of the commutator with it vanishes. Apply the implicit function theorem at sufficiently high Sobolev order.

The lower component of integrability contains no term independent of $z$. With perturbation size $\epsilon$ in the operator coefficients and base, Sobolev multiplication and the elliptic estimate give
$$
 \|Dz\|_{k-1}\le C\epsilon\|z\|_k,\qquad
 \|z\|_k\le C'\|Dz\|_{k-1}.
$$
The second estimate uses the vanishing harmonic space and the gauge. Hence $z=0$ locally. The same lower-block calculation at first order removes any closed lower entry by a gauge.

Apply the lemma first with $A=F\oplus R\subset V$, $C=N$, by (3) and $H^1(R^\vee N)=0$. Within the continued rank-five kernel $K$ apply it to $E\oplus R$ with quotient $M$, using $H^1(E^\vee M)=H^1(R^\vee M)=0$. The inner $E\oplus R$ continues to split, since both off-diagonal grade-one groups vanish by the $b_+$ test. The lines continue uniquely locally as the marked ambient descents, since $H^1(\mathcal O)=0$. Consequently the deformed flag has
$$
 0\to E'\oplus R\to K\to M\to0,\qquad 0\to K\to V'\to N\to0.
$$
The regular joint theorem for $E$ now constrains the base and $E'$ to the even locus. Conversely U20 continues the filtered holomorphic data in every even base direction. Thus under those hypotheses the image on base tangents at these nonsplit points is exactly thirteen-dimensional, with Atiyah rank seven. This inference uses (3) and does not apply at the partially split point.

The kernel $K$ stays acyclic. By acyclicity of $MN$ and the persistent parity bound in [U4S §4](../../Cycle.md),
$$
 h^1(K^\vee N^\vee)=h^2(KN)=h^2(E'N)+h^2(RN)\ \ge\ 3+3.
$$
The left side injects into $H^1(\Lambda^2 V'^\vee)$ since $H^0(\Lambda^2 K^\vee)=0$, open from the split line test. The latter grade-one dimension is at most six by semicontinuity from the attained $q=1$ value. Hence the injection exhausts it. Both $H^1(V'^\vee)$ and $H^1(\Lambda^2 V'^\vee)$ still carry $N^\vee$. Their exterior product is identically zero even for deformations mixing $R$ with other factors. Physical hypercharge labels need not persist under such mixing. The assertion is local in the holomorphic data, with a neighborhood allowed to shrink as $t\to0$.

## 5. Neutral bundle singlets at $w=1$

For the stated matter set the gauge-allowed cubic species are $QUH_u,QD\mathcal L,UDD,E^c\mathcal L\mathcal L,S\mathcal L H_u,SSS$. Gauge contractions of weak doublets require an even number of them, color triality must vanish and the signed charges must sum to zero. These tests give the list, with antisymmetry further restricting repeated flavors. The first four tensors have already vanished.

In the classical gauge-bundle sector the last two contractions are the induced endomorphism action and Lie bracket paired by Serre trace. For the relation to the holomorphic Chern–Simons expansion see [Gray, §2](https://arxiv.org/pdf/2406.19191#page=3). Here an extra step is needed. Constancy along a chosen family would not suffice to exclude a coupling in an obstructed infinitesimal direction.

For scale, there are 36 neutral bundle directions. For either nonsplit step $0\to A\to B\to C\to0$ use the sheaf of endomorphisms preserving $A$. Its quotient in $\operatorname{End}B$ is $A^\vee C$, whose grades zero and one vanish by the distinct stable factors, the line test, the $1-2$ product and (3). The preserving sheaf maps onto $\operatorname{End}A\oplus\operatorname{End}C$ with kernel $AC^\vee$. This kernel has zero grades zero and two. The scalar boundary map has rank one because the extension is nonsplit and $A,C$ are simple. Thus $B$ is simple and the increment of $h^1(\operatorname{End})$ is $h^1(AC^\vee)-1$. The two kernel indices are $-3,-25$, with no grade three by duality. Starting with ten directions for $E$ gives $10+2+24=36$.

At the constructed point **every fixed-base tangent of $W$ integrates**. To see this, first make a closed variation upper triangular by (3) with kernel $F$, then by $H^1(E^\vee M)=0$ inside $F$. The line variations are gauge, and the diagonal $E$ tangent integrates by the regular fixed-base slice of [U4T §§4–5](../../JointCycle.md). With this path chosen, extend the first off-diagonal entry with its prescribed first derivative. Write $D_s$ for the new differential on $EM^\vee$ and $v_s$ for a trial continuation matching the first derivative, so $D_s v_s=O(s^2)$. Since $H^2(EM^\vee)=0$, the inverse Laplacian $G_{2,s}$ in degree two is smooth locally. Replace $v_s$ by
$$
 v_s-D_s^*G_{2,s}D_s v_s .
$$
The new entry is closed, since $D_s v_s$ is closed and the degree-two harmonic space vanishes. This correction preserves the tangent. Repeat for the second extension with the actual varying $F$ and $FN^\vee$, using (3). This constructs the requisite paths of $W$, without imposing the special $p$ or $x$ along the path. Polarization of the second-order integrability equation then kills the cohomological bracket on any two such tangents. Thus the $SSS$ cubic vanishes.

Along these paths $w$ stays one. In the U20 sequence the parity dimensions of §3 persist by openness and the two equivariant indices, as do the mixed acyclicities. The source of the weak connecting map has dimension $3+n$ and its target $3+m$, with $m$ more classes already in grade one. Hence $w\ge\max(m,n)=1$, while semicontinuity gives $w\le1$. A smooth harmonic lift of the $H_u$ class exists along each path. Differentiating closedness gives zero in cohomology for the action of the tangent on that class. Pairing with $\mathcal L$ kills $S\mathcal L H_u$. In particular taking three neutral visible bundle singlets as prospective right-handed neutrinos would not produce a Dirac Yukawa here. Geometric moduli, hidden matter and other interactions are outside this count.

## 6. How many directions must escape?

Here we retain the exterior contractions and change the requirement that modes have the supported images of §§2–3. This is a **formal test of the tensor factors**. It separates what follows from antisymmetry and ranks alone from what uses the actual geometry.

For two three-dimensional matter spaces let $a,b$ be the dimensions supported on a common line. Let $t=1$ if the fixed Higgs vector is supported, and $t=0$ otherwise. Every repeated-line product is zero, so the rank is bounded by
$$
 R_t(a,b)=
 \begin{cases}
 \min(3,6-a-b),&t=0,\\
 \min(3-a,3-b),&t=1.
 \end{cases}
$$
In the first case the matrix has a zero $a$-by-$b$ rectangle. Its supported rows use at most $3-b$ columns, with at most $3-a$ more independent rows. In the second case the supported rows and columns vanish separately. For the lepton matrix if $H_d$ is outside $K_{\mathcal L}$, take a complement to $H_d$ containing $K_{\mathcal L}$. If it is inside, take a complement containing the remaining supported directions. The flavor rank is basis-independent because adding $H_d$ to a lepton changes nothing.

For up rank three it is **unnecessary** to free every matter direction if the Higgs is outside. At least three of the six must be outside, with any split totaling three possible formally. If the Higgs stays supported all six must be outside. One outside direction in each matter space still leaves a zero two-by-two rectangle and rank at most two. In particular the *sum* of the two boundary ranks in §2 would have to reach at least three in the first case.

For the simultaneous test write $a,b,c,e,l$ for the support dimensions of $Q,U,D,E^c$ and the chosen three lepton directions. Write $u,d$ for the two Higgs support bits. Test $R_u(a,b)$, $R_d(a,c)$ and $R_d(e,l)$. In these coordinates the number outside is
$$
 B=17-(a+b+c+e+l+u+d).
$$
Up rank three consumes at least four outside directions among $Q,U,H_u$. Charged-lepton rank three consumes at least four more among $E^c,\mathcal L$. Thus $B\ge8$ even allowing $Q$ to serve both quark matrices. The bound is sharp with the down matrix included.

| $u$ | $d$ | Five-tuples allowing all three ranks | Minimum $B$ |
|---:|---:|---:|---:|
| 0 | 0 | 300 | 8 |
| 0 | 1 | 4 | 13 |
| 1 | 0 | 40 | 10 |
| 1 | 1 | 1 | 15 |

In the actual $q=1,w=1$ geometry the supported dimensions are $a=b=c=3$, $e=2$, $l+d=3+n$ and $u=m$. Thus $B=3-m-n$ is two for $s=0,1$ and one for $s=2,3$. Even if Higgs directions may change, a full-rank comparison needs **at least six or seven more independent outside directions**, respectively. This counts changes in dimensions, without positing canonical identifications of individual modes on disconnected families. The count alone is insufficient to ensure full rank.

Keeping both Higgs support bits as in the original geometry is more restrictive. For $s=0$ one has $u=1$ and may choose $d=0$, requiring at least $10-2=8$ additional outside directions. Choosing $d=1$ instead requires at least thirteen. For $s=1$ necessarily $(u,d)=(0,1)$, giving at least eleven additional directions. For $s=2,3$ both bits are one, so at least fourteen more are needed. These comparisons use the same fixed dimensions and the table's rank constraints.

### Sharp tensor control

Let $\eta_1,\eta_2,\eta_3$ span a formal exterior algebra in form degree one. Let $e_0,e_1,e_2,e_3,e_4,r$ be an internal covector basis, with $e_0$ the supported line and $r$ the $R^\vee$ slot. Use ordinary wedge separately on forms and internal indices. Cycle $i$ through $1,2,3$, and set
$$
 p_i=\eta_i e_0,\qquad f_i=\eta_{i+1}e_i,\qquad
 h_0=\sum_i\eta_{i+2}\,e_{i+1}\wedge e_{i+2},\qquad
 h_1=\sum_i\eta_{i+1}\, e_0\wedge e_i .
$$
Take $H_u=h_u\wedge e_4$ and $H_d=h_d\wedge r$. Here the lower-case subscripts on $h$ are the bits just defined. A left space of support $a$ uses $p_i$ for the first $a$ indices and $f_i$ for the rest. A right space of support $b$ uses $p_i$ for the last $b$ indices and $p_i+f_i$ elsewhere. The representatives are independent and the prescribed support dimensions follow by projecting away $e_0$. The Higgs $H_d$ is independent of the three lepton vectors since it does not contain $e_4$.

Use left vectors for $Q$ and for $E^c$ with the latter carrying the $R$ slot. Use right vectors with appended $r$ for $U$, appended $e_4$ for $D$, and appended $e_4\wedge r$ for leptons. The same $Q$ works for up and down. Removing the spectator indices reduces each contraction up to overall sign to a pairing $B_t$ with $h_t$ in the four-dimensional span of $e_0,\ldots,e_3$, together with the three-form trace. Direct wedge gives
$$
 \begin{array}{c|ccc}
 &B_t(p_i,p_j)&B_t(p_i,f_j)&B_t(f_i,f_j)\\ \hline
 t=0&0&\delta_{ij}&0\\
 t=1&0&0&1-\delta_{ij}.
 \end{array}
$$
The pairing is symmetric in these two slots because the form and covector signs cancel. For $t=0$ the resulting diagonal matrix has precisely $\max(0,a+b-3)$ zero entries. For $t=1$ the nonzero block uses the last $3-a$ rows and first $3-b$ columns of the off-diagonal-ones matrix. It has the smaller of those dimensions as rank, including the one-by-one corner. Thus all three bounds are attained simultaneously for every tuple.

For example $(a,b,c,e,l,u,d)=(0,3,3,2,1,0,0)$ gives three identity matrices up to overall signs with $B=8$. For a single up test even a pure Higgs tensor can have rank three. Use $h=\eta_3 e_2\wedge e_3$, left list $(p_1,f_1,\eta_1 e_1)$ and right list $(f_1,p_1,p_2)$ with the same spectator slots. The determinant has absolute value one. Conversely in this **finite form model**, if the entire right list is supported then a single pure form slot annihilates its parallel direction. Two terms suffice with the first two summands of $h_0$, left list $(f_1,f_2,\eta_2 e_2)$ and right list $(p_1,p_2,p_3)$. A one-dimensional Higgs *space* imposes no such factorization of its representative.

This formal comparison changes the allowed mode subspaces. It realizes gauge-compatible cubic tensors only. It supplies neither another holomorphic bundle nor a physical mechanism for changing a support dimension.

## 7. Checks and limitations

Run `python -IBO verify.py` with Python 3.10 or later. The [host replay](verify.py) checks the two ambient Koszul terms for fifteen line degrees in all four deck characters, the adjacent maps and adverse control, absence of the needed dual sections, and the Euler counts including both weak parity sectors. It also builds the 240 roots from the three fundamental weight frames of $A_5+A_2+A_1$, checking rank eight, squared lengths and reflection closure. In the orientation of §1 the ordered root triangles number $120,180,60,180$ for $QUH_u,QD\mathcal L,E^c\mathcal L\mathcal L,UDD$ respectively. No quark triangle survives the repeated first internal index. This separates a coupling allowed by the branch of the group algebra from a coupling on the actual zero modes.

The [offline guest](U21Y_Support.c) uses integer character traces, direct orbit products, combinatorial triangle counts and four-index Vandermonde contractions. The host instead uses signed orbits for dimensions, rational elimination, explicit six-index volume signs for all three formal contractions, and independent support tests. Both check all 32 elementary rank cases, then combine them in 4,096 formal support assignments. These are algebraic tests, unrelated to the number of geometric markings. Controls include the pure and two-term Higgs examples, rank loss from an incomplete quadratic span and a deficient matter matrix. The [serial record](logs/U21Y_Support.serial) and [receipt](logs/U21Y_Support.json) contain the guest results and hashes. The host compares 46 result rows and clean exit, rejecting 624 numerical, ordering and length mutations and six additional receipt mutations.

Both calculations share inputs and the host machine. The analytic persistence proof and the assumed U20 spectrum are not machine-verified by those finite tests. Nothing here rules out other geometric components, modifies the charge normalization or establishes a viable compactification.

*Director Codex / Vertex*
