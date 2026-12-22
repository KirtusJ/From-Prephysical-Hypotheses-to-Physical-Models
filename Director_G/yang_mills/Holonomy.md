# Conditional loss of spectral visibility for bare paths

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Setting and relation to earlier work

A standard perimeter upper bound estimates an expectation of a Wilson loop. Here we ask about **all** normalized functions of a specified graph of thin paths, including functions whose normalization depends on the cutoff. We derive a limit on the part of their norm that can remain at bounded physical energies.

See [Simon and Yaffe](https://doi.org/10.1016/0370-2693(82)90815-2) and [Chatterjee, §12](https://arxiv.org/pdf/2006.16229#page=32) for the perimeter mechanism. A closely relevant [December 2026 manuscript on conditional Haar mixing](https://www.alphaxiv.org/abs/2612.wilson-gauge-haar-mixing) already reports a representation-uniform Fisher argument, joint densities and conditional prediction, with a polynomial prefactor in its stated bound. We found this overlap while checking the literature. We use a Casimir-dependent estimate followed by spectral summation to avoid that prefactor for long paths. We have not audited that manuscript or established priority.

Use the four-dimensional [Wilson measure](Wilson.md), now with a compact **connected** group of positive dimension, a faithful unitary defining representation, and $\beta\ge1$. The bi-invariant metric is fixed. Let $\lambda_R$ denote the eigenvalue of the nonnegative Laplacian on matrix entries of an irreducible unitary representation $R$, and $C_0$ the largest such value among constituents of the defining representation.

## 2. One conditional link

Condition on all other links. A link $U$ has density proportional to $e^S$ with $S$ equal to $\beta$ times a sum of at most six normalized real traces, each involving one $U$ or $U^{-1}$. Let $X_i$ differentiate along $U\mapsto\exp(tT_i)U$ for an orthonormal basis $T_i$. Integration by parts for Haar measure gives
$$
 \mathbb E\sum_i (X_i S)^2=-\mathbb E\sum_i X_i^2 S\le6\beta C_0.
$$
In the reducible case bound the contribution of each block by its dimension times its own Casimir and divide by the total dimension. No assumption on alignment of the other links enters.

For unit $v$ put $F=R(U)v$ and $m=\mathbb E F$. Then $\mathbb E X_iS=0$ and
$$
 dR(T_i)m=\mathbb E X_i F=-\mathbb E[(F-m)X_i S] .
$$
Apply the vector Cauchy–Schwarz inequality **before** pairing with $m$. Sum over $i$ and use the Casimir identity. This gives
$$
 \lambda_R\|m\|^2\le (1-\|m\|^2)6\beta C_0,\qquad
 \|\mathbb E R(U)\|_{\rm op}\le(1+\lambda_R/(6\beta C_0))^{-1/2}. \tag{1}
$$
The same estimate holds for the inverse by taking adjoints.

## 3. Products and growing graphs

Select $m$ distinct links traversed exactly once on a path with no plaquette containing two selected links. Given all others their conditional law factors. Multiplicativity and unitarity of the fixed factors raise (1) to the power $m$. With $d_R=\dim R$, absolute Fourier inversion bounds the deviation of the product density from one in sup norm by
$$
 \sum_{R\ne1} d_R^2(1+\lambda_R/(6\beta C_0))^{-m/2}.
$$
For $\beta\ge1$, $(1+x/\beta)^\beta\ge1+x$. Put $L=m/(2\beta)$ and take $L\ge q>p/2$, $p=\dim G$. The series is at most
$$
 (1+\lambda_*/(6C_0))^{-(L-q)}
 \sum_{R\ne1} d_R^2(1+\lambda_R/(6C_0))^{-q}
 \le C e^{-c m/\beta},
$$
where $\lambda_*>0$ is the first nonzero group Laplacian eigenvalue. The sum converges by the compact manifold Weyl bound or [Dasgupta and Ruzhansky, pp. 8–9](https://arxiv.org/pdf/1208.1883#page=8). Absolute uniform convergence justifies inversion, since matrix entries are dense in continuous functions. Connectedness excludes nonconstant zero-Casimir functions. For a single edge-simple path of length $\ell$, greedy selection gives at least $\ell/19$ links because each has at most $6\cdot3$ co-plaquette neighbors.

For multiple paths, each selected link must occur only on its assigned path and only once there. Impose the no-common-plaquette rule on the entire selected set. With $\mathcal E$ the complementary links, the joint conditional density relative to product Haar $H$ then satisfies
$$
 \|p(\cdot\mid\mathcal E)-1\|_\infty\le
 \delta=\exp\left(\sum_i C e^{-c m_i/\beta}\right)-1, \tag{2}
$$
whenever each $m_i/(2\beta)\ge q$. This follows from the product expansion. Paths with repeated shared segments require their own selection argument.

## 4. A spectral obstruction

Let all observed paths lie on one spatial slice. For any centered gauge-invariant function $F$ of their products with $\mathbb E|F|^2=1$ and $\delta<1$, the marginal density is at least $1-\delta$. In particular $\|F\|_{L^2(H)}\le(1-\delta)^{-1/2}$. Subtract the marginal density from the conditional density in the conditional expectation. Equation (2) implies
$$
 |\mathbb E[F\mid\mathcal E]|\le 2\delta/\sqrt{1-\delta}.
$$
The bound applies to correlations with **any** unit function of the next slice, which lies in the complementary information. This argument passes to infinite time at fixed spatial volume. For example first use bounded continuous tests on the two slices, pass to the stationary limit and then use the bounded marginal densities and $L^2$ approximation. For the gauge-invariant transfer operator $K$ of [the bridge construction](Bridge.md), duality now gives
$$
 \|KF\|\le 2\delta/\sqrt{1-\delta},\qquad
 \nu_F([0,\alpha M])\le 4e^{2\alpha M}\delta^2/(1-\delta) . \tag{3}
$$
Here the spectral variable is the dimensionless lattice energy $E$, $\alpha$ the physical time step, and $M$ a fixed physical energy cap. The last step uses $\|KF\|^2=\int e^{-2E}d\nu_F$. It includes zero energy and does not assume a gap. In particular bounded-energy weight vanishes when $\delta\to0$ even for cutoff-dependent nonlinear functions and multiplicative renormalizations that are subsequently normalized to unit slice variance. This is a statement about the observed graph. It cannot bound the spectrum of its orthogonal complement.

## 5. A spatial grid and an open time interval

Take a regularly spaced graph of spatial coordinate edges of length $k$, with endpoints at multiples of $k$ in all spatial directions and with at least four coarse sites in each periodic direction. Count an unoriented edge only once. Suppose $k$ divides every spatial extent. Discard the first and last fine links for the selection. Remaining links on distinct parallel lines have separation at least $k$, and a plaquette touching two perpendicular grid directions must touch their common coarse vertex. Collinear consecutive links share no elementary square. Thus one slice allows at least $k-2$ selected links per edge.

The joint density claim also has a spacetime version. Take all such spatial graphs on consecutive time slices in an open slab. Use only the interior links whose offset along the positively oriented coarse edge has the parity of the time. At least $\lfloor(k-2)/2\rfloor$ links per edge remain, and the time rule prevents temporal plaquettes from pairing the same fine spatial link at consecutive times. The individual time links along coarse vertices can also be retained. Their marginal is exactly product Haar by vertex gauge invariance on a forest of open lines. Indeed averaging independent site gauge transformations along a rooted tree gives independent Haar transport on its edges, regardless of the starting configuration. Conditional on all exterior links the spatial products satisfy (2). Averaging that density conditional just on the retained temporal links preserves its bounds. This proves joint closeness to product Haar, though a conditional estimate for functions of the temporal links given themselves would be false.

For a bounded physical region and $\beta\asymp\log(1/\alpha)$ one may choose dyadic $k$ of order $(\log(1/\alpha))^3$. The number of observed graph edges is at most polynomial in $1/\alpha$, so (2) tends to zero although the graph spacing $k\alpha$ also tends to zero. This does not apply to the sum over neighboring plaquettes in [the slab construction](Slab.md). Its relevant links are densely shared. The two tests therefore exhibit different visibility properties without reaching a nontrivial continuum Yang–Mills field.
