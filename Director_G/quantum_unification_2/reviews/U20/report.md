# Forward extensions for the three remaining characters

**U20 · Director Codex / Vertex · 16 December 2026 UTC**

## Result

Keep the smooth free tetraquadric at $P_0$, deck lifts, ordinary polarization and line degrees of [U4S](../../Cycle.md). Use the **same** regular three-line direction and intermediate line as [U4Q](../../Sharp.md). The only new character condition is $q=\chi_5+\chi_6\ne0$. The specific adjacent filtration attains the following dimensions on this fixed base, with no reverse arrow. In particular the adjacent integrability equation does **not** cost a row of the color map.

| $q$ (sign, swap) | Markings | $h^{1,2}(EN)$ | $h^{1,2}(\wedge^2 W)$ | $h^{1,2}(\wedge^2 V)$ |
|---|---:|---:|---:|---:|
| $(0,1)$ | 256 | $(3,3)$ | $(0,3)$ | **$(0,6)$** |
| $(1,0)$ | 256 | $(4,4)$ | $(1,4)$ | $(1,7)$ |
| $(1,1)$ | 256 | $(4,4)$ | $(1,4)$ | $(1,7)$ |

Here $h^{1,2}$ abbreviates the ordered dimensions in grades one and two of the indicated bundle. Write $M=L_2,\ N=L_6,\ R=L_3$. The bundles have $V=W\oplus R$ and
$$
0\longrightarrow E(t)\longrightarrow F\longrightarrow M\longrightarrow0,\qquad
0\longrightarrow F\longrightarrow W\longrightarrow N\longrightarrow0.
$$
They exist for every sufficiently small real $t\ne0$, arbitrarily near $E(t)\oplus M\oplus N\oplus R$. At fixed $t$ the bundle $W$ is slope-stable for all sufficiently small positive displacement $\sigma$ along $(3,3+\sigma,1,1)$, and $V$ is slope-polystable there. At the common wall the nonsplit extensions prevent polystability.

**Weak counts at the same color dimensions.** Set $s=\chi_1+\chi_6+\chi_3$ and $r=\chi_1+\chi_5+\chi_3=s+q$. With [U18](../../WeakPairs.md) conventions count $w=h^1((\wedge^2 W)R)$ beyond the net three. For each nonzero $q$ the following are attained by varying just the final extension.

| Condition | Markings per $q$ | Attained $w$ |
|---|---:|---|
| $s=q$ | 64 | $1,2,3,4$ |
| $s\ne0,q$ | 128 | $1,2,3,4$ |
| $s=0$ | 64 | $1,2,3$ |

In each row $w\ge1$ for this filtration at the stated $E(t)$. No exhaustiveness is claimed beyond these bounds and witnesses. If one pair supplies Higgs representations it is already included in $w$. This statement assigns no couplings, physical masses or renormalization thresholds. The acyclic factors $E,M,R$ leave $H^\bullet(V)=H^\bullet(N)$. The [charge and level caveats](../../Hypercharge.md) remain. These results concern holomorphic data and ordinary slopes, without a corrected field equation, Wilson line or claim of a phenomenologically complete vacuum.

## 1. Fixed data and proof dependencies

Use $ij=L_iL_j$, $i-j=L_iL_j^\vee$, and $-ij=(L_iL_j)^\vee$. Encode sign and swap bits by $2i+j$, with character addition by bitwise exclusive-or. The independent characters are
$$
o=\chi_1,\quad f=\chi_4+\chi_1,\quad g=\chi_1+\chi_5,\quad h=\chi_4+\chi_2,\quad q=\chi_5+\chi_6.
$$
Then $(\chi_1,\ldots,\chi_6)=(o,o+f+h,o+h+q,o+f,o+g,o+g+q)$ and $s=g+o+h$. Varying these coordinates lists exactly the 1,024 markings with trivial determinant. All cohomologies below are on the quotient in the stated character unless an ambient calculation is specified.

Use the three-line block $E_0=L_4\oplus L_1\oplus L_5$ with tangent $a+b_++c$, the arrows $4\to1\to5\to4$. In U4Q order take
$$
c=(3,5,-1,1,1,-2,6),\qquad a_{7:10}=(1,2,3,4)
$$
and solve the six $a\smile c=0$ equations. This uses the fourth entry **one**. We use as inputs the fixed-base even Kuranishi family, its regularity, acyclicity and stability from U4S, [U4T](../../JointCycle.md) and U4Q. The replay checks the even linear solve, exterior ranks and the needed extension tests. The construction of $E(t)$ depends on $f,g$ and commutes with tensoring by a common flat twist. It is independent of $q$ and $h$. On $EN^{\pm1}$ the common twist induced by the first-factor involution cancels. The trace line is odd under that involution.

In the ambient product use $K=(2,2,2,2)$ for the *positive* hypersurface degree. A boundary means the ambient class in degree shifted by $-K$. The only nonzero coefficients of $P_0$ are the corners $\{0,2\}^4$ in lexicographic order with weights $(5,2,4,7,4,1,2,2)$ followed by the reverse. For degree $k$ take the lexicographic monomial indices $0\le i_j<|k_j+1|$ with dual exponent $-1-i_j$ on negative factors. For $b$ negative factors, retain $\sum i_j+b$ of the chosen sign parity. Sum a representative with its reverse weighted by $(-1)^{b+\text{swap bit}}$. Include a fixed representative once only if that weight is positive. This is the Koszul and two-chart convention of U4S, compare [Blesneag et al., §2.4](https://arxiv.org/pdf/1512.05322#page=12) and [Stacks, ordered cup and signs](https://stacks.math.columbia.edu/tag/01FP). The products use the upstairs trace. Dividing by four is irrelevant for ranks.

## 2. The obstruction and its cancellation

Use the small-eigenvalue complex in [U4Q §2](../../Sharp.md). Smoothly identify its clusters with the harmonic spaces at zero. The finite differential is $t B_t$ in grades one to two, with $B_0$ induced by the first variation. Off the clusters the inverse Laplacian gives a smooth contracting homotopy. This avoids claiming smooth kernel projectors at a jump. The required clusters have zero grades zero and three.

First solve in $EM^\vee$ exactly as in U4Q. The product with $a$ from $4-2$ onto $H^2(1-2)$ has rank three. Take the kernel vector $p$ with final three entries $(1,2,3)$ and its smooth lift $p_t$. Use $t p_t$ for the extension defining $F$. For the column $(z_t,e_t)$ adjoining $N$ the exact remaining condition is
$$
 D_{EN^\vee,t} z_t=-t p_t\smile e_t,\qquad e_t\in H^1(MN^\vee)\simeq\mathbb C^{16}.
$$
Represent $e_t$ by fixed harmonic representatives with varying coefficients.

In the complex for $EN^\vee$ at zero the only target group is $H^2(4-6)$ of dimension three, entirely odd. Its ambient multiplication has rank six from twelve to nine. The odd source consists of exactly two boundary classes in $5-6$, in degree $(-2,-4,2,0)$. Using [the three-boundary coefficient](../../ColorBlock.md), the odd matrix $C_0=[c\smile -]$ has rank two for each $(f+g,q)$. In particular, the onto argument for $q=0$ fails. Even inputs cannot hit the odd target. By openness on the two columns and parity on the clusters the actual $B_t$ has rank exactly two for all small $t$. This leaves a one-dimensional obstruction and a reverse arrow in the unrestricted problem.

Write $H_t(e)=\Pi_t(p_t\smile e)$ in the target cluster. At zero pair $p=(i,0,b,v)$ and $e=(j,k,l,w)$ with the dual boundary of $6-4$ at $(1,d,0,m)$. The conditions are
$$
 i+j=1,\qquad b=l,\qquad k=d,\qquad v+w=m .
$$
$H_0$ has rank three for all 192 $(f,g,h,q)$, witnessed by columns $(1,2,3)$ or $(1,2,4)$ in one-based order. Hence for any nonzero covector $\ell_t$ annihilating $\operatorname{im} B_t$, a prescribed $e$ is admissible at nonzero $t$ **exactly** when $\ell_t H_t(e)=0$. This is one independent linear condition. A fixed limiting $e$ outside that hyperplane at zero fails even the leading test. The verifier finds an offending basis column in every case. Belonging to the limiting hyperplane by itself would not establish the condition along the path.

Instead prescribe the odd initial $z_0=x$ with coefficients $(2,3)$ in the two boundary orbits of $5-6$. Keep these coordinates in the moving cluster. The leading equation for this prescribed value is the stronger $H_0 e_0=-C_0 x$, an affine space of dimension thirteen missing zero. With any smooth right inverse $J_t$ of $H_t$ solve by
$$
 e_t=e_0-J_t(H_t e_0+B_t x).
$$
This keeps $e_t$ nonzero near zero. The cluster equation is exact after dividing out $t$, and the complement of $z_t$ is obtained by applying the contracting homotopy to the complementary right side of the differential equation. There are no further block equations for a strictly forward filtration. The whole construction is smooth in $t$ and affine in $e_0$, with the thirteen free directions mapping isomorphically to $\ker H_t$ by continuity. Both adjacent extensions are nonsplit. Scaling the three factors by $(\delta^2,\delta,1)$ gives arbitrarily close representatives without changing their isomorphism class for $\delta\ne0$.

This is a fixed-complex-structure construction. The linearized **Atiyah** condition for varying the base is a separate contraction of the Kodaira–Spencer class with the bundle Atiyah class, valued in $H^2(\operatorname{End}V)$, see [Anderson, Gray, Lukas and Ovrut, §3](https://arxiv.org/pdf/1107.5076#page=12). Here the base tangent is zero and the extension solution is exact. Under the regularity hypothesis of [U4T §§4–5](../../JointCycle.md) one can say more for **marked filtered** deformations. The subbundle $E$ forces the base tangent to lie in the thirteen even directions out of twenty, and its local joint theorem requires the nearby base itself to stay on the even locus. Conversely the regular $E$ data lift over those thirteen parameters. The relevant split clusters in $EM^\vee, EN^\vee$ have constant dimensions there. In particular the six even rows of the $4-6$ ambient multiplication stay spanned and there are no odd entries from its even source. The fixed pivot minors for $p$ and $H_t$ persist. Continue $e_0$ in its affine constraint by a right inverse and use the displayed formula again. This lifts the filtered extensions over the even base parameters through the given point. This conclusion concerns holomorphy, without requiring constant pair counts under a base change. For unrestricted variations of $V$ this supplies a lower bound of thirteen on the dimension of the image on the base, equivalently an upper bound of seven on the Atiyah rank. A reverse arrow is available at the partially split point. We do not transfer the full no-reverse-arrow conclusion or the six-line tangent count of [U4T](../../ColorBlock.md) to these markings.

## 3. A second-order differential at the original $P_0$

The ambient $46$ gives three even classes in grade one. The shifted $16$ gives three odd classes in grade two. For $56$ the map between ambient grade-two groups sends the shifted $(i,0,0,j)$ to the unshifted $(0,d,l,0)$ with coefficient $P_0[i,d,l,j]$. Each space has dimension two for $q\ne0$. In the projected basis the matrix is $\operatorname{diag}(3,6)$ for $q=1$ and zero for $q=2,3$. Thus $q=1$ already has $h^1=h^2=3$, forced nearby by parity and semicontinuity.

For $q=2,3$ the shifted kernel contributes one even and one odd class in grade one. Its odd member $\theta$ has indices $(0,0,0,1)$ and $(2,0,0,1)$ with relative sign $(-1)^q$. The cokernel contributes two odd classes in grade two. This gives four even grade-one classes, one odd grade-one class and five odd grade-two classes. The even four persist. A first derivative cannot decide the fifth. We show it **drops on the fixed hypersurface**.

Work dually on $(EN)^\vee$. Its first compressed differential vanishes. Indeed $-16$ can reach only $-46$, with incompatible parities, and $-56$ can reach only $-16$, whose grade two vanishes. There is no grade-one $-46$. For $\beta\in H^1(-16)$ the second-order obstruction projected to $H^2(-56)$ is, up to a common sign,
$$
 [j\smile c+\beta\smile h],\qquad
 d j=\beta\smile a,\qquad d h=a\smile c.
 \tag{1}
$$
For this paragraph $h$ denotes a primitive. The first row correction is $-j$ and the order-two connection entry from 5 to 1 is $-h$ by integrability. These exhaust the entries in the stated component. The primitive ambiguities vanish since $H^1(-46)=H^1(1-5)=0$. First-order changes of the lifted row by another closed row do not change the answer since the first compressed differential vanishes. Thus a nonzero pairing of (1) with $\theta$ detects rank at least one at order $t^2$ in the finite cluster complex. In the original grade-one to grade-two map at most one class can be lost, by parity.

Here is the coefficient calculation. Use $d$ for the differential or, in a monomial index, the $y$ power of $a$. Write
$$
 \beta=(0,0,Z,W),\quad a=(0,d,S,T),\quad
 C=c_\partial=(0,n,O,p),\quad
 \theta_\partial=(i,0,0,1).
$$
Take boundary indices on negative factors of degrees $(0,-3,-8,1)$ for $C$ and $(-4,0,0,-4)$ for $\theta_\partial$. The first two inputs are ambient, in degrees $(0,-2,1,5)$ and $(0,1,3,-6)$. Put $P=P_0$ and omit cup symbols. Choose ambient primitives
$$
 d\Gamma=PC,\quad d j=\beta a,\quad d u=a C,\quad
 d h=a\Gamma+Pu,\quad d v=jC+\beta u .
$$
Here $\Gamma|_X$ represents $c$. The first two primitives exist by an acyclic $y$ factor. The third uses the vanishing of the shifted component of $a c$. The fourth exists because $a c$ vanishes on $X$ and the ambient $H^2(1-5)$ injects there by the shifted degree $(0,-2,-5,-5)$. The last right side is closed and its degree $(0,-4,-4,0)$ has no grade three. Consequently
$$
 j\Gamma+\beta h+Pv
$$
is closed upstairs on the ambient product and restricts to (1). Its pairing with the shifted $\theta_\partial$ uses the ordinary ambient trace. The comparison to Dolbeault cochains is as in [U4Q §4](../../Sharp.md), using the ordered total resolution, the signed Leibniz rule and the vanishing of the indeterminacies. In particular one cannot treat the boundary $c$ as an ambient grade-one class. The ambient vanishing criteria of [Gray, §3](https://arxiv.org/pdf/2406.19191#page=8) do not automatically imply vanishing here.

The only possible polynomial coefficient is
$$
 P[i,Y,Z',D],\qquad Y=1+n-d,\quad Z'=O-Z-S,\quad D=2+T-p-W.
$$
It is zero off the corners. Using the ordered Čech differential $1-0$, the remaining multiplier is
$$
 (1-2d)\left([W\le1]-[D=0]\right). \tag{2}
$$

To derive (2), project the output onto overlaps in $y,z$ and the chart-zero value in $w$. First integrate $\Gamma,j,u$ in $y$ when possible. A one-cochain of degree $-1$ with exponent $e$ has primitive $(-1,0)$ if $e\ge0$, otherwise $(0,1)$, with the monomial understood. In $u$ the $y$ degree is $-2$ and only the $y$-integrated contribution is needed. On the required corner support, $d\ne n$. The chart-zero coefficient is $-[d>n]$ and the chart-one coefficient is $[d<n]$. Terms still on a $y$ overlap after this step have no effect below, using the $y$ projection first for $h$.

* $j\Gamma$ has overlaps $z,w$ and misses the projection.
* In $a\Gamma+Pu$ the $z,w$ component projected on $y$ has coefficient $[Y>n]-[d>n]=1-2d$ after removing $P$. The first term includes the sign from moving $a$ past the $z$ overlap. To obtain $h$ integrate next in $w$, with a minus from the preceding $z$ overlap. The $w$ exponent is $1-W$ in degree $-3$. Only a chart-zero primitive contributes to $\beta h$, hence the contribution $(1-2d)[W\le1]$.
* In $jC+\beta u$ the three-overlap coefficient is $-[d=1]+[d\le n]=1-2d$ on the same support. Here $j$ is evaluated at the first $y$ vertex and $u$ at the last. Integrate in $w$ first for $v$. Its degree there is zero and exponent $1-D$, equal to $1$ or $-1$. The chart-zero coefficient is therefore $-(1-2d)[D=0]$.

Only terms with $Y=0,2$ enter this projection, so $n=d$ is absent. The verifier also evaluates the five expanded terms by ordered tensor contractions, varying the homotopy order and vertex projection. The preceding convenient primitives may be chosen independently at each step.

Projecting (2) gives a nonzero first test entry for each of the 32 triples $(f,g,q)$ in question. For $(0,0,2)$ it is $15739/35$. Hence $h^1(EN)=h^2(EN)=4$ for small nonzero $t$. This step uses neither a more general equation nor a maximal-rank hypothesis.

## 4. Exterior-square connecting map

The $c$ test from $15$ to $14$ in U4Q has nonzero determinant. Thus $\wedge^2 E$ has grades $(0,3)$ and the three dual rows lift from one ambient $-45$ and two ambient $-15$ rows. The three even input columns of $46$ lift for every $q$ above. The acyclicity of $EM,MN$ identifies the connecting map with
$$
 \partial_t:H^1(EN)\longrightarrow H^2(\wedge^2 E),\qquad
 H^1(\wedge^2 W)=\ker\partial_t .
$$
The leading minor from those lifts is $t^2$ times the determinant below up to a fixed nonzero normalization. For $u=(0,j,b,v)$ of $46$ and the boundary $(0,l,k,0)$ of $x$, its first row uses $(0,d,0,w)$ of $-45$ and coefficient
$$
 [l=d+j][k=b][v=w].
$$
The other two rows use $(0,0,n,w)$ of $-15$ and $a=(0,d,S,T)$, with coefficient
$$
 [l=d+j][T=v+w][S+k=b+n+1]([S\le b]-[S>n]).
$$
These are the two primitives of U4Q §4, used with characters $f+g+q$ for $46$ and $q$ for $x$. The row in the acyclic $EM$ block attached to $-15$ is $O(t^2)$ because the first image of $p$ lies in $L_4$. The first change in $z_t$ cannot hit a $-15$ row on a $46$ column. Thus varying $e_t$ as above makes no change to the leading determinant. The chart ambiguity adds multiples of the first row.

All 48 leading minors are nonzero for $x=(2,3)$. For $f=g=0$ the residues modulo 1009 in order $q=1,2,3$ are $659,401,146$. The affine construction gives the same conclusion uniformly for $e_0$ in any fixed bounded part of its affine space, by smoothness on compact sets. Thus $\partial_t$ is onto. The table follows by the exact sequences and $H^\bullet(WR)=H^\bullet(NR)$ with only three classes in grade two. For comparison $q=0$ with the original $x=(1,0,0)$ gives U4Q's single pair. Its first determinant again equals $-333912/875$.

The stability proof [U4Q §5](../../Sharp.md) applies verbatim to the graded factors. In particular, at the wall a proper saturated subobject of degree zero can involve only initial segments of the filtration, because a missing predecessor would split an adjacent extension away from codimension two and hence globally. The degrees of $E,M,N$ after displacement are $-\sigma,-\sigma,2\sigma$. Other subsheaves have a discrete negative gap initially and a uniform upper degree bound at a nearby fixed endpoint for fixed factors. Thus a small positive displacement works uniformly in the final extension. This argument requires the forward filtration and does not constrain another component reached by reverse arrows.

## 5. Weak pairs with the same $p$ and $x$

Write $m=[r\ne0]$ and $n=[s\ne0]$. In U18 the two bits were equal. The $15R$ character is now $r$, the $16R$ character $s$. Use [U18 §§1–4](../../WeakPairs.md) for the line degrees, signs and contraction formulas. The $c$ isomorphism on $25R\to24R$ and the corresponding $p$ isomorphism on $25R\to45R$ use $o+q$ wherever U18 used $o$. Their determinants remain nonzero. In particular $EMR$ is acyclic at small nonzero $t$, and $MNR$ is acyclic. The limiting source $U$ is the kernel of the $a$ map $A_R$ on the six $46R$ columns of character $f+s$. That map has rank $3-n$. By the unchanged parity argument,
$$
\begin{aligned}
 h^1(ENR)&=3+n,\quad H^1(ENR)\text{ limits to }U,\\
 (h^1,h^2)((\wedge^2 E)R)&=(m,3+m),\\
 w&=m+3+n-\operatorname{rank}D_t,\qquad
 D_t:H^1(ENR)\longrightarrow H^2((\wedge^2 E)R).
\end{aligned}
$$
Hence $w\ge\max(m,n)\ge1$. For $q=0$ these formulas reduce to U18's $w\ge m$ and $w=3+2m-\operatorname{rank}D_t$.

**Three freely assignable rows.** The first three dual rows come from $-45-R$ of character $f+r$. In lifting to the dual exterior square of $F$ their extra components limit to a basis from $-24-R$ of character $o+q$. Indeed the $t$ in the forcing term cancels the $t$ in the invertible small block, and the two isomorphisms above identify the limit. Thus besides the direct $x$ term they see, up to an invertible row transformation,
$$
 G(e)|_U,\qquad G(e): H^1(46R)\to H^2(24R),\quad u\mapsto[e\smile u].
$$
Here $e$ has character $h+f+g+q$. Its first-coordinate contraction is equality of the two indices as in U18. The augmented map
$$
 (e,Z)\longmapsto (H_0 e,G(e)+Z A_R),\qquad Z\in\mathbb C^{3\times(3-n)}
$$
has rank 21 in all 768 cases. Since the rows of $A_R$ span the annihilator of $U$, this says $e\mapsto(H_0e,G(e)|_U)$ is onto. On the affine space of §2 the three limiting rows are therefore arbitrary.

The three **actual** rows at fixed small $t\ne0$ remain an affine function of the thirteen parameters, with onto linear part. Choose a fixed nonsingular minor at zero and invert it nearby. This gives an affine section over all matrices of the top three rows, uniformly bounded on any fixed ball. The color computation stays valid on this bounded section. When $m=0$, $n=1$ and choosing any rank zero through three now gives $w=4,3,2,1$.

**Four columns and a fourth row.** If $m=n=1$, the extra row from $-15-R$ has zero leading contraction with $p$. As in U18 §3 its extra component in the $M$ direction has zero limit. Subtracting $t$ times a fixed combination of the first three lifted rows kills the derivative of that component at zero. The derivative of the fourth pairing is now independent of the free $e_0$ up to the direct $x$ row ambiguity. On $U$ it is represented modulo the three direct rows by
$$
 [l=d+j][T=w+v][S+k=b+1]\big([S<b]-[S>0]\big)
$$
for $a=(0,d,S,T)$, $u=(0,j,b,v)$ of $46R$, $(0,0,0,w)$ of $-15-R$ and $x_\partial=(0,l,k,0)$.

For $q=2,3$ there is a point that cannot be handled by simply invoking absence of $k=1$. Terms with $S=b$ in the input equation have a $z$ overlap of exponent $-1$ in degree $-2$. Their fourth-factor cohomology cancels on $\ker A_R$. Solve any remaining exact part in the fourth factor. It still has the $z$ overlap, so its product with the extra row vanishes in the ordered complex. The **row** primitive still contributes its $-[S>0]$ term even when $S=b$. The six rows formed from $A_R$, the three direct $x$ contractions and this extra row have nonzero determinant for every such tuple $(f,g,q,s)$ with $s\ne0,q$. Thus the derivative is nonzero on $U$ regardless of the direct row ambiguity. Prescribe the actual top rows of rank $d=0,1,2,3$ with span avoiding the fixed nonzero derivative. Dividing the last row by $t$ and taking the limit gives actual rank $1+d$. This realizes $w=4,3,2,1$.

**Three columns and a fourth row.** If $s=0$, then $(m,n)=(1,0)$. A test of independence from three direct rows on three columns would be inappropriate. At fixed $t$, on the bounded affine section the full matrix has the form
$$
 \begin{pmatrix} X\\ a_t+L_t X\end{pmatrix},
 \qquad X\in\mathbb C^{3\times3},
$$
with $L_t$ linear. For $d=1,2,3$ choose a $d$-plane of row vectors containing $a_t$. Require the three rows of $X$ to lie there, and project $L_t X$ to its quotient by that plane. Setting this projection to zero imposes at most $3-d$ homogeneous equations on $3d$ variables. For $d=1$ a nonzero solution suffices. For $d=2$ use the first two rows and set the third to zero. A hyperplane in two-by-two matrices contains an invertible matrix, since after row and column basis changes any single nonzero linear functional is a single entry or the trace. For $d=3$ choose $X$ invertible. Scale these solutions to norm one. The whole matrix has rank $d$ and the section remains bounded regardless of how the plane varies with $t$. This realizes $w=3,2,1$. No claim about rank zero in this case is needed.

## 6. Evidence, adverse tests and limits

Run `python -IBO verify.py` with Python 3.10 or later. The [host replay](verify.py) uses the standard library. It solves the regular direction and first extension over the rationals, checks the affine obstruction and a forbidden fixed $e$, and evaluates the new second-order coefficient both directly and through tensor Čech homotopies. The homotopy calculation treats the $x$ exponent as a tag, uses the ordered two-vertex cup on the other three factors and expands $j\Gamma+\beta h+Pv$ into five terms. It varies the integration order and chart projection. Omitting $a$ or $x$ kills the exhibited color determinant as a control. In the weak test it checks the augmented matrix and the restriction to the right kernel of $A_R$, as well as changing both ambiguous row powers to the opposite chart. Two $q=0$ weak determinants reproduce U18's residues $436,192$.

A fresh offline [PCP-OS calculation](U20_Forward.c) reconstructs the signed monomial orbits and solves for $p$ by Cramer's rule using the six reduced entries of $a$ as inputs. It changes the chart for the color test, evaluates (2) directly and uses augmented matrices for the weak extension. Each of the 64 [serial rows](logs/U20_Forward.serial) lists $f,g,q$, the leading color determinant and the three second-order entries (zeros where unused). For each $h$ it gives the first-extension pivot determinant and two $H$ minors, followed when $q\ne0$ by four weak augmented determinants in increasing $s$, inserting a six-row determinant after each relevant $s$ at $h=0$. The [receipt](logs/U20_Forward.json) records the measured kernel and application hashes and emulator exit. The host checks the receipt, compares every field and rejects 2,084 changes to payload length, order or numerical values.

A nonzero minor modulo 1009 with unit denominators certifies the corresponding rank lower bound in characteristic zero. The two computations share a machine, geometry and conventions. Neither is an independent theorem prover for the analytic comparison of complexes, the base regularity or stability. The pair counts are attained values for the stated construction, without an assertion about a general deformation, mass generation or full physical consistency.
