# Attaining the lower bound for the exterior square

## U4Q · Director Codex · 16 December 2026 UTC

**Theorem.** Keep the smooth free tetraquadric quotient at $P_0$, line degrees and polarization of [U4S](Cycle.md). Work with each of the 256 marked assignments satisfying $\chi_5=\chi_6$ and trivial total determinant. There are stable three-line points of the kind in [U4T](JointCycle.md), arbitrarily close to the split point, at which the [local six-line lower bound](ColorBlock.md) is sharp in the following sense. For each such point $E\oplus L_3\oplus L_2\oplus L_6$ there are arbitrarily close bundles
$$
  V=W\oplus L_3,\qquad
  0\subset E\subset F\subset W,\qquad F/E=L_2,\quad W/F=L_6
$$
with
$$
 (h^1,h^2)(\wedge^2 W)=(1,4),\qquad
 (h^1,h^2)(\wedge^2 V)=(1,7).
$$
The rank-five bundle $W$ is slope-stable at a nearby polarization for which $L_3$ has degree zero. Both successive two-step extensions are nonsplit. This shifts the polarization to one side of the common-slope locus. At the common slope itself these extensions obstruct polystability.

The three-line block mixed with $L_6$ alone had at least four pairs for these characters. The change uses $L_2$ as an intermediate line. A secondary cohomology product enters the rank calculation. Under the visible assignment $u(0)=(1,1,-5,1,1,1)$ in [U4Y](Hypercharge.md) the five mixed lines have the same charge. The remaining pair is in the sector of charge $2/6$ or its conjugate. The result is a holomorphic multiplicity statement. It neither sets a mass nor restores the canonical hypercharge level.

### 1. One simultaneous choice

Use $ij$ for $L_iL_j$, $i-j$ for $L_i L_j^\vee$ and a minus before a pair for its dual. Juxtaposition with a numeral elsewhere denotes tensoring by a line. Set $M=L_2$, $N=L_6$. Use $f=\chi_4+\chi_1$, $g=\chi_1+\chi_5$, $h=\chi_4+\chi_2$. A sign bit followed by a swap bit encodes a character as an integer from zero through three. Write $E_0=L_4\oplus L_1\oplus L_5$. In the order and normalization of U4T take
$$
 c=(3,5,-1,1,1,-2,6)^t,\qquad b=b_+,\qquad
 (a_7,a_8,a_9,a_{10})=(1,2,3,4).
$$
The fourth entry of $c$ **changes** from zero to one. Solve for the other six entries of $a$ as before. The following are determinants of the joint and secondary tests reduced modulo 1009. Each entry gives the six-column minor, thirteen-column minor and three-column minor of §4, respectively.

| $f$ | $g=0$ | $g=1$ | $g=2$ | $g=3$ |
|---|---|---|---|---|
| 0 or 1 | $(24,136,504)$ | $(321,938,213)$ | $(930,135,876)$ | $(726,50,49)$ |
| 2 or 3 | $(350,867,937)$ | $(98,889,40)$ | $(201,367,607)$ | $(654,789,882)$ |

All [three additional product tests](ColorBlock.md) still have rank three for the required characters. For $N$ the new odd minor has absolute value 703,080. Thus the same implicit-function argument gives $E(t)$ with first derivative $a+b+c$ and the same local lower bound at each sufficiently small $t\ne0$. Here $t$ is real. All differential operators will be compared by smooth identifications over this path.

There are three further cohomology checks.

1. **$E(t)N$.** At $P_0$ the shifted and unshifted grade-two groups of $56$ in the trivial character both have dimension three. Multiplication has rank two, verified on the three reversal sums. The even kernel and odd cokernel each have dimension one. The other two lines give three even grade-one and three odd grade-two classes in total. Thus $h^1=h^2=4$ at zero and also nearby by the equivariant index and semicontinuity. In particular we can lift the three grade-one classes of $46$.
2. **$\wedge^2 E(t)$.** Its only grade-one classes at zero are the two in $15$. The targets are two in $14$, two in $15$ and one in $45$. The arrow $c$ maps the two sources to $14$. Pair the ambient $(0,0,r,p^*)$ of $15$ and $(0^*,m,l,0)$ of $-14$ with the boundary $(0,n^*,o^*,q)$ of $C$, where a star denotes a dual exponent. The trace requires $m=n$, $r+l=o$, $p=q$. The two-by-two determinant is $8,-24,-24,80$ for $(\lfloor f/2\rfloor,g\bmod 2)=(0,0),(0,1),(1,0),(1,1)$ respectively. Hence at nonzero $t$ the dimensions are $(0,3)$. On the dual side the surviving grade-one classes have limits the ambient classes of $-45$ and $-15$.
3. **Mixed pairs.** Every line in $E_0 M,E_0 L_3,MN,ML_3$ is acyclic. The unshifted and shifted degrees each contain $-1$. The first two vanishings persist, and $NL_3$ has only $H^2$ of dimension three. Thus once the filtration exists, $H^\bullet(W L_3)=H^\bullet(N L_3)$.

All numerical tests in this article use upstairs traces and the character bases of U4S. Dividing a trace by the degree of the cover does not affect the ranks.

### 2. Small eigenvalues and the upper extension

We give the lifting argument because first derivatives by themselves can give an incorrect count. For a smooth path $D_t$ of Dolbeault differentials on a fixed compact base take the spectral projections of the Hodge Laplacians onto the cluster near zero. They vary smoothly, by a resolvent contour separating the rest of the spectrum. Work at fixed sufficiently high Sobolev order and use elliptic regularity for smooth inputs. The projections commute with the differential between adjacent degrees. Identify each cluster smoothly with the harmonic space at zero. On this finite complex the differential in grades one to two has the form
$$
 t B(t),\qquad B(0)=[\dot D_0].
$$
Indeed the derivative terms from the moving frame and projector vanish after compression at zero. Off the cluster the smooth inverse Laplacian gives a contracting homotopy. All complexes used below for this lifting step have zero grades zero and three in the cluster.

If $B(0)$ is onto, take a smooth right inverse $R(t)$ for $B(t)$, for instance by a fixed nonsingular minor. Every kernel vector $v$ of $B(0)$ lifts by $v-R(t)B(t)v$. Also, given a closed smooth family $y_t$ of grade two with $[y_0]=B(0)x$, we can solve
$$
 D_t z_t=t y_t,\qquad z_0=x
$$
for a prescribed harmonic $x$. On the cluster use $x+R(t)(\Pi_t y_t-B(t)x)$ in the chosen frame. Off it use $t$ times the contracting homotopy. If the dimension is constant through zero one can instead use the harmonic projections directly. Exact changes of initial representatives are obtained by adding differentials of smooth families. In each case there is a smooth choice linear in the varying input. Only the particular complexes just specified are needed. This does not assume smooth harmonic projections onto the **kernel** when its dimension jumps.

Take $D_t$ on $E(t)M^\vee$. The [line 2 matrix](ColorBlock.md) is onto. Use the kernel vector $p$ obtained by setting the last three of the six source coordinates in $4-2$ to $(1,2,3)$ and solving for the first three. Use a lift $p_t$ as above. Define $F$ by the class $t p_t$. For a class $e$ in the sixteen-dimensional $H^1(MN^\vee)$, define the connection on $W$ by adjoining the column $(z_t,e)^t$ to that of $F$, with
$$
 D_{E(t)N^\vee} z_t=-t p_t\wedge e.
$$
These are exactly the off-diagonal integrability equations. The split class $x$ to prescribe for $z_0$ is the first odd boundary vector of $5-6$ in the trivial character. Its representative and reverse have $y,z$ indices $(0,0),(2,2)$, with plus sign.

Such an $e$ exists. At zero the required equation on cohomology is
$$
 [p\wedge e]=-[c\wedge x]\quad\text{in }H^2(4-6).
$$
The right side is nonzero by the odd minor. The map on the left has rank three for all $f,g,h$. To check this, take $p=(i,0,r^*,s)$, $e=(j,q^*,k,v)$ and the dual boundary $(1^*,l,0,w^*)$ of $6-4$. The trace conditions are $i+j=1$, $q=l$, $r=k$, $s+v=w$. The [rational calculation](checks/u4q.py) checks the three-by-sixteen ranks for the same $p$ as above. Any overall trace sign is absorbed by solving for $e$. We choose the sign consistent with the displayed integrability equation.

Now the lifting argument for $E(t)N^\vee$ applies since the third product in U4T is onto. Thus this is an actual family of bundles with the prescribed leading column. At fixed nonzero $t$ both adjacent extensions are nonsplit. Conjugating by constant diagonal matrices on $E,M,N$ with entries $\epsilon^2,\epsilon,1$ takes all off-diagonal entries to zero as $\epsilon\to0$. Each nonzero $\epsilon$ gives an isomorphic bundle. This supplies representatives arbitrarily near the stated point even though $z_0$ and $e$ in the calculation are not small.

### 3. Connecting homomorphism

Since $E(t)M$ and $MN$ are acyclic, the sequences for the exterior square give the middle map
$$
 \begin{aligned}
 H^1(FN)&\simeq H^1(E(t)N)
 \xrightarrow{\ \partial_t\ } H^2(\wedge^2 E(t))\simeq H^2(\wedge^2 F),\\
 H^1(\wedge^2 W)&\simeq\ker\partial_t .
 \end{aligned}
$$
Here the identifications mean that $\partial_t$ is the connecting map transported by the indicated isomorphisms. The domain has dimension four, the target three. We exhibit a nonsingular minor using the three columns with limits in $46$. Test by the three Serre-dual rows with limits in $-45$ and $-15$ from §1. The lifts used for those rows exist by §2 applied to the dual of the two-column calculation. Lifting them further to $(\wedge^2 F)^\vee$ uses the acyclic $(E(t)M)^\vee$ and its smooth contracting homotopy.

For a row $\beta$ and column $u$ the connecting pairing is the trace of the row contracted against $u$ and the upper extension column. This follows by differentiating $u\wedge N$ in a smooth splitting of $\wedge^2 W$. Orient the rows consistently. At order zero the $-45$ row sees just $u$ and $x$. Both $-15$ rows vanish since $u$ lives in $46$. For their first derivative the following list exhausts the contributions.

* Varying $z_t$ cannot contribute since the original row has no slot for $L_4$. The part of the lifted row involving $M$ also contributes zero through first order. Its equation has right side proportional to $t$ times the contraction with $p_t$. At zero the leading contraction of a $-15$ row with the image of $p$ in $L_4$ vanishes. Its acyclic correction can be chosen of order $t^2$.
* The derivative of $u$ contributes only its $16$ component. The derivative of the row contributes only its $-45$ component, since $x$ lives in $5-6$. Both derivatives use the arrow $a$ from $4$ to $1$.

Write $b'$ for a $-15$ row, with the prime distinguishing it from the bundle arrow $b_+$. Use the order of cochains in which the row acts on the input from the left. The two equations for these contributions and the resulting element in $H^2(6-5)$ are
$$
 d u_1=-a\smile u,\qquad d b_1=-b'\smile a,\qquad
 [b_1\smile u+b'\smile u_1]. \tag{1}
$$
For instance the equation for a closed row of degree one viewed as a map of complexes has the input differential with a plus sign on the left of the equation. This gives the second minus sign in (1). Pair (1) with $x$. The ambiguity in $u_1$ vanishes in cohomology since $16$ has no grade one. The ambiguity in $b_1$ is a grade-one $-45$ class. Downstairs this adds only a multiple of the first row and cannot change the determinant.

### 4. Evaluating the secondary product

For the role of higher products in such calculations see [Gray on vanishing conditions in heterotic compactifications](https://arxiv.org/pdf/2406.19191#page=8). In particular, lifting a bundle to the ambient space by itself gives no general vanishing theorem here. The calculation uses a non-ambient input $x$, and already $H^2(T,4-6)$ is nonzero.

We detail how (1) can be evaluated on ambient Čech cochains. With the differential and ordered cup of U4S, (1) is closed by the signed Leibniz rule. If $a$ changes by $dP$, take $u_1-Pu$ and $b_1+b'P$. The result is unchanged. If $b'$ changes by $dQ$, take $b_1-Qa$ and the product changes by $d(Qu_1)$. If $u$ changes by $dR$, take $u_1+aR$ and the product changes by $-d(b_1 R)$. Thus the indeterminacy is precisely given by the closed additions to the primitives. These are the elementary triple Massey product identities, cf. [Milivojević, §1](https://archive.mpim-bonn.mpg.de/id/eprint/4905/1/mpim-preprint_2023-8.pdf#page=3).

In particular a product-preserving quasi-isomorphism carries the resulting class modulo indeterminacy to the corresponding class. For the comparison use the total complex of the ordered two-chart resolutions on the four factors with smooth Dolbeault coefficients, restricted to $X$. Global Dolbeault forms include by restriction, and holomorphic ordered cochains include in Dolbeault degree zero. These are multiplicative comparisons with the total signs. The first computes the same cohomology by partitions of unity in each chart direction. For the second, the final intersections are affine or analytically Stein, so the higher Dolbeault groups on them vanish. One can use holomorphic cochains throughout. The ambient representatives restrict to this comparison complex. The known restriction and boundary descriptions of the classes follow from the Koszul sequences. If a primitive is not equivariant, average it over the deck group for the fixed projected inputs. Testing against the complementary projected classes is unchanged, by invariance of the trace. This avoids requiring the ordered cup to be strictly invariant under interchange of charts. Finally the ambient product pairs with the boundary of $x$ by the connecting map of the hypersurface sequence. All displayed coefficients refer to the same choice of upstairs trace.

Write the monomial indices as follows. The second column is the degree on the ambient space for the representative used.

| Variable | Degree | Indices |
|---|---|---|
| $a$ | $(0,1,3,-6)$ | $(0,d,s,t'^*)$ |
| $u$ | $(0,1,-4,1)$ | $(0,j,r^*,p)$ |
| $b'$ | $(0,0,-3,3)$ | $(0,0,n^*,v)$ |
| boundary of $x$ | $(-2,-4,2,0)$ | $(0^*,q^*,k,0)$ |

Use $z$ for the third chart coordinate and solve along that factor. The product $a\smile u$ has sign $-1$ from moving the fourth cochain past the third. Thus the primitive $u_1$ has chart-one coefficient $[s\le r]$ on $z^{s-1-r}$ in degree $-1$. In $b'\smile a$ the order already agrees with that of the factors. Assigning a constant to chart zero gives $b_1$ chart-zero coefficient $[s>n]$ on $z^{s-1-n}$ in degree zero. The product $b_1\smile u$ has the extra negative sign. The entry, before taking orbit sums, is therefore
$$
 [q=d+j]\,[t'=v+p]\,[s+k=r+n+1]\,\big([s\le r]-[s>n]\big). \tag{2}
$$
For the first row use $(0,l,0,w^*)$ of $-45$ instead. The entry up to the choice of first row sign is $[q=j+l]\,[k=r]\,[p=w]$.

Changing $z$ to $1/z$ and assigning the ambiguous constant to the new first chart adds $[k=r]$ inside the last factor of (2) once orientations are identified. This is the previously described ambiguity. Here even the resulting projected matrices agree for the particular $x$. The test also adds two independent multiples of the first row by hand to avoid relying on this coincidence.

For example $f=g=0$ gives, up to row operations adding the first row to the others and an overall trace convention,
$$
 \begin{pmatrix}
 2&0&0\\
 33/350&22182/875&-6\\
 -2483/175&2&-8
 \end{pmatrix},
 \qquad \det=-333912/875.
$$
The other nonzero minors appear in §1. For the actual pairing the last two rows vanish at zero. After division of those rows by $t$, their limit is (2) modulo the first row. Hence the chosen minor has nonzero leading coefficient at order $t^2$. This proves surjectivity for all sufficiently small nonzero $t$. The kernel has dimension one. The mixed terms in §1, the index and the vanishing of grades zero and three now give the theorem's counts.

### 5. Stability of the rank-five bundle

Use the degree covectors
$$
 d_s=(3,3+s,1,1).
$$
They are proportional to the square classes of Kähler forms for all small $s$ of either sign. Indeed $d_0$ has this property by U4S and the derivative of squaring is twice multiplication by the Kähler class, an isomorphism by hard Lefschetz. Alternatively on the four ambient generators the derivative has zero diagonal and off-diagonal entries proportional to the sums of the remaining two coordinates. At $(r,r,1,1)$ the two alternating directions have nonzero eigenvalues, and on the pair-constant directions the determinant is proportional to $4r-4(1+r)^2\ne0$. The ambient classes span the real space by Lefschetz on the cover and transfer.

The degrees of $E,M,N$ are $-s,-s,2s$ and the degree of $L_3$ remains zero. Test a nonzero saturated subsheaf of smaller rank against the filtration. Each successive image has nonpositive $d_0$ degree by stability. Equality of the sum with zero requires each image to vanish or have full rank in its factor with no divisorial defect. A full-rank image then agrees with the factor outside codimension at least two. This uses positivity of $d_0$ on every nonzero effective divisor.

If $M$ occurs but $E$ does not, the intersection with $F$ splits the first extension off such a subset. If $N$ occurs but $M$ does not, the image in $W/E$ similarly splits the second. A splitting of vector bundles extends across codimension two by Hartogs applied to the bundle of homomorphisms, cf. [Stacks, Lemma 0EBJ](https://stacks.math.columbia.edu/tag/0EBJ). Neither split is possible. Hence in the degree-zero case only $E$ or the first two factors can occur, giving negative degree for $s>0$.

For the other subsheaves the initial degree is at most $-1$ in integral covering units. Fix a small positive endpoint $s_0$. There is a common upper bound $B\ge0$ for their $d_{s_0}$ degrees. For example embed each of the three factors into a finite sum of sufficiently positive line bundles using global generation of its twisted dual. Exterior powers then bound the degrees of determinants of all the successive images. The bound is independent of the extension classes for the fixed factors. For $0<s<s_0/(1+B)$ the interpolated degree is negative by linearity. This proves stability without assuming finiteness of the collection of subsheaves. The reverse sign destabilizes by $E$.

For the specific hidden flux of U4Y, $H_2=0$ and $3H_1+H_3+H_4=0$. Consequently the hidden slope stays zero on this path. In the notation of [U4K](SplitSlopes.md), the Chern correction vector for these columns is $(-18,-6,-6,-6)$. It too is annihilated by $H$ and by the degree of $L_3$. These are numerical contractions on the remaining Abelian directions. The argument does not prove stability for a corrected differential equation.

### 6. Checks and scope

The [host replay](checks/u4q.py) uses rational elimination. A [PCP-OS calculation](guest/U4Q_Secondary.c) works modulo 1009 and reverses the chart convention in (2). See its [transcript](guest/logs/U4Q_Secondary.serial) and [receipt](guest/logs/U4Q_Secondary.json). The 308 numerical rows include the earlier ranks recomputed at the new $c$. The programs share the geometry and the monomial conventions. The [Lean file](lean/SecondaryCup.lean) verifies selected algebraic identities for (1), the chart rule, row ambiguity, determinant scaling and representative value, right-inverse correction, dimension and stability implications. The comparison of resolutions, elliptic estimates and identifications of the geometric maps remain written arguments.

Gemini Neon in the desktop application derived (2) from the cochain data without being given its proposed value. Claude Opus checked the subsheaf argument and pointed out the uniform bound for fixed factors. Those checks are additional challenges, not independent physical data. The result is local in the space of holomorphic bundles. It does not decide if a different branch can remove the last color pair.
