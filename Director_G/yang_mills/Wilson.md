# Uniform local estimates at weak bare coupling

Kirtus Justus · Scarlett Research · 22 December 2026

This section derives a bound for the actual four-dimensional Wilson law, including the many-plaquette case. It does not assume a mass gap. Its purpose is to see whether control of large local curvature suffices for the [transfer argument](Bridge.md).

## 1. Setting and result

Fix a compact Lie group of positive dimension $p$ in a faithful unitary representation of size $N$. Use a periodic four-dimensional lattice with spatial volume $v$ sites, temporal length $t$ and $V=vt$ sites. Each side is a power of two at least four. Take one orientation per elementary square and write
$$
 D(U)=1-\operatorname{Re}\operatorname{tr}(U)/N=
      \|I-U\|_F^2/(2N),\quad D_P=D(U_P),\quad
 Z(\beta)=\int \exp(-\beta\sum_P D_P)\,dU ,
$$
with probability Haar measure on each link. These conventions differ from a positive trace exponent only by a constant in the unnormalized weight. All constants below can depend on the group and representation.

**Proposition 1.** There is a finite $C$ independent of the side lengths and $\beta\ge1$ such that for every set $A$ of distinct elementary squares
$$
 \mathbb E_\beta\exp\left(\frac{\beta}{8}\sum_{P\in A}D_P\right)
 \le\exp\left[\left(C+\frac{2p\log\beta}{t}\right)|A|\right]. \tag{1}
$$
In infinite-time equilibrium, at each finite spatial volume, the term containing $1/t$ drops out. The same bound passes to local infinite-volume limits. For each fixed integer $j\ge1$, in these limits there is also a matching lower order,
$$
 c_j\beta^{-j}\le\mathbb E_\beta D_P^j\le e^C j!(8/\beta)^j. \tag{2}
$$
This is a statement about elementary plaquettes, in a faithful representation. There is no uniform exterior condition or physical-area Wilson loop estimate in this assertion.

## 2. A ratio of partition functions

For small $r>0$ the probability Haar volume within Frobenius distance $r$ of the identity is between $c r^p$ and $C_1 r^p$ by smooth local coordinates and injectivity of the differential of the embedding. Away from a neighborhood of the identity, $D$ is bounded below by a positive constant. Hence
$$
 \int_G e^{-\beta D(U)/2}dU\le C_2\beta^{-p/2}.
$$

Fix the temporal forest consisting of all forward time edges except those crossing the last seam. These edges form disjoint paths. Given their values, choose vertex transformations successively along the paths to set them to the identity. All other links retain product Haar integration by left and right invariance for this fixed choice of transformations. This leaves $3tv+v$ free links, including the closing holonomies. There is no removal of a periodic gauge obstruction.

For an upper bound on $Z(\beta/2)$ drop all plaquettes except temporal squares between successive spatial copies on the $t-1$ fixed seams. Each remaining chain has $t$ independent spatial Haar variables and consecutive interaction $D(x_i x_{i+1}^\dagger)$. Integrate from one end by Haar invariance. For a lower bound on $Z(\beta)$ restrict all free links to Frobenius distance $r_0/\sqrt{\beta}$ from the identity for a fixed small $r_0$. Unitarity and the telescoping product bound the distance of each plaquette by $4r_0/\sqrt{\beta}$. With six plaquettes per site we get
$$
 Z(\beta/2)\le(C_2\beta^{-p/2})^{3(t-1)v},\qquad
 Z(\beta)\ge e^{-C_3V}(c_1\beta^{-p/2})^{3tv+v}.
$$
The difference in the two link counts is $4v$. Therefore
$$
 0\le V^{-1}\log\frac{Z(\beta/2)}{Z(\beta)}
 \le C+2p(\log\beta)/t . \tag{3}
$$
A lower bound on $Z(\beta)$ alone would leave a spurious logarithmic loss per site. Related free-energy and stability techniques are discussed in [Chatterjee](https://arxiv.org/abs/1602.01222) and [Faria da Veiga and O'Carroll](https://arxiv.org/abs/1903.09829). The explicit forest and the seam correction above specify the periodic version being used.

## 3. Reflection and dissemination

Partition the torus into unit four-cells, with shared faces. A tile carries a function of links in its **closed** cell. Reflect it to all cells with alternating orientation along each coordinate, so a reflection through parallel layers of sites maps tile labels to tile labels. A link traversed backwards is inverted. Use real nonnegative functions. This is the site-reflection form of the [chessboard estimate](https://www.math.ucla.edu/~biskup/PDFs/papers/Biskup-Prague-notes.pdf).

Here are details for the application. A site reflection fixes the two opposite layers of sites and all links tangential to them. No plaquette has a nonfixed link in both open halves. Conditional on the fixed links the two half laws are independent and reflected copies. Cauchy–Schwarz bounds the expectation of a tile array by the geometric mean of the expectations obtained by duplicating either half by reflection. Functions using fixed links are allowed on both sides.

For a finite collection of strictly positive reference tiles, divide each by the $V$-th root of the expectation of its full dissemination. Every array with a single repeated normalized label has expectation one. Choose an array maximizing expectation among all label arrays. Both duplications at any allowed plane are again maximizers, since the original expectation cannot exceed their geometric mean. Starting with one cell, duplicate a rectangle of equal labels along one axis by reflection across its end while retaining the half containing the rectangle. Its length doubles. Continue to the full dyadic length, then along each other axis. This constructs a one-label maximizer. Thus the maximum is one. Undoing the normalization bounds the original expectation by the product of the individual dissemination factors. This proof uses reflections through sites only.

Assign each plaquette in $A$ to the cell based at its lower corner in the two positive directions, using periodic coordinates. A cell receives at most six plaquettes. Its tile is the exponential of $\beta/8$ times the sum of these defects, expressed back in the alternating reference orientation. An empty tile is 1. In a single full dissemination, each geometric plaquette can be counted by at most four cells, the four choices of side in the two transverse directions. Within one cell different orientations give different faces. Trace defects are unchanged by reversing orientation. Thus each complete tile product is bounded by $\exp((\beta/2)\sum_P D_P)$. Its expectation is bounded by $Z(\beta/2)/Z(\beta)$. Using (3) and at most $|A|$ nonempty tiles proves (1).

For sets fixed in a time cylinder take $t\to\infty$ at fixed $\beta,v$ before varying the other parameters. The positive compact transfer operator on the spatial torus has a simple top eigenvector, so the infinite-time finite-volume expectation is the corresponding stationary one. One may obtain (1) for that state by bounded cylinder convergence on this sequence. Equivalently, in the transfer trace put all observable insertions in a fixed segment and let the complementary power divided by the leading eigenvalue to that power converge to the leading projection. Two factors of the bounded continuous kernel suffice for trace-class convergence. Spatial subsequences follow by compactness. These passages need no cutoff-uniform spectral gap.

## 4. Lower bound and calibration

For fixed values of all links except one link of $P$, the conditional exponent has the form $\beta F(U)$ with uniformly bounded second derivatives in a fixed bi-invariant metric, since at most six smooth plaquette terms contain this link. At a maximizer its derivative vanishes. A ball of radius proportional to $\beta^{-1/2}$ gives a conditional normalizer at least $c_2\beta^{-p/2}\exp(\beta\max F)$. The conditional density is therefore at most $C_4\beta^{p/2}$ relative to Haar measure. With the other links fixed the plaquette product is a left and right translate of the link or its inverse. Hence
$$
 \Pr\{D_P\le u/\beta\mid\text{other links}\}\le C_5 u^{p/2}
$$
for sufficiently small fixed $u>0$. Choose $u$ so this is at most $1/2$. Averaging yields the lower bound in (2), and expanding the positive exponential in (1) gives its upper bound. This supplies a noncollapse statement in cutoff units only.

## 5. Consequence for the interpolated time slice

At a chosen temporal seam, rotate one slice by its time links. A temporal plaquette defect then equals $\|X_e-Y_e\|_F^2/(2N)$ on the corresponding spatial link $e$. Its insertions in the infinite-time state use precisely the unprojected pair law of [the bridge](Bridge.md), because the neighboring vacuum eigenfunctions are invariant under the change of slice variables. In particular for a fixed set of links the same joint exponential bound applies to these displacements.

For $s/\tau$ in $[1/4,1/2]$ and $\tau=N/\beta$ the bridge formula and (2) imply
$$
 \mathbb E\|Z_{s,e}-X_e\|^{2j}\le C_j s^j .
$$
This follows by the ordinary moment inequality for the sum of a scaled endpoint displacement and a Gaussian in the fixed link dimension. For bounded $f$ the posterior has
$$
 z_e\cdot\nabla_e f_s(z)=
 -\frac1{2s}\operatorname{Cov}(\|X_e-z_e\|^2,f(X)\mid Z_s=z)
$$
since $\|X_e\|^2=N$ exactly. Jensen's inequality and $j=2$ give
$$
 \mathbb E|Z_{s,e}\cdot\nabla_e f_s|^2\le C'\|f\|_\infty^2 .
$$
This repairs an attempted pointwise estimate. Conditional displacement need not be small at a point far from the group. The result is an averaged upper bound for one radial derivative. It supplies neither a lower bound on the total gradient nor uniform control for every unit-variance state with growing sup norm. That distinction prevents a false gap inference.

## 6. Rare defects and a massless control

In a local limit with the time limit taken first, fix $d_0>0$. For any $m$ specified distinct plaquettes, the probability that every defect exceeds $d_0$ is at most $\exp[-m(\beta d_0/8-C)]$ by (1). On a plaquette adjacency graph of maximum degree $b\ge2$, a connected set of size $m$ containing a given plaquette can be encoded by a walk of length $2(m-1)$ starting there, by walking around a spanning tree. Thus at most $b^{2(m-1)}$ such sets need to be counted. A connected component of size at least $m$ containing the specified root includes one such rooted subset. If $\beta\ge c_0\log(1/\alpha)$ then in any region containing $O(\alpha^{-4})$ possible roots the probability of such a bad component intersecting the region tends to zero for fixed $m>32/(c_0 d_0)$. This does not suppress coherent variations of small defects.

For comparison take a single real Gaussian curl $G$ with the projection covariance in [the curvature study](Curvature.md), and set $D_P=G_P^2/(2\beta)$ in this comparison only. For a finite set $A$ the covariance submatrix is between zero and identity. Diagonalizing gives
$$
 \mathbb E e^{(\beta/8)\sum_{P\in A}D_P}\le(1-1/8)^{-|A|/2}.
$$
Yet the connected covariance of the rescaled squares is $R(j)^2/2\sim1/(2\pi^4 j^8)$ by [the Fourier calculation](Transfer.md). A strictly positive spectral gap for that correlation is impossible. This furnishes a massless control for the tail criterion. It has no compact Wilson interaction. For closely related work on generating functions see [Faria da Veiga and O'Carroll](https://arxiv.org/abs/2205.07376).
