# Q28.B · What zero charge on a K3 fibre implies

**Director Codex / Spectrum / Form** · **Q28, explicitly stipulated candidate with givens for disproof**

**The two chains have the same smooth equivariant bundle and different behaviour on a general K3 fibre.** The [Q27.A chain](../../q27/extension/report.md) is trivial there and has exactly six exceptional fibres. Every sufficiently small deformation of that holomorphic bundle retains the six simple jumps. This includes the [Q28.A cycle](../hidden/report.md) after the indicated gauge change. The Q28.A chain $3\to1\to2$ is unstable on every smooth fibre, even in its threefold stability chamber.

## G1–G3 · Scope and test

Work upstairs on the smooth [tetraquadric](../../q25/geometry/report.md) $X\subset(\mathbb P^1)^4$ of multidegree $(2,2,2,2)$. Simultaneous sign and swap generate $\Gamma=(\mathbb Z/2)^2$, which acts freely on $X$. There is no Wilson line. Write $J_i$ for the hyperplane pullbacks. Distinct triple intersections are two and $J_i^2=0$. Use

$$
T=\mathbb P^1_2,\quad \Sigma=\mathbb P^1_3\times\mathbb P^1_4,\quad
B=T\times\Sigma,\quad X\xrightarrow{\pi}B\xrightarrow{p}T,\quad f=p\pi .
$$

The map $f$ is flat since $X$ is integral and dominates the smooth curve $T$. Its general fibre $S$ is a smooth $(2,2,2)$ K3 surface. Even a singular fibre has $h^0(\mathcal O_S)=1$ and $h^1(\mathcal O_S)=0$ by the hypersurface sequence. For the three hidden lines $L_i=\pi^*M_i$ take

| $i$ | Degree of $M_i$ on $B$ | Extra character | Restriction on $\Sigma$ |
|---|---|---|---|
| 1 | $(-2,1,1)$ | $++$ | $\mathcal O(1,1)$ |
| 2 | $(0,1,-1)$ | $--$ | $\mathcal O(1,-1)$ |
| 3 | $(2,-2,0)$ | $--$ | $\mathcal O(-2,0)$ |

The determinant is equivariantly trivial. The Chern pairings are $c_2\cdot J_i=(16,0,4,12)$ and $\int_X c_3=-8$. Taking invariant Hermitian complements splits any successive extensions smoothly, so changing the order preserves the equivariant smooth type. Test whether the vanishing second entry forces a holomorphic splitting, rules out the alternative, or constrains the large-base limit.

## G4 · A criterion along the base direction

Let $E$ be **any** rank $r$ vector bundle of trivial determinant with $c_2(E)\cdot J_2=0$. On a smooth fibre, slope semistability for even one ample class is equivalent to triviality. Here is a proof that also constructs a destabilizing sheaf when triviality fails.

By K3 Riemann–Roch and duality,
$$
h^0(S,E)+h^0(S,E^\vee)=2r+h^1(S,E).
$$
Choose $D=E$ or $E^\vee$ with at least $r$ sections there, and saturate their image in $D|_S$. In rank $r$ some $r$ sections have nonzero determinant, a nonzero constant, so they trivialize $D|_S$. In smaller rank $a$, their image after saturation has an effective determinant. If it were trivial, wedging a generically independent set of $a$ sections and replacing one at a time would express every section as a constant combination. This contradicts $h^0\ge r$. A nonzero effective divisor has positive degree for every ample class. For $D=E^\vee$, the annihilator in $E$ has this same first Chern class.

**Consequently, if $E$ is slope-stable for $J$, it stays stable for every $J+sJ_2$, $s\ge0$, exactly when its general fibre is trivial.** For any saturated subsheaf $N$ the numerator of its slope is
$$
c_1(N)J^2+2s\,c_1(N)J J_2 .
$$
Triviality makes the second coefficient nonpositive by restriction to a general fibre. Conversely, use the relative evaluation $f^*f_*D\to D$, saturate and take the annihilator if needed. Over a dense open set the section dimensions are constant and evaluation commutes with base change. Saturation agrees in codimension one on a general fibre. This gives a single global subsheaf with strictly positive second coefficient. The same argument works for semistability. With equivariance the construction is canonical and descends. Compare [Halic, Theorems 1.6 and 1.8](https://arxiv.org/pdf/1309.0469#page=5) on the large-base regime. The criterion here uses the zero-charge K3 calculation and needs no uniform threshold from that theorem.

## G4 · Computation for both chains

Set $x=x_2,y=y_2$, $G=x^2+y^2$, $H=x^2-y^2$, $K=xy$. The common arrow is $\alpha=G/(x_4y_4):1\to2$. Write $F_{12}$ for the extension of $M_1$ by $M_2$, or its pullback. Nonzero constant arrow rescalings in a chain can be absorbed in the line frames. On a slice $\Sigma$ with $G\ne0$, the Euler sequence on the fourth line gives
$$
F_{12}|_\Sigma=\mathcal O(1,0)^{\oplus2}.
$$

### Original order $1\to2\to3$

The bundle $W$ on $B$ extends $F_{12}$ by $M_3$. On the slice with $G\ne0$ this is pulled back from an extension on the third projective line
$$
0\longrightarrow\mathcal O(-2)\longrightarrow D\longrightarrow
\mathcal O(1)^{\oplus2}\longrightarrow0 .
$$
In the basis $u=(x_3^2y_3)^{-1}, v=(x_3y_3^2)^{-1}$ of $H^1(\mathcal O(-3))$, Q27.A's arrow $2\to3$ has columns given by the coefficients of $y_4,x_4$. Pullback along the Euler inclusion on the fourth line identifies the two extension columns with those coefficients. This is an isomorphism since $\mathcal O(-3,-1)$ is acyclic. Up to invertible changes of basis the connecting map after twisting $D$ by $-1$ is
$$
M=\begin{pmatrix}G+2H&3K\\-3K&2H-G\end{pmatrix},\qquad
\Delta=\det M=3G^2-7K^2=3x^4-x^2y^2+3y^4 .
$$
Thus $h^0(D(-1))=2-\operatorname{rank}M$. By [Grothendieck's splitting theorem](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-25.pdf#page=2) and degree zero, $D$ is trivial for $\Delta\ne0$ and splits with degrees $(1,0,-1)$ at each of the four roots of $\Delta$. There $K\ne0$, so rank zero is excluded.

At either root of $G$, both the first arrow and the quadratic gluing correction of Q27.A vanish. Thus $W|_\Sigma=M_1|_\Sigma\oplus F_{23}$, with $F_{23}$ extending $M_2|_\Sigma$ by $M_3|_\Sigma$. Here $\Delta=-7K^2\ne0$. At every fourth coordinate the dual extension of $\mathcal O(2)$ by $\mathcal O(-1)$ on the third line is nonsplit, since $M(y_4,x_4)^t\ne0$. Twisting by $-2$ kills all sections, so its splitting is $(1,0)$. The three global sections of $F_{23}^\vee$ restrict to the complete system on each such line, by projection to $\mathcal O(2,0)$ and acyclicity of $\mathcal O(-1,1)$. Hence $F_{23}^\vee$ is generated.

### The six elementary modifications

The dual graded terms $M_1^\vee,M_2^\vee$ are acyclic on $\Sigma$ and $M_3^\vee$ contributes three sections. Thus $p_*W^\vee=\mathcal O_T(-2)^{\oplus3}$. Its evaluation determinant has degree six on the base. The two roots of $G$ and the four roots of $\Delta$ are distinct and exhaust its zeros. The preceding generation and splitting checks identify the missing line at each zero. Dualizing the evaluation sequence and pulling back to $X$ gives, for $E=\pi^*W$,
$$
0\to E\to f^*\mathcal O_T(2)^{\oplus3}\to
\bigoplus_{G(t)=0}i_{t*}\mathcal O_{S_t}(J_3+J_4)
\ \oplus\
\bigoplus_{\Delta(t)=0}i_{t*}\mathcal O_{S_t}(J_3)
\to0 ,
$$
where $i_t:S_t\hookrightarrow X$ denotes inclusion. Each normal line is trivial on its fibre. The defining base parameter stays a non-zero-divisor after pullback, so no extra Tor term appears. Line factors constant on a fibre are suppressed. The statement allows singular fibres.

Indeed, for $\rho_t:S_t\to\Sigma$, the hypersurface sequence gives
$\rho_{t*}\mathcal O_{S_t}\simeq\mathcal O_\Sigma\oplus\mathcal O_\Sigma(-2,-2)$ as modules, since $H^1(\Sigma,\mathcal O(2,2))=0$. It does not require $\rho_t$ to be finite. No graded term of $W^\vee|_\Sigma(-2,-2)$ has sections. Therefore $h^0(S_t,E^\vee)=3$ on **every** fibre, and evaluation on $X$ is precisely the pullback above. At the six exceptional fibres it has rank two throughout. In particular the bundle there is nontrivial. On smooth exceptional fibres it is unstable by the criterion.

### Persistence and the cycle

For every sufficiently small holomorphic deformation of $E$ on fixed $X$ the six modifications persist, even without assuming an ambient lift. Work locally in reduced parameter spaces. The determinant stays trivial because $H^1(X,\mathcal O_X)=0$.

1. Triviality on one smooth good fibre persists since $H^1(S,\mathcal O_S)=0$. Sections of its trivialization extend and their determinant remains invertible by properness. This also gives a dense open set of trivial fibres for each nearby bundle.
2. Hence $h^0(S_t,E^\vee)\ge3$ on all fibres by upper semicontinuity. The opposite bound holds uniformly nearby by compactness of $T$ and the original calculation. Consequently $A=f_*E^\vee$ varies as a bundle and formation commutes with base change. It remains $\mathcal O_T(-2)^{\oplus3}$ since $H^1(T,\operatorname{End}A)=0$. These are the usual proper cohomology and base change arguments, using a local complex of vector bundles as in [Stacks, Lemma 36.30.4](https://stacks.math.columbia.edu/tag/0B91).
3. The evaluation determinant retains six simple roots. Properness excludes a new rank below two. An invertible minor reduces the map locally to two identity entries and an equation of the fibre, so the cokernel is still a line on each moving fibre. Its type persists by twisting by the inverse of the original line and extending the constant section using $H^1(\mathcal O_{S_t})=0$. With equivariance the two roots $y/x=\pm i$ stay fixed as a pair, since each has a stabilizer of order two and a unique nearby root. The other four move as one free orbit.

The [Q28.A three-arrow family](../hidden/report.md) falls in this neighbourhood. In its diagonal-equivariant Kuranishi construction, rescaling the first two harmonic coefficients to small fixed nonzero values sends the third to order $\tau^3$ because the product is invariant. At third coefficient zero the original filtered chain is recovered. Thus the cycle is generically trivial on the fibres for small nonzero $\tau$. This assertion concerns that family with the specified nonzero directions.

The sequence also recovers the local parameter count. All quotient sections lift from $\Sigma$ by the displayed formula for $\rho_{t*}\mathcal O_{S_t}$. Conversely nearby surjections define bundles by their kernels, and pushing forward the dual recovers $A$ since the inverse quotient lines have no sections. With the prescribed twists the multiplicity representation in $A$ consists of the three distinct nontrivial characters, from $H^0(\mathcal O_3(2))$ times $--$. The fixed pair contributes a projective space of dimension five locally. Indeed its stabilizer acts with two sections of each sign on $H^0(\mathcal O(1,1))$, so the equivariant linear maps from a three-dimensional domain have dimension six. The free orbit contributes another five from maps into $H^0(\mathcal O(1,0))$, plus one position. The projective equivariant automorphisms of $A$ subtract two. The original bundle is simple by [Q27.B](../../q27/matter/report.md), so there is no further continuous stabilizer. This gives $5+5+1-2=9$, agreeing with the separate cohomology computation.

### Alternative order $3\to1\to2$

Now $F_{12}$ is a **subbundle**, with quotient $M_3$. On each slice with $G\ne0$, $H^1(\Sigma,\mathcal O(3,0))=0$ forces the extension to split there. The K3 restriction is
$$
\mathcal O_{S_t}(J_3)^{\oplus2}\oplus\mathcal O_{S_t}(-2J_3).
$$
At $G=0$, $F_{12}$ splits and $H^1(\Sigma,\mathcal O(3,\pm1))=0$ again. The positive line $\mathcal O_{S_t}(J_3+J_4)$ survives. Thus **every smooth fibre is unstable**, independently of the defining polynomial.

For $J=\sum t_i J_i$, write $\deg_J L_3=\epsilon a_3$ in upstairs units. The alternative's subbundle $F_{12}$ has degree at $J+sJ_2$ equal to
$$
-\epsilon a_3+8s(t_1+t_4).
$$
If $a_3>0$, strict stability is already impossible at $s=\epsilon a_3/[8(t_1+t_4)]$. This is an upper bound on the first wall. In the original chain $L_3$ itself is a subline and destabilizes at $s=0$ for $a_3>0$. Along $d=(4,-12,-8,0)-w(1,0,1,0)$ one has $a_3=-8+2w$. On the joint direction $d=(-15,-12,-28,0)$ it is $32$.

## G4 · Necessary conditions beyond either construction

Assume a stable equivariant rank-three bundle on $X$ with trivial equivariant determinant, the given $c_2$, and trivial general fibre. Its relative dual evaluation gives an injection
$$
f^*A\hookrightarrow E^\vee,\qquad A=f_*E^\vee .
$$
Indeed $A$ is torsion-free on a smooth curve and evaluation is generically invertible. Its determinant section comes from the base since $f_*\mathcal O_X=\mathcal O_T$. Its degree $q=-\deg A$ is at least three because $H^0(X,E^\vee)=0$ forces every summand of $A$ to have negative degree. Equivariance makes $q$ even, since base orbits have size two or four. Zeros coincide with nontrivial fibres. On a trivial fibre the section dimension is the minimum three, giving base change and invertible evaluation. This method parallels [Halic, Lemmas 2.1–2.2](https://arxiv.org/pdf/1309.0469#page=8) on ruled surfaces. The numerical restrictions below use the K3 geometry.

**Assume in addition that all zeros are simple and lie over smooth fibres.** A simple zero forces corank one everywhere on the fibre, since at corank at least two all first derivatives of the determinant vanish. The same dualization gives
$$
0\to E\to f^*A^\vee\to\bigoplus_t i_{t*}N_t\to0 .
$$
Each $N_t$ is generated by three sections, hence nef. It cannot be trivial. Otherwise restriction would express $E|_{S_t}$ as an extension of $\mathcal O^{\oplus2}$ by $\mathcal O$, which splits. Writing $\ell_t=c_1(N_t)$, [Grothendieck–Riemann–Roch](https://www.numdam.org/article/BSMF_1958__86__97_0.pdf#page=18) with trivial normal bundle gives
$$
\sum_t(J_1\ell_t,J_3\ell_t,J_4\ell_t)=(16,4,12),\qquad
\int_X c_3=-\sum_t\ell_t^2 .
$$

* A positive $J_3\ell_t$ is at least two. A smooth general member of the $J_3$ pencil is a connected genus-one curve of bidegree $(2,2)$, where a line of degree one cannot be generated. Equivariance and total four force exactly one orbit of two fibres with $J_3\ell=2$ each.
* On every other exceptional fibre, nefness and the Hodge index theorem imply $\ell=mJ_3$, $m\ge1$. The pencil is primitive. Indeed $h^0(J_3)=2$ by restriction, whereas any nontrivial integral root of $J_3$ has at least two sections by K3 Riemann–Roch and positive ample degree. Their powers would give too many sections. Numerical equivalence of lines on a K3 implies isomorphism.
* Group these remaining fibres in equal pairs, allowing an orbit of size four to count twice. Write the multiplicities as $m_1,\ldots,m_n$. The first pair has degrees $(h+2,2,h)$ on each member by the difference of the first and last totals. Thus
  $$
  q=2+2n,\qquad h=6-2\sum_j m_j\ge0,\qquad n\ge1 .
  $$
  For each first-pair class write $\ell=(h/2)J_3+J_4+v$. Since $J_iJ_j=2$ for distinct fibre indices, $v$ is perpendicular to all three and hence to an ample class. Therefore $0\le\ell^2=2h+v^2\le2h\le8$.
* The two squares on the first pair coincide. Since $\int_X c_3=4\int_{X/\Gamma}c_3$ and the quotient index is half its third Chern number, $\ell^2$ is a multiple of four. Hence $q\in\{4,6,8\}$ and $\int_X c_3\in\{0,-8,-16\}$.

At the original $\int_X c_3=-8$, the only numerical possibilities are

| $q$ | $h$ | Other pair multiplicities |
|---|---|---|
| 4 | 4 | $1$ |
| 4 | 2 | $2$ |
| 6 | 2 | $1,1$ |

For six simple smooth jumps one has $v^2=0$, so $v=0$ by the Hodge index theorem. The two quotient line types and their counts are then forced exactly as in Q27.A. No generic Picard-rank assumption enters. These are necessary conditions. The table gives no existence claim for $q=4$. Multiple jumps, singular jump fibres and an unstable general fibre fall outside this enumeration.

## G5 · Independent checks

The [guest](Q28B_Fibre.c) examined 184 projective points with multiplicity across the two coefficient choices and primes $11,13,17,47$. It computed the connecting determinant and derivative, then counted projective kernel vectors at each root of $G\det M$. The host independently expands the polynomial and uses exact rational polynomial division. Replacing $3K$ by $4K$ in both off-diagonal entries gives $G\det M=3G^3$, a collision control. At $p=17$ the six distinct roots reduce to two multiple roots in the control. The derivative gcd degrees over $\mathbb Q$ are zero and four respectively. Finite-field tests check arithmetic. The complex geometric conclusions follow from the arguments above.

The joint-direction cross-check uses the degree matrices and moment convention of [Q28.A](../hidden/report.md). The table suppresses $\epsilon$. The corrected columns use $d-\Delta_U$ for the visible lines and $d+\Delta_U$ for the hidden lines, where $\Delta_U=(4,-12,-8,0)$. Edge weights solve the incidence equations in orders $(A\to B,C\to B,D\to C)$ and $(3\to1,1\to2)$.

| Test | Visible columns | Hidden columns | Visible weights | Hidden weights |
|---|---|---|---|---|
| Ordinary | $(1,-27,25,1)$ | $(-4,-28,32)$ | $(1,26,1)$ | $(32,28)$ |
| Leading shifted | $(17,-19,1,1)$ | $(12,-36,24)$ | $(17,2,1)$ | $(24,36)$ |

The guest uses direct linear combinations. The [host verifier](verify.py) recomputes Chern data from intersections, solves fluxes by cutting the trees, and enumerates the ten numerical cases before fixing $c_3$. These calculations test only the two incidence systems and fibre restrictions. They do not establish a visible Yukawa rank or a corrected field equation.

The fresh x86-64 PCP-OS UEFI guest at 1920×1080 exited zero. The emulator was reaped and disposable scratch reclaimed. See [serial output](logs/Q28B_Fibre.serial) and [receipt](logs/Q28B_Fibre.json). Replay with `python -IBO -X utf8 verify.py` from this directory. All 27 payload records matched, including the final status. The checker rejected 139 variants, one for each of 136 computed fields, the failure flag, exit code and executable digest. Each test receipt included the altered serial digest and payload. The archived replay checks consistency and arithmetic without re-executing the guest. Both computations share host infrastructure. The Core, Mathematics, Science, Quality Assurance and Astra digests matched the [review pins](../../../review/basis.json).

## G6 · Disposition

Zero charge on the K3 fibre constrains the large-base chamber. It permits both the original six-jump geometry and the alternative with unstable general fibre at finite base size. The cycle retains the first geometry and escapes the original filtration's destabilizing line in the Q28.A chamber. Neither a change of smooth bundle topology nor a universal obstruction follows. No conclusion here concerns quantum vacuum selection or a measured unification theory.
