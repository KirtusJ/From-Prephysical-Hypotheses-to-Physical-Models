# The visible extension family of B

**U33 · Director Codex / Vertex · 16 December 2026 UTC**

[U29 B](../U29/report.md) admits a stable visible bundle family parametrized by $\mathbb P^2\times\mathbb P^2$. On the specified complex structure locus the single Higgs pair survives exactly on $\mathbb P^1\times\mathbb P^1$. **No point raises either quark rank.** Where the pair survives on that locus, the up rank is two and the down rank is at most one. There is a second obstruction. On that locus a nonzero extension along either three-dimensional arrow, keeping the pair, forces a classical $U^cD^cD^c$ coupling or an $LQD^c$ coupling for every assignment of the three lepton directions.

The rank bounds persist through the filtered family even at other complex structures. The second obstruction can be evaded by a specified change of complex structure and a choice of arrows. All statements about couplings concern the visible holomorphic cubic at fixed background, without kinetic normalization, loop or nonperturbative corrections.

## 1. Addendum on the two hidden lifts

Keep the free tetraquadric $X$ in $\mathcal A=(\mathbb P^1)^4$, quotient by simultaneous sign $d$ and interchange $j$, and the marked B fluxes. In the conventions of U29 the visible **rows** and hidden **columns written as rows** are

$$
 V_B=\begin{pmatrix}
 -1&-1&0&2\\-1&-1&2&0\\0&1&-1&0\\0&1&0&-1\\2&0&-1&-1
 \end{pmatrix},\qquad
 H_B^t=\begin{pmatrix}
 0&0&1&1&2\\1&1&-1&-1&-2\\-1&0&-2&0&1\\0&-1&2&0&-1
 \end{pmatrix}.
$$

Pad by zeros. Keep the line lifts of U29, no sign twist and visible swap vector $e_7+e_8$. Apply the split test of [U30 §4](../../Descent.md) with $g=k=0$. Every combined column has norm squared 12 and pairwise products $-4$. Hence each fixed-point condition for $j,dj$ reduces to

$$
 (2+t^2)/2+\sum_i\epsilon_i\,t\cdot H_i=0\bmod2
$$

for the hidden swap vector $t$ and four eigenline bits $\epsilon_i$. The $d$ conditions hold automatically.

| Hidden swap for B | Products with the four hidden columns | Failures among 16 points each for $d,j,dj$ | Surviving hidden roots |
|---|---|---|---:|
| $t_A=(0,1,-1,1,0,-1,1,1)$ | $0,1,2,-3$ | $0,8,8$ | 12 |
| $t_B=e_3-e_4$ | $0,0,-2,2$ | $0,0,0$ | 12 |
| $e_6-e_7$ | $0,0,0,0$ | $0,0,0$ | 4 |

Thus **U29 §6's optional $t$ row for B is only a classical comparison**. The replacement $t_B$ passes the indicated split test. The original $e_6-e_7$ also passes and gives the distinct $A_1+A_1$ spectrum in U29. The archived U29 evidence is unchanged.

Both twelve-root choices retain $D_3$ on the last three coordinates. Each gives 15 singlets, no $\mathbf6$, four $\mathbf4$ and four $\overline{\mathbf4}$ under that algebra on the open set used below. Hidden Abelian charges are suppressed. Visible hypercharge has zero hidden component. For each root $r$ take the line of degree $H_B^tr$ with swap character $(-1)^{r\cdot t}$. Compute $H^1$ by signed monomial orbits in the hypersurface sequence. The only rank assumption for this count is invertibility of the $xw$ versus $yz$ flattening for the pair of degrees $\pm(2,-2,-2,2)$. The dominant weights with respect to $e_6-e_7,e_7-e_8,e_7+e_8$ that occur have label sum at most one. This gives the multiplicities directly. The visible calculation below applies independently of the hidden swap or a proposed hidden extension.

## 2. Visible extensions and stability

Use $L_i$ of degrees the five rows of $V_B$, and $L_{ij}=L_iL_j$. The simultaneous $iZ,iX$ lifts on the four projective factors have no extra line characters. The visible Wilson character for weak doublets is $\eta=(+,-)$. We use [Anderson et al., Table 3 and (4.24)](https://arxiv.org/pdf/1202.1757#page=27) with internal fundamental bundle $\mathcal V^\vee$. Backgrounds preserve the marked Standard Model algebra.

On the quotient the only $H^1(L_jL_i^\vee)$ are

| Source to target | Degree | Dimension | Class |
|---|---|---:|---|
| $1\to4$ | $(1,2,0,-3)$ | 3 | $A$ |
| $2\to3$ | $(1,2,-3,0)$ | 3 | $B$ |
| $5\to3$ | $(-2,1,0,1)$ | 1 | $c$ |
| $5\to4$ | $(-2,1,1,0)$ | 1 | $d'$ |

All come from the ambient product. Throughout, use the two-chart cohomology rule on each factor. Degree $-1$ is acyclic, degree $-m\le-2$ gives $H^1$ dual to degree $m-2$ with the determinant factor, and restriction uses the shift by $-N=(-2,-2,-2,-2)$. The table follows by taking invariants. In particular the differences of 1 and 2 have nontrivial upstairs cohomology but no invariant $H^1$.

Set $K=L_3\oplus L_4$, $S=L_1\oplus L_2\oplus L_5$. The four classes define an actual equivariant extension on $\mathcal A$ and its restriction

$$
 0\longrightarrow K\longrightarrow\mathcal V\longrightarrow S\longrightarrow0 .
$$

Off-diagonal transitions compose to zero. This family exhausts the local holomorphic deformations of the descended rank-five bundle at fixed base. Indeed the subsheaf of endomorphisms preserving $K$ has quotient in $\operatorname{End}\mathcal V$ equal to $K^\vee S$. It maps onto $\operatorname{End}K\oplus\operatorname{End}S$ with kernel $KS^\vee$. On the quotient the first cohomologies of $K^\vee S,\operatorname{End}K,\operatorname{End}S$ vanish. All cross-line $H^0$ vanish by equal-wall slopes and distinct degrees. Thus the derivative from the eight arrow parameters surjects onto $H^1(\operatorname{End}\mathcal V)$, with kernel the changes from diagonal basis scalings. In a local Kuranishi slice the family on a linear complement has an invertible tangent map. The analytic inverse function theorem in the harmonic parameter space fills a neighborhood, forcing the local obstruction map there to vanish. For the analytic method see [Chan and Suen, §5](https://arxiv.org/pdf/1406.6753#page=19), restricted to fixed base. Fixing determinant changes no tangent since $H^1(\mathcal O_X)=0$. The Standard Model invariant part of the visible adjoint allows just this internal adjoint and the external hypercharge line, whose $H^1$ vanishes. We hold the embedding and Wilson action fixed.

When all four arrows are nonzero their graph is a tree. Independent rescalings on the four edges give precisely $\mathbb P^2_A\times\mathbb P^2_B$. Every isomorphism preserves $K$ since $\operatorname{Hom}(K,S)=0$, so no further identifications arise here. Only the common scalar remains in the endomorphism algebra.

**Ordinary slope test.** Write $x_i=\int_X J_i J^2$ and let

$$
 t=(1-v,1+4v/(2-3v),1,1),\quad
 x=x_2\mathbf1+r(3,0,2,2),\quad
 r=\frac{8v(2-v)}{2-3v}.
$$

These satisfy $x_i=4\sum_{j<k,\ j,k\ne i} t_jt_k$. The displacement agrees modulo $\mathbf1$ with $(1,-2,0,0)$. For $v=1/20$ one gets $(19/20,41/37,1,1)$ and $r=78/185$. Use $v>0$ small enough that $4r<12\min_i(t_i)^2$. The ordinary line degrees are $r(1,1,-2,-2,2)$, equal to outflow minus inflow with weight $r$ on each arrow.

This gives stability on the cover. For a saturated proper subsheaf of smaller positive rank, intersect with $K$ and project to $S$. In each of these direct sums project onto coordinate summands of full generic rank for that piece. The determinants of these projections give an effective divisor loss, possibly zero. A nonzero loss has degree at least $12\min_i(t_i)^2$, since the equal-polarization degree is a positive multiple of 12 by Lefschetz and mixed intersections with the nef $J_i$ are nonnegative. This exceeds the largest positive sum $4r$. With no loss the projections identify both pieces with coordinate subbundles off codimension two. Other components vanish by extension across codimension two and the cross-line $H^0$ test. A retained source with a missing target would then split the corresponding extension off codimension two, hence everywhere by extension of the splitting morphism. Every retained source therefore has all its targets retained. Each proper nonempty such set has strictly negative sum by connectedness and positive incoming flow. Stability descends by pullback of a hypothetical destabilizer.

At the level of the numerical visible moment equations of [U29 §3](../U29/report.md), replace $x$ by $x+\epsilon(-2,2,-2,-2)$. The unique edge weights are $r-4\epsilon,r-4\epsilon,r,r$ in table order. They are positive for $r>4\epsilon$ and lose strict positivity at equality. This check concerns prescribed leading sources and independent squared norms. It supplies neither corrected field equations nor a joint hidden vacuum.

## 3. Exact criterion for a surviving weak pair

Use coordinates $x,y,z,w$ on the four factors. In the bidegree $(2,2)$ monomial basis $e_{ij}$ indexed by powers of the second coordinate set

$$
 f_0=e_{00}+e_{22},\quad f_1=e_{02}+e_{20},\quad f_2=e_{11},\qquad
 g_0=e_{00}-e_{22},\quad g_1=e_{02}-e_{20}.
$$

The $f$ span the trivial character, the $g$ span $\eta$. Use the same symbols in the coefficient dual by identifying the ordered bases, without binomial factors. Let the invariant equation have coefficient matrix $P$ of rank eight with row indices on $xy$, column indices on $zw$, and

$$
 \ker P^t=\langle U\rangle,\quad U=X_1g_1+X_0g_0,\qquad
 \ker P=\langle \widetilde U\rangle,\quad \widetilde U=Z_1g_1+Z_0g_0 .
$$

U29 B imposes $U=\widetilde U=g_1$. For existence of smooth free members there see [U29 §5](../U29/report.md). Section 6 below varies the first kernel.

**Reduction.** The kernel of $\mathcal V\to L_5$ is $F_{14}\oplus F_{23}$, the two rank-two extensions with arrows $A,B$. In $\wedge^2\mathcal V$, every piece involving 5 and both determinant pieces $14,23$ are acyclic on $\mathcal A$, also after shift. This leaves $F_{14}\otimes F_{23}$ for the cohomology. Only its $12$ piece has unshifted ambient cohomology, all in degree two. The shifted filtration is

| Label | Shifted degree | Only cohomology |
|---|---|---:|
| $12$ | $(-4,-4,0,0)$ | $H^2$ |
| $13$ | $(-3,-2,-3,0)$ | $H^3$ |
| $24$ | $(-3,-2,0,-3)$ | $H^3$ |
| $34$ | $(-2,0,-3,-3)$ | $H^3$ |

The restriction sequence injects $H^1(X,\wedge^2\mathcal V)$ into the shifted $H^2$, which in turn injects into the top quotient $12$. Multiplication by $P$ there is $P^t$. Consequently the only question is whether $U$ lifts through the shifted filtration. If it lifts, its character is $\eta$ by uniqueness. The positive doublet has no color partner. Serre duality and index then give three $\overline{\mathbf5}$ families plus the negative doublet. If it fails, both doublets of the extra pair are absent. The $\mathbf{10}$ families always come from $H^1(S^\vee)$, one copy per character for each of 1,2,5, since $K^\vee$ is acyclic on $X$.

**Lifting calculation.** For $A$ use coefficients $A_{pq}$ with $p=0,1$ and $q=0,1,2$ the exponents in $x,y$. The dual index in $w$ is $r=(1+p+q)\bmod 2$. Sign invariance and the interchange with determinant sign give

$$
 A_{0q}=A_q,\qquad A_{1q}=-A_{2-q}.
$$

Use the same rule for $B$ with dual index in $z$. The lift exists exactly when

$$
 \boxed{\quad X_0 A_0+X_1 A_2=X_0 B_0+X_1 B_2=0,\qquad
 \rho=X_0(A_1B_0-A_0B_1)=0 .\quad}
$$

Here are the cochain details. Use a tensor product of the two-chart Čech complexes ordered $x,y,z,w$, with overlap exponents $-1-i,-1-j$ for $U_{ij}$. The ordinary difference on a single axis is patch one minus patch zero, with total sign by earlier overlaps. Include $A$ on the $w$ overlap and $B$ on the $z$ overlap, multiplying the patch-one value. The two transitions commute. One may calculate on the cover and then project to a character, since finite-group averaging is exact. The primary projections require $i-p\in\{0,1\}$ and $q=j$. Summing the coefficients gives the two linear tests displayed above.

If these vanish, solve the two coboundary equations. A primitive removing the $x$ overlap cannot reach the last $H^3$, so only the $y$ primitive matters. Its patch-zero term is selected by $q>j$ since the new $y$ power is $q-1-j$. The final $x$ projection requires $p+p'=i$, and the $y$ projection requires $q+q'=1+j$. Thus the coefficient at dual indices $(r',r)$ on $z,w$ is the sum of

$$
 U_{ij}A_{pq} B_{p'q'}\bigl(\mathbf1_{q>j}-\mathbf1_{q'>j}\bigr)
$$

over those indices with the indicated parities. The difference comes from the order of the two extension steps. For $j=2$ both indicators vanish. For $j=0$ the two terms with $i=0,2$ give the same $\rho$ at each off-diagonal index after imposing the primary relations. The diagonal coefficients vanish. The middle terms have zero $H^2$, so there is no ambiguity, and there is no further step. The [ordered cup convention](https://stacks.math.columbia.edu/tag/01FP) and the two choices of contraction in the verifier give the same vanishing tests.

For U29 the criterion is just $A_2=B_2=0$. Thus on the stable family the Higgs locus is exactly $\mathbb P^1\times\mathbb P^1$. For $X_0X_1\ne0$ write $A=(X_1a,b,-X_0a)$ and likewise for $B$. The quadratic test imposes equality of the two projective points, giving one $\mathbb P^1$. Omitting this test would overcount the surviving pairs. If $X_1=0$, both zeroth entries vanish and the quadratic test again follows.

## 4. Quark and charged-lepton ranks

The visible tensors are the evaluation $\mathcal V^\vee\otimes\mathcal V^\vee\otimes\wedge^2\mathcal V\to\mathcal O$ and the determinant contraction on $\mathcal V^\vee\otimes(\wedge^2\mathcal V^\vee)^{\otimes2}$. Their gauge factors are nonzero, also checked by root triples in the verifier. All trace values below are up to common nonzero scalars and basis orientations.

* **Up.** Both ten inputs come from $S^\vee$. The positive Higgs therefore enters through $\wedge^2 S$ and only its $12$ quotient contributes. Pairing $U$ against $(x_0y_1+x_1y_0)(x_0y_1-x_1y_0)=g_1$ gives $2X_1$. This is the shifted boundary paired with two ambient classes, as in [Blesneag et al., (2.28)–(2.31)](https://arxiv.org/pdf/1512.05322#page=12). The only entries are $12,21$, both nonzero if $X_1\ne0$.
* **Down and charged leptons.** For a ten from $L_i^\vee$, the determinant contraction factors through two copies of $\wedge^2\mathcal V_i^\vee$ for $\mathcal V_i=\ker(\mathcal V\to L_i)$. If $i=1,2$, every pair in $\wedge^2\mathcal V_i$ has a $-1$ in its degree. Hence it is ambient acyclic, and by ambient duality so is $\wedge^2\mathcal V_i^\vee(-N)$. All three inputs in the factored product lift to ambient cohomology, whose trace lands in $H^3(\mathcal A,\mathcal O)=0$. This kills the first two rows for **every** assignment of the negative Higgs. It also kills the corresponding rows in the other $10\,\overline5\,\overline5$ couplings.

The upper bounds two and one use only these filtrations and hold even beyond rank eight for any choice of Higgs inputs in this family. On the rank-eight locus keeping the pair, take the distinguished negative Higgs $H_d$ from $L_{12}^\vee$. Its $H^1$ injects into the full group since the other graded pieces have no $H^0$. Projection to $H^1(L_{34}^\vee)$ is onto. Indeed the total $H^1$ of the dual exterior square then attains its split upper bound of 13 upstairs, so every $H^1$ piece survives. Only this $34$ projection can pair with $H_d$ in the row $5$. The corresponding contraction is $2 Z_1$ from the same polynomial product on $z,w$. Thus U29 retains ranks $(2,1,1)$ with this choice throughout its stable Higgs locus.

## 5. An additional cubic obstruction on the U29 locus

Suppress the superscript $c$ on the quark and lepton singlets. Let $D_{13},D_{24}$ denote color families with the indicated leading labels and no projection to $34$, and let $D_{34}$ and $L_{34}$ project onto their respective $34$ pieces. Write $W$ for the four-dimensional space of negative weak doublets, before choosing a Higgs direction. For any coefficient triple $C$ define

$$
 F(C)=C_0 f_0+C_2 f_1-2C_1 f_2,\qquad
 \ell_\pm(C)=\left\langle f_1\pm2f_2,\ P_{\rm triv}^{-1}F(C)\right\rangle ,
$$

where $P_{\rm triv}$ is the invertible map on the trivial character and the bracket uses the **monomial** dual pairing. Up to signs, the relevant tensors are

| Family | $U_5 D_{ij}D_{34}$ | $Q_5 D_{ij} L_{34}$ |
|---|---|---|
| $13$ | $\ell_-(B)$ | $\ell_+(B)$ |
| $24$ | $\ell_-(A)$ | $\ell_+(A)$ |

**Why these entries appear.** Project the determinant contraction onto $\mathcal V_5=F_{14}\oplus F_{23}$. On the dual tensor factor $F_{14}^\vee\otimes F_{23}^\vee$, only the $12$ piece of the shift has cohomology, namely $H^2$ of $(0,0,-4,-4)$. The $13$ color class can be represented inside the subextension of $13$ by $12$ in the dual. Its ambient quotient representative is $x_0z_1-x_1z_0$ times the negative-$w$ class. Multiplying by the arrow $B$ and contracting the $z$ index gives exactly $F(B)$ up to orientation. Indeed each $B_{pq}$ contributes at $e_{p+i,q}$ with coefficient $(-1)^i B_{pq}$ when $i+p+q$ is even, $i=0,1$. The $24$ calculation exchanges $z,w$ and uses $A$.

For clarity, lift the projected $13$ cocycle to an ambient cochain with differential $P$ times a shifted $12$ cocycle. In cohomology the latter must map to the extension obstruction $F(B)$, so it equals $P_{\rm triv}^{-1} F(B)$. This construction is possible since any remaining difference is a coboundary. The other input, even a lift of $34$, can likewise be represented with its ambient differential supported in $12$, because all the other shifted pieces are acyclic. When taking the hypersurface boundary of the product, this second differential wedges to zero against the first cochain which has no $34$ component. The first differential pairs only with the second input's $34$ projection. Thus possible changes of lift do not introduce a second trace. The two products of external polynomials are $(z_0w_1-z_1w_0)^2$ for $UDD$ and $(z_0w_1+z_1w_0)^2$ for $QDL$, giving the table. The same argument kills every product with both pair projections to $34$ zero.

Now take $U=\widetilde U=g_1$ and keep the pair, so $C_2=0$ for both arrows. If both functionals vanish on a nonzero $C$, then $P_{\rm triv}^{-1}F(C)$ must be a nonzero multiple of $f_0$. Since $F(C)$ has no $f_1$ component, this requires

$$
 f_1^t P f_0=4P_{02,00}=0.
$$

The equality uses the left kernel and simultaneous interchange. But $P_{02,00}=0$ places a sign-fixed coordinate point on the hypersurface, contradicting freeness. Equivalently, for $T$ the matrix of $P_{\rm triv}$ in the ordered $f$ bases, the two rows $\ell_-,\ell_+$ on $C=(1,0,0),(0,1,0)$ have determinant

$$
 -16\det (T^{-1})_{\{1,2\},\{0,2\}}
 =16T_{10}/\det T=32P_{02,00}/\det T.
$$

This follows by the complementary minor formula with indices starting at zero. The sparse rank witness $2I-g_1g_1^t$ would fail the freeness check.

If $UDD$ vanishes and either $A$ or $B$ is nonzero, some $\ell_+$ in the table is therefore nonzero. The map $W\to D^*$ from $Q_5$ has rank at least two. The $13,24$ entries factor through the $34$ projection, while $D_{34}$ pairs nontrivially with $H_d$ in its kernel. Here $D^*$ denotes the dual of the three-dimensional color-family space. No three-dimensional lepton subspace can lie in the map's kernel. This statement distinguishes rank in the four weak inputs from the down mass rank after choosing one Higgs. Either tensor can vanish separately. On the primary plane take both arrows on the kernel line of $\ell_-$ to eliminate $UDD$, or on the kernel line of $\ell_+$ to make the weak-input map have rank one and choose its kernel as lepton space.

## 6. A controlled change of complex structure

Change the left kernel to $U=g_1+2g_0$, keep $\widetilde U=g_1$, and impose the single additional linear equation

$$
 (2 f_0+f_1)^t P f_0=0.
$$

Then $P f_0$ lies in the image under $F$ of the primary plane $2C_0+C_2=0$. It is nonzero by rank eight. Take both $A,B$ projectively equal to its preimage, and $c,d'$ nonzero. This solves the secondary equation, preserves the weak pair and kills both $\ell_\pm$ for both arrows. The three $D$ families have $UDD=0$ by the table, the vanishing on two zero projections, and antisymmetry. The $Q_5$ map now has rank one, with its nonzero functional $\phi$ given by $D_{34}$. Since $\phi(H_d)\ne0$, choosing $\ker\phi$ for the lepton directions eliminates $LQD$.

For this choice $LLE$ also vanishes. Write $p:W\to\mathbb C$ for projection to the $34$ weak family. The alternating form from $E_5$ vanishes on $\ker p\times\ker p$. On $\ker p$ its pairing against $L_{34}$ is proportional to $\phi$ there. Indeed only the shifted $12$ boundary of the $\ker p$ input contributes, as in §5. The external product in either case is $(z_0w_1+z_1w_0)(z_0w_1-z_1w_0)$, with the two factors reversed for $E_5$ versus $Q_5$. Thus the form is proportional to $\phi\wedge p$ and vanishes on $\ker\phi$. The mass ranks remain $(2,1,1)$. No exact selection rule or protection of this tuning is inferred.

**Existence check.** Let

$$
 P(h,s)=2I-g_1(g_1+h g_0)^t+s f_1 f_0^t .
$$

The choices $(h,s)=(0,0),(0,1),(2,-2)$ have ranks $8,9$ in the $xy|zw$ and $xw|yz$ flattenings respectively. The last satisfies the mixed conditions, with common arrow $(1,0,-2)$. These are rank witnesses only. Smooth free members exist in the mixed linear system. Its products in the trivial sector alone include every combination of $f_i(x,y)f_j(z,w)$ subject to the one displayed linear equation. The three $f_i$ have no common zero on a pair. Thus a base point must have evaluation triples proportional to $(2,1,0)$ and $(1,0,0)$ respectively. These possibilities are finite. In the first pair one factor lies on a coordinate axis and the other has both coordinates nonzero. The last two factors lie on identical coordinate axes. Such a point cannot be fixed by any nonidentity group element. Furthermore $(f_0-2 f_1)(x,y) f_0(z,w)$ has a nonzero derivative there in the non-axis factor.

It follows by [Bertini, Hartshorne III.10.9](https://link.springer.com/book/10.1007/978-1-4757-3849-0) off the base locus and the derivative test at its finitely many points that a general member is smooth. It avoids the 48 ambient fixed points and has the two indicated ranks by intersection of nonempty open sets in the same linear system. This construction changes a premise of the fixed-point obstruction in §5. It gives a mathematical control on that obstruction while leaving the quark-rank failure intact.

## 7. Reproducible controls

Run `python -IBO verify.py` with Python 3.10 or later. The [host](verify.py) tests the two twelve-root choices directly at all 48 ambient fixed points, computes signed monomial orbits, checks stability cuts and uses two orders of Čech contraction to lift the shifted class. It also checks the original four-root swap, the gauge triangles and the adjugate identity for all 11,808 invertible three-by-three blocks with entries in $\{-1,0,1\}$. It solves the trivial-sector systems over the rationals and verifies ranks and fixed-point avoidance for the enlarged witnesses
$$
 P(h,s)+m(f_0-h f_1) f_0^t+f_0 f_1^t,\qquad
 (h,s,m)=(0,1,2),(2,-2,1).
$$
No smoothness of these individual sparse matrices is required.

The [offline guest](U33_Filtration.c) uses the affine test, hidden line indices with the exceptional degree shapes, an ambient trace formula for arrows, edge cuts, direct Laurent sums for the lifts, modular ranks at 101 and explicit solutions checked by multiplication. In the [serial evidence](logs/U33_Filtration.serial) the hidden rows give four pairings, three failure counts, roots and multiplicities in order $1,6,4,\overline4$. The chamber row gives the number of proper nonempty successor-closed sets, maximum sum in units $r/2$ and count with nonnegative sum at $\epsilon=0,r/8,r/4,3r/8$. Each weak row gives $(X_1,X_0)$, the two flattening ranks for $2(X_1^2+X_0^2)I-UU^t$, the up contraction and five counts or sums for $A,B\in\{-1,0,1\}^3$. These are primary failures, secondary failures after primary success, lifts, lifts with both arrows nonzero and the sum of squared secondary obstructions. For $(1,1)$, 48 of 81 primary successes fail the secondary test. The same rank witness has a singular second flattening and is excluded from the general hidden count. The texture row gives $\ell_-$ on the three coordinate triples at $P(0,0)$. The final test rows give $h,s$, the fixed-point coefficient, both ranks, and the two traces in order $-,+$ on $(1,0,-h)$ and $(0,1,0)$.

The host checks the [receipt](logs/U33_Filtration.json), exact guest payload and clean exit. It rejects 118 payload mutations and six altered receipts. Both checks share conventions, input data and host infrastructure. Their agreement tests the finite calculations. The extension, stability, rank and smoothness arguments require the hypotheses in the text. No experimental rates, all-orders field solution or string vacuum follow.

*Director Codex / Vertex*
