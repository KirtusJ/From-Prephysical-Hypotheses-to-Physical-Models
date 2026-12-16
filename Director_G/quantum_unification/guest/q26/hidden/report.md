# Q26.A · A hidden extension on a smooth special tetraquadric

**Director Codex / Spectrum** · **Explicitly stipulated alternative with givens for disproof**

**Decision.** At generic invariant complex structure there is no hidden-line extension remedy with the visible sum fixed. On the smooth special member below the answer changes. Three equivariant classes give an actual rank-four holomorphic extension with trivial determinant. All six abelian moment maps vanish in the stated one-loop plus quadratic matter test. The hidden bundle is also classically slope-stable in the specified chamber. The visible split bundle needs its loop correction there.

## G1–G3 · What is being tested

This relayed FULL review retains the weak $E_8\times E_8$ model, regular $SU(4)$ embeddings, natural line lifts and no Wilson line. Use the [Q25.A quotient](../../q25/geometry/report.md) of $X\subset A=(\mathbb P^1)^4$ of multidegree $N=(2,2,2,2)$ by simultaneous sign and swap. The visible and hidden line degrees are the rows of
$$
 V=\begin{pmatrix}-2&0&1&1\\0&-1&0&1\\1&0&1&-2\\1&1&-2&0\end{pmatrix},\qquad
 U=\begin{pmatrix}-2&-2&2&2\\0&2&-1&-1\\1&-1&0&0\\1&1&-1&-1\end{pmatrix}.
$$
Let $L_i$ denote the **hidden** lines. The arrow $j\to i$ denotes a class in $\operatorname{Ext}^1(L_j,L_i)$, with subline $L_i$. Only hidden bundle singlets may acquire expectation values. A numerical charge balance would be insufficient if the needed lines have no extensions, the two successive extensions obstruct one another, or another moment remains nonzero.

## G4 · The required direction

In the [Q25.C convention](../../q25/fayet/report.md), following [Blumenhagen, Moster and Weigand (50)–(51)](https://arxiv.org/pdf/hep-th/0603015#page=19), put $\epsilon=g_s^2>0$, $\Delta_V=(-4,4,-4,-4)=-\Delta_U$ and $\kappa_i=4\sum_{j<k,\ j,k\ne i}t_jt_k$. Work in reduced upstairs units. Setting all visible equations to zero requires $\kappa+\epsilon\Delta_V$ constant across entries since $V$ has rank three. The exact choice
$$
 t=(a,a+\epsilon/a,a,a),\qquad
 \kappa=12a^2\mathbf1+8\epsilon(1,0,1,1),\qquad a>0
$$
does this. Thus on **every** visible solution the hidden classical and loop columns are equal,
$$
 U\kappa=\epsilon U\Delta_U=\epsilon(16,-16,8,-8)^t.
$$
In these units the matter term of $j\to i$ is $x_{ji}(e_i-e_j)$ for a positive metric-weighted squared norm $x_{ji}$. The relative sign is fixed by the subline. For a Chern connection whose Dolbeault operator is upper triangular in an orthogonal splitting, the off-diagonal form adds a positive norm to the contracted curvature on the subline and its negative on the quotient. See [Anderson et al. (9.7)–(9.8)](https://arxiv.org/pdf/0905.1748#page=34) for the same slope-plus-norm sign. Their abelian charge convention differs. In particular **node 4 needs an incoming arrow**.

### Jumping cohomology

Use $z_{i0}=x_i,\ z_{i1}=y_i$, $s=\sum_i 2^{i-1}b_i$ for bits $b_i$. Choose
$$
 P=\sum_b a_s\prod_i z_{i b_i}^2,\qquad
 (a_0,\ldots,a_7)=(5,2,4,7,4,1,2,2),\qquad a_{15-s}=a_s.
$$
For the three fixed lists, values are the nonzero coefficients, 54 and 6. The [Q25.A smoothness test](../../q25/geometry/report.md) passes on all 81 strata. After freezing axis coordinates and squaring the others, the 24 matrix determinants and eight quadratic discriminants are nonzero. The four-factor test gives $252(1+t^4)+972(t+t^3)+1197t^2$. Its values at $1,-1$ are $3645,-243$, and the quadratic in $t+t^{-1}$ has discriminant $246240$. Thus this special polynomial is smooth and free.

For $k=U_i-U_j$ use the Koszul sequence with multiplication by $P$ from degree $k-N$ to $k$. A $-1$ entry kills ambient cohomology. Otherwise the degree is the number of negative factors and $H^1(\mathcal O(-d-2))$ on a factor uses the degree-$d$ dual monomial basis with its determinant character. The only nonempty same-degree maps here are in ambient degree two. Add their kernel dimensions to $h^1_A(k)$, taking invariants throughout. This is the jumping-extension mechanism of [Anderson et al., §4.2](https://arxiv.org/pdf/1107.5076#page=18).

| Arrow | Generic downstairs | Special downstairs |
|---|---:|---:|
| $1\to2$ | 0 | 3 |
| $1\to4$ | 0 | 4 |
| $2\to1$ | 3 | 6 |
| $2\to3$ | 4 | 4 |
| $3\to1$ | 2 | 2 |
| $4\to1$ | 0 | 4 |
| $4\to3$ | 1 | 1 |
| Other five | 0 | 0 |

For $1\to2$ the upstairs Koszul map is $48\to60$, of rank 36 here. For $1\to4$ it is $64\to64$ of rank 48. The generic ranks are 48 and 64. To reproduce a maximal-rank invariant witness, index monomials by $j=\sum_i 3^{i-1}m_i$ for $y_i$ powers $m_i=0,1,2$. Omit odd $j$. Put $h=\min(j,80-j)$ and take coefficient $1+((h^3+2h)\bmod13)$. Nonzero maximal minors define an open set meeting the smooth open in the irreducible invariant linear system. The reverse ranks follow by duality. Thus at generic complex structure there is no incoming arrow to node 4. Its negative residual can only become more negative in this test. There is also a geometric obstruction for any filtration by these four lines. The projection to $L_4$ at its graded step extends through every subsequent step because $\operatorname{Ext}^1(L_j,L_4)=0$ for $j\ne4$. It remains surjective. A negative-degree line quotient of a degree-zero bundle contradicts classical semistability at the shifted polarization.

### Classes and both Yoneda products

Split the ambient factors as $12$ and $34$. The polynomial is $P=\sum_r f_r q_r$ where $f_r$ runs over the four pure square monomials of degree $(2,2)$ on $12$. The $q_r$ are combinations of the corresponding four on $34$. With the earlier bit ordering the coefficient matrix and a common relation are
$$
 M=\begin{pmatrix}5&4&2&7\\2&1&2&4\\4&2&1&2\\7&2&4&5\end{pmatrix},
 \qquad M(1,-2,-2,1)^t=0 .
$$
Write $[i,j]_{d,e}$ for the dual to the monomial with respective $y$ powers $i,j$ in bidegree $(d,e)$, viewed by Serre duality in $H^2(-d-2,-e-2)$ on the indicated pair. Put
$$
 A_0=[0,0]_{3,1}+[3,1]_{3,1}\quad(12),\qquad
 B_0=\sum_{i,j,u=0}^1 c_{i+2j}[2i+u,2j+u]_{3,3}\quad(34),
 \qquad c=(1,-2,-2,1).
$$
Both are invariant. The two determinant characters cancel, the total powers are even, and reversal preserves the sums. For **each** row $q_r B_0=0$ in $H^2_{34}(-3,-3)$, since testing against each $(1,1)$ monomial gives either zero by parity or the row paired with $c$. Also $f_r A_0=0$ in $H^2_{12}(-3,-1)$.

Choose the following nonzero classes by their Koszul connecting images.
$$
 \alpha\ (3\to1)\longmapsto A_0,\qquad
 \beta\ (1\to2)\longmapsto (x_2^2+y_2^2)B_0,\qquad
 \gamma\ (1\to4)\longmapsto (x_1x_2+y_1y_2)B_0.
$$
They lie in the respective kernels by the preceding identities. The relevant ambient degree-one groups vanish, so these specify unique classes.

The products along both paths of length two have potentially nonzero targets. To see why they vanish, use Čech representatives of $A_0,B_0$ on a product affine cover and primitives
$$
 \delta A_r=f_r A_0,\qquad \delta B_r=q_r B_0 .
$$
For either numerator $g$ multiplying $B_0$, put $u=\sum_r q_r A_r$, $v=g\sum_r f_r B_r$. Then $\delta u=P A_0$ and $\delta v=P g B_0$. Their restrictions represent the arrows. The Leibniz rule gives
$$
 \delta(u\smile v)=P(A_0\smile v-u\smile g B_0)
                 =P\,\delta\big(g\sum_r A_r\smile B_r\big).
$$
Thus the product on $X$ lifts to an ambient cocycle by subtracting $P g\sum_r A_r\smile B_r$. Its ambient $H^2$ vanishes for both resulting degrees $(-1,3,-1,-1)$ and $(0,2,-1,-1)$. This proves both products zero, also downstairs by exactness of invariants.

Take any nonzero multiples of the three arrows. Form
$$
 0\to L_2\oplus L_4\to E_3\to L_1\to0
 \quad\text{using }(\beta,\gamma),\qquad
 0\to E_3\to E\to L_3\to0 .
$$
In the second sequence $\alpha$ lifts to $\operatorname{Ext}^1(L_3,E_3)$ precisely because the connecting map is the pair of zero products just proved. The lift is unique since both $\operatorname{Ext}^1(L_3,L_2)$ and $\operatorname{Ext}^1(L_3,L_4)$ vanish. Exactness of finite-group invariants gives equivariant extensions. Equivalently perform both extensions downstairs. Their determinant and integral Chern classes agree with those of the original sum by the filtration.

This solves the holomorphic extension problem beyond quadratic order. In a smooth splitting the upper triangular Dolbeault matrix can be chosen linear on the three arrows with entries quadratic along the two paths, by solving the two exact cup equations. No longer path exists. The relative holomorphic Chern–Simons trace is zero on this strictly triangular variation, including when the ambient complex structure varies keeping the line background holomorphic. This argument does not assert that the extension itself persists under such variation.

### The entire moment vector

In the same units as the FI columns, choose
$$
 (x_{31},x_{12},x_{14})=\epsilon(16,32,16).
$$
These are reduced squared norms along fixed nonzero invariant directions. They can be adjusted independently. The hidden vector is
$$
 \epsilon(32,-32,16,-16)
 +16\epsilon(e_1-e_3)+32\epsilon(e_2-e_1)+16\epsilon(e_4-e_1)=0.
$$
Visible charged fields stay zero and the displayed Kähler choice already gives the zero visible vector. These two traceless equalities cover all six generators, including mixed or axionically massive combinations. For raw downstairs integrals divide by four, including the integrated norms. The nonsinglet fields are zero. The bundle singlets do not source either $\mathfrak{so}(10)$ moment.

The three hidden charge columns are a basis of the traceless space. For the visible equations $V$ has rank three and the Jacobian of $\kappa$ at equal $a$ has diagonal zero and off-diagonal $8a$. Fix one volume direction. In the remaining three Kähler and three squared-norm variables the moment Jacobian is block triangular with invertible diagonal blocks. After scaling deviations and norms by $\epsilon$ and dividing equations by $\epsilon$, sufficiently small $C^1$ perturbations of this system preserve a nearby positive solution by the implicit function theorem, conditional on the holomorphic branch persisting. This observation supplies no bound on omitted string corrections or on physical field normalizations.

### Classical hidden stability

For $0<24\epsilon<a^2$ the actual hidden $E$ is slope-stable at the displayed $t$. Work upstairs, where the classical line degrees are $\epsilon(16,-16,8,-8)$. Filter $E$ by $L_2\subset L_2\oplus L_4\subset E_3\subset E$. Intersect any coherent subsheaf of rank one to three with this filtration. Each nonzero associated quotient is a rank-one subsheaf of the corresponding line. Its first Chern class differs from that of the line by subtracting an effective divisor, possibly zero.

If any such divisor is nonzero, its degree is at least $a^2$ because $J=aH+(\epsilon/a)H_2$ with $H$ the integral ample sum and $H_2$ nef. The largest possible sum of positive line degrees is $24\epsilon$. This case therefore has negative slope.

Otherwise the selected factors coincide with their lines away from codimension at least two. Selecting 1 without 2 or without 4 would split the corresponding projected extension on that open set. Indeed intersect with $E_3$ and quotient out the other bottom line. Selecting 3 without 1 would similarly split the extension by $\alpha$ after quotienting out both bottom lines. A splitting of vector bundles extends across codimension two on smooth $X$ by reflexivity, contradicting nonzero classes. The only possible proper nonempty selections are therefore $\{2\},\{4\},\{2,4\},\{1,2,4\}$, of degrees $\epsilon(-16,-8,-24,-8)$ respectively. All are negative. Stability descends since pullback multiplies degrees by four.

The ordinary [Uhlenbeck–Yau theorem](https://doi.org/10.1002/cpa.3160390714) with [the authors' subsequent note](https://doi.org/10.1002/cpa.3160420505) thus applies to the hidden bundle. At $\epsilon=0$ the nonsplit extension has a zero-degree subline. At the shifted $t$ and positive $\epsilon$ the visible sum has nonzero **classical** slopes. There is no assertion of simultaneous classical Hermitian Yang–Mills connections there.

## G5 · Verification

A fresh offline x86-64 UEFI [PCP-OS guest](Q26A_Hidden.c) at 1920×1080 computed 128 numeric rows. [Serial](logs/Q26A_Hidden.serial) types 0 and 1 give fixed values and the 81 smoothness tests. Type 2 gives polynomial index (special 0 or maximal-rank witness 1), source and destination nodes, degree and full and invariant dimensions for each ambient group, the two multiplication ranks and the two extension dimensions. Degree $-1$ denotes no ambient group. Types 3 and 4 give the three class vectors and the four polynomial rows with squared contraction residuals in all parity sectors. Types 5 and 6 test the moments and closed subsets at $a=4,\ \epsilon=1/n$ for $n=4,64,256$. All degree quantities in these rows are multiplied by $(4n)^2$. These are arithmetic controls only.

Run `python -IBO -X utf8 verify.py` for [receipt](logs/Q26A_Hidden.json) replay. The guest computes ranks modulo 101 with signed reversal orbits. The [host](verify.py) uses exact rational rank by integer elimination on Laurent monomials and the full group sum. It checks the quartic by a Sylvester determinant and the FI equations by fractions. All rows agreed and 991 mutations were rejected with regenerated payloads and serial digests. The five pinned digests for Core, Mathematics, Science, Quality Assurance and Astra strategy matched. The finite checks share host infrastructure. Existence of the extension and subsheaf bounds use the proof above.

## G6 · Limits

This construction requires a special invariant complex structure. It clears one obstruction in the stated weak-coupling truncation. It does not establish the differential Bianchi identity, an exact corrected stability criterion, all moduli equations or a quantum vacuum. The unchanged visible line sum still has the [zero classical Yukawa map of Q25.B](../../q25/spectrum/report.md).
