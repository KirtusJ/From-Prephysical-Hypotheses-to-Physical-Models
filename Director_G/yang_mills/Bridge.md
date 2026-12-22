# A Gaussian bridge for the Wilson transfer operator

Kirtus Justus · Scarlett Research · 22 December 2026

## 1. Physical slice and exact Gaussian factorization

Here is a second attack on the mass estimate. It avoids a supremum over fixed exterior fields. In exchange it requires control of an equilibrium distribution containing the true ground state. All claims in §§1–4 are at a finite spatial cutoff and volume, in the infinite-time ground state.

Embed a compact gauge group faithfully in $U(N)$. Put $m$ positively oriented spatial links on a finite spatial torus. Regard $x\in G^m$ as a point in $\mathbb R^{2mN^2}$ by real and imaginary parts with the Frobenius metric. Use product Haar probability $dx$. With $p_s$ the Euclidean heat kernel of covariance $sI$, $\tau=N/\beta$, $\beta>0$,
$$
 p_\tau(x-y) \ \propto\
 \exp\left(\frac{\beta}{N}\sum_e\operatorname{Re}\operatorname{tr}(x_e y_e^\dagger)\right)
$$
because $\|x-y\|^2=2mN-2\sum_e\operatorname{Re}\operatorname{tr}(x_e y_e^\dagger)$. Only a constant independent of $x,y$ has been dropped.

Write $V$ for half the spatial Wilson exponent. In temporal gauge the one-step operator has symmetric kernel
$$
 A(x,y)=e^{V(x)}p_\tau(x-y)e^{V(y)} .
$$
More explicitly the time links between two slices perform an independent vertex gauge transformation of the second slice in the cross term. Haar integration over these links therefore projects the operator onto gauge invariants, since $V$ and spatial Haar measure are gauge invariant. On that subspace it is exactly the displayed operator up to the same constant. One need not gauge away a temporal holonomy on a periodic time circle. The use of a positive transfer operator follows the construction of [Lüscher](https://doi.org/10.1007/BF01614090).

The unprojected operator is compact and self-adjoint. Its quadratic form is nonnegative by factoring $p_\tau$ into two heat kernels of time $\tau/2$ through ambient Lebesgue measure. Its strictly positive kernel has a simple positive leading eigenfunction $h$, normalized by $\int h^2 dx=1$, with eigenvalue $\Lambda$. Indeed the norm is attained by a nonnegative eigenvector by compactness and the absolute-value inequality. A sign-changing maximizer would strictly improve on taking its absolute value. Strict positivity and continuity then give $h>0$, and orthogonality rules out a second leading eigenfunction. Gauge covariance and simplicity make $h$ invariant.

Let $q(dx)=h(x)e^{V(x)}dx$ as a measure on the ambient space. The pair law and ground-state transform are
$$
 dP(X,Y)=\Lambda^{-1}q(dx)p_\tau(x-y)q(dy),\qquad
 Kf(x)=\mathbb E[f(Y)\mid X=x]=\frac{A(hf)(x)}{\Lambda h(x)}.
$$
Both marginals are $h^2dx$. On its centered gauge-invariant subspace the norm $r$ of $K$ is the largest nonvacuum transfer ratio, with the convention $r=0$ for a zero operator. The physical decay rate in a time step $\alpha$ is $-\log r/\alpha$.

## 2. Interpolation on one time step

For $0<s<\tau$ put
$$
 u_s(z)=\int p_s(z-x)q(dx),\quad
 v_s(z)=\int p_s(z-x)f(x)q(dx),\quad
 f_s=v_s/u_s,\quad
 \rho_s(z)=u_s(z)u_{\tau-s}(z)/\Lambda .
$$
These are ambient Euclidean integrals. The variable $s$ is an auxiliary variance, **not** physical time or gradient flow time. Under the joint law with density proportional to $q(dx)p_s(z-x)p_{\tau-s}(z-y)q(dy)dz$, $f_s$ is the posterior mean of $f(X)$ given $Z_s=z$. Conditional on both endpoints,
$$
 Z_s=(1-s/\tau)X+(s/\tau)Y+\sqrt{s(\tau-s)/\tau}\,\xi
$$
in distribution for independent standard Gaussian $\xi$. This is a Brownian bridge between the embedded link configurations. Gauge transformations act orthogonally on the ambient matrices, so $f_s$ is invariant if $f$ is. No group-valued interpolation or extra physical field is assumed.

For bounded real centered $f$, let $F(s)=\int f_s^2\rho_s dz$. The means of $f_s$ vanish. For $0<s<\tau$,
$$
 F'(s)=-\int\|\nabla f_s\|^2\rho_s dz . \tag{1}
$$
In fact $u_s,v_s$ solve the forward heat equation with generator $\tfrac12\Delta_z$. Applying the product rule to $u_s f_s^2=v_s^2/u_s$ gives
$$
 (\partial_s-\tfrac12\Delta_z)(u_s f_s^2)=-u_s\|\nabla f_s\|^2.
$$
The factor $u_{\tau-s}$ solves the backward equation. After multiplication, integration by parts cancels the two Laplacians. Compact endpoint support supplies Gaussian tails on every closed interior interval of $s$. The quotient is bounded by $\|f\|_\infty$ and its first and second spatial derivatives are bounded there by conditional moments of bounded $x$ divided by powers of $s$. The differentiation and boundary terms are thus controlled despite singular endpoint support.

At the left endpoint $F(s)\to\mathbb E[f(X)^2]$. For continuous $f$ extend it boundedly and continuously from the compact support. Predicting it by this extension at $Z_s$ incurs mean squared error tending to zero by the bridge formula. Conditional expectation does at least as well. Density and $L^2$ contraction give the endpoint statement for bounded measurable functions. At $s=\tau/2$ the endpoints are conditionally independent and identically distributed given the midpoint, so
$$
 F(\tau/2)=\mathbb E[f(X)f(Y)]=\langle f,Kf\rangle .
$$
It follows that
$$
 1-r=\inf_f\int_0^{\tau/2}\int\|\nabla f_s(z)\|^2\rho_s(z)\,dz\,ds \tag{2}
$$
over bounded invariant centered unit vectors when that subspace is nonzero. Bounded truncations followed by centering and normalization are dense. Equation (2) is an identity for the deficit. It does not already lower-bound it uniformly.

## 3. A sufficient static estimate

Let $c(s)\ge0$ be any measurable function such that the invariant Poincaré inequality
$$
 c(s)\operatorname{Var}_{\rho_s}(g)\le\int\|\nabla g\|^2\rho_s\,dz
$$
holds for the smooth bounded invariant functions used above, almost everywhere. From (1), comparison of the scalar differential inequality on closed interior intervals and passage to the endpoint give
$$
 r\le\exp\left(-\int_0^{\tau/2}c(s)\,ds\right).
$$
It suffices that there be $B<\infty$ independent of spatial volume and cutoff such that the invariant Poincaré **constant** is at most $B\tau/\alpha$ for $\tau/4\le s\le\tau/2$. The resulting physical gap is at least $1/(4B)$. One can take $c=0$ on the rest of the half-interval. All claims about physical limits still require the order of limits and the observable convergence and totality in [the block argument, §4](Blocks.md). Conditional independence and the factor of two in the Gaussian variance matter here.

The method is related to variance contraction for a noisy observation under heat flow, as in [Klartag and Ordentlich](https://arxiv.org/abs/2406.03427). The second, backward heat factor in this calculation comes from the other endpoint of the transfer step. The interpolation uses exact one-step dynamics with neither a Gaussian approximation to the gauge field nor an assumption that the Wilson distribution is log-concave.

## 4. Direct uniformity test

Write $D$ for the diameter of the embedded configuration space, and $v=s(\tau-s)/\tau$. The bridge distribution is a mixture of Gaussians of covariance $vI$ with means of diameter at most $D$. The following bound is elementary and deliberately tests the cost of ignoring the distribution of those means,
$$
 C_{\rm P}(\rho_s)\le v+\tfrac12 D^2 e^{D^2/(8v)}. \tag{3}
$$
To see it, split the variance into within-component variance and variance of component means. The first is at most $v$ times the mean gradient energy by the Gaussian Poincaré inequality. For two means $a,b$, interpolate along the segment $a_\theta=(1-\theta)a+\theta b$. Differentiate the mean of $g$ under the translated Gaussian, integrate along the segment and apply Cauchy–Schwarz. The squared difference is bounded by
$$
 D^2\int_0^1\int\|\nabla g\|^2 p_v(z-a_\theta)\,dz\,d\theta.
$$
Completing the square and applying weighted arithmetic–geometric mean bounds the density by $e^{D^2/(8v)}[(1-\theta)p_v(z-a)+\theta p_v(z-b)]$. Average over independent component means with factor $1/2$ to get (3).

The bound does prove a strictly positive finite-volume rate. But $D^2\le4mN$ used in its right side gives an exponent of order $m\beta$ on the central quarter interval. This is precisely the volume and weak-coupling loss that must be removed. Substituting the diameter of an individual link would be unjustified for correlated link means. The missing step is a bound on the actual equilibrium mixture on the invariant sector.

## 5. Equivalent midpoint problem and a cancellation

There is an alternative to looking for a Poincaré inequality at every bridge time. Put $u=u_{\tau/2}$, $\rho=u^2/\Lambda$ and $P f(z)=\mathbb E[f(X)\mid Z_{\tau/2}=z]$. Then $P$ maps $L^2(h^2dx)$ to $L^2(\rho dz)$ and its adjoint takes the conditional expectation given $X$. By conditional independence $P^*P=K$. Constants correspond under both operators, and both maps commute with the gauge action. Restricting both spaces to centered invariants, $\|PP^*\|=\|P\|^2=r$. Consequently
$$
 1-r=\inf_{\substack{\mathbb E_\rho g=0,\ \mathbb E_\rho |g|^2=1\\g\ {\rm invariant}}}
 \mathbb E\,\operatorname{Var}(g(Z_{\tau/2})\mid X).
$$
This expression allows all invariant midpoint functions. It retains the full conditional jump.

For Lebesgue measure at the midpoint and spatial Haar measure at the endpoint, the operator obtained from $P$ by multiplying by $\sqrt\rho$ on the output and dividing by $h$ on the input has kernel
$$
 L(z,x)=\Lambda^{-1/2}p_{\tau/2}(z-x)e^{V(x)} .
$$
Indeed $\sqrt\rho=u/\sqrt{\Lambda}$ cancels the posterior denominator. Thus $LL^*$ has kernel
$$
 \frac{1}{\Lambda}\int p_{\tau/2}(z-x)p_{\tau/2}(z'-x)e^{2V(x)}\,dx .
$$
The unknown ground function has left the kernel, but it remains in the centering condition through $u$ and the overall scale still requires $\Lambda$. Factoring the operator in either order has the same positive spectrum. No uniform bound on its second invariant eigenvalue is known from this factorization. The [switching example](Switch.md) explains why replacing the global infimum by unrelated pointwise optimizations can be costly.
