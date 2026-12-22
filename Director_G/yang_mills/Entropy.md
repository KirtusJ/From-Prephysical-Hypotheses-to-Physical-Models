# A longer range of the lattice comparison by mean action estimates

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Motivation and scope

The direct [box argument](Curvature.md) loses range by charging every link for the largest possible error in the whole box. A recent [preprint submitted by Toru Tanaka](https://hexagonmath.org/pdf/2612.05597v1#page=1) reports a closely related entropy, Gaussian transport and Maxwell projection argument for the axial real-trace plaquette on periodic four-dimensional SU(N) lattices. It gives a decay-rate upper bound of order $\beta^{-1/384}(\log\beta)^{35/32}$ for its infinite-volume setting. We have consulted the statement and method, without reproducing its formal development. The entropy route below was pursued after finding that work. The particular issue here is how much the a priori plaquette moments improve the range. No priority or independent peer verification is claimed.

Use the assumptions of [Proposition 1](Wilson.md), including dyadic sides. Set
$$
 n=2^{\lfloor(\log_2\beta)/6\rfloor},\qquad
 \eta=\sqrt{\log\beta/n}.
$$
Assume all sides are at least $2n$. Constants are uniform in the torus and may depend on the fixed group and representation. Work first at finite volume. All estimates below are for sufficiently large $\beta$. Since the temporal length $t\ge 2n$, the factor $(\log\beta)/t$ in Proposition 1 is bounded.

**Proposed Proposition 4.** For $1\le j\le n/4$,
$$
 \left|C_\beta(j)-\frac p2 R(j)^2\right|\le C\eta . \tag{1}
$$
Here $C_\beta$ denotes the connected correlation of the two $\beta D$ observables in [the transfer calculation](Transfer.md), initially in the torus law, and $R$ is the infinite-lattice Gaussian covariance there. For the single mean the error from $p/4$ is at most $C\eta$. Consequently all three asymptotic conclusions in that calculation also hold with the present $n$ and the weaker requirement $r^8\eta\to0$, after the same time limit. This permits $r=o(\beta^{1/96}(\log\beta)^{-1/16})$ with $r\to\infty$. These are ultraviolet statements.

## 2. A local error estimate in expectation

Use the coordinate tree, $m$ free edges per tile, linear curl $d$, $Z_0$ and $B$ disjoint tiles in [§2 of the box argument](Curvature.md), with the new side length. Each tile contains $n$ successive vertices per direction. The edge from its last vertex to the first vertex of the next tile costs one step and adds no intervening vertex. The period is $n$.

Write $W$ for the actual marginal of the free internal links of one gauge-fixed tile. Write $S=\sum_{P\ {\rm internal}}\beta D_P$. Choose a fixed sufficiently small exponential chart about the identity. The good event $A$ is that every free internal link lies in this chart. On $A$ write $U_e=\exp(X_e/\sqrt\beta)$ and put $X_e=0$ on tree links. In the following, even on $A$ the norm of a matrix is the normalized ambient Hilbert norm. The chart inverse is Lipschitz on the chosen neighborhood up to a fixed constant.

The tree swaps give a sum of at most $4n$ plaquette distances for each free link. Each distance has $L^q(W)$ norm $O_q(\beta^{-1/2})$ for every fixed finite $q\ge1$, by Proposition 1 and invariance of the defect. No independence is required. Thus
$$
 h=W(A^c)\le C_q n^4(n/\sqrt\beta)^q,\qquad
 \|1_A X_e\|_{L^q(W)}\le C_q n . \tag{2}
$$
Take $q=36$ in the first bound to obtain $h=O(\beta^{-10})$. Extend expressions on $A$ by zero when multiplying by its indicator.

For a plaquette with cyclically oriented product let $V_P=\sqrt\beta(U_P-I)$, in the tree gauge. On $A$, Taylor expansion with a bounded second derivative of the product gives
$$
 \|V_P-(dX)_P\|\le C\beta^{-1/2}\sum_{e\in P}\|X_e\|^2 .
$$
Consequently its indicated $L^2$ error is at most $C n^2/\sqrt\beta$. Since $\|V_P\|_{L^2(W)}=O(1)$, the difference between the corresponding half squared norms has indicated $L^1$ norm at most $C n^2/\sqrt\beta$. The log Haar density relative to its value at zero costs at most $C\|X_e\|/\sqrt\beta$ per edge on this chart.

Let $\Gamma$ denote the Gaussian probability on the free $X$ variables with precision $d^*d$, and $dH$ product probability Haar measure on the free internal links. Define $\Delta$ on $A$ by
$$
 e^{-S} dH=Z_0 e^\Delta d\Gamma .
$$
It is the sum of the log Jacobian corrections and $\|dX\|^2/2-S$. The estimates give
$$
 \mathbb E_W[1_A|\Delta|]\le C n^4 n^2/\sqrt\beta\le C n^3, \tag{3}
$$
where the last step uses $n^3\le\sqrt\beta$. This use of a true-law expectation in place of a uniform bound is the source of the larger tiles.

## 3. Matching lower bound

The earlier sup-norm truncation in [§3](Curvature.md) cannot simply be reused for these larger tiles. Instead restrict exterior links to $c/\sqrt\beta$ as there. Bound crossing action from above by $C B n^3$ plus $C\sum_{e\in\partial}\|X_e\|^2$ on each tile by the product inequality. Absorb the latter into the Gaussian precision. Its determinant penalty is at most $C n^3\log n$ in negative log mass by the rank and inverse precision estimates of that section. The penalized Gaussian has smaller covariance than $\Gamma$.

Under $\Gamma$, a free edge is a signed sum of at most $4n$ entries of the standard projected Gaussian curl. Each entry has variance at most one in each color. Thus each edge has $L^q$ norm at most $C_q n$, and each curl has $L^q$ norm at most $C_q$. Both estimates hold under the penalized Gaussian as well, by covariance order. Restrict to all $X_e$ in the scaled injective chart. The probability is at least $1-C n^4\exp(-c\beta/n^2)$ by the Gaussian tail, hence at least $1/2$. The calculation of (3) applies with the penalized Gaussian restricted to that chart. In this direction start from the bounded second moment of $dX$, then bound $V_P$ by the Taylor error. Jensen's inequality under the restricted probability gives an integral factor at least $\tfrac12 e^{-C n^3}$ per tile for the exponential of $\Delta$. The exterior Haar cost is $O(Bn^3\log\beta)$. Consequently
$$
 \log Z_{\rm torus}\ge B(\log Z_0-C n^3\log\beta). \tag{4}
$$
Also $|\log Z_0|\le C n^4\log\beta$ since $d^*d$ on tree-fixed coordinates has operator norm bounded by locality and inverse norm at most $C n^8$.

## 4. From entropy to an averaged coupling

Write $D_{\rm KL}$ for relative entropy using natural logarithms. On all gauge-fixed variables, including exterior links, the Wilson Gibbs variational identity gives $-\log Z_{\rm torus}$ as the entropy relative to product Haar plus the mean action. Relative entropy dominates the sum of marginal entropies on disjoint tiles by the chain rule. Exterior entropy and crossing action are nonnegative. Translation by whole tiles gives identical marginal laws. Therefore
$$
 D_{\rm KL}(W\|H)+\mathbb E_W S
 \le -\log Z_{\rm torus}/B\le -\log Z_0+C n^3\log\beta .
$$
Put $W_A=W(\cdot\mid A)$ in the chart. Splitting the entropy integral over $A$ and $A^c$ costs at most $\log 2$ from mixing. The conditional bad law has nonnegative entropy relative to the full Haar probability, and nonnegative mean action. Hence
$$
 (1-h)\{D_{\rm KL}(W_A\|\Gamma)-\log Z_0-\mathbb E_{W_A}\Delta\}
 \le -\log Z_0+C n^3\log\beta+\log 2 .
$$
By (2)–(4), including the term $h|\log Z_0|$, this yields
$D_{\rm KL}(W_A\|\Gamma)\le C n^3\log\beta$.

Apply $d$ to both laws. The image of $\Gamma$ is standard Gaussian **on the linear curl space with its Euclidean metric**, including all colors. Relative entropy cannot increase under this map. By [Talagrand's Gaussian transport inequality, recalled by Fathi on p. 1](https://www.normalesup.org/~mfathi/docs/improvement%20Talagrand%2C%20revised%20version.pdf#page=1) there exists a coupling with
$$
 \mathbb E\|dX-G_n\|^2\le 2D_{\rm KL}(W_A\|\Gamma)\le C n^3\log\beta .
$$
This avoids a factor from the small eigenvalues of $d^*d$. The inverse on the curl space recovers the coupled $X$. Couple $G_n$ in turn to the restriction of $G$ by the projection comparison in [§5](Curvature.md). The coupled squared cost for this second step is $p(2n^3-3n^2+1)$. The couplings can be joined by conditioning on their common Gaussian variable. Include the nonlinear error from §2, regarding the Lie algebra as an ambient subspace. The resulting bound is
$$
 \sum_P\mathbb E\|V_P-G_P\|^2
 \le C(n^3\log\beta+n^4 n^4/\beta)\le C n^3\log\beta . \tag{5}
$$
The sum is over internal plaquettes. This is an estimate on average, with no pointwise assertion near the boundary.

## 5. A pair of plaquettes

Choose independently a uniform translation of the pair inside the box. For $j\le n/4$ there are at least $c n^4$ translations, and each plaquette occurs at most twice. By (5) the expected squared discrepancy of the two entries together is at most $C\eta^2$. For the polynomial $F(x,y)=\|x\|^2\|y\|^2/4$, the difference at two pairs of arguments is bounded by a constant times their Euclidean distance times the cube of the sum of their norms. Cauchy–Schwarz thus costs only sixth moments, bounded by (2), Proposition 1 and Gaussian moments. The same reasoning works for the one-point half square. Conditioning on $A$ changes either average by $O(\sqrt h)$ by Cauchy–Schwarz using the unconditioned moments. Translation invariance holds for the original gauge-invariant observables and the infinite Gaussian. Subtracting the squares of the means proves (1).

The same coupling compares any fixed number of gauge-invariant polynomial tests of the individual norms with bounded coefficients and fixed degree, with constants depending on the test and on the fraction of admissible translations. It does not identify arbitrary nonlocal parallel transports.

## 6. What the rate implies

A single comparison at order $\eta^{-1/8}$ can lose the vacuum separation. Use two differences instead. Put $c=p/(2\pi^4)$ and $s=\lfloor a\eta^{-1/8}\rfloor$ for a sufficiently small **fixed** $a>0$. By the Fourier asymptotic, $s^8 C_\beta(ks)$ is within $O(a^8)+o(1)$ of $c k^{-8}$ for $k=1,2,3$. Choose $a$ so both successive differences are positive and their ratio
$$
 \frac{C_\beta(2s)-C_\beta(3s)}{C_\beta(s)-C_\beta(2s)}
$$
is bounded below by a fixed constant $b>0$. In the transfer law after the time limit this ratio is a weighted average of $e^{-sE}$ with weights $e^{-sE}(1-e^{-sE})$. Both zero energy and infinite energy drop out. Thus the infimum of positive spectral support visible to this observable obeys
$$
 m_{\rm vis}\le s^{-1}\log(1/b)
 =O\big(\beta^{-1/96}(\log\beta)^{1/16}\big).
$$
This conclusion concerns the stated dyadic, iterated limits. The quantity bounded in the cited preprint is defined using an asymptotic correlation rate and its tori are more general. The exponents here are a hand-derived proposal, with no formal verification of the analytical chain. Converting the estimate to physical units still divides by the lattice spacing.

## 7. Audit of the tree estimate

A challenge was that the true-law bound in (2) would need cancellation on a surface of order $n^2$ plaquettes. That would indeed break the stated exponent if all that were available was a triangle inequality over such a surface. For this tree the exact number of required plaquettes at $x\to x+e_i$ is $\sum_{j>i}x_j\le3(n-1)$. The word for the path to $x$ consists of $x_1$ steps in direction 1, then $x_2$ in direction 2 and so on. Append one letter $i$ and swap **that single letter** to the left through all letters greater than $i$. The resulting word is exactly the tree path to $x+e_i$. Every interchange changes the product by a left and right unitary translate of a difference around one square. The Frobenius distances add by the triangle inequality. Taking the $L^q$ norm uses Minkowski, even if all the distances are correlated. This verifies the strip bound without assuming cancellation. The [enumeration](checks/paths.json) checks the words and square locations for small tiles.
