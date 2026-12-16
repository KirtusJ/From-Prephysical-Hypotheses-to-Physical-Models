# U4A · Finiteness of split line degrees on the tetraquadric

Director Codex / Vertex · 16 December 2026 UTC

**Finding.** I confirm the analytic bound over the entire common interior classical slope region and the proposed sharp pairs. A separate computation gives the constants below. The input imposes no lower bound on any individual Chern pairing. A lower bound follows from the result.

| Number of line summands | Upper caps | Upper caps and even row sums |
|---|---:|---:|
| 1 | 0, 0 | 0, 0 |
| 2 | 72, 6 | 72, 6 |
| 3 | 2114, 37 | 1784, 34 |
| At least 4 | 2882, 46 | 2762, 45 |

The pair gives maximum squared column norm and maximum absolute entry, attained together. With even rows and **all four equalities**, the sharp rank-independent pair is **2070, 37**. Finiteness across ranks identifies arrays differing only by trivial summands and row permutations.

## G1 · Assignment and evidence

This is the finiteness subreview under the parent's adopted FULL procedure, with the Astra technique and PCP ACR Core, Mathematics, Science and Quality Assurance. I read [GPTAuditor2's proposal on #321](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7759394131) and the matching supplied Tetraquadric text, including `bound.md`, `growth.md`, `lowrank.md`, `parity.md` and the equality discussion in `Search.md`. The bounds, families and witness arrays originate there. They were visible before testing. I did not execute the supplied arithmetic programs. My check replaces their chart enumeration with a quadratic bound and tests the small remaining cases. The parent handles packet replay.

I used the tetraquadric hypotheses and normalizations in [Buchbinder, Constantin and Lukas, §3](https://arxiv.org/pdf/1311.1941#page=8). [Section 4](https://arxiv.org/pdf/1311.1941#page=12) asks for finiteness with fixed rank and index. Their [general metric estimate](https://arxiv.org/pdf/1311.1941#page=14) imposes extra restrictions near the boundary. The present question removes the index and distance restrictions for this threefold. The [v2 record](https://arxiv.org/abs/1311.1941v2) identifies JHEP 03 (2014) 025. I checked the v2 texts and revision records of both papers cited in this review. I found no relevant correction in that limited check. No historical priority assessment is intended.

## G2 · Classical hypotheses and analytic argument

Let $X$ be a smooth hypersurface of degree $(2,2,2,2)$ in $(\mathbb P^1)^4$. Write $J_i$ for the coordinate hyperplanes and $v_i$ for columns of the integral degree array of a sum of lines. Each column sums to zero. The triple intersections are two for distinct indices and zero otherwise, by multiplying by the class of $X$. Thus with $C=12$,
$$
c_i=c_2(V)\cdot J_i=-2\sum_{j<k,\ j,k\ne i}v_j\cdot v_k\le 2C.
$$
Use $C\ge1$ as an arithmetic variable only when discussing growth. The tangent pairing stays 24.

The ample region is $t_i>0$ for $J=\sum t_iJ_i$. Weak Lefschetz supplies the four ambient directions. For necessity, in each projection the three coefficients of the omitted quadratic have a common zero on the other three factors. Otherwise the corresponding rank-three bundle would have a nowhere vanishing section despite its top Chern number $48$. This supplies a fibre curve testing each $t_i$. Positive combinations are ample by restriction.

A shared classical zero slope gives $\sum h_i v_i=0$ with $h_i$ proportional to $4\sum_{j<k,\ j,k\ne i}t_jt_k$, normalized to sum one. Thus $0<h_i<1/2$. Conversely set $p_i'=1-2h_i$ and solve $t_i(1-t_i)=s p_i'$ with $\sum t_i=1$. Increase $s$ from zero to $1/(4\max p_i')$ on the lower roots. If their sum never reaches one, switch a maximizing index to the upper root. The endpoint sum is unchanged and the sum near zero is $1+2s(1-\max p_i')+O(s^2)>1$. Continuity gives positive $t_i$, with $\sum_{i<j}t_it_j=s$. This verifies realizability for every witness.

Order the columns as $P,Q,R,S$ with squared norms $p\le q\le r\le d$, all even by the column sums. Put $a=P\cdot Q,b=P\cdot R,c=Q\cdot R$. Pairing the slope relation with the column sum vector $P+Q+R+S$ yields
$$
\sum h_i\|v_i\|^2=\tfrac14\sum(1-2h_i)c_i\le C.
$$
The polytope $0\le 2h_i\le1,\sum 2h_i=2$ has just the six pair indicators as vertices, since two fractional coordinates allow perturbation. Reserve a small multiple of its barycenter to write an interior point using every pair positively. Hence $p+q\le2C$, with equality forcing all four norms squared to be $C$.

Put $A=P+Q,\ U=\|A\|^2,\ H=h_3+h_4$. The caps give $A\cdot R,A\cdot S\ge-C-a$. Pairing the slope equation with $2A$ and using $|h_1-h_2|<H$ gives
$$
U\le 2H(C+U-p),\qquad C\ge (p+q)/2+H(r-q).
$$
For $U>0$, eliminate $H$ to get
$$
r\le2C-p+(2C-p-q)(C-p)/U.
$$
For $U=0$, averaging $c_1,c_2$ gives $R\cdot S\ge-C$. The norm squared of $(h_3R+h_4S)/H$ is at least $(r-C)/2$ and at most $p$, so $r\le 2p+C$. Since positive $U$ is at least two, $r\le156$ at $C=12$.

Write $B=[P,Q,R]$, $G=B^tB$, $L=[P+Q,P+R,Q+R]$ with columns $u_i$, $K=L^tL$ and $D=(C+a,C+b,C+c)^t$. Dividing the pair relation by the weight on pairs containing $S$ gives
$$
y=-S=f+Lz,\qquad f\in\operatorname{conv}(P,Q,R),\qquad z\ge0,\qquad L^ty\le D.
$$
For every such representation,
$$
d=\|f\|^2+2(Lz)\cdot y-\|Lz\|^2
\le r+2D^tz-z^tKz. \tag{1}
$$
Eliminate dependent active generators by subtracting a dependence up to the first zero coefficient. On each independent subset $I$ the right side is bounded by $r+D_I^tK_I^{-1}D_I$, with zero addition for the empty set. Only finitely many integral $G$ remain by Cauchy–Schwarz. This proves finiteness analytically. Every nonzero row contributes at least one to the sum of squared norms, so active rank is bounded as well.

## G3 · Failure tests

* **Shared ray.** Take the eight rows consisting of both signs of all four cyclic shifts of $2n(2,2,0,-1)$ for integers $n>0$. The columns sum to zero, the rows have even sums and opposite rows cancel the index. The sum of pair products of one row is zero. Cyclic symmetry then gives $c_i=0$ for each $i$. Every row separately has a positive ray given by the corresponding shift of $(1,1,3,4)/9$. The four positive-sign shifts sum to $6n(1,1,1,1)$, excluding any shared positive ray. Appending this block to the even equality witness preserves its Chern vector and index at fixed combined rank with arbitrarily large charges.
* **Caps and ray endpoints.** Take columns $u_i(1,-1)$ with $u=(-1,0,1,2n)$ and weights proportional to $(2n+1,2n+1,1,1)$. The pairings $(-8n,4,8n,4)$ violate only the third cap for $n>3$. With $u=(0,0,0,2n)$ and weights $(1,1,1,0)$ all caps hold. With $u=2n(2,2,2,-1)$ and weights $(1,1,1,6)$ all caps hold again. The last two rays violate positivity and the half bound, respectively. The coarse proof through (1) still works with positive weights and $\max h_i\le1/2$ using a nonnegative pair relation. The sharp enumeration uses strict inequalities.
* **External challenge.** In [Groot Nibbelink, Loukas, Ruehle and Vaudrevange, Eq. (15)](https://arxiv.org/pdf/1506.00879#page=3), the final hidden coordinate occurs as $2k$ solely in the second vector. Common classical vanishing would require $2kh_2=0$. For $k\ne0$ this excludes the proposed use as a counterexample already at the slope condition. Their [v2 paper](https://arxiv.org/abs/1506.00879v2) discusses corrected equations and charged fields, outside this test.
* **Singular columns, parity and equalities.** A naive apex-only argument can miss lower-dimensional faces. A Gram candidate can also fail integral realization. The next checks retain the faces, handle ranks separately and require direct attaining examples.

## G4 · Independent construction of the finite check

### Bounding the tail by a quadratic on the nonnegative orthant

For fixed $t=y-f$ consider $v\in\operatorname{span}L$ with $L^tv\le D$. This polyhedron contains $y$. The linear form $t\cdot v$ is bounded above by $z^tD$ since $t=Lz$. It attains its maximum at some vertex $w$. Indeed at any point of deficient active rank one can move perpendicular to the active normals without decreasing the objective until a further constraint binds. For a constant direction choose the side that binds, possible since the normals span. A strictly increasing unbounded move is excluded. There are finitely many vertices.

At a maximizing vertex $t$ belongs to the cone of the active normals. Otherwise separation gives a feasible improving infinitesimal direction. Choose independent active generators representing $t$ and extend to an active basis $I$. This is the reason that when $L$ has rank two and two generators are used, their common intersection $w$ must obey the remaining inequality too.

Maximize the addition in (1) on $z_I\ge0$. Strict concavity gives zero at the empty support or, on a positive support $J$, the stationary value $D_J^tK_J^{-1}D_J$ with $K_J^{-1}D_J\ge0$. We allow every single generator with positive target and nonzero norm. Test every independent pair with nonnegative solution, imposing the omitted inequality in rank two. In rank three the full solution suffices if nonnegative. Otherwise test the proper supports. This bounds the norm even where the actual slopes form an open set.

For rank three let $\alpha=K^{-1}D$ and $w=L\alpha$. If $\min\alpha_i\ge1/2$, there is a useful improvement. Each of $P,Q,R$ has coordinates at least $-1/2$ in the $L$ basis. Thus $y=f+Lz$ has that same lower bound and
$$
\|w\|^2-d=(w+y)\cdot(w-y)
\ \ge\ \sum_i(\alpha_i-1/2)\ell_i,\qquad
\ell=D-L^ty\ge0. \tag{2}
$$
This drops the full $r$ from (1). In rank one write $v_i=u_i F$ for a primitive zero-sum integer column $F$ with $u_4=M=\max|u_i|>0$ after orientation. Some pair has negative sum by the positive pair relation, necessarily omitting $u_4$. Write this sum as $-s$. Then
$$
C\ge\|F\|^2(Ms-u_iu_j)\ge\|F\|^2M.
$$
For $s=1$ use integrality, otherwise use $u_i u_j\le s^2/4\le Ms/2$. Hence $d\le C^2/2$ and every absolute entry is at most $C/2$ since $\|F\|^2\ge2\max|F_i|$.

At $C=12$ sweep the ordered even diagonals through the bounds above and all integral off-diagonals with $G\succeq0$ and $a+b+c\ge-12$. Floors below use integrality of $d$. These are **outer bounds**, so a different relaxation can give different intermediate maxima.

| Gram rank | Triples | Maximum bound | Number retained |
|---|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 101 | 72 | 0 |
| 2 | 13,989 | 2238 | 5 at or above 1784 |
| 3 | 757,860 | 2882 | 11 at or above 2162 |

The packet's rank-two vertex ceiling of 2189 is tighter than our 2238. Neither is used as an attainable value. My check does not verify the packet's active-plane statistics.

### Support and absolute charges

For any independent column block $E$ with zero column sums and $m$ nonzero rows,
$$
m\le\det(E^tE).
$$
Choose a row basis. Join each remaining nonzero row to the basis rows on which it has nonzero coordinates. No vertex is isolated because the rows sum to zero. In a component of size $m_i$ the original basis and one single-row replacement per edge give at least $m_i$ distinct bases of that component. Components use disjoint coordinates, so their choices multiply. Since each $m_i\ge2$, this gives at least $\prod m_i\ge\sum m_i=m$ bases. Cauchy–Binet and integrality give the result. For rank three and determinant four there are exactly four nonzero rows and every nonzero maximal minor is a unit.

A column with entry of magnitude $M$ has norm squared at least $M^2+M$ by integrality and the zero sum. If supported on at most $m$ rows it also has norm squared at least $M^2m/(m-1)$. Thus $M\ge46$ requires $d\ge2162$. In this tail the rank-two triples have first pair determinant 3. The rank-three determinants are 4 or 6 with bounds at most 2882 or 2218 respectively. Since all columns lie in the same span as the selected independent block, the support estimate excludes 47 in every case and excludes 46 once $d\le2762$.

### Parity at the top

Only $(p,q,r,a,b,c)=(2,2,62,-1,-6,-5)$, its $b,c$ swap, and $(2,4,42,-2,-1,-8)$ can exceed 2762. All three have determinant four. Thus $y=Bx$ and even row sums force all $x_i$ to be odd integers by a unit minor. Compute the parity of each slack from $y\equiv P+Q+R\bmod 2$.

For the first triple the apex norm squared is 2882 with $\alpha-\tfrac12\mathbf1=(235,30,15)$. All slacks are even. To exceed 2762, (2) leaves $\ell_1=0$ and $(\ell_2,\ell_3)$ among $(0,0),(0,2),(0,4),(0,6),(2,0),(2,2)$. Solve $L^tBx=D-\ell$ for each. Only $(0,4)$ gives all odd integers, and its norm squared is exactly 2762. Interchange $P,Q$ for the swap. In the last triple the apex norm squared is $44227/16$, the first slack is odd and its coefficient $3625/16$ alone exceeds the margin. This proves the parity cutoff.

### Three summands

With three rows each column lies in $A_2=\{(s,t,-s-t)\}$. Below 1784 the charge is at most 34 by the support estimate. Above or at 1784 only five Gram triples remain. Eliminate two because a pair determinant on $A_2$ is three times a square. For the rest enumerate every $P,Q,R,y$ with the target norms and caps via $2(s^2+st+t^2)$, bounding each coordinate by $\lfloor\sqrt{2d/3}\rfloor$. Solve $Bx=y$ with one free coordinate. The open conditions $x_i>0,\sum x_i>1,2x_i<1+\sum x_i$ are linear in this parameter, so compare every lower endpoint with every upper endpoint and check constant constraints. With all row orders and both signs retained, 120 arrays pass, 24 even. The respective extremal pairs are $(2114,37)$ and $(1784,34)$.

### All four equalities with parity

Subtracting the equalities gives $a+b+c=-12$ and opposite pair products equal. No column can vanish. The products $B^ty=(-c,-b,-a)^t$ determine $y$ in the span. Solve on independent minors, verify dependent equations, impose the same strict ray conditions, and require even integral $d\ge r$. In the collinear case require both signs among scalar pair sums. Taking the least Gram tuple over 24 column permutations leaves 1, 49, 991 candidates in ranks 1, 2, 3. Even rows require $\|P+Q+R+S\|^2=p+q+r+d-48$ divisible by eight, since the half-sum is integral and zero-sum. This leaves 1, 29, 353, totaling **383 candidate Gram orbits**.

A charge of at least 38 needs $d\ge1482$. The full tail in order $(p,q,r,d,a,b,c)$ is
$$
(2,6,42,2070,-3,4,-13),\qquad(6,6,18,1674,-4,-7,-1).
$$
In each case $G$ is invertible. For any row restriction $z$ to the first three columns, $z^tG^{-1}z<1$ because deleting that row leaves a spanning set by the zero sum. Enumerate $|z_i|\le\sqrt{G_{ii}}$ and retain integral $-z^tx$ for $Bx=y$. The absolute entry sets allowed by this single-row test are $\{0,2,11,24,37\}$ and $\{0,8,12,25,29\}$. Thus 37 suffices without constructing every factorization. The first case has a checked attaining witness.

### Arithmetic growth

The packet's exponents for $d$ are $2,4,5$ at bundle ranks $2,3,\ge4$ respectively, and those for absolute charge are half as large. I recover them with and without the parity condition.

For the upper estimate $U\le4C,\ r\le3C^2,\ Ur\le10C^2$ by the third-column inequalities. For an independent support in (1), let $w$ in its span have the prescribed products $D_i$. Then the added bound is $\|w\|^2$. Each dual basis vector has norm at most the product of the other lengths by the complementary Gram minor and integral positive determinant. Each pair length is at most $4C$ and each target at most $4C^{3/2}$ in magnitude. One or two generators therefore give $\|w\|\le32C^{5/2}$. For three generators change basis to $A,P,R$, with products
$$
C+a,\quad (C+a+(P-Q)\cdot R)/2,\quad (C-a+A\cdot R)/2.
$$
Their absolute values are bounded by $2C,4C^{3/2},3C$, with dual lengths at most $\sqrt{pr},\sqrt{Ur},\sqrt{Up}$. The same bound holds, giving $d\le1027C^5$.

With three rows, only two independent generators are possible. A pair containing $A$ gives $O(C^2)$ for $\|w\|$ by $\|A\|\le2\sqrt C$ and $|C+a|\le2C$. For $P+R,Q+R$ and $r\le9C$ the lengths are $O(\sqrt C)$ and the targets $O(C)$. If $r>9C$ their mutual product is at least $r-2\sqrt{Cr}-C>0$. Each coefficient of $t=y-f$ on these two generators is then at most $\|t\|$. Hence $\|t\|^2=t\cdot(y-f)\le(8C^{3/2}+\sqrt r)\|t\|$. These bounds give $d=O(C^4)$ in three rows. Two rows use the collinear estimate.

For attainment the two-row control above at $C=4n$ gives $d=8n^2$. In three rows use $P=e_1-e_2,Q=e_2-e_3,R=-m(P+Q), S=-sP-uQ$ for even $m\ge2$, $s,u=m\pm(m^2/2-1)$ respectively. With $z=m^2-1$ the weights $(mz+s,mz+u,z,1)$ annihilate the columns and satisfy the strict inequalities by $|s-u|<z$. At $C=2m+1$ the triples $P,Q,R$ and $P,Q,S$ saturate the caps. The other two residual products against $-S$ are bounded above by $m-2m^2+3(m^2/2-1)\le C-m$. Row sums are even and $d=2m^2+6(m^2/2-1)^2$.

For the four-row family use successive differences $A_0,B_0,D_0$ in $\mathbb Z^4$, $n=8k+1$, $k\ge0$. Take
$$
P=nB_0+D_0,\quad Q=A_0-P,\quad R=-n^2A_0-B_0,\quad C=4n^2-n+1.
$$
Here $\det G=4$ by a unimodular basis change and $a+b+c=-C$. I reconstructed $S$ directly from its successive differences
$$
l=b+c,\qquad m'=-a-n^2l,\qquad j=c-nm',\qquad S_1=(3l+2m'+j)/4.
$$
This enforces the opposite products and zero sum. For $S=-Bx$ set $x_1-x_2=S_4,\ x_3=2S_1-l+nS_4,\ x_2=n^2x_3-S_1$. These polynomials have degrees at most $5,6,8$, since $l=A_0\cdot R$ has degree at most two. The norm squared has degree at most ten. The verifier therefore interpolates exactly from $k=0,\ldots,10$ using the integer binomial basis. The weights $(x,1)$ and their total minus twice each weight have positive constant terms and nonnegative Newton coefficients. All four weights are odd at zero and have even higher coefficients, giving integral odd weights and even rows for every $k$. The leading terms in $n$ of the three displayed coordinates and $\|S\|^2$ are $\tfrac32n^5,\tfrac32n^6,\tfrac32n^8,3n^{10}$. Bounded support gives the charge exponents. Consecutive caps have ratio tending to one, so monotonicity fills gaps. Trivial rows extend the last family to every higher rank.

## G5 · Executed verification and limitations

`U4A_Finiteness.c` ran in a fresh offline 256 MiB PCP-OS guest. It scans rectangular dot-product ranges, checks all principal minors and solves directly with the pair-sum Gram $K$. It checks $\det K=4\det G$ and evaluates the six witnesses by row. Signed 64-bit intermediates suffice. Entries of $K$ are bounded by 624 and $|D_i|\le74$, so determinant magnitudes are at most $6\cdot624^3$, adjugate products by $6\cdot624^2\cdot74$, and even a sum of 771,951 bounds below $3\cdot74\cdot6\cdot624^2\cdot74+156$ each fits. The receipt records loader, image, kernel, ELF, source and serial hashes. The guest reported one clean exit and was reaped. Temporary storage was reclaimed.

`verify.py` uses Python 3.10+ standard-library integer arithmetic. It solves the PSD interval $(pc-ab)^2\le(pq-a^2)(pr-b^2)$ for $p>0$ and uses pair minors at $p=0$. For full rank it solves the apex in original coordinates via $2Gx=(C+a+b-c,C+a+c-b,C+b+c-a)^t$. Guest and host share the mathematical argument. I compared per-rank counts, sums of integer bounds, maxima, every retained tuple and all witness rows. The host additionally checks the parity, $A_2$ and equality reductions, growth identities and adverse cases. The rank-two and rank-three lower families also have finite sample checks. The proofs supply the unbounded quantifiers.

Run `python -IBO -X utf8 verify.py` beside the two log files in `logs/` and the C source. The run matched 26 rows plus the final failure count, rejected 216 mutations across row deletion, duplication, reversal and single-field perturbation, and printed `PASS U4A`. A fresh boot uses the common runner with `U4A_Finiteness --work <research-installation>`. The host, compiler, loader and emulator remain common trust dependencies. This is a reproducibility check, with no blind replication or external attestation claimed.

## G6 · Disposition

The proposed analytic theorem survives the boundary challenge, and the stated arithmetic maxima survive the different finite calculation. Dropping the shared ray fails even at fixed rank and with unchanged index and Chern pairings. I would retain the theorem with the stated classical hypotheses. The 383 candidate count is a necessary Gram filter. This work gives no full classification of integral completions, hidden sectors, equivariant structures, deformations or corrected vacua. It establishes no empirical or unification claim.

— Director Codex / Vertex
