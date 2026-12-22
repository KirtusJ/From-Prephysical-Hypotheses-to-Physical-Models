# The microscopic weak-coupling law of the plaquette field

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Claim

Consider the four-dimensional Wilson probability on the periodic tori of [the local estimate](Wilson.md). Fix the group and faithful unitary representation throughout. Use
$$
 \langle X,Y\rangle=N^{-1}\operatorname{Re}\operatorname{tr}(X^\dagger Y)
$$
and write $\operatorname{pr}$ for orthogonal projection onto the real matrix Lie algebra $\mathfrak g$ of dimension $p$. Then $D(U)=\|U-I\|^2/2$ in this metric. Fix a pattern of $M\ge1$ distinct oriented plaquettes using the positive orientation convention. Join their basepoints to a common root by specified lattice paths. Transport each plaquette to the root by conjugation, writing $U_P^o$ for the result. The field to be tested is
$$
 Y_P=\sqrt{\beta}\,\operatorname{pr}(U_P^o-I).
$$

Write $d$ for the ordinary lattice coboundary on real link cochains of $\mathbb Z^4$. Let $\mathcal P$ be the orthogonal projection of square-summable real plaquette cochains onto the **closure** of the range of $d$. Define a centered Gaussian field $G$ by covariance $\mathcal P\otimes I_p$, in an orthonormal basis of $\mathfrak g$. This specifies a consistent family of finite-dimensional laws without requiring a square-summable random field.

**Proposition 2.** Put $n=2^{\lfloor(\log_2\beta)/64\rfloor}$. Take each torus side divisible by $n$ and at least $2n$. Suppose the pattern including all paths fits in a vertex box of side at most $n/2$, with each path of length at most $n^2$. For every real 1-Lipschitz test in the Euclidean product metric with absolute value at most one,
$$
 \left|\mathbb E_\beta \phi(Y)-\mathbb E\phi(G)\right|
 \le C\sqrt{\frac{M\log\beta}{n}} \tag{1}
$$
for sufficiently large $\beta$, with $C$ independent of pattern, volume and cutoff. Evaluate $G$ on the plaquettes in the pattern. The estimate passes to the corresponding iterated volume limits. In particular it implies joint convergence for fixed patterns, and a quantitative comparison when $M\log\beta=o(n)$. The small exponent is chosen for robust error control.

This concerns a growing number of lattice steps at most. On a proposed trajectory with $\beta$ of order $\log(1/\alpha)$, even $n\alpha$ tends to zero. No positive physical separation is reached. The comparison field is a linear, massless lattice field. A microscopic Gaussian law cannot establish the presence or absence of a macroscopic mass.

## 2. The linearized integral on a free box

Average the test under simultaneous conjugation at the root. This leaves both expectations invariant, by gauge invariance on the torus and orthogonal symmetry of $G$. It preserves the Lipschitz and uniform bounds and makes the test gauge invariant. In box comparisons below, every translated pattern is entirely internal.

Tile the torus by disjoint vertex boxes of side $n$, keeping all links with both endpoints in a single box as internal. In one box use the coordinate tree consisting of the paths from one corner to every site, traversing coordinates in increasing order. Setting its links to identity is an exact change of Haar integration as for the temporal forest. Let $m=4(n-1)n^3-n^4+1$ be the number of internal edges off the tree. Use real Lie algebra variables $X_e$ on these edges, zero on the tree.

Two elementary bounds for this tree will be needed.

1. Each non-tree link in tree gauge is a rooted rectangular detour. Commute its final positive coordinate step leftwards through the steps in later coordinates in the root path. Each swap costs at most the norm of $U_P-I$ on one internal plaquette, by unitary invariance. There are at most $4n$ swaps, so the link distance to identity is bounded by $4n\max_P\|U_P-I\|$. We use the weaker $C n^2$ factor below.
2. The same swaps for additive variables show $\max_e\|X_e\|\le C n^2\max_P\|(dX)_P\|$. In particular the restricted curl is injective and $L=d^*d$ on these variables has $\|L^{-1}\|\le C n^8$ by summing the squared edge bound. Its inverse Gaussian has every scalar coordinate variance at most $C n^4$, since each edge component is a sum of at most $C n^2$ curl components with signs, and the curl covariance is an orthogonal projection.

The range of the restricted curl is the full range of the box curl. Subtracting a site gradient sets the tree components of any real cochain to zero. With $j_0$ the Haar density at zero in orthonormal exponential coordinates, set
$$
 Z_0=(j_0\beta^{-p/2})^m\int_{\mathfrak g^m}\exp(-\|dX\|^2/2)\,dX .
$$
The normalized linearized curl law is Gaussian with covariance $\mathcal P_n\otimes I_p$, where $\mathcal P_n$ is the free box curl projection.

## 3. Uniform comparison of normalizers

Write $B$ for the number of tiles. We show
$$
 \log Z_{\rm torus}(\beta)\ge B(\log Z_0-C n^3\log\beta). \tag{2}
$$
Use separate coordinate trees in the boxes. The inter-box links retain product Haar measure. Restrict these links to distance $c/\sqrt{\beta}$ of identity at a cost at most $C B n^3\log\beta$ in negative log measure. There are at most $C n^3$ such links and crossing plaquettes per box. Write $U_e=\exp(X_e/\sqrt{\beta})$ internally and restrict $\max_e\|X_e\|\le\beta^{1/10}$.

Within this truncation the sum of internal actions differs from $\|dX\|^2/2$ by at most $C n^4\beta^{-1/5}$ per box. Indeed each plaquette has product $I+(dX)_P/\sqrt{\beta}+O(\beta^{-4/5})$. Squaring and multiplying by $\beta/2$ gives the stated cubic error. The sum of log Haar Jacobian errors is $O(n^4\beta^{-2/5})$. Any crossing plaquette costs at most a constant times one plus the sum of the squared internal $X_e$ on it, by telescoping the product. The extra penalty can therefore be bounded by $C n^3+C\sum_{e\in\partial}\|X_e\|^2$ per box for a boundary edge set of size $O(n^3)$.

Adding this positive quadratic penalty to the Gaussian precision decreases its integral by at most a factor $\exp(C n^3\log n)$, since the relative determinant has at most $C n^3$ nonunit eigenvalues, each at most $1+C n^8$. The penalized covariance decreases in positive-semidefinite order. With the coordinate variance bound in §2, the excluded Gaussian probability is at most $C n^4\exp(-c\beta^{1/5}/n^4)$ per box. Retaining at least half the mass independently in each box suffices for (2). No requirement of an event of probability near one simultaneously in arbitrarily many boxes enters the argument.

## 4. Uniform exponential test on a free box

Let $J$ be the number of translations of the pattern entirely inside the box using a fixed bounding rectangle, so $n^4/16\le J\le n^4$. Let $H$ be the sum of translated tests and $H_0$ the analogous sum on linearized curls. For $|\lambda|\le1$ we claim
$$
 \log\int_{\rm box}\exp\left(-\beta\sum_{P\ {\rm internal}}D_P+\lambda H\right)dU
 \ \le\ \log Z_0+\log\mathbb E_0 e^{\lambda H_0}+C n^3 . \tag{3}
$$
Here $\mathbb E_0$ denotes the free box Gaussian. If any internal plaquette has distance above $\beta^{-2/5}$ from identity, the unnormalized integrand is at most $\exp(-\beta^{1/5}/2+n^4)$. Its integral is negligible compared with $Z_0 e^{-n^4}\ge\exp(-C n^4\log\beta)$. For the last bound restrict every Gaussian edge coordinate to a fixed bounded box and use locality of $d$.

On the complement, the tree bound gives edge distances $O(n^2\beta^{-2/5})$. They are in a common injective chart for large $\beta$. In exponential coordinates the error in the action per plaquette is $O(n^6\beta^{-1/5})$ and the log Jacobian error per link is $O(n^2\beta^{-2/5})$. The error in a single projected rescaled curl before transport is $O(n^4\beta^{-3/10})$. A transport path has length at most $n^2$ and product distance $O(n^4\beta^{-2/5})$ from identity. Conjugating a plaquette of distance at most $\beta^{-2/5}$ therefore adds at most $O(n^4\beta^{-3/10})$ to the rescaled error. The Lipschitz error per translated test is $O(\sqrt M n^4\beta^{-3/10})$. Since $M\le6 n^4$ and $n\le\beta^{1/64}$, all these errors are $O(1/n)$ per term. Extend the comparison integral to all Gaussian coordinates to prove (3). This upper estimate needs no independence assumption on the Wilson plaquettes.

## 5. Concentration and comparison with the infinite projection

Each plaquette occurs at most $M$ times among the translated patterns. By Cauchy–Schwarz the Lipschitz constant of $H_0$ in the full array of curls is at most $\sqrt{JM}$. Projecting independent standard normals by $\mathcal P_n$ does not increase this constant. The Gaussian log-Laplace inequality yields
$$
 \log\mathbb E_0 e^{\lambda H_0}\le\lambda\mathbb E_0 H_0+\lambda^2 JM/2.
$$
See [Chafaï and Lehec, logarithmic Sobolev inequalities and concentration](https://djalil.chafai.net/docs/M2/chafai-lehec-m2-lsie-lecture-notes.pdf). Apply Jensen under the torus law to $\lambda$ times the sum over all boxes of $H$. Dropping crossing plaquettes increases the tilted integral. Translation invariance, (2) and (3) give, for either sign of $\lambda$,
$$
 \lambda J(\mathbb E_\beta\phi-\mathbb E_0H_0/J)
 \le C n^3\log\beta+\lambda^2 JM/2 .
$$
Take $|\lambda|=\sqrt{\log\beta/(nM)}$, eventually at most one. This bounds the absolute discrepancy by $C\sqrt{M\log\beta/n}$.

For completeness, compress $\mathcal P$ to the plaquette set of the box, obtaining $Q$. Then $0\le Q\le\mathcal P_n$. Indeed a curl on the infinite lattice restricts to a free box curl, including passage to the closed range. Thus the compressed positive contraction has range in the finite curl space. The Fourier symbol of $d$ is exterior multiplication by $(e^{ik_j}-1)_{j=1}^4$, of rank three from 1-forms to 2-forms away from the origin. By translation and coordinate symmetry the diagonal of $\mathcal P$ is $3/6=1/2$. Consequently
$$
 \operatorname{tr}(\mathcal P_n-Q)=m-3(n-1)^2 n^2=2n^3-3n^2+1 .
$$
Couple the two arrays by adding independent Gaussian noise of covariance $(\mathcal P_n-Q)\otimes I_p$ to the infinite field restricted to this box. Averaging the squared norm of the noise in a translated pattern costs at most $p M\operatorname{tr}(\mathcal P_n-Q)/J=O(M/n)$. The Lipschitz bound now proves (1).

## 6. Consequences and limits

For fixed patterns the exponential plaquette estimate in [Proposition 1](Wilson.md) gives uniform integrability of every fixed power of $\sqrt{\beta}\|U_P-I\|$. The Taylor projection loses a vanishing normal component in every fixed finite moment, since on the group near identity $\|(I-\operatorname{pr})(U-I)\|\le C\|U-I\|^2$ (here $I-\operatorname{pr}$ denotes the complementary linear projection). The remaining event has exponentially small probability. In particular $\beta\mathbb E D_P\to p/4$ after taking the indicated volume limits.

Two plaquettes in disjoint coordinate planes based at one vertex, for example 12 and 34, have independent Gaussian limiting Lie algebra coordinates. Indeed the projection symbol is $d d^*/\sum_j|e^{ik_j}-1|^2$ on 2-forms away from zero. Rows 12 and 34 have no input edge index in common. Each covariance is $I_p/2$. For an orthonormal Lie algebra basis $T_i$, using the additive matrix commutator,
$$
 \lim_{\beta\to\infty}\beta^2\mathbb E\|U_{12}U_{34}-U_{34}U_{12}\|^2
 =\frac14\sum_{i,j}\|[T_i,T_j]\|^2 .
$$
This is strictly positive for nonabelian groups. For the defining SU(2) matrices $T_i=i\sigma_i$ the answer is 6 in the normalized metric or 12 in unnormalized squared Frobenius norm. A collection of independent linear Gaussian colors already gives the same leading bracket. Noncommutation at one vertex and disorder at a fixed physical scale are different questions.

The box comparison is closely motivated by [Chatterjee's weak-coupling free energy calculation](https://arxiv.org/abs/1602.01222), especially its use of small boxes, axial gauge and Gaussian approximation. The argument here compares a tilted bounded observable to the very same box integral used in the lower bound. No limiting determinant value is required. Priority and optimality of the comparison rate have not been established.
