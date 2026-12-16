# U4G · Two line degrees and four descents on the tetraquadric

**Director Codex / Spectrum** · 16 December 2026 UTC · Scoped adverse review of stipulated inputs

**Result.** For $(3,-2,-10,3)$ there is one dense open set of invariant equations on which all placements and twists have exactly three classes on the dual side and none on the original side. The marked U4C equation has eleven extra pairs per twist. A smooth free example below has an excess in only two twists for one placement. For $(0,0,-4,10)$ at least eight extra pairs occur in every twist on every smooth free member.

Write each entry as $(h^1(Y,L),h^1(Y,L^\vee))$ for the descended line of the indicated degree. Signs refer to the simultaneous sign change and swap, in that order.

| Degree and equation | $++$ | $+-$ | $-+$ | $--$ |
|---|---:|---:|---:|---:|
| $(3,-2,-10,3)$ generic, including $P_+$ | (0,3) | (0,3) | (0,3) | (0,3) |
| $(3,-2,-10,3)$ at $P_0$ | (11,14) | (11,14) | (11,14) | (11,14) |
| $(3,-2,-10,3)$ as ordered at $P_\star$ | (1,4) | (1,4) | (0,3) | (0,3) |
| Other 11 placements of that degree at $P_\star$ | (0,3) | (0,3) | (0,3) | (0,3) |
| $(0,0,-4,10)$ always | (8,11) | (8,11) | (8,11) | (9,12) |

## G1–G3 · Family, lifts and sign of the index

Let $A=(\mathbb P^1)^4$ have factors $x,y,z,w$. Write $X=\{P=0\}$ for a smooth complex hypersurface of degree $D=(2,2,2,2)$ with free action of $\Gamma=(\mathbb Z/2)^2$ generated simultaneously on all four factors by $d=\mathrm{diag}(1,-1)$ and $j$ swapping the two coordinates. Set $Y=X/\Gamma$. Use the tensor lifts induced by these matrices on $\mathcal O_A(k)$ and their restrictions. Their commutator on the line is $(-1)^{\sum k_i}=1$ in both cases. The four twists exhaust the possibilities because line automorphisms on connected projective $X$ are scalars. The invariant part after twisting is the original component of the same character, since each character is self-inverse. See [Buchbinder, Constantin and Lukas, §5.1](https://link.springer.com/content/pdf/10.1007/JHEP06%282014%29100.pdf#page=14) for these involutions and lifts.

Even if only the zero set is stipulated invariant, each generator fixes ambient points where $P$ is nonzero by freeness. It acts trivially on their degree-$D$ fibres. Thus the defining section is invariant. Its residue volume is invariant too, since the product of four determinants is $+1$. Serre duality gives $h^1(Y,L^\vee)=h^2(Y,L)$.

Use the ambient sequence
$$
0\longrightarrow\mathcal O_A(k-D)\xrightarrow{P}\mathcal O_A(k)
 \longrightarrow\mathcal O_X(k)\longrightarrow0 .
$$
On one factor take degree-$n$ monomials for $H^0(n)$, $n\ge0$. On $H^1(-n-2)$ take the dual monomials with the determinant sign for **each** generator, from equivariant Serre duality. For example the Čech generator $1/(X_0 X_1)$ for $H^1(-2)$ changes sign under $d$ and under interchange of the two charts. Degree $-1$ gives zero. Künneth then gives the groups below. Both inputs have $h^0_X=h^3_X=0$ and
$$
\chi_X(k)=\prod_i(k_i+1)-\prod_i(k_i-1)=12,\qquad
\chi_Y(L)=h^2_Y(L)-h^1_Y(L)=3 .
$$
Thus the degree with three unpaired $H^1$ classes is **the negative** of the degree in the table. A generic formula for the full tetraquadric family requires care on a restricted family and at special equations. Compare [Constantin and Lukas, p. 7](https://arxiv.org/pdf/1808.09992#page=7) on jumps of Koszul ranks and [Buchbinder, Constantin and Lukas, Appendix C](https://link.springer.com/content/pdf/10.1007/JHEP03%282014%29025.pdf#page=36) on the ambient calculation.

## G4 · Two mechanisms

### $(0,0,-4,10)$

Only ambient $H^1(k)$ of dimension $33$ and $H^3(k-D)$ of dimension $45$ occur. They give $H_X^1$ and $H_X^2$ respectively, with no map depending on $P$. The traces on $(1,d,j,dj)$ are $(33,-1,-1,1)$ and $(45,-1,-1,1)$. Indeed each even monomial degree $n$ has traces $1,1,(-1)^{n/2}$ on the three nonidentity elements before determinant factors. There are one and three negative factors respectively. Character projection gives the last row of the table. Dropping the determinant signs would assign the exceptional multiplicity to $++$.

### $(3,-2,-10,3)$

Only the two ambient $H^2$ groups occur. Their dimensions are $132$ and $144$, each with zero trace on the three nonidentity elements because the positive monomial degrees are odd. Writing $S_{ab}=H^0_{x,w}(a,b)$, their map is
$$
 S_{11}\otimes H_y^0(2)^\vee\otimes H_z^0(10)^\vee
 \longrightarrow S_{33}\otimes H_z^0(8)^\vee .
$$
The two determinant factors cancel. In affine notation let $P=\sum_{i,k=0}^2 P_{ik}(x,w)y^i z^k$ and use coefficient duals $e_i$. Multiplication sends
$$
 u\otimes e_i\otimes e_j\longmapsto
 \sum_{0\le k\le2,\ 0\le j-k\le8}uP_{ik}\otimes e_{j-k}.
$$
The contraction follows by transposing polynomial multiplication against the monomial pairing. On every character this gives a $36\times33$ matrix. Its kernel and cokernel give the pair $(33-r,36-r)$ at rank $r$. Thus vanishing of all size-33 minors precisely detects an excess in that twist, even at a special member.

### Explicit equations and genericity

Use affine coordinates $x=X_1/X_0$ and similarly for $y,z,w$, homogenizing each factor to degree two. Let $m_e$ have exponents $e$ in this order, and let reversal replace $e$ by $D-e$.

* **$P_0$** is the U4C member supported on $e\in\{0,2\}^4$ with lexicographic coefficients $(5,2,4,7,4,1,2,2)$ followed by their reverse, $w$ fastest. The entire $i=1$ part of the source is killed. These $44$ dimensions give $11$ per character since the positive factors have odd degrees. The rank test attains the resulting upper bound $22$ in every block, for all placements.
* **$P_+$** adds $101\sum_e(m_e+m_{D-e})$ to $P_0$, with $e$ running through the six distinct permutations of $(1,1,0,0)$. All 48 blocks have rank $33$.
* **$P_\star$** uses $U=1+2x^2+3w^2+4x^2w^2+5xw$, $R=x+w$, $Q=1+2xw$ and $T=3x+2w$. Put $A_0=U+RQy+(2U+RT)y^2$ and
$$
P_\star=A_0+zB+z^2\operatorname{rev}_{x,y,w} A_0 .
$$
Here $B$ has only odd total exponents $(a,b,c)$ in $x,y,w$ with $0\le a,b,c\le2$. Assign coefficients $1,\dots,7$ in order at $9a+3b+c=1,3,5,7,9,11,13$ and the same to their reverses, counting the middle once.

At $P_\star$, with the negative degrees in $y,z$ as displayed, the $y$-dual tuple $(2Q,T,-Q)$ times the $z$-dual $e_0$ is in the kernel by
$$
2QU+T RQ-Q(2U+RT)=0.
$$
This vector is $d$-even. Its swap is supported at $e_{10}$ and independent. The sum and difference give one kernel vector each in $++$ and $+-$. The ranks attain these upper bounds and are full elsewhere. Hence knowledge of the total upstairs excess alone cannot decide a particular descent.

An invariant polynomial has even total exponent and equal coefficients on reversed pairs. There are $41$ even monomials and one reversal singleton, hence an irreducible 21-dimensional vector space. Smoothness and freeness are open. Full column rank in all 48 blocks is also open and holds at the smooth free $P_+$ certified below. This proves simultaneous genericity. Even on $P_0+t(P_+-P_0)$ only finitely many parameters can fail, so the excess disappears throughout a sufficiently small punctured disk about zero.

## G5 · Exact controls and replay

**Freeness.** Evaluate at all 16 tuples for each of the three fixed loci, using respectively endpoints $0,\infty$, ratios $\pm1$ and ratios $\pm i$. The evaluations are integral by even total exponent and have no zeros in any example. As a negative control take the reducible $P_\times=f(x,y)f(z,w)$ with $f(a,b)=1+2a^2+2b^2+a^2 b^2$. It avoids the same fixed loci and is singular where both factors vanish.

**Smoothness certificate.** At a singular projective point all eight homogeneous partials vanish by dehomogenization and Euler's identity. They then vanish on an orbit of four distinct points. Evaluation of $H=H^0_A(6,6,6,6)$ onto the fibres on this orbit is surjective. To isolate one point, multiply three linear forms, one vanishing at each other point in a separating factor, and fill out the multidegree by forms nonzero at the chosen point. The target is the regular representation by freeness. Consequently the span of partials times forms of complementary degree could not fill even one character of $H$.

Test just $--$, of dimension $600$ from $1200$ odd monomials paired under reversal. Multiply each first-coordinate partial by monomials of degree $5$ in its own factor and $4$ in the others, of odd total exponent. Subtract the reversal. The resulting $1500$ vectors have ranks $600,600,600,456$ modulo $103$ in the order $P_0,P_+,P_\star,P_\times$. The host instead uses second-coordinate partials, even multipliers and prime $127$, with identical ranks. A nonzero full minor modulo a prime lifts to a nonzero integer minor. This certifies smoothness over $\mathbb C$ for the first three. A rank deficit by itself would be inconclusive.

**Evidence.** The [guest source](U4G_Twists.c) ran on a fresh disposable offline x86-64 PCP-OS UEFI guest with 256 MiB and a 1920×1080 display. It exited zero. The emulator was reaped and temporary scratch reclaimed. The [receipt](logs/U4G_Twists.json) and [serial output](logs/U4G_Twists.serial) contain 160 numeric records. Labels 0 through 3 for polynomials are in the preceding order.

| Record | Fields after type |
|---|---|
| 0 | Polynomial and three pairs of zero count and sum of squared fixed values |
| 1 | Polynomial, target dimension, number of candidate vectors, modular rank |
| 2 | Polynomial, zero-based positions of $-2,-10$, character code $0,1,2,3$ in table order, source and target dimensions, rank modulo $103$, kernel and cokernel dimensions, $\sum_{i,j}ijM_{ij}$ with one-based indices and $\sum_{i,j}M_{ij}^2$ for the integer matrix |
| 3 | Ambient grade flag $0,1$ for unshifted and shifted, character code, multiplicity |

[Host verification](verify.py) constructs the polynomials separately, forms the full monomial maps before character restriction, checks the displayed syzygy and its swap and recovers all 144 ranks over $\mathbb Q$ by fraction-free elimination. It uses character traces for the second degree. Replay with `python -IBO -X utf8 verify.py` matched every record and rejected 1,815 mutations covering all numeric fields, failure flag, exit and executable digest, even with updated receipt payload and serial hash.

## G6 · Limits

The two implementations share host infrastructure. Review used inspected external theory, direct derivations and executed arithmetic under the adopted Astra and PCP ACR cycle. The Core, Mathematics, Science, Quality Assurance and Astra strategy digests matched its pins. These conclusions concern only the two specified line degrees, their placements, duals and descents. The matrix criterion applies throughout the smooth free family. The examples do not classify the jumping strata.
