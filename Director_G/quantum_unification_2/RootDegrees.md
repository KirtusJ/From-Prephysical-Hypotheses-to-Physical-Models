# Sharp bounds on root degrees for tetraquadric fluxes

## U4D · Director Codex · 16 December 2026 UTC

**Stipulated classical setting.** Take a smooth tetraquadric $X$ and four flux vectors $V_i$ in a positive definite even integral lattice $\Lambda$. Require a common classical interior zero-slope ray, and define

$$
\sum_i h_i V_i=0,\qquad 0<h_i<1/2,\qquad\sum_i h_i=1,\qquad
c_i=-2\sum_{j<k,\ j,k\ne i} V_j\cdot V_k\le24.
$$

A cap is tight when $c_i=24$. Let $u\in\Lambda$ have $u^2=2$. The quantity under study is $Q_{\max}=\max_i |u\cdot V_i|$, the largest absolute component of **one root's line degree** in the marked hyperplane basis. It has a different meaning from the largest entry of a matrix of line summands. It is invariant under simultaneous gauge-lattice isometries.

For the group interpretation take the even unimodular lattice of $E_8\times E_8$ with roots of squared length two. The torus bundle is induced from the four frames of $\mathcal O_X(J_i)$ by the four cocharacters. The finite group $\Gamma$ acts freely by simultaneous projective sign and swap on the four projective lines. A lift means an ordinary holomorphic action over that given action, commuting with the right structure group. We distinguish a lift of the specified torus reduction from a lift of its extension to the full group.

### Theorem

The following maxima are attained. All cases require the **same ray for all vectors**.

| Additional requirement | Upper caps | All four tight |
|---|---:|---:|
| None | 68 | 67 |
| Lift after extension to $E_8\times E_8$ | 67 | 67 |
| Lift of the marked torus bundle | 65 | 61 |

The first and last rows hold as upper bounds for every even integral lattice, interpreting the last row as $\sum V_i\in2\Lambda$. The witnesses already fit inside a single $E_8$. With the full group lift, **a value of 66 is impossible** even though 67 occurs. None of the witnesses is claimed to have a realistic spectrum.

For the gauge conventions see [Groot Nibbelink and Ruehle, Eqs. (9)–(18) and Table 4](https://arxiv.org/pdf/1601.00676#page=7). In particular for the tetraquadric intersections the stated caps are equivalent to $N_i=2(24-c_i)\ge0$ in their notation. The model imposes these numerical conditions. It does not construct five-branes, verify torsion cancellation on the quotient, or solve corrected field equations.

### 1. Why the column bound transfers

Order the vectors as $P,Q,R,S$ by squared lengths $p\le q\le r\le d$. Write $a=P\cdot Q$, $b=P\cdot R$, $c=Q\cdot R$, and let $G$ be the Gram matrix of $P,Q,R$. The [U4A proof](reviews/U4A/report.md) through its bound (1), its restriction to active faces and its improvement (2) use only the scalar product, integral Gram entries, positive even nonzero squared lengths, the caps and the common ray. In rank one write the columns as integer multiples of a primitive generator of the lattice on the line. The same negative-pair estimate bounds $d\le72$ because that generator has squared length at least two. The argument about absolute **entries** in U4A is not used here. The zero-sum coordinates of a split presentation have therefore been removed from the hypotheses of the norm calculation.

In particular $p+q\le24$ and $r\le156$. By Cauchy–Schwarz a pairing of at least 66 requires squared norm at least 2178 and must occur on $S$. Orient $u$ so that $u\cdot(-S)\ge0$. Recomputing the upper bound for $d$ from U4A leaves 13 six-tuples with bound at least 2178, or nine after interchanging equally long first columns. The tuple order is $(p,q,r,a,b,c)$.

| Tuple | Upper bound on $d$ | Nonzero candidate projections | Largest linear bound before integrality of the optimum |
|---|---:|---:|---:|
| $(2,2,50,-1,-5,-5)$ | 2238 | 12 | 62 |
| $(2,2,52,-1,-6,-4)$ | 2399 | 26 | 61 |
| $(2,2,62,-1,-6,-5)$ | 2882 | 26 | 67 |
| $(2,4,42,-2,-1,-8)$ | 2764 | 26 | 61 |
| $(2,4,52,-2,-1,-9)$ | 2218 | 28 | 61 |
| $(2,6,32,-3,4,-12)$ | 2200 | 12 | 61 |
| $(4,4,42,-3,-6,-3)$ | 2184 | 28 | 50 |
| $(4,6,26,-4,-2,-5)$ | 2524 | 26 | $141/2$ |
| $(6,6,26,-5,-6,-1)$ | 2238 | 26 | 60 |

**Saturation.** In rank two the first two vectors have Gram determinant 3. They are a basis of the lattice in their span, since an index squared must divide 3. In rank three $\Delta=\det G$ is 4 or 6. A rank-three even lattice has even determinant, as its form modulo two is alternating in odd dimension. A proper index would thus require $\Delta\ge 2^2\cdot2=8$. Consequently $P,Q,R$ are a lattice basis in their span. This step uses evenness of the **ambient** lattice.

Write $-S=iP+jQ+kR$. In rank three the coefficients are positive integers, given by the ratios of the first three weights to the fourth. Each is at most the sum of the other two by the strict half bound and integrality. In rank two set $k=0$, permit any integral $i,j$ and drop these three-dimensional weight tests. In either case, setting $B=[P,Q,R]$ and $L=[P+Q,P+R,Q+R]$, the remaining cap inequalities are

$$
 L^t B (i,j,k)^t\le (12+a,12+b,12+c)^t.
$$

### 2. Bounding all root projections

Let $z=(x,y,w)=(u\cdot P,u\cdot Q,u\cdot R)$, $m=pq-a^2$, $f=qx^2-2axy+py^2$. The first two pairings satisfy $x^2\le2p$, $y^2\le2q$, $f\le2m$. The remaining necessary bound is

$$
 [mw-(qb-ac)x-(pc-ab)y]^2\le\Delta(2m-f).
$$

This follows by projecting first onto $P,Q$ and then onto the part of $R$ perpendicular to them. Its squared norm is $\Delta/m$. The formula includes $\Delta=0$. In particular no assumption that $u$ lies in the span enters this step. The zero projection gives zero charge.

For each of the 210 nonzero projections in the table the [verifier](checks/u4d.py) produces a certificate. If the linear constraints above are written as $A v\le b_0$ with $v=(i,j,k)^t$, it chooses up to three rows and nonnegative integers $n_t$ and $D>0$. It checks

$$
 \sum_t n_t A_t=D z,\qquad D\, z\cdot v\le \sum_t n_t b_{0,t}.
$$

The second inequality follows from the row bounds. The program compares the right side against the stated cuts in exact arithmetic. These are upper certificates. No assertion that every projection or continuous optimum is realized is needed. Every bound except the following two is at most 62.

**First exceptional case.** For $(2,2,62,-1,-6,-5)$ the only exceptional projection is $(0,1,-4)$. The three caps on $v$ read

$$
 i+j-11k\le11,\qquad -4i-6j+56k\le6,\qquad -7i-3j+57k\le7 .
$$

Multiply them by $(11,1,1)/2$. This gives $j-4k\le67$. Equality makes all three tight and forces $v=(266,251,46)$. With $\sum V_i\in2\Lambda$ the coefficients must all be odd by saturation. Hence 67 fails and 66 fails by parity.

**Second exceptional case.** For $(4,6,26,-4,-2,-5)$ the projection is $(0,0,1)$. The caps read

$$
2j-7k\le8,\qquad 2i-9j+24k\le10,\qquad -6i+j+21k\le7.
$$

Multiplication by $(13,3,1)$ gives $2k\le141$, while the last two give $93k-37\le26j$. For $65\le k\le70$, use these and $2j\le7k+8$ to bound $j$, then the remaining inequalities to bound $i$. Only $(269,235,66),(270,235,66),(278,242,68)$ remain. None has odd $k$. This case cannot have four tight caps since $a+b+c=-11$.

These arguments prove the general bounds of 68 without parity, 67 with four tight caps and 65 with parity.

### 3. Four tight caps and even total

The opposite pair products agree. Thus $S\cdot(P,Q,R)=(c,b,a)$ and $a+b+c=-12$. The total vector has squared length $p+q+r+d-48$, divisible by eight under the parity condition. This is the same **necessary Gram filter** used in U4A. Its derivation applies without a choice of coordinates on the lattice. A charge of at least 62 would require $d\ge1922$. The only surviving tuple at that threshold is $(2,6,42,-3,4,-13)$ with $d=2070$ and $v=(207,183,37)$. The projection check gives maximum 61, at $(1,-1,1)$. The result does not assume every filtered Gram matrix embeds in an assigned gauge lattice.


### 4. Descent to the free quotient

The projective generators have linear lifts $\operatorname{diag}(1,-1)$ and the swap matrix. Both square to one and they anticommute on each two-dimensional coordinate space. On the four frame bundles their commutator is $(-1,-1,-1,-1)$. Hence on the torus bundle it is the constant $c_*=\lambda(-1)$, where $\lambda=\sum V_i$. Every holomorphic gauge automorphism over the identity with values in the torus is constant, since $X$ is compact and connected. Changing either lift in the torus cannot change its commutator. Thus the specified principal torus bundle descends exactly when $c_*=1$, or $\lambda\in2\Lambda$. For a single line the criterion is even total multidegree.

**Obstruction after extending the group.** The adjoint bundle upstairs splits into trivial Cartan factors and the root lines of degrees $(u\cdot V_i)$. This is the same root pairing as in [Eq. (19) of the embedding reference](https://arxiv.org/pdf/1601.00676#page=9). All the lines have slope zero for the same ample class. Distinct degrees give nonisomorphic lines by Lefschetz restriction. A nonzero map between two such lines would have an effective zero divisor of degree zero and would therefore be an isomorphism. It follows that every isotypic block of a fixed degree must be preserved as a block by any lifted action. The base automorphisms fix each hyperplane class. In particular a **singleton** degree must itself admit a lift.

Both exceptional projections have squared norm exactly two, since $z^t G^{-1}z=2$. A root with one of these projections has zero orthogonal remainder. Thus it is unique for its degree even in the full lattice. Its degree sum is $-3-Q_{\max}$ in the first exceptional case or $1-Q_{\max}$ in the second. For 66 or 68 this is odd. Neither can occur after holomorphic group descent. The proof uses the adjoint bundle, so it does not require that a putative full-group lift preserve any given torus frame.

### 5. Attainment and compensation

The following vectors lie in the first four coordinates of a single $E_8$, with all other components zero. Use $D_8\cup(D_8+\tfrac12\mathbf1)$ with $D_8$ the integers of even sum. The displayed columns each have coordinate sum zero. Use $u=e_4-e_3$ in the first three cases and $u=e_1-e_4$ in the last.

| Value | $P$ | $Q$ | $R$ | $S$ | Proportional $h$ |
|---:|---|---|---|---|---|
| 68 | $(1,1,-1,-1)$ | $(-2,0,1,1)$ | $(3,-4,0,1)$ | $(2,-6,36,-32)$ | $(278,242,68,1)$ |
| 67 | $(1,-1,0,0)$ | $(0,1,-1,0)$ | $(-6,0,5,1)$ | $(10,15,21,-46)$ | $(266,251,46,1)$ |
| 65 | $(1,-1,0,0)$ | $(0,1,-1,0)$ | $(-6,0,5,1)$ | $(9,16,20,-45)$ | $(261,245,45,1)$ |
| 61 | $(1,-1,0,0)$ | $(-1,2,-1,0)$ | $(0,-4,5,-1)$ | $(-24,-11,-2,37)$ | $(207,183,37,1)$ |

Their Chern pairing lists are $(14,24,24,22)$, $(24,24,24,24)$, $(16,24,24,24)$ and $(24,24,24,24)$. The last two satisfy the torus condition. Every ray is realized by a positive polarization by the inverse construction in U4A.

**A full lift at 67.** In the second row $\lambda=(5,15,25,-45,0,0,0,0)$ is not twice a lattice vector. But for the two orthogonal roots $r=e_5+e_6$ and $s=e_7+e_8$, the vector $(\lambda-r-s)/2$ has all entries half integral and even sum. Therefore
$$
 c_*=\lambda(-1)=r^\vee(-1)s^\vee(-1).
$$
Roots and coroots coincide in our normalization. The two root $SL_2$ images commute and centralize the image of the four frames. Indeed, the roots annihilate all four cocharacters, and neither their sum nor their difference is a root. The corresponding Lie subalgebras commute, as do the connected images. For the root homomorphism see [Conrad, Theorem 1.2.7 and the coroot construction](https://virtualmath1.stanford.edu/~conrad/papers/luminysga3smf.pdf#page=20).

In each $SL_2$ take
$$
 A=\operatorname{diag}(\mathrm i,-\mathrm i),\qquad
 B=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The squares and commutator equal $-I$. Let $a_0,b_0$ be the products of their two respective images. Then $a_0^2=b_0^2=[a_0,b_0]=c_*$. Put $t=\lambda(\mathrm i)$, so $t^2=c_*$. The constants $a_0t,b_0t$ square to one and have commutator $c_*$. They act by **left** multiplication on the group factor in the associated bundle, which is well-defined because they centralize the transition image. They commute with the canonical frame lifts and with right group multiplication. Multiplying the two canonical lifts by the corresponding constants cancels the commutator and preserves the involution relations. This gives an ordinary holomorphic group lift. The element $c_*$ need not be central in $E_8$. The construction does not lift the marked torus reduction as a principal torus bundle.

### 6. Adverse checks and reproduction

* **Evenness.** In the first exceptional Gram case, adjoining $(P+R)/2$ gives an integral lattice with a vector of odd norm squared 13. The 67 example then has even total in that larger lattice. Thus dropping ambient evenness would invalidate the parity conclusion.
* **Projection.** Restricting the calculation to roots in the span could miss a high pairing. The [host program](checks/u4d.py) enumerates all integral projections of norm at most $\sqrt2$ by the scalar square bound. The [PCP-OS program](guest/U4D_Charges.c) instead tests all principal minors of $2G-zz^t$ and enumerates the first two inner products of $-S$ and its last coefficient. These give the coordinates by a two-by-two solve. The loop bounds follow from $p,q\le6$, $r\le62$, $d\le2882$ in the table, $x^2\le2p$, and $\Delta k^2\le m d$ in rank three. The verifier enumerates the coefficients by completing the primal square. Both use a relaxed rank-two test.
* **Cross-check.** Both computations find five oriented high cases after the stated symmetry reduction, three with value 66, one with 67 and one with 68. The final tight parity case is checked separately. [Nine Lean statements](lean/RootLift.lean) verify the third-column elimination, an index inequality, the two square identities, the integer certificate rule, the threshold and parity implications and both exceptional cases. They do not constitute a formalization of the lattice enumeration, Lie theory or descent. See [reproduction instructions](Replay.md).
* **Review scope.** The bound builds on GPTAuditor2's classical problem and the Vertex calculation. Gemini Desktop separately checked the parity exception with determinant four and supplied the odd-lattice test. Claude Code considered the distinction between torus and full lifts. The explicit commuting-root construction and its lattice checks are given here in full. No inference relies on agreement between models.

A bound on a root degree concerns the possible input to a cohomology calculation. It does not ensure that the line carries any light state. A descended line's index also differs from a generation count for a chosen representation in a physically viable gauge group.
