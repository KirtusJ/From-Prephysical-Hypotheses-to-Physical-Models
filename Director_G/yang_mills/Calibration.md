# Controls on the local correlation test

These controls test the [finite-region hypothesis H](Blocks.md). The first uses a free scalar field with known dynamics. The second gives a quantitative bound directly from the Wilson action. The third records the risk of extrapolating a smoothness estimate to a statement about maximal correlation.

## 1. The sharp Gaussian threshold on a rectangle

Use a scalar nearest-neighbor Gaussian field with precision equal to the discrete positive Laplacian plus $(m\alpha)^2I$. Exterior sites are fixed. Work in any tested rectangle $R$ from H. The side in the split direction has length $3\ell-2$ and each transverse side has length $L_j$ equal to either $2\ell-2$ or $(k+1)\ell-2$. All lengths count sites. Dirichlet conditions change the conditional mean through exterior values but leave the covariance independent of them. A massless field with these fixed boundaries is well-defined without any periodic zero-mode convention.

After the orthogonal sine transform in the three transverse directions, the precision along the split direction is a direct sum of tridiagonal matrices with diagonal $2\cosh\theta$ and off-diagonal $-1$, where
$$
 \cosh\theta=1+\tfrac12\left((m\alpha)^2+
          4\sum_{j=1}^3\sin^2\frac{\pi p_j}{2(L_j+1)}\right),\qquad
 1\le p_j\le L_j.
$$
Write $D=3\ell-1$. The Green matrix for a single mode is
$$
 G(i,j)=\frac{\sinh(i\theta)\sinh((D-j)\theta)}
 {\sinh(\theta)\sinh(D\theta)},\qquad 1\le i\le j<D
$$
with symmetry for the other half. Substitution into the three-term recurrence gives zero off the diagonal and a unit jump on it.

The exclusive ends have closest slices $i=\ell$ and $j=2\ell-1$. Conditional expectation along this Markov chain has norm at most one. The maximal correlation of the two ends equals that of the two closest slices, since the inner slices separate the remaining variables and are themselves allowed observations. In each transverse mode the linear correlation is
$$
 r_\theta=\frac{G(\ell,2\ell-1)}
 {\sqrt{G(\ell,\ell)G(2\ell-1,2\ell-1)}}=
 \frac{\sinh(\ell\theta)}{\sinh((2\ell-1)\theta)} .
$$
This is the maximal correlation over arbitrary square-integrable functions of the two scalar variables. For standardized Gaussian variables with correlation $r$, conditioning the generating function $\exp(sX-s^2/2)$ on $Y$ gives $\exp(srY-s^2r^2/2)$. The normalized Hermite basis therefore has singular values $r^j$, $j\ge0$. Tensoring the independent modes yields products of these values. Removing the constant leaves the largest single-mode correlation. This is also consistent with [Gebelein's inequality](https://arxiv.org/abs/1812.08838).

The ratio decreases with $\theta>0$ since $x\coth x$ increases there. The worst case uses $p_j=1$ and all $L_j=(k+1)\ell-2$, an actual first split. With $\alpha\ell=R_0$ fixed and $\ell\to\infty$ the worst correlation tends to
$$
 r_*(k,mR_0)=\frac{1}{2\cosh u},\qquad
 u=\sqrt{(mR_0)^2+3\pi^2/(k+1)^2}.
$$

**Massless.** The end correlation is strictly below $1/2$ at each fixed $k$ in the limit. That alone does not pass the patch test. Indeed $1-\mathrm{sech}(u)\le u^2/2$ by integration of $\mathrm{sech}(x)\tanh(x)\le x$. Hence $\lambda\le(3\pi^2/2)^4/(k+1)^8$, whereas $\delta_k\ge54/k$ by the difference of fourth powers. For $k\ge4$ the former is smaller, as is also immediate for $k=2,3$ from $\lambda\le1$. This rejects the proposed certificate for a massless comparison, as it must.

**Massive.** For every $mR_0>0$, however small, $\lambda$ approaches a strictly positive value as $k$ grows, while $\delta_k$ tends to zero. One can choose a fixed sufficiently large $k$ and a small slack in $\rho$ before removing the cutoff. For $mR_0=2$, $k=4096$, taking $\rho=1/4$ works for sufficiently large $\ell$. This is a test of a sufficient estimate. Its resulting lower bound on mass is far below $m$. The calculation also refutes the stronger claim that this argument must fail whenever $mR_0<1$.

The scalar model does not implement the constrained transverse sector of a gauge field. Gaussian intuition at weak bare coupling is insufficient to turn this calculation into a proof or a counterexample for the Wilson law.

## 2. Direct action bound and its loss

Within a Wilson rectangle with fixed exterior, order all interior anchor slices along the split direction. Interactions are within a slice or between neighbors, so the conditional law is a Markov chain of whole slices. Let $A$ be the transverse area in sites. At most $3A$ plaquettes couple adjacent variable slices. For each transverse orientation the variable link anchored in the later slice identifies at most one crossing plaquette. Plaquettes containing only fixed links on one side give one-slice terms. The adjacent law has positive density of the form
$$
 a(x)b(y)\exp V(x,y),\qquad |V|\le 3\beta A
$$
with respect to product Haar. Here $\beta\ge0$ and the factors include all other slices after integration. After normalization of $b$, the conditional law of $Y$ given any $X=x$ dominates $e^{-6\beta A}b(y)dy$.

For any common minorization $K(x,dy)\ge c\,b(dy)$, sample a Bernoulli coin independent of $X$. At success use $b$, otherwise the residual kernel. For centered $f(X)$, the conditional mean given $Y$ and the coin vanishes on success. Conditional expectation is a contraction on failure, giving $\|\mathbb E[f(X)\mid Y]\|_2^2\le(1-c)\|f\|_2^2$. Along the chain the centered norms multiply as upper bounds. The two ends are separated by $\ell-1$ steps. We obtain
$$
 \rho_{\rm ends}\le(1-e^{-6\beta A})^{(\ell-1)/2}.
$$
For fixed positive $\beta$ and a transverse area growing cubically in $\ell$ the right side tends to one. The same failure occurs for logarithmically increasing $\beta$. This computation diagnoses an ineffective bound. It says nothing about whether H itself fails.

A pointwise action bound does have a small-coupling use. For any fixed geometry, the right side goes to zero with $\beta\downarrow0$. Thus the finite-region argument is nonempty, although this estimate is much weaker there than available strong-coupling results. It gives no route by itself to a nontrivial continuum limit.

## 3. Why a Hessian bound alone is insufficient for a general pair

Consider two smooth compact variables with joint density proportional to $\exp(F(x)+G(y)+V(x,y))$. Write $C_X$ for the optimal gradient Poincaré constant of the first marginal and bound the operator norm of $\operatorname{Cov}(\nabla_x V\mid X=x)$ by $J$. For $u(x)=\mathbb E[f(Y)\mid X=x]$, differentiating the normalized conditional law gives
$$
 \nabla u=\operatorname{Cov}(f(Y),\nabla_x V\mid X=x).
$$
Test against a unit vector and use Cauchy–Schwarz. Then $\|\nabla u\|^2\le J\operatorname{Var}(f\mid X=x)$. Thus $\operatorname{Var}(u)\le C_XJ(\operatorname{Var}(f)-\operatorname{Var}(u))$. The maximal correlation satisfies $r^2/(1-r^2)\le C_XJ$ when $C_XJ$ is finite.

A tempting simplification is to replace $J$ by a constant times a uniform Hessian bound of order $\beta$. This fails on two circles with density proportional to
$$
 \exp\{\beta(\cos(2y)+\tfrac12\cos x\cos y)\},\qquad\beta\ge1 .
$$
The full Hessian is $O(\beta)$, including the mixed block. The following estimates use constants independent of $\beta$, with ordinary angular measure. Set $a=|\cos x|$. For fixed $x$, write $w(x)$ for the integral over $y$ and $Z=\int w$. On the half-circle with the favored sign of $\cos y$, the exponent divided by $\beta$ is at most $1+a/2-2\sin^2y$. Integrating within distance $\beta^{-1/2}$ of the favored maximum gives a lower bound of matching order. On the other half it is at most $1-a/2-(3/2)\sin^2y$, since $1-|\cos y|\le\sin^2 y$. Integration gives
$$
 w(x)\asymp\beta^{-1/2}e^{\beta(1+a/2)},\qquad
 Z\asymp\beta^{-1}e^{3\beta/2}.
$$
These estimates use $\int e^{-\beta\sin^2 y}dy\asymp\beta^{-1/2}$ and quadratic decay of the cosine at its maxima. The integral of $e^{-\beta|\cos x|/2}$ is $O(1/\beta)$ by its two simple zeros in the absolute cosine. Thus the probability of different cosine signs is $O(\beta^{-1/2}e^{-\beta/2})$. Both signs have zero mean by simultaneous translation by $\pi$. Testing these signs gives
$$
 r^2/(1-r^2)\ \gtrsim\ \sqrt{\beta}\,e^{\beta/2}.
$$

On the other hand, for the first marginal density $p=w/Z$, the squared oscillation of any smooth function is bounded by $(\int |f'|^2p)(\int 1/p)$ by integration on an arc. Hence
$$
 C_X\le Z\int 1/w(x)\,dx=O(\beta^{-3/2}e^{\beta/2}).
$$
The proposed universal upper bound $C(1+\beta C_X)$ is too small by at least a factor of order $\beta$. At the unfavorable saddle $x=\pi/2$, the conditional variance of $\partial_x V$ is of order $\beta^2$. This is a counterexample to a generic step. A Wilson transition has more structure than an arbitrary smooth pair.

The circle example was proposed independently in closely related forms by OpenAI Codex and Gemini 4 Neon. The displayed version uses the latter's choice of coefficients with an elementary order estimate. No exact saddle prefactors from the review are needed.

## 4. A gauge theory with an exact answer

Take $1+1$ dimensions, a spatial circle of $n$ links and the SU(2) Wilson exponent $\beta\,\operatorname{tr}(U_P)/2$. There are no spatial plaquette factors on a single slice. In temporal gauge the transfer kernel is a product of $n$ central kernels $e^{\beta\cos\theta}$. On the physical space the only coordinate up to conjugation is the holonomy $W=U_1\cdots U_n$. Successive vertex transformations set the first $n-1$ links to identity. The last is $W$ up to conjugation, with Haar distribution under product Haar.

The characters $\chi_j=\sin(d_j\theta)/\sin\theta$ with spins $j=0,1/2,1,\ldots$ and $d_j=2j+1$ form the class-function basis. The coefficient of $\chi_j$ is
$$
 \frac2\pi\int_0^\pi e^{\beta\cos\theta}\sin\theta\sin(d_j\theta)d\theta
 = I_{d_j-1}(\beta)-I_{d_j+1}(\beta)
 = \frac{2d_j}{\beta}I_{d_j}(\beta).
$$
Here $I_n$ is the modified Bessel function. The last identity follows by integration by parts. Orthogonality in convolution divides the coefficient by $d_j$ on each link, and the holonomy character uses the same representation on every link. Its transfer eigenvalue is $[2 I_{d_j}(\beta)/\beta]^n$. The largest nontrivial ratio uses $d_j=2$. To see monotonicity, [the integral representation](https://dlmf.nist.gov/10.32) gives $I_{m+1}/I_m$ as the expectation of $u$ under the density proportional to $e^{\beta u}(1-u^2)^{m-1/2}$ on $[-1,1]$, by integration by parts. This expectation is strictly below one. Comparison of individual power series terms or only every second order would not justify the assertion.

At spatial length $L_0=n\alpha$ and convention $\beta=4/(g_2^2\alpha^2)$, the [large-argument expansion](https://dlmf.nist.gov/10.40) at fixed order yields
$$
 E_j=\frac{n}{\alpha}\log\frac{I_1(\beta)}{I_{d_j}(\beta)}
   =\frac{g_2^2 L_0}{2}j(j+1)+O(\alpha^2).
$$
For $g_2=L_0=1$ the first level tends to $3/8$. Keeping just one link in the energy would divide this by $n$ and give zero in the limit. This is a genuine distinction caused by the gauge constraint. The degree-two spatial vertices of the circle are essential. A three-dimensional spatial graph admits intertwiners and small contractible loops, so the common-label argument fails there. The continuum limit here is at fixed circle length, with different coupling scaling from the target theory.

The circle calculation was supplied by Claude Opus 5.6 and checked with the integral argument and the [interval replay](checks/intervals.json).
