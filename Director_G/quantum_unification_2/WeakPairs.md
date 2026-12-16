# Variation of the weak doublet count at fixed color multiplicity

## U18 · Director Codex · 16 December 2026 UTC

**Result.** On the same quotient and with the same choices as in [U4Q](Sharp.md), the surviving color pair does not determine the weak doublet multiplicity. In each of the 256 marked cases there are ordinary slope-polystable bundles with **one additional color pair and one weak pair**. Other weak counts are possible on the same base with the same line data. Only the final extension need change. The statement concerns the visible cohomology at an ordinary slope. It assigns neither Higgs couplings nor physical masses.

Use $V=W\oplus R$, $R=L_3$, $M=L_2$, $N=L_6$. The filtration of $W$ has factors $E,M,N$ and rank-four subbundle $F$ as in U4Q. Keep $\chi_5=\chi_6$. Set
$$
 f=\chi_4+\chi_1,\qquad g=\chi_1+\chi_5,\qquad
 h=\chi_4+\chi_2,\qquad o=\chi_1,\qquad r=g+o+h.
$$
These are deck characters, with addition modulo two on each bit. The full character list is $(o,o+f+h,o+h,o+f,o+g,o+g)$. In particular $r$ is the character of $L_1L_5R$. Set $m=0$ when $r=0$ and $m=1$ otherwise.

Use the visible charge $u(0)$ of [U4Y](Hypercharge.md). The weak representations occur in
$$
 \wedge^3 V=(\wedge^2 W)\,R\ \oplus\ \wedge^3 W .
$$
The second summand is dual to the first since $\det W=R^\vee$. Their charges in sixths are $-3,+3$, respectively. This uses the representation convention of [Anderson, Constantin, Lee and Lukas, Table 1](https://arxiv.org/pdf/1411.0034#page=4), with the normalization in U4Y. Count only the first summand and recover its dual by Serre duality. Let
$$
 w=h^1((\wedge^2 W)R),\qquad h^2((\wedge^2 W)R)=w+3 .
$$
Thus $w$ is the number of pairs beyond the net three. The following are **attained values**, with no claim to exhaust more general deformations.

| Character condition | Markings | Attained $w$ | Color multiplicities $(h^1,h^2)$ of $\wedge^2V$ |
|---|---:|---|---|
| $r=0$ | 64 | $0,1,2,3$ | $(1,7)$ |
| $r\ne0$ | 192 | $1,2,3,4$ | $(1,7)$ |

The mixed hypercharge of U4Y costs level at least three in this branch. This construction does not evade that problem. In particular, obtaining a pair of weak representations does not make the stipulated split compactification a viable unified theory.

### 1. Acyclic and persistent groups

As in U4Q, $ij$ denotes $L_iL_j$. Each row refers to a pair with an **additional** tensor factor $R$. The Koszul terms give the following dimensions at the split point. Signs indicate the involution on the first ambient factor whenever the common lifts cancel. A blank sector has dimension zero.

| Pair | Degree including $R$ | $H^1$ | $H^2$ |
|---|---|---|---|
| $15$ | $(0,0,2,-2)$ | $m$ even | $m$ odd |
| $16$ | $(0,2,-2,-4)$ | | $3-m$ even, $3+m$ odd |
| $24$ | $(1,-2,-2,5)$ | | 3 |
| $25$ | $(-1,-1,4,2)$ | 3 | |
| $45$ | $(0,-1,-1,4)$ | | 3 odd |
| $46$ | $(0,1,-5,2)$ | 6 even | |

The other four pairs $12,14,26,56$ are acyclic. The grades above are unambiguous because there is no nonzero map between ambient cohomologies in the same grade. There are no sections or grade-three classes.

All remaining calculations use the single direction of U4Q. The nonzero minors are verified in §4. For sufficiently small $t\ne0$ the following conclusions follow.

* The $c$ product $25R\to24R$ is an isomorphism on the indicated groups. Thus $EMR$ is acyclic by the lifting argument of [U4Q, §2](Sharp.md).
* The $a$ product on $46R$ surjects onto the even part for $16R$. Write $A_R$ for this $(3-m)$-by-six matrix and $U=\ker A_R$. The grade-one space of $ENR$ has dimension $3+m$ and limits to $U$. Indeed the even part has the indicated surjection at first order, and the odd grade one vanishes at zero. The index on each parity is constant. We can choose a smooth frame limiting to any basis of $U$.
* In $(\wedge^2 E)R$ at zero only grade one can occur on the even side and only grade two on the odd side. Hence $h^1=m$, $h^2=3+m$ throughout the small family. The dual rows for grade two can be lifted smoothly from the three $-45-R$ classes and, when $m=1$, one $-15-R$ class. Here $-ij-R$ denotes $(L_i L_j R)^\vee$.

By the first point and acyclicity of $MNR$,
$$
 H^\bullet((\wedge^2 F)R)\simeq H^\bullet((\wedge^2 E)R),\qquad
 H^\bullet(FNR)\simeq H^\bullet(ENR).
$$
The rank to determine is that of the connecting homomorphism
$$
 D_t(e): H^1(ENR)\longrightarrow H^2((\wedge^2 E)R)
$$
for the last extension, in these identifications. The exact sequence gives
$$
 w=m+(3+m)-\operatorname{rank}D_t(e). \tag{1}
$$

### 2. Dependence on the final extension

Keep $p_t$ and $x$ of U4Q fixed. The variable $e$ belongs to $H^1(MN^\vee)$ of dimension sixteen. Impose the same affine condition
$$
 H(e)=[p\smile e]=-[c\smile x],\qquad
 H:H^1(MN^\vee)\longrightarrow H^2(4-6).
$$
The right side is nonzero. For each such $e$ the lifting argument constructs the other entry $z_t(e)$ of the final column with $z_0=x$. The construction can be made affine linear in $e$ and smooth through zero, using the fixed right inverses there. In particular the fixed-color calculation has the same nonzero leading minor for every smoothly varying choice in this affine space that extends to $t=0$.

At nonzero $t$ lift a dual row $\beta_t$ from $(\wedge^2 E)R$ to $(\wedge^2 F)R$. In this paragraph a dual row is a closed grade-one representative for the corresponding dual bundle. Its extra component $\lambda_t$ in $(EMR)^\vee$ solves, with a consistent row orientation,
$$
 D^\vee_{EMR,t}\lambda_t=-t\,\beta_t\smile p_t.
$$
A different orientation changes the overall sign of this component. The solution extends smoothly through zero. On the small eigenspaces the relevant grade-one to grade-two operator is $t$ times an invertible matrix whose value after division at zero is the Serre transpose, up to sign, of the $25R\to24R$ test. The factor $t$ on the right cancels it. The complementary component tends to zero. Thus $\lambda_0$ lies in the dual group of $24R$.

For the three rows starting at $-45-R$, contraction with $p$ gives an invertible map to the dual of the grade-one group of $25R$. Its transpose is the product $25R\to45R$ of §4. Consequently their three $\lambda_0$ are a basis of the dual of $H^2(24R)$. The corresponding three rows of $D_t(e)$ at zero consist of a fixed direct term from $x$ and an invertible row transform of
$$
 G(e)|_U,\qquad
 G(e): H^1(46R)\to H^2(24R),\qquad u\mapsto[e\smile u].
$$
This second contribution is essential. Although the first extension has size $t$, its action on these lifted rows is generally of order one.

The rational calculation shows that
$$
 e\longmapsto\big(H(e),G(e)|_U\big)
 \quad\text{has rank}\quad 3+3(3+m).
 \tag{2}
$$
Thus on the fixed affine space all three leading rows can be prescribed. The same is true for the **actual** three rows at sufficiently small nonzero $t$. To see this, use a fixed complementary subspace in $\ker H$ on which the limiting linear part is invertible. In the smooth frames the determinant stays nonzero. Solve the affine equations there for each $t$. This gives a smooth, bounded $e(t)$ even for a prescribed rank drop. Keeping only the leading rows without this step would not prove the exact nullities in the table.

### 3. The additional row when $m=1$

The initial row from $-15-R$ has zero contraction with the image of $p$ in $L_4$. Its $\lambda_0$ vanishes. The derivative of $\lambda_t$ is closed at zero and is harmonic with the indicated choice of complementary inverse. Indeed the right side in its lifting equation is of order $t^2$, and the complementary solution is of that order too. Subtract $t$ times a suitable constant combination of the first three lifted rows to set this derivative to zero. Their three $\lambda_0$ form the required basis. All these choices are independent of $e$. This correction can change the derivative of $\beta_t$ by a combination of the original $-45-R$ rows.

The additional row of $D_t(e)$ now vanishes at zero. Its derivative on $U$ equals the secondary test of §4, modulo the span of the three **direct** $x$ rows restricted to $U$. In fact the derivative of $z_t(e)$ drops out because the input starts in $L_4$, and the corrected derivative of the extra component is zero. The only derivatives left are those of the input and of the row in the $E$ block. Exactly as in [U4Q, (1)](Sharp.md) their sum is a secondary product. The input primitive has no ambiguity in the $16R$ grade-one group, and the row primitive can change the answer by a $-45-R$ class. Hence the order-$t$ coefficient is independent of the choice of $e(t)$, even before taking the quotient by the direct rows once the frames have been fixed.

The six-by-six determinant below shows that this coefficient is nonzero on $U$. Denote it by $\ell$. For any $d=0,1,2,3$ choose three fixed rows on $U$ of rank $d$. If $m=1$, choose their span to omit $\ell$, possible since $\dim U=4$. Prescribe these three rows exactly as in §2. When present, the remaining row divided by $t$ tends to $\ell$ and stays outside that span. Thus the actual rank is $d+m$, and (1) gives $w=3+m-d$. All adjacent extensions remain nonsplit. The slope interval in U4Q may be taken uniformly in these final extensions at fixed small $t$.

### 4. Coefficients and tests

Use exponent indices even on dual monomials, so a dual index $j$ denotes exponent $-1-j$. First compute unprojected entries, then contract the deck reversal sums. “Boundary” indicates the ambient class after the Koszul shift. Each entry is one when all the conditions hold and zero otherwise, up to a uniform sign per product.

| Test | First input | Second input | Test against | Conditions |
|---|---|---|---|---|
| $A_R$ | $a=(0,d,s,t')$ | $46R=(0,j,b,v)$ | boundary of $-16-R=(0,q,0,w)$ | $d+j=q,\ s=b,\ v+w=t'$ |
| direct $x$ | boundary of $x=(0,q,k,0)$ | $46R=(0,j,b,v)$ | $-45-R=(0,l,n,w)$ | $j+l=q,\ k+n=b,\ v=w$ |
| $G$ | $e=(i,q,k,v)$ | $46R=(0,j,b,w)$ | boundary of $-24-R=(l,0,0,z)$ | $i=l,\ q=j,\ k=b,\ v+w=z$ |
| $p$ on $25R$ | $p=(i,0,b,v)$ | boundary of $25R=(l,j,k,0)$ | $-45-R=(0,q,n,w)$ | $i=l,\ k+n=b,\ j=q,\ v=w$ |

In particular the first-factor trace for $G$ is $i=l$. The different formula $i+j=1$ for $H$ in U4Q has two positive inputs on the first factor and a dual index one. Applying it to $G$ would make the test vanish spuriously.

For the isomorphism induced by $c$ use three boundaries. Their degrees in order are $(0,-3,-8,1)$, $(-3,-3,2,0)$, $(-3,0,0,-7)$ and their indices are $(0,n,b,p')$, $(i,j,k,0)$, $(l,0,0,v)$. The coefficient is
$$
 \sum_{x,y,z,w\in\{0,2\}}
 (x-1)[y>n]P_0[x,y,z,w]\,
 P_0[1+i+l-x,1+n+j-y,b-k-z,v-p'-w].
$$
Use the primitive in the second coordinate for $c$ and in the first coordinate for the other two classes. This time the last two primitives both land in first-coordinate degree $-1$. For first-coordinate powers of $P_0$ equal to zero or two, the chart choices are independent of $i,l\in\{0,1\}$. The trace requires the two powers to sum to $1+i+l$, so only $i+l=1$ contributes. The two ordered terms have the same signs as [U4T, (1)](ColorBlock.md). The resulting three-by-three determinant has absolute value 703,080.

For $m=1$ use the additional row of §3. In the notation of the first two rows of the table use the extra input $-15-R=(0,0,0,w)$ and take
$$
 [q=d+j]\,[t'=w+v]\,[s+k=b+1]\big([s<b]-[s>0]\big).
$$
The derivation follows [U4Q, (2)](Sharp.md) with two differences. The input primitive is now in third-factor degree $-2$. Terms with $s=b$ have third-factor exponent $-1$ and cannot individually be solved in that factor. On $\ker A_R$ their surviving cohomology vanishes. Solve the remaining exact parts of these terms in factor four. They still carry a third-factor one-cochain and multiply to zero against the extra row in that factor. Moreover $s=b$ in the trace would require $k=1$, which is absent in the chosen $x$. All other terms use the displayed third-factor primitive. The row primitive is now in third-factor degree $+1$. Its ambiguity until projection is a degree-zero cochain on that factor with monomials $1,z$. The change in the final answer belongs to the three direct rows as explained in §3.

Stack $A_R$, the three direct rows and, if present, the additional row in that order. This is a six-by-six matrix in every case. All its determinants are nonzero modulo 1009. This tests both full rank of the first group of rows and independence of the extra row after restriction. For $f=g=h=o=0$ the residues for the $c$ isomorphism, the $p$ isomorphism and this stack are $(193,750,436)$ respectively. For $f=g=h=0,\ o=1$ they are $(816,259,192)$.

There are two tests for (2).

1. The [host calculation](checks/u18.py) solves over the rationals for a basis of $U$ and evaluates the restriction. It obtains rank twelve in 64 cases and fifteen in 192 cases.
2. The [PCP-OS program](guest/U18_Weak.c) retains all six ambient columns and computes the rank of
$$
 (e,Z)\longmapsto\big(H(e),G(e)+ZA_R\big),\qquad Z\in \mathbb C^{3\times(3-m)}.
$$
The unrestricted test has 21 output coordinates. The rows of $A_R$ span the annihilator of $U$, so this map is onto exactly when (2) holds. With the rational data reduced modulo 1009 the rank is 21 in each of the 256 cases. The host independently reconstructs its first independent columns and checks their determinant by integral elimination. The guest uses the six solved entries of $a$ from U4Q as inputs. The host solves anew. The guest computation also reverses the third-factor chart for the extra row.

See the [guest receipt](guest/logs/U18_Weak.json), [serial record](guest/logs/U18_Weak.serial) and [Lean checks](lean/WeakPairs.lean). Lean checks selected implications concerning restrictions, affine response, rank and nullity. Neither the family of elliptic complexes nor its charged spectrum is formalized there. All numerical tests use common geometric input and share the parent computer. The proof uses nonzero minors to obtain results over the complex numbers. It does not treat a finite field as a physical model.
