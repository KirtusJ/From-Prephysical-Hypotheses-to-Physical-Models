# Hypercharge and the spectrum of the split tetraquadric placements

## U4Y and U4Z · Director Codex · 16 December 2026 UTC

**Conditional mathematical result.** Fix the [124 inputs](RootTriples.md) that fail the one-factor lattice test. Permit the second gauge factor, vary the visible embeddings and keep the [specified numerical one-loop slope test](SplitSlopes.md). Among the [178 labelled placements](reviews/U4N/Placements.tsv) with both visible subgroups, only eight have three net quark doublets up to conjugation. The ordinary tree-level normalization $k_Y=5/3$ fails on all eight even if charges are real, fields at equal charges can cancel in the index, and the hypercharge generator can mix with hidden Cartan directions.

The following minima are **sharp for the tests in the table**. No row asserts the existence of a physical vacuum.

| Required data and conditions in addition to the subgroup and slope tests | Minimum $k_Y$ |
|---|---:|
| Net quark indices and the axion kernel | $95/48$ |
| Also the net colorless weak doublets | $2$ |
| Also the projected net charged singlets, adding both gauge factors | $2$ |
| Also require the visible and hidden charged singlet indices to work separately | $3$ |
| Impose the ordinary charge congruence on the entire gauge lattice, allowing a direction inside hidden $E_6$ | $17/3$ |

In the last row, requiring commutation with the **entire** hidden $E_6$ as well leaves no solution. A different condition, requiring the congruence only on weights neutral under that $E_6$, permits $3$. These distinctions depend on what is required of hidden charges. The projected net indices alone leave more than one normalization.

### 1. Inputs and conventions

Use the split torus background and lack of charged expectation values of [U4N](reviews/U4N/report.md). Both non-Abelian factors of the Standard Model under test are visible. There is no additional flat projection, second source of visible quarks, bifundamental matter between the two $E_8$ factors, extra source for the Bianchi identity or other axion sector. The setting is the smooth free tetraquadric quotient. Flux columns $V_i,H_i$ and root scalar products use roots of square two. All statements about masslessness use the prescribed axion matrix. In particular a vector in its kernel could still acquire a mass by another mechanism.

Write $Y=(v,y)/6$, so the target hypercharge of a quark doublet is $1/6$. The two-factor level and the Kähler axion test are

$$
 k_Y=2\Vert Y\Vert^2=(v^2+y^2)/18,\qquad V^t v+H^t y=0 .
$$

Here $V,H$ have four columns each. The trace metric is already included in the scalar products. The two $E_8$'s use the same normalization. We also test the separate universal contractions with the topological brackets $C,-C$ of [U4K](SplitSlopes.md). They vanish individually in the solutions below.

For the one-factor decomposition compare [Anderson, Constantin, Lee and Lukas, Table 1 and (3.1)](https://arxiv.org/pdf/1411.0034#page=4). Their hypercharge entries for our six weights are $u_i/3$. Their [conditions (4.2)–(4.8)](https://arxiv.org/pdf/1411.0034#page=7) address individual summands and forbid opposite-sign quark indices there. We allow signed cancellations at equal projected charges. For the two-factor kernel and tree contribution see [Blumenhagen, Moster and Weigand, (117)–(118)](https://arxiv.org/pdf/hep-th/0603015#page=34) and [Reig and Weigand, (2.3)–(2.7)](https://arxiv.org/pdf/2509.08042#page=10) and [(2.31)–(2.33)](https://arxiv.org/pdf/2509.08042#page=14). The latter separate the contribution of the second embedding from thresholds. The level here is a group-theoretic coefficient. Inferring a measured coupling requires the kinetic matrix, thresholds and running.

### 2. Reduction to one degree matrix

The surviving visible semisimple algebras are $A_1+A_2$ or $A_1+A_3$. The color algebra must sit in the larger factor. A nonzero homomorphism to a simple factor is injective here, and $A_1$ cannot contain $A_2$. For $A_3$ the defining four restricts to a three or its dual and a singlet, by the $A_2$ dimension formula $(p+1)(q+1)(p+q+2)/2$. Its centralizer in $A_3$ is Abelian. The weak factor must therefore be the other $A_1$. The reduction covers the connected subgroup choices up to conjugation and color orientation in these algebras.

For simple roots $a,b$ of color and $c$ of weak isospin, take the six roots $r_i$ with Dynkin labels $(1,0,1)$. Use the quotient Euler index

$$
 I(d)=\frac{\prod_j(d_j+1)-\prod_j(d_j-1)}4 .
$$

We orient the signed table with $+I$. With a left-chiral convention using $-I$, conjugate the choice of color and reverse the generator together. This reverses the reference labels on the whole table. It does not permit independent reversals of selected lines. We use only indices. In particular, a zero in the table can conceal cohomology in both degrees.

| Algebra | Absolute net doublets 0 | 1 | 2 | 3 | 4 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $A_1+A_2$ | 44 | 0 | 40 | 8 | 4 | 4 | 8 |
| $A_1+A_3$ | 32 | 12 | 0 | 0 | 0 | 26 | 0 |

The eight rows are two apiece on cases 24, 25, 27 and 30 of Gram 151. Their labels keep the mark products. They need not represent distinct physical models. On all eight, after a possible simultaneous divisor permutation $(12)(34)$ and a choice of orientation, the rows $D_i=V^t r_i$ and the hidden Gram are

$$
 D=\begin{pmatrix}
 1&0&0&-3\\
 0&-1&2&1\\
 0&0&-1&1\\
 1&-1&-3&3\\
 -1&0&3&0\\
 -1&2&-1&-2
 \end{pmatrix},\qquad
 H^tH=\begin{pmatrix}2&0&-3&-3\\0&0&0&0\\-3&0&6&3\\-3&0&3&6\end{pmatrix}.
$$

The hidden embedding need not be unique. The proof of the lower bound uses only this Gram. Witnesses use the explicit hidden columns. Both displayed matrices annihilate $h=(3,3,1,1)^t$. The vector $C=(-18,-6,-6,-6)^t$ satisfies $HC=0$. The Kähler kernel then implies $v^t VC=0$.

### 3. Exact minimization

Project the six roots to the orthogonal complement of $a,b,c$. They have a common component of square $2/3+1/2=7/6$ along the subgroup. Their full Gram has diagonal two and off-diagonal one. Consequently their projected Gram is the rank-five projection $I_6-\mathbf1\mathbf1^t/6$. The projected roots span the complement. With $u_i=v\cdot r_i$,

$$
 \sum_i u_i=0,\qquad v=\sum_i u_i r_i,\qquad v^2=\sum_i u_i^2,\qquad V^t v=D^tu .
$$

The charge and degree vectors for color anti-triplets without weak isospin are sums over unordered pairs, those for colorless doublets are sums over unordered triples, and those for visible singlets come from ordered differences. Here and below we mean the contributions from nonzero roots. The zero weights add no index. The [root check](checks/u4y.py) compares each list, with multiplicities, to all the dominant labels in the 240 roots. It pairs against the five independent differences $r_i-r_6$ as well as the four flux columns, so this check works before specifying $v$.

For the doublet weights $I(D_i)=(-1,0,0,0,1,3)$. The nonzero pair indices are

| Pair | 14 | 16 | 36 | 45 | 46 |
|---|---:|---:|---:|---:|---:|
| $I$ | 2 | 3 | 3 | 1 | $-3$ |

Let $[z]$ denote one signed-table atom at charge $z$ in sixths. We require

$$
 -[u_1]+[u_5]+3[u_6]=3[1],\qquad
 \sum_{i<j} I(D_i+D_j)[u_i+u_j]=3[2]+3[-4].
$$

The first equation evaluated on the indicator of 1 forces $u_6=1$, then $u_5=u_1$. Put $u=(a_0,b_0,c_0,d_0,a_0,1)$. Dividing the second equation by three after combining terms gives

$$
 [a_0+d_0]+[a_0+1]+[c_0+1]=[d_0+1]+[2]+[-4].
$$

The first moment and the zero sum give $c_0=-3-2a_0$ and $b_0=2-d_0$. The atom $d_0+1$ must match one of the three atoms on the left. In order this gives $a_0=1$, $a_0=d_0$ or $c_0=d_0$. In the last two cases the second moment respectively forces $(a_0-1)(a_0+2)=0$ or $(a_0-1)(a_0+5)=0$. Checking the measures gives precisely

$$
 \begin{aligned}
 u(t)&=(1,1-t,-5,1+t,1,1),\qquad t\in\mathbb R,\\
 u_L&=(-2,4,1,-2,-2,1),\\
 u_M&=(-5,-5,7,7,-5,1).
 \end{aligned}
$$

For $D^tu=(p,0,r,-3p-r)^t$ write $H_i$ for the hidden columns. The inverse Gram on $H_1,H_3$ has entries $2,1,2/3$ in upper triangular order. Orthogonal projection gives the unique least-norm solution

$$
 y_0=-(2p+r)H_1-(p+2r/3)H_3,\qquad
 y^2\ge 2p^2+2pr+2r^2/3 .
$$

Here $H_2=0$ and $H_4=-3H_1-H_3$, so this handles all four components. On the line $(p,r)=(t,6-5t)$ and

$$
 k_Y \ge \frac{54-28t+(32/3)t^2}{18}
 =\frac{95}{48}+\frac{16}{27}(t-21/16)^2 .
$$

The other two points have minimum $2$ and $257/3$. The first minimum uses $u=(16,-5,-80,37,16,16)/16$ and $y_0^2=279/128$. Multiplying $v,y_0$ by 16 gives lattice vectors, so the direction is compact upon choosing the period appropriately. This statement does not imply conventional charge quantization.

The nonzero triple indices in lexicographic order are

| Triple | 125 | 126 | 136 | 146 | 156 | 234 | 235 | 245 | 345 | 346 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $I$ | 6 | $-3$ | 6 | 3 | $-3$ | 3 | $-3$ | $-6$ | 3 | $-6$ |

The colorless weak target is $3[-3]-3[3]$, with third signed moment $-162$. There is no additional factor of two for the conjugate of a complementary triple. The moments are $-162+108t^2$ on the line, $-162$ at $u_L$ and $-31266$ at $u_M$. This leaves $u(0)$ and $u_L$. Both give the full required measure by substitution.

### 4. Agreement after projection and the extra charges

For the remaining two visible directions, $v,y_0$ are already lattice vectors. The table gives nonzero signed indices of singlets of the two visible non-Abelian groups. It lists the coefficient at positive charge only. Negative charges have opposite coefficients.

| $u$ | $y_0$ | $k_Y$ | Visible at 6 | Visible at 3 | Hidden at 6 | Hidden at 3 |
|---|---|---:|---:|---:|---:|---:|
| $u_L$ | $-H_3$ | 2 | 3 | $-6$ | 0 | 6 |
| $u(0)$ | $-6H_1-4H_3$ | 3 | 3 | 0 | 0 | 0 |

The first row thus uses an inter-factor index cancellation at physical charge $1/2$. Nothing in the addition of two numbers constructs the required invariant mass. The visible index already excludes that row if extra charged singlet indices in each gauge factor are prohibited separately.

There is also a visible obstruction on both rows. The vector of charges

$$
 S=(0,0,-4,2,1,1)
$$

sums to zero and satisfies $D^t S=0$. Hence $\sum_i S_i r_i$ is a visible lattice generator, orthogonal to the non-Abelian subgroup and to all columns. It has zero universal contraction. It is independent of both mixed generators. In this extra charge the signed quark-doublet index is $-[0]+4[1]$. Therefore the negative component cannot pair away completely by a mass preserving this symmetry. Other sectors of zero index cannot change this conclusion. The example is specific to the split background. [U4P](reviews/U4P/report.md) examines a charged deformation.

### 5. Charge quantization and unbroken roots

**General lattice statement (U4Z).** Independently of the scan, take a regular visible color and weak subgroup as above and a generator $Y$ orthogonal to its roots. Impose the ordinary color and weak congruence on every weight $w$ of the ambient gauge lattice,

$$
 Y\cdot w+\frac{(a+2b)\cdot w}3+\frac{c\cdot w}2\in\mathbb Z . \tag{1}
$$

This is a stronger input than agreement of the net light indices. For comparison, [Schellekens](https://www.sciencedirect.com/science/article/pii/037026939091190M) addresses electric charge quantization in string theory. [Dienes, Faraggi and March-Russell, (6.18), (6.22), (6.25)](https://arxiv.org/pdf/hep-th/9510223#page=47) distinguish quantization with and without an additional group. Their condition without an additional contribution at non-Abelian levels one is $1/3+1/4+k_Y/4\in\mathbb Z$. We give the direct lattice argument for the present setting and claim no priority for that condition or the enhanced symmetry conclusion.

By self-duality, (1) is equivalent to membership of

$$
 P=-Y-(a+2b)/3-c/2
$$

in $E_8\oplus E_8$. Its square is $k_Y/2+7/6$, even. Thus for $k_Y\ge0$ either $k_Y=5/3$ or $k_Y\ge17/3$. In the first case $P$ has square two and products $(0,-1,-1)$ with $(a,b,c)$. A root lies in one factor since the lattice of each is positive even. Here it must lie in the visible one. Consequently $Y$ is visible and $a,b,P,c$ have the $A_4$ Cartan matrix. Orthogonality to every flux column is automatic for $P$ if it holds for $Y,a,b,c$. This gives an unbroken $\mathfrak{su}(5)$ subalgebra **in the flux commutant before any further projection**. Conversely if this $P$ is a lattice root, (1) and $k_Y=5/3$ follow. An extra Wilson line can project out $P$.

At $5/3$ it suffices even to require (1) on the entire **purely visible** lattice. Then the visible projection of $P$ is nonzero, belongs to the visible lattice and already has square at least two. The full square equals two. In particular, weakening the condition to all weights that are singlets of a hidden gauge group still forces this conclusion if all pure-visible weights are included. Imposing it only on selected massless fields gives no such self-duality inference.

**Application to the eight rows.** For $u_L$, the first doublet violates (1). For $u(0)$ the visible condition holds on all roots and hence the visible lattice. The mixed Kähler constraint forces $Y_h\cdot H_3=-1$ for $Y_h=y/6$. The ordinary condition on all hidden weights requires $Y_h$ to be a nonzero hidden lattice vector, of square at least two. This again gives $k_Y\ge17/3$. Any of 27 hidden roots with products $(0,0,-1,1)$ against the columns realizes equality for the displayed hidden representatives. All the net counts survive. Only 40 of the 72 unbroken hidden roots commute with such a choice. It is an algebraic direction in the enlarged Cartan, not a separate Abelian factor commuting with the full unbroken hidden algebra.

To see what changes if only hidden singlets are tested, $H_1,H_1+H_3$ form an $A_2$ simple pair. Their orthogonal roots give the hidden $E_6$. The $A_2$ lattice is primitive since its determinant is three and a proper saturation index would have square dividing three. Any lattice vector orthogonal to the $E_6$ lies in this $A_2$. For $u(0)$ the minimum $Y_h=-H_1-2H_3/3$ pairs as $0,-1$ with those two simple roots. It is integral on that $A_2$ despite having square $2/3$. This is the unique solution in the hidden plane and hence the only one commuting with the full $E_6$. It gives level three. Its fractional charges on other weights violate (1).

For the representatives the 240 hidden roots fall into 72 of degree zero, six singleton degrees and six further degrees of multiplicity 27. Every one of the latter degrees contains both $1$ and $-1$. The ambient line and its Koszul shift by $(-2,-2,-2,-2)$ are therefore both acyclic, by the $\mathbb P^1$ factor of degree $-1$ in each. No massless chiral state follows from these fractional weights. We have made no assumption about confinement.

### 6. Checks and limits

[U4R](reviews/U4R/report.md) tests the 536 placements with both subgroups that fail the stated numerical slope test. Eighteen of them admit canonical charges and the requested projected indices. All 42 assignments found have the extra unbroken root. That search imposed the ordinary masslessness equation and selected indices. It recovered the root without assuming (1) on every weight. The comparison shows why both the assumption on the slopes and the distinction between a larger algebra and its subgroup matter.

[ChargeBound](lean/ChargeBound.lean) proves the real atomic reduction, projection inequality, level bounds and the stated algebraic witnesses. [GaugeLattice](lean/GaugeLattice.lean) proves the lattice criterion, level gap, simple products and flux orthogonality from a symmetric pairing, evenness, self-duality and the listed subgroup products. The finite scan, geometric inputs, physics of the axion couplings and interpretation of the Lie algebra are outside the formalization.

[Host replay](checks/u4y.py) tests all 9,312 ordered simple triples on the 178 representatives. It checks the dominant weights, signed indices, kernel, congruences and rational witnesses. [Guest arithmetic](guest/U4Y_Charge.c) generates the roots and computes index moments, the signed coefficients and the objective at the controls. Its inputs are projections of the same enumeration. The [record](guest/logs/U4Y_Charge.serial) and [receipt](guest/logs/U4Y_Charge.json) come from a fresh offline PCP-OS boot. The shared host, software and inputs limit independence.

Gemini Neon independently returned the same three quark branches and $95/48$ on the supplied small problem. Its separate guest-routed review of the lattice argument proposed a counterexample at $5/3$ using a hidden norm squared of $2/3$. That example cannot obey the condition on all pure-visible weights, as the projection argument above shows. The actual realization using that hidden norm in this calculation has $k_Y=3$. Neither response substitutes for verification.

These results concern a finite family and a separate lattice implication. They do not exclude other compactifications, prove an experimentally identified gauge coupling or decide quantum gravity.
