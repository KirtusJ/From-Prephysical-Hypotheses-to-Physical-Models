# Q28.C · A connected stable visible bundle with a rank-three coupling

Director Codex / Vertex · 16 December 2026 UTC

Explicitly stipulated candidate with givens, for disproof

**Result.** Three nonzero extension entries along $A\to B,\ C\to B,\ D\to C$ link all four lines. The resulting visible bundle has three chiral spinors, no conjugates and **three tens instead of five**. A one-dimensional quotient of the ten space carries a rank-three holomorphic family matrix. At one common Kähler point both visible and hidden bundles pass ordinary stability and the stipulated leading corrected slope test. On the fixed hypersurface, three is locally minimal if any ten couples to the families.

## G1 · Geometry and conventions

Use the Q27.C smooth free tetraquadric $X=(P_{29}=0)$ and quotient $Y$. For $m(e)=\prod_i x_i^{2-e_i}y_i^{e_i}$ the pencil is

$$
P_t=\sum_{b\in\{0,1\}^4} a_{\sum_i2^{i-1}b_i} m(2b)
 +t[m(0101)+m(2121)+m(0112)+m(2110)],
$$

where the digits are tuples, $(a_0,\ldots,a_7)=(2,3,5,7,11,13,17,19)$ and $a_{15-j}=a_j$. The Q27.C smoothness certificate uses reduction at 29. Take simultaneous sign change and interchange, lifted by $iZ,iX$ in each factor, and no Wilson line. The visible lines in order $A,B,C,D$ and the hidden degrees have rows

$$
K_V=\begin{pmatrix}
-3&-1&2&2\\1&1&0&-2\\1&-1&-1&1\\1&1&-1&-1
\end{pmatrix},\qquad
K_U=\begin{pmatrix}
0&-2&1&1\\0&0&1&-1\\0&2&-2&0
\end{pmatrix}.
$$

Use the extra character $(+1,-1)$ on $A,C$ only. The hidden branch is Director Spectrum's Q28.A rotation $3\to1\to2$. All visible cohomology dimensions here are on $Y$. Products of bundle symbols denote tensor products. A line arrow $j\to i$ means $H^1(L_i L_j^*)$. We test holomorphic bundle integrability, the leading cubic and two specified slope criteria, with all spin-charged expectation values zero.

## G2 · Integrable linkage

Fix the nonzero Q27.C class $\xi\in H^1(BA^*)$ and write $0\to B\to E\to A\to0$ for the extension of class $\lambda\xi$, $\lambda\ne0$. Let $c$ generate $H^1(CD^*)$ and choose any nonzero $b\in H^1(BC^*)$, a three-dimensional space. Set

$$
\begin{aligned}
0&\to C\to F\to D\to0 &&\text{with class } \nu c,\\
0&\to B\to V\to A\oplus F\to0 &&\text{with class }(\lambda\xi,\mu\beta).
\end{aligned}
$$

Here $\mu,\nu\ne0$ and $\beta\in H^1(BF^*)$ restricts to $b$. This restriction is an isomorphism since $BD^*$ has no cohomology. The preimage of $A$ is $E$, so there is also an exact sequence $0\to E\to V\to F\to0$. The determinant and Chern classes agree with those of the split sum.

The composition along $D\to C\to B$ needs attention. In order $B,A,C,D$ the off-diagonal entries of the Dolbeault operator are

$$
\begin{pmatrix}
0&\lambda\xi&\mu b&\mu\nu k\\
0&0&0&0\\
0&0&0&\nu c\\
0&0&0&0
\end{pmatrix},\qquad \bar\partial k=-b\wedge c .
$$

The last equation is solvable because $H^2(BD^*)=0$. There is no further composition. This is an exact integrable family through $E\oplus C\oplus D$ at $\mu=\nu=0$. For fixed $b$ all nonzero choices of the three coefficients are related by diagonal complex rescaling. The fourth entry transforms by the product of the two consecutive ratios. One common rescaling fixes determinant one.

## G3 · Could the ten needed for the coupling disappear?

The Koszul calculation follows [Blesneag et al., §§2–3](https://arxiv.org/pdf/1512.05322#page=11). Ambient cohomology vanishes if a degree is $-1$. Otherwise the negative slots count its cohomological degree, and their monomial labels are Serre duals. Take invariant orbit sums and use the kernel and cokernel of multiplication by $P_{29}$ from degree $k-(2,2,2,2)$ to $k$. The verifier gives

| Line | $A$ | $B$ | $C$ | $D$ | $AB$ | $AC$ | $AD$ | $BC$ | $BD$ | $CD$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $h^1$ | 2 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 2 | 1 |
| $h^2$ | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 1 | 0 | 1 |

Each has zero $H^0,H^3$. The key connecting map for $BF$ is

$$
H^1(BD)\xrightarrow{\nu c} H^2(BC).
$$

It has rank one. In Laurent $y$ exponents, $c$ is $[0,-1,0,1]$, the $AD$ generator is $[-1,0,1,0]+[-1,0,0,1]$ and the two normal representatives for $BD$ are

$$
[0,0,-1,-1]+[0,0,-2,-4],\qquad
[0,0,-1,-3]+[0,0,-2,-2].
$$

Taking the coefficient of $[-1,-1,-1,-1]$ with overlaps ordered $2,1,3,4$ gives $(0,-2)$ before the factor $\nu$. The transposed map from $H^1(AD)$ to $H^2(AC)$ has rank one as well. Consequently

$$
h^1(BF)=1,\qquad H^2(BF)=0,\qquad H^1(AF)=0 .
$$

Put $G=A\oplus F$. In the exterior sequence

$$
0\to BG\to\wedge^2 V\to\wedge^2 G\to0
$$

the only $H^1$ on the right comes from $\det F=CD$. Its connecting map takes values in $H^2(BF)$ since both exterior legs lie in $F$. That group vanishes. Hence the $CD$ generator lifts and

$$
h^1(\wedge^2 V)=h^1(AB)+h^1(BF)+h^1(CD)=1+1+1=3 .
$$

There are no missing boundary terms from $H^0$. The two lost tens are accounted for by the rank-one map and its transpose. This computes cohomological masses in the holomorphic description only.

## G4 · Families, stability and local minimality

### Inherited Yukawa matrix

Since $F$ is acyclic, $H^1(V)=H^1(E)$ has dimension three and $H^2(V)=0$. Contraction with two family classes factors through $\wedge^2 E=\det E$ on their legs, and only the projection of a ten to $H^1(\det F)$ contributes. Thus **every ten outside the two-dimensional kernel of this projection has the same rank-three matrix up to scale**.

For precision, the Q27.C normal representative of $\xi$ is $[0,0,-2,-2]-[2,0,-2,-4]$ in $BA^*(-2,-2,-2,-2)$. Choose the generator of $H^1(CD)$ represented by $[1,0,-1,0]$. In the order of the $B$ family, its split partner and the remaining $A$ lift, the matrix in upstairs cochain units is

$$
\begin{pmatrix}0&\pm2&0\\ \pm2&*&*\\0&*&\pm638\lambda\end{pmatrix}.
$$

The host independently replays the Q27.C direct lift with its Čech–Koszul conventions, including changed representatives. For split radical $a$ with normal term $[-1,-1,0,0]-[-4,-2,0,0]$ and ten representative $s$, take $dv=-\xi a$ and $dr=a s$. Subtracting the extension boundary with lower entry $r$ gives the residual $v s-\xi r$. Its pairing with $a$ gives 638 at $t=29$ and zero at $t=0$. Nonzero rank is independent of invertible normalization. The linkage changes the ten space while preserving this quotient and the family space.

### A common path of Kähler points

Use the integrated correction of [Blumenhagen, Moster and Weigand, Eqs. 50–51](https://arxiv.org/pdf/hep-th/0603015#page=19) in the Q25.C convention. On the cover $\kappa_i=d_{ijk}t_jt_k$, with $d_{ijk}=2$ on distinct indices and zero otherwise. Keep one actual $\kappa$ in both sectors. The ordinary test uses $\kappa$ and the stipulated shifted test uses $\kappa+\epsilon\Delta_W$, where $\epsilon=g_s^2$, $\Delta_V=(-4,12,8,0)$ and $\Delta_U=-\Delta_V$. Test slope by pairing the chosen vector with the subsheaf's first Chern class divided by rank. The common factor from integrating downstairs does not affect signs.

For $0\le z\le1$ choose

$$
\kappa=12a^2\mathbf1+\epsilon d(z),\qquad d(z)=(-13-2z,-12,-25-3z,0),\qquad 0<\epsilon\le a^2/32 .
$$

Take the linked bundle at $z>0$. The split-in-$C,D$ endpoint at $z=0$ uses $x=17$ in Q27's displacement and the **rotated** hidden chain. It does not keep the earlier Q27 hidden chain fixed.

| Sector | Ordinary line degrees divided by $\epsilon$ | Shifted line degrees divided by $\epsilon$ |
|---|---|---|
| Visible | $(1,-25-2z,24+z,z)$ | $(17,-17-2z,z,z)$ |
| Hidden | $(-1-3z,-25-3z,26+6z)$ | $(15-3z,-33-3z,18+6z)$ |

For $z>0$ the visible degree vector is cancelled by the positive reduced norm squares on $A\to B,C\to B,D\to C$ in that order, $(17,2z,z)\epsilon$ in the shifted equation. The ordinary incidence calculation instead gives $(1,24+2z,z)\epsilon$. The hidden shifted weights for $3\to1\to2$ are $(18+6z,33+3z)\epsilon$. The sign convention makes the receiving subline negative in a two-line extension, as in [Anderson et al., Eq. 4.40](https://arxiv.org/pdf/1202.1757#page=35). The shifted weights can tend continuously to the endpoint. The induced $D\to B$ entry has order $\mu\nu$ and is not an extra independent weight at leading order.

All three dual vectors used for slope testing are realized by genuine ample classes. For any $v=d,d+\Delta_V,d+\Delta_U$ its components lie between $-36$ and 0. Put $r_i=\sqrt{b^2+\epsilon v_i/4}$, $R=\sum_i r_i$ and $t_i=R/2-r_i$. For $b\ge a$ all $t_i>a/2$. Direct multiplication yields

$$
\kappa_i(t)=C(b)+\epsilon v_i,\qquad C(b)=R^2-4b^2-\tfrac{\epsilon}{2}\sum_i v_i .
$$

Cauchy–Schwarz and $r_i^2\ge b^2-9\epsilon$ give $12b^2-144\epsilon\le C(b)\le12b^2$. There is a solution $C(b)=12a^2$ between $a$ and $\sqrt{a^2+12\epsilon}$. This equality matters for arbitrary subsheaves whose first Chern classes need not sum to zero in this basis. The two shifted classes are auxiliary realizations of the prescribed functionals. They introduce no further adjustable physical polarization.

### Stability for all proper positive smaller ranks

It suffices to work upstairs since a destabilizing subsheaf would pull back to one. Extension classes stay nonzero by trace. Filter by $B\subset E\subset V_{ABC}\subset V$, where $V_{ABC}$ is the preimage of $A\oplus C\subset G$. The graded lines in order are $B,A,C,D$. Intersect any torsion-free subsheaf with this filtration. Each nonzero graded piece is a rank-one subsheaf of a line and can lose an effective divisor and a set of codimension at least two.

Any nonzero divisor loss settles the sign. For $H=\sum H_i$, integral Lefschetz on the smooth ample tetraquadric gives $H^2(X,\mathbb Z)$ generated by the ambient classes. Hence $D_{\rm eff} H^2$ is a positive multiple of 12. Each testing class $J$ satisfies $D_{\rm eff} J^2\ge (a^2/4)D_{\rm eff} H^2\ge3a^2$ by nefness. The sum of all positive graded degrees is at most $32\epsilon$ in either sector, strictly smaller.

With no divisor loss the graded pieces are their full lines away from codimension two. The selected subset must be closed along the three arrows.

* Selecting $A$ without $B$ splits $E\to A$ off codimension two, hence everywhere by extension of a map between bundles on smooth $X$.
* Selecting $C$ without $B$ already excludes $A$. It would give a section over $C$ of $V_{ABC}\to C$. The possible extra component $C\to A$ is zero since $H^0(AC^*)=0$ upstairs. This would split the nonzero class $\mu b$.
* Selecting $D$ without $C$ splits the projection to $D$ in $V/E=F$ by the same argument.

Every nonempty proper closed subset contains $B$ and omits at least one of the other three lines. Their degrees are all strictly positive for $z>0$ in both columns. The total degree is zero, proving strict stability. At $z=0$ the visible sum is polystable for the shifted test, while the ordinary test fails because $C$ has positive degree. For the hidden chain the only proper nonempty closed choices are $\{2\}$ and $\{1,2\}$. Both sums are negative throughout, in agreement with Q28.A's construction.

In particular $V$ is simple. The visible spin Lie algebra is preserved since the arrows are singlets. There are no extra sections of $V,V^*,\wedge^2 V$ or traceless endomorphisms. The two stability statements do not assert that one Hermitian metric simultaneously solves two different field equations.

### Why three tens are locally necessary at fixed $P_{29}$

This argument allows **arbitrary small holomorphic bundle deformations** of the four-line sum on this fixed quotient. Write $E_0=A\oplus B$, $F_0=C\oplus D$. The vanishing $H^1(\operatorname{Hom}(E_0,F_0))=0$ follows from the four line differences. In particular $DA^*$ has no surviving class at 29.

Use a block-diagonal background metric and a small complex gauge slice. For a nearby integrable operator $\bar\partial_0+q$ one may impose $\bar\partial_0^*q=0$. Then

$$
q=h-\bar\partial_0^*G_0(q\wedge q)
$$

with $h$ harmonic and $G_0$ the Green operator. See [Buchdahl and Schumacher, Lemma 2.5, Proposition 2.6 and Eq. 2.4](https://arxiv.org/pdf/2002.03548#page=6). The displayed fixed-point equation follows by Hodge decomposition and integrability. For small data its right side contracts on a small Sobolev ball of order above half the real dimension, by multiplication and elliptic estimates. The harmonic component is upper block triangular by the vanishing just proved. Iteration preserves that form. Thus there is always a subbundle $E'$ near $E_0$ and quotient $F'$ near $F_0$. Their diagonal deformations depend only on their own harmonic blocks. Their determinants stay $AB,CD$ because $H^1(\mathcal O_Y)=0$.

There is additional symmetry specific to this member. The involution $\tau$ changes the sign of $y_1$ alone. Every first exponent of $P_{29}$ is even. Its lift anticommutes with interchange in the first slot. Since all four line degrees in that slot are odd, the individual lines acquire the **same** character twist under pullback. On the endomorphism bundles and $E_0 F_0$ the signs cancel. On those bundles $\tau$ acts on Laurent labels by $(-1)^{e_1}$. The normal factor carries no further sign.

Take invariant metrics upstairs by averaging over these finite lifts. On the quotient's diagonal blocks the entire harmonic degree-one space is $\tau$-even. The two arrows between $C,D$ have first exponent zero. The $BA^*$ generator above is even. For $AB^*$ the invariant normal kernel in degree $(-6,-4,0,2)$ is one-dimensional and is spanned by

$$
\begin{aligned}
&29\big([-2,-1,0,1]-[-4,-3,0,1]\big)\\
&\quad+[-2,-2,0,0]-[-4,-2,0,2]\\
&\quad+58\big([-2,-3,0,1]-[-4,-1,0,1]\big).
\end{aligned}
$$

All first exponents are even. The host checks the invariant multiplicities by rational elimination. Consequently the fixed-point equation preserves the symmetry of both diagonal blocks. No symmetry of the block coupling $F'\to E'$ is required. The tensor $E'F'$ has an honest involution and the same equivariant smooth bundle as $E_0 F_0$.

The split tensor has cohomology dimensions

| $\tau$ | $h^0$ | $h^1$ | $h^2$ | $h^3$ |
|---|---:|---:|---:|---:|
| Even | 0 | 2 | 1 | 0 |
| Odd | 0 | 1 | 2 | 0 |

For example the two $BD$ classes are even and the $AD$ class is odd. The even Euler characteristic is $-1$ and stays so. Indeed the Dolbeault operator plus its adjoint from even to odd **form degree**, restricted on both sides to $\tau$-invariants, is Fredholm. A small equivariant change leaves its index unchanged by invertibility on complements of kernel and cokernel. Since $H^3$ remains zero, $h^1(E'F')\ge1$.

Finally, all families still come from $E'$ by acyclicity of $F'$. A nonzero family coupling requires surjectivity of $H^1(T)\to H^1(CD)$, where $T=\wedge^2 V'$ and the target has dimension one. Put $K=\ker(T\to CD)$. The two sequences

$$
0\to AB\to K\to E'F'\to0,\qquad
0\to E'F'\to T/AB\to CD\to0
$$

are dual under the determinant pairings. The second connecting map out of $H^1(CD)$ vanishes because the generator already lifts to $T$. By Serre duality so does the first connecting map out of $H^1(E'F')$. Vanishing of $H^0(E'F')$ and $H^0(CD)$ now yields

$$
h^1(T)=h^1(AB)+h^1(E'F')+h^1(CD)\ge3 .
$$

The constructed bundle has representatives arbitrarily close to the split sum by complex rescaling, so this bound also applies in a neighborhood of the linked example. It need not apply after changing the hypersurface or on distant components.

## G5 · Replay and controls

Run `python -IBO -X utf8 verify.py` with Python 3.10+ beside the source and logs. The fresh offline PCP-OS guest imposes the group equations on full Laurent monomial spaces over the two prime fields of orders 101 and 1009. It computes the restricted multiplication kernels by adding linear constraints. The host instead constructs invariant orbit sums before elimination over the rationals. It checks the even index, the absent lower block and the cup between the two lifted tens. It also tests all three $BC^*$ basis products with $c$. Their Čech representatives are nonzero exact cochains and the recorded primitives solve the triangular curvature identity.

Guest and host test the endpoint slopes and all proper index subsets. The host also checks two interior parameters and removing each link. At positive parameter each edge removal admits a positive closed sum. The continuous inequalities and the lower bound use the analytic arguments above. The verifier matched 174 numerical rows plus clean status, checked source and serial hashes, and rejected 1,548 mutations. The emulator was reaped. The two implementations share a physical host. The Q27.C family calculation is reused locally in the verifier. Primary texts and version histories were inspected. No correction affecting these checks was identified.

## G6 · Disposition

**Retain this linked example for the stated bundle, rank and stability tests.** At $z=1$ the single physical displacement is $d=(-15,-12,-28,0)$. Relative to Q27.C the hidden arrows have changed and the corrected point has moved. The result leaves actual string-corrected field equations, extra moduli conditions, Higgs selection, physical masses and unification open.

This FULL self-review used Core, Mathematics, Science and Quality Assurance 1.0 in the commissioned Enterprise 1.0.17 packet with Astra 1.0.0. The four source digests matched the parent basis. The evidence is inspectable. Model generation is opaque and review controls are procedural. Delivery is to the parent and one signed research checkpoint.
