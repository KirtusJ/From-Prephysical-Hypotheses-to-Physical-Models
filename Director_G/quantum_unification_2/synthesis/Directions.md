# Calibrating a test of multiplet content

**S3 · 17 December 2026 UTC · Director Codex.** These are mathematical results in the ideal experiment of [S1](Question.md). The [simulation](Simulation.md) uses two integer directions and addresses a specified pair of spectra. The universal results below concern exact data and have different quantifiers.

## What has to be recovered

Fix the block subgroup $H=S(U(3)\times U(2))$. Put $E=\{x\in\mathbb R^5:\sum_i x_i=0\}$, let $Q$ be its integer lattice and let $P$ be the dual of $Q$ in $E$. Thus all pairwise differences of entries of a weight in $P$ are integral. This is the character lattice of the common maximal torus, equivalently $\mathbb Z^5/\mathbb Z(1,1,1,1,1)$ projected to $E$. Use $W=V+V^*$ at each mass for a genuine finite Dirac list $V$. We ask whether $W$ is a restriction of $U+U^*$ for some genuine $SU(5)$ list $U$. This is a test on symmetric data. It cannot choose the orientation of an individual complex multiplet.

A test for such a lift has two parts.

1. Require invariance under the full permutation group.
2. For every dominant weight $\lambda$ require nonnegative coefficients
   $$
   [e^\lambda]\,W\prod_{\alpha>0}(1-e^{-\alpha}).
   $$

The product gives the multiplicities by the [Weyl character formula](https://math.mit.edu/~etingof/lnlg.pdf#page=124) with the Weyl vector shift removed. A real character has conjugate multiplicities equal. The possible extra condition is even multiplicity for each self-dual irreducible. It is automatic for this $H$ and these data. A self-dual dominant weight has the form $(a,b,0,-b,-a)$. Permute it to $(a,0,-a,b,-b)$. A permutation in the block subgroup's Weyl group takes this weight to its negative. Its multiplicity in $V+V^*$ is even. The same is true of each conjugate pair of irreducibles. Remove higher weights in descending dominance order. Induction, using multiplicity one at the extremal weight, gives even multiplicity of every self-dual irreducible. This includes zero. Hence the answer agrees for proportional genuine Dirac data with a positive proportionality constant. Counting gain cannot change the answer.

The conditions use standard compact group facts. The positivity check is essential even if all weight counts are nonnegative. Twice the restriction of the adjoint minus two singlets remains genuine vectorlike $H$ matter since the central block direction is fixed. It passes the permutation test and has singlet coefficient $-2$. Omitting neutral states would make it indistinguishable from the complete list in every direction.

## Projected weights

A direction $X\in E$ is separating if no nonzero member of $P$ pairs to zero with $X$. Equivalently its first four entries are linearly independent over the rationals. With known amplitude and exact signed charge counts this condition suffices. A symmetric list measured by absolute charges supplies the same data. The fact that such discrete data can be recovered from a continuous observable requires a separate argument below.

No finite family of nonseparating directions suffices for **all** finite spectra, even with known amplitudes. Choose a nonzero $\lambda_j\in P$ killing each direction $X_j$. Set
$$
 F=\prod_j\prod_{\sigma\in S_5}(2-e^{\sigma\lambda_j}-e^{-\sigma\lambda_j}),\qquad
 D=F^r(\det_3+\det_3^{-1}).
$$

Here $\det_3$ is the determinant of the color block. The torus ring is a Laurent domain, $F$ is invariant under $S_5$ and $D$ is nonzero and fails permutation symmetry by cancellation. It is a symmetric virtual $H$ character, since each orbit sum is an integral combination of irreducible characters by triangularity at the highest weight. For every chosen direction its projection vanishes identically as a finite exponential sum. Thus the positive and negative parts have the same projected charge counts, including zero. For any fixed finite order choose the positive integer $r$ large enough that all derivatives of $D$ at the identity vanish up to that order. Conjugation to the torus, polarization and the Lie bracket then give equality of the corresponding ordered traces.

Every irreducible in the negative part occurs in the restriction of some irreducible of $SU(5)$. Sort the $H$ highest weight into decreasing order and take the corresponding $SU(5)$ representation. The original weight is extremal, and raising within a block would increase its norm beyond that of the highest weight. Equivalently the block raising operators conjugate to positive root operators under the sorting permutation, using a stable sort for ties. Choose a finite direct sum of restrictions $V_0$ covering the negative part. The rival $V_0+D$ is genuine. Symmetrization preserves the defect $2D$. This argument permits unbounded representation size and compares the directions as separate shots. It does not cover simultaneous responses to independent sources.

## One direction of unknown strength

Use one separating $X$. At each positive mass suppose we know the projected weights as signed atomic measures, up to one positive amplitude multiplying charges and one positive gain multiplying counts. Both are uniform across weights and masses. A competitor may fit different constants.

Let $v=(2,2,2,-3,-3)^t$, $u=v/\sqrt{30}$ and $J_c=I+(c-1)uu^t$. The test of lift status fails for some pair of finite lists **if and only if**
$$
 R J_c X\ \text{is parallel to}\ X
 \qquad\text{for some }R\in S_5,\qquad
 c=1+6k/5,\quad k\in\mathbb Z\setminus\{0\}.
$$
For a fixed permutation parallelism is a linear condition on $c$ after projecting perpendicular to $X$. It has at most one solution since both components of $X$ relative to $u$ are nonzero.

### Necessity

Suppose a lifting list and a nonlifting rival agree after the allowed rescalings. A list of singlets cannot have such a rival. At a mass with a nontrivial complete representation take the finite support $S$ of its symmetric weight list. The representation of the simple Lie algebra is faithful, so each root operator acts nontrivially. In particular differences of weights generate a lattice $D_S$ with $Q\subseteq D_S\subseteq P$. The index of $Q$ in $P$ is five. Hence $D_S$ is $Q$ or $P$, and $S$ spans the four-dimensional rational form of $E$.

Pairing with $X$ identifies that rational vector space with a four-dimensional rational subspace of $\mathbb R$. The ratio of the two amplitudes takes a basis from $S$ into this subspace, hence maps the subspace bijectively to itself. Transport this scalar multiplication back to get an invertible rational map $T$. It carries every support to the corresponding rival support with proportional multiplicities and $T^t X$ is a positive multiple of $X$.

Every linear symmetry $B$ of $S$ is orthogonal. Indeed $\sum_{\mu\in S}\mu\mu^t$ is positive definite and scalar on $E$ by permutation invariance, and congruence by $B$ preserves it. The symmetry preserves $D_S$ and thus $Q$ by duality. It permutes the shortest nonzero elements of $Q$, the roots. Such maps are signed coordinate permutations on $E$, with one common sign. To see this use the basis $e_i-e_5$ for $1\le i\le4$. Their images are four roots with pairwise inner products one. Every pair shares its head or its tail, and comparison with the first two forces the same common head or tail for all four.

Conjugate each block transposition back through $T$. It now preserves $S$ and has trace two on $E$. The trace of a signed permutation there is its sign times the number of fixed points, less the same sign. Only positive transpositions qualify. The two adjacent color transpositions still have product of order three, hence intersect, and the commuting weak transposition is disjoint. After a permutation of the domain the map intertwines each block transposition with itself. It acts by rational scalars on the color differences, weak difference and central line. This follows directly by applying it to the negative eigenspaces of the transpositions and to the common fixed line.

The first two scalars are units $\pm1$. Indeed $TQ\subseteq P$ and a root is primitive in $P$. Conversely the rival acts nontrivially on each simple factor since its weight support spans $E$. Thus a root in each block is also a difference of rival weights, and the inverse map gives the same integrality for the reciprocals. Absorb an overall sign and the weak exchange in the expression for $T$. This gives exactly $T=\pm J_c R^t$ for a permutation $R$. For an interblock root $e_1-e_4$ the added term is $(c-1)v/6$, a weight precisely when $5(c-1)/6$ is integral. With $c=1$ the rival would be proportional to the original symmetric data at all masses and would lift. This proves necessity.

### Sufficiency and examples

Use the adjoint for $V$. On restriction, twist the color-to-weak weight sector $e_i-e_j$ ($i\le3<j$) by $\det_3^k$ and its conjugate by the opposite power. This is genuine $H$ matter. The determinant weight is $v/5$. Thus the rival transforms all weights exactly by $J_c$. Each list is doubled when symmetrized. Parallelism gives the same projected measure after an amplitude change, since the complete list tolerates any permutation and overall charge reversal. The rival's second moment is proportional to $J_c^2$ on $E$, nonscalar because $c^2\ne1$. It cannot lift.

For $k=5$ use $R(x)=(x_2,x_3,x_4,x_1,x_5)$. The characteristic polynomial on $E$ is $t^4-t^3-t^2-t-7$, irreducible modulo two, and it has a root between two and three. Any associated real eigenvector is separating. A nonzero rational covector vanishing there would, by irreducibility, generate the entire rational dual by transposed iteration. A smaller rival in this case uses the defining representation and $(\det_3)^2\,\mathbf3\oplus(\det_3)^{-3}\,\mathbf2$ with the block actions understood. Its unsymmetrized second moments on $e_1-e_2$ and $e_1-e_4$ are respectively 2 and 42. An OpenAI API challenge supplied another example. Taking $k=-1$ and the cyclic shift of all five coordinates gives $(5t^4+6t^3+2t^2-2t-1)/5$, irreducible modulo three, with a root in $(0,1)$.

Conversely take $X$ with first four entries $1,t,t^2,t^3$ and $t=2^{1/5}$. Irreducibility by Eisenstein gives independence. A scalar stabilizing their rational span belongs to $\mathbb Q(t)$ and has degree at most four by its action on this span. The field degree is five, so it is rational. A rational linear map with this rational eigenvalue and eigenvector $X$ must be scalar by separation. Thus it cannot be $R J_c$ with $c^2\ne1$.

## Two independent amplitudes

Let the second direction be $PX$, with a permutation $P$ that changes the block partition. Both directions are separating. Even with an independent unknown positive amplitude and count gain in each shot, a change of lift status is impossible. The matter lists are fixed between shots.

To prove it, form $T_1,T_2$ as above and observe that $T_1^{-1}T_2$ preserves the original support. Therefore $T_1 T_1^t=T_2 T_2^t$ and $c_1^2=c_2^2$. The arithmetic progression for $c$ contains no opposite pair, so both have the same $c$. Write $J_u=I+(c-1)uu^t$, $w=P^t u$, and similarly $J_w$. Then $X$ is a common eigenvector of $M=R J_u$ and $N=L J_w$ for permutations $R,L$, conjugating the second equation by $P$. The rational commutator kills $X$, hence vanishes on $E$. It also vanishes on the constant vector.

Compare the Gram matrices of $MN$ and $NM$ and cancel $c^2-1$. With $r=N^tu$ and $s=M^tw$, this gives
$$
 ww^t+rr^t=uu^t+ss^t.
$$
Their ranges contain the independent vectors $u,w$ and have rank at most two. Thus both ranges are their plane, and $L^tu,R^tw$ are in that plane by invertibility of $J_u,J_w$ there.

The only elements of the permutation orbit of $u$ in that plane are $u,w$. Scale out the common denominator $\sqrt{30}$. If the two weak pairs meet, a common color position and a common weak position require both $2(x+y)$ and $-3(x+y)$ to be in $\{2,-3\}$ for an orbit point $xu+yw$. Thus $x+y=1$. If the pairs are disjoint, coordinates occur in two identical pairs and a singleton. The singleton must equal 2 by parity, again giving $x+y=1$. The line meets the unit sphere at the two indicated points.

If $L^tu=w$ then $r=cw$, contradicting rank two. Likewise $R^tw\ne u$. Hence $r=u+bw$ and $s=w+bu$, with $b=(c-1)u^tw$. The inner product is $1/6$ or $-2/3$. Substitution forces $b^2(ww^t-uu^t)=0$, impossible.

The [finite arithmetic check](simulation/directions.py) calculates both polynomials and tests the rational commutator independently. For each relative partition it takes the integer roots of the polynomial entries of the commutator, after clearing denominators, and intersects them. All 14,400 permutation pairs in each case exclude every nonzero integer $k$. The program places no upper bound on $|k|$.

### Physical limitation

These are directions of the **coupling-weighted connection**. If the directions of the applied fields alone are specified, comparison with a theory having a different free central coupling can fail even for infinitely many settings. Use the twisted five above. Every weight undergoes $J_7$. Multiply the central coupling in the rival by $1/7$, leaving both simple factors alone. Pairings are identical for every source, since $J_7 J_{1/7}=I$. The same choice works across all shots. This objection concerns what one may learn about representations from prescribed backgrounds with unknown couplings. It need not preserve the dynamics of a specified interacting theory.

## Why the continuous spectrum suffices

Use the occupation in [S2](Calculation.md) for positive $m,\tau,A$, $0<d<1$, with finitely many nonempty species. Use **outgoing kinetic** momenta $(s,z)$ as in [the test](Test.md), with $s$ the squared transverse coordinate. The only information assumed about multiplicative efficiency is a single positive gain per shot. With calibration fixed, the proof on the slice $z=0$ separates $(m,|q|)$ as in [the formal result](../lean/SpectrumRecovery.lean).

More generally suppose the entire response is given on an open rectangle. Even if $\tau,d,A$ are all unknown, the response uniquely determines $\tau,d$ and the weighted atoms $(m,h=qA)$, with multiplicities up to one positive scale. Here is the argument.

All functions are real analytic on $s>0$, $z\in\mathbb R$, so exact equality extends to this domain. For fixed $z$, each term of the sum is asymptotic as $s$ tends to infinity to
$$
 2\big(\cosh(2\pi\tau\sqrt{d^2m^2+h^2})-1\big)e^{-2\pi\tau\sqrt s}.
$$
The strictly positive prefactors determine the common exponential rate even for unknown gain. Next use a single $z$ avoiding coincidences of the distinct endpoint polynomials on both sides. These polynomials are
$$
 (z+2h)^2+m^2(1-d)^2\quad\text{and}\quad z^2+m^2(1+d)^2.
$$
If $h\ne0$ the first has a nonzero linear term and the second does not. For $h=0$ they are strictly ordered. Thus for each unordered pair the roles are unique, there are no coincident endpoints within one pair, and the two positive intercept scales recover $m,d$ after subtracting the known $4h^2$ in the first. The linear coefficient supplies $h$. Apply the signed-sum independence result at this $z$. It only uses algebraic properties of the endpoints and the two constants allowed per pair. Here even one suffices, since the oriented pair fixes $d,m,h$ and hence the constant. All multiplicities agree after gain scaling.

If the data use physical late momenta, the effective duration is $\tau(1+d)$, the effective strength $h/(1+d)$ and the two mass terms $m(1-d)/(1+d)$ and $m$. The two terms still determine $d$ and the conversion is invertible. No actual measurement on an infinite range or with exact continuation is claimed.

## Finitely many translated bins

Fix positive widths. If every translate of a rectangular mean vanishes on an open set of centers, analytic continuation gives all translates inside the domain. Write $D$ for a response difference before averaging. Differentiating the integral in both center coordinates shows that the finite difference of $D$ in $z$ is periodic in $s$, with the two periods fixed by the bin widths. It vanishes by decay as $s\to\infty$. The remaining periodicity in $z$ implies $D=0$ by decay as $|z|\to\infty$. The latter follows because $|x-y|\le2r$ and both energies grow without bound.

For at most $n$ distinct masses per hypothesis, **almost every** choice of $2n+8$ bin centers per direction in any open admissible window suffices for the lift test with separating directions related by a change of partition. The centers can even be common to both shots. For each individual shot compare two hypotheses. If their response functions are different, their comparison has at most $2n+7$ continuous variables, namely the masses, two values each of $d,\tau,A$ and a gain ratio. Weight lists are countable. For fixed common calibration and known gain the corresponding count is $2n+1$ centers.

The dimension argument uses the principle of generic experiments in [Sontag's analytic identification theorem](https://sontaglab.org/FTPDIR/ident-experiments.pdf). For completeness let $b$ be the number of centers and $p<b$ the dimension of the continuous comparison variables. At any incidence where all $b$ responses agree and the two functions differ, each mean difference has a nonzero partial derivative of finite positive order in its center. Choose an order of minimal total degree and differentiate one fewer time in a coordinate used. That derivative vanishes and has nonzero derivative in the chosen coordinate. For **each fixed choice** of multi-indices and coordinates, the corresponding incidence subset lies on the common zero set of the lower derivatives wherever the specified higher derivatives are nonzero. This set is locally a smooth graph of dimension $p+b$, since the $b$ center derivatives form a nonsingular diagonal matrix. Take a countable atlas. Its projection into $2b$ center dimensions is null. Countable union over derivative choices and lists preserves the null conclusion. This argument does not impose a uniform bound on the vanishing orders. Comparing each shot separately and taking the union of its bad center sets proves the assertion.

There is no stability claim for unbounded weights, arbitrarily close masses or estimated directions in this result. The rational directions of the [actual numerical example](Simulation.md) discriminate two specified hypotheses under bounded errors. Their projections cannot decide the universal problem.
