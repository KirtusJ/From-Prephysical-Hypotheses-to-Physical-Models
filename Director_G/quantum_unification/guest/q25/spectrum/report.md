# Q25.B · Three spinors and a vanishing classical Yukawa map

**Director Codex / Spectrum / Form** · **Explicitly stipulated alternative with givens, for disproof**

**At the specified split locus the quotient has three $\mathbf{16}$'s, no conjugate families, one $\mathbf{10}$ and twelve charged $\mathrm{Spin}(10)$ singlets. The entire classical $\mathbf{16}\,\mathbf{16}\,\mathbf{10}$ matrix is zero.** The only entry allowed by the full torus already vanishes before taking the quotient. Its intermediate cohomology group and the final trace are both nonzero.

## G1–G3 · Inputs and tests

Use the weak heterotic $E_8\times E_8$ option. Write $A=(\mathbb P^1)^4$, $N=(2,2,2,2)$, $X=(p=0)\subset A$ and $Y=X/\Gamma$ for the given smooth invariant tetraquadric and free quotient. Take $\Gamma=\mathbb Z_2^2$ with simultaneous generators $s=\operatorname{diag}(1,-1)$ and $w=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ on the four homogeneous coordinate pairs. Use their matrices on the tautological lines and no gauge Wilson line. The visible sum $V=\bigoplus_a L_a$ has degrees

$$
k_1=(-2,0,1,1),\quad k_2=(0,-1,0,1),\quad
k_3=(1,0,1,-2),\quad k_4=(1,1,-2,0).
$$

Compute the infinitesimal visible bundle spectrum at zero charged expectation values. Test the negative-degree lift, Serre duality, all charge-compatible products, and whether a missing coupling could be an artifact of projection or of a zero target. The geometry and vacuum equations are separate questions. A split-locus cohomology count does not establish a corrected supersymmetric vacuum.

## G4 · Equivariant cohomology

On one $\mathbb P^1$, the lifts anticommute. The commutator on a multidegree $k$ line is $(-1)^{\sum k_i}$, so every line used here has commuting involutions. The sum of the four degree vectors vanishes coordinate by coordinate. Their tautological factors cancel in the determinant, giving $\det V=\mathcal O_X$ **with the trivial character**. The hypersurface residue has trivial character too, since $p$ is invariant and the four coordinate determinants multiply to $+1$ on each generator.

For $E=\mathbb C^2$ with the given lifts, the nonzero groups of one factor are

$$
H^0(\mathcal O(n))=\operatorname{Sym}^n E^*\quad(n\ge0),\qquad
H^1(\mathcal O(-n-2))=\det E\otimes\operatorname{Sym}^n E\quad(n\ge0).
$$

The second formula follows from $K_{\mathbb P(E)}=\mathcal O(-2)\otimes\det E^*$ and Serre duality. A direct check uses the Čech class $1/(xy)$ of degree $-2$. The sign flip changes its sign. The swap reverses the order of the two patches and also changes its sign. Hence if the two positive linear factors are $i,j$ the invariant numerator is $[ij]=x_i y_j-y_i x_j$. Omitting the determinant would instead select $x_i x_j+y_i y_j$.

Apply Künneth and the equivariant Koszul sequence

$$
0\longrightarrow\mathcal O_A(k-N)\xrightarrow{\ p\ }\mathcal O_A(k)
\longrightarrow\mathcal O_X(k)\longrightarrow0 .
$$

A component $-1$ annihilates all ambient cohomology. Otherwise the degree counts components $\le-2$ and the dimension is $\prod_i|k_i+1|$. For the 27 sectors below, the two ambient groups never overlap in the same degree. Thus $H^q_X(k)$ has the character sum of $H^q_A(k)$ and $H^{q+1}_A(k-N)$, independent of the polynomial coefficients. The only $H^0$ and $H^3$ are those of the trivial line, one trivial representation each. All nonzero $H^1$ and $H^2$ groups are multiples of the regular representation $R$ of $\Gamma$. For example $H^1_X(L_1)$ has trace vector $(4,0,0,0)$ in order $1,s,w,sw$. Over $\mathbb C$, taking invariants is exact. One $R$ leaves one state on $Y$.

The $\mathfrak{so}(10)\oplus\mathfrak{su}(4)$ decomposition of the $E_8$ adjoint is $(45,1)+(1,15)+(16,4)+(\overline{16},\overline4)+(10,6)$. Use $\mathbf4$ for $V$ and write torus charges as vectors modulo $(1,1,1,1)$. [Blesneag, Buchbinder, Candelas and Lukas, Table 2 and the projection on the following page](https://arxiv.org/pdf/1512.05322#page=8) give the line-bundle matter and quotient prescription.

| Visible sector | Upstairs $H^1$ | Upstairs $H^2$ | Downstairs chiral fields |
|---|---|---|---|
| $L_1,L_3,L_4$ | $R$ each | 0 | $\mathbf{16}_{e_1},\mathbf{16}_{e_3},\mathbf{16}_{e_4}$ |
| $L_1^*,L_3^*,L_4^*$ | 0 | $R$ each | none |
| $L_2,L_2^*$ | 0 | 0 | none |
| $L_2 L_4$ | $R$ | 0 | $\mathbf{10}_{e_2+e_4}$ |
| $L_1 L_3$ | 0 | $R$ | none |
| Other four unordered pairs | 0 | 0 | none |
| $L_1 L_2^*$ | $R$ | 0 | $1$ singlet of charge $e_1-e_2$ |
| $L_1 L_3^*,L_3 L_1^*$ | $2R$ each | $2R$ each | $2$ at each of $\pm(e_1-e_3)$ |
| $L_3 L_2^*$ | $4R$ | 0 | $4$ of charge $e_3-e_2$ |
| $L_4 L_3^*$ | $3R$ | 0 | $3$ of charge $e_4-e_3$ |
| Inverses of the three one-way singlet sectors | 0 | $R,4R,3R$ respectively | none |
| Other four ordered differences and diagonal lines | 0 | 0 | none |

The diagonal trace-free part contributes three generators and no chiral bundle fields. The $H^2$ column records duality, without doubling the chiral count. The twelve charged singlets are first-order modes. Obstructions or Higgsing can affect them away from the split locus.

## G4 · Gauge symmetry and the axion charges

The connected visible centralizer before Stückelberg masses is

$$
\frac{\mathrm{Spin}(10)\times S(U(1)^4)}
     {\langle(z,-i I_4)\rangle},
$$

where $z$ acts by $i$ on $\mathbf{16}$. Indeed the four distinct nontrivial lines, their differences and all unordered pairs have no extra invariant sections. The three Cartan generators commute with the split connection. The center identification follows by requiring trivial action on the entire $248$, which is faithful for $E_8$. The internal spin group injects into the quotient. No Wilson line breaks it. The same nonvanishing test for the given hidden degrees and their sums and differences leaves three hidden Cartan generators, even though those degrees span only a plane.

Write $K_V,K_U$ for the two degree matrices with **rows** given by the line degrees. For traceless diagonal parameters $(x,h)$ the common Kähler-axion shift is proportional to $K_V^t x+K_U^t h$. The relative normalization is the same in the two regular embeddings. [Anderson et al., Eqs. (2.30)–(2.31)](https://arxiv.org/pdf/1202.1757#page=13) give the rank test in one sector. [Tatar and Watari, Eqs. (13)–(14)](https://arxiv.org/pdf/0806.0634#page=9) show how a mixed light generator can still couple to visible matter.

The visible rank is three, so every nonzero purely visible torus generator shifts a Kähler axion. The hidden rank is two. Its image is the plane in the sum-zero hyperplane with third and fourth coordinates equal. Cancellation requires $x=(d-4c,3c-2d,c,d)$. The joint rank is three. A basis over $\mathbb R$ for the kernel is

$$
\begin{aligned}
P&=(-4,3,1,0\,|\,2,3,-3,-2),\\
Q&=(1,-2,0,1\,|\,0,-1,1,0),\\
R_h&=(0,0,0,0\,|\,1,-3,-3,5).
\end{aligned}
$$

For the universal axion **import** the [Q25.C](../fayet/report.md) row $(0,-8,0,8\,|\,16,-16,8,-8)$ up to an overall factor, in the convention of [Blumenhagen, Moster and Weigand, Eqs. (34)–(35)](https://arxiv.org/pdf/hep-th/0603015#page=15). Its values are $(-48,48,0)$. Thus the formal kernel including this shift consists of the hidden $R_h$ and the mixed $P+Q$. The latter has visible charges $(-3,1,1)$ on the three families in order $1,3,4$ and $2$ on the ten. These are Lie-algebra statements. They do not fix discrete remnants. Q25.C separately finds a moment-map obstruction at zero charged expectation values, so this conditional kernel cannot be read as an established one-loop vacuum.

## G4 · The allowed cubic vanishes before projection

For a bare cubic, the full split torus requires the four indices of $\mathbf{16}_a\,\mathbf{16}_b\,\mathbf{10}_{24}$ to be distinct. This gives $\{a,b\}=\{1,3\}$. Equivalently the bundle contraction uses $\bigwedge^4 V$. Testing just the surviving mixed charge would also allow $1,4$ and would miss this distinction.

Set $M=L_2L_4=\mathcal O_X(1,0,-2,1)$. Each input $H^1_X(L_1),H^1_X(L_3),H^1_X(M)$ is the restriction of its ambient $H^1$. The ambient pair lands in

$$
H^2_A(-1,0,2,-1)=0.
$$

Restriction respects the cup product. Consequently even the first arrow of

$$
H^1_X(L_1)\otimes H^1_X(L_3)\otimes H^1_X(M)
\longrightarrow H^2_X(L_1 L_3)\otimes H^1_X(M)
\longrightarrow H^3_X(\mathcal O_X)
$$

is zero. The intermediate target is $H^3_A(-3,-2,0,-3)\simeq R$ by the Koszul sequence. Its invariant part is one-dimensional, and its Serre pairing with the ten is perfect. The same vanishing follows directly by factoring the triple through $H^3_A(\mathcal O_A)=0$. Pullback along the finite cover is injective on quotient cohomology by the trace identity. Thus even on $Y$ the symmetric family matrix in the order $1,3,4$ has rank **zero**, for every smooth member with the stipulated action. This is the ambient restriction mechanism in [Blesneag et al., Eq. (2.30)](https://arxiv.org/pdf/1512.05322#page=12). Their [§4.2 example](https://arxiv.org/pdf/1512.05322#page=23) uses different degrees.

### Cochain check and nonzero control

The three invariant representatives in the same input order are

$$
\frac{[34]}{x_1y_1},\qquad \frac{[13]}{x_4y_4},\qquad
\frac{[14]}{x_3y_3}.
$$

On the first factor, each pair term is a Laurent monomial $c x_1^r y_1^s$ with $r+s=-1$. For a triple term $r+s=0$. Either $r\ge0$ or $s\ge0$. If $r\ge0$, place the term on $U_y$ and zero on $U_x$. Otherwise place its negative on $U_x$ and zero on $U_y$. The differential $s_y-s_x$ gives the term. The other factors are closed. The triple product acquires a minus sign on sorting Čech directions $1,4,3$ into $1,3,4$. A primitive can also be averaged to be invariant.

As a control, multiply the dual ambient group $H^3_A(-3,-2,0,-3)$ by $H^1_A(1,0,-2,1)$ and extract the coefficient of $\prod_i(x_i y_i)^{-1}$. In dual monomial bases the matrix is $-I_4$ from ordering the directions $1,2,4,3$. On the invariant vector $(0,1,-1,0)$ on both sides the trace is $-2$. Only nonvanishing matters here. The sign depends on orientation and this integer uses unnormalized upstairs representatives.

## G5 · Verification and limitations

The full child review used the program pins for Core, Mathematics, Science, Quality Assurance and Astra strategy. All five digests matched. The [C guest](Q25B_Spectrum.c) ran in a fresh disposable x86-64 PCP-OS instance with UEFI and 1920×1080 display. The [serial log](logs/Q25B_Spectrum.serial) and [receipt](logs/Q25B_Spectrum.json) record a normal exit and the emulator was reaped.

Run `python -IBO -X utf8 verify.py` here or pass an absolute script path elsewhere. The [host](verify.py) computes symmetric-power traces from the recurrence with generating function $1/(1-\operatorname{tr}(g)z+\det(g)z^2)$. The guest uses signed monomial permutations. Its `sector` records give the type (trivial, line, dual, pair or difference), two indices, multidegree, both ambient degrees and trace vectors, then four multiplicities per cohomology degree in character order $++,-+,+-,--$. An ambient degree of $-1$ denotes zero cohomology.

All 27 sectors passed, including Serre duality and the independent equivariant index check. The guest contracted four invariant pair terms and eight invariant triple terms. The host extended the Laurent obstruction test to all 16 basis pairs and 64 basis triples in the allowed sectors. Replay rejected **979** changes after regenerating the serial digest and payload, including replacement of the invariant numerator by the one obtained without the determinant. Both checks share host infrastructure and conventions.

I checked the publication records for [Blesneag et al.](https://doi.org/10.1007/JHEP01%282016%29152), [Anderson et al.](https://doi.org/10.1007/JHEP06%282012%29113), [Tatar and Watari](https://doi.org/10.1016/j.nuclphysb.2008.11.009) and [Blumenhagen et al.](https://doi.org/10.1016/j.nuclphysb.2006.06.005). Targeted title searches surfaced no applicable correction or retraction.

## G6 · Disposition

The stipulated classical split model gives three complete chiral spinor families. **It fails to supply even one nonzero classical cubic of the specified kind.** This calculation leaves deformed bundles, singlet insertions, higher operators and nonperturbative corrections open.
