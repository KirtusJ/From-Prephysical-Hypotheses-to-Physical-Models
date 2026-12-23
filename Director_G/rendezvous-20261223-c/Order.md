# Convex divergence order along the entire thermal trajectory

[Experiment and notation](README.md) · [Exact cell calculation](checks/curves.py) · [Cell signs](results/curves.txt)

## Pointwise comparison

For a convex function $f$ with $f(1)=0$, compare $D_f(p\Vert\pi)=\sum_i\pi_i f(p_i/\pi_i)$. Any added linear term in $r-1$ cancels. Each such divergence contracts under a stochastic map that preserves $\pi$ by Jensen's inequality applied to the conditional mixture of likelihood ratios. The two divergences need not contract at the same rate.

The criterion used here is established in the theory of relative majorization. [Vu and Hayakawa, *Thermomajorization Mpemba Effect*](https://arxiv.org/abs/2410.06686) give the thermal interpretation and finite threshold test, including supplementary equations S12–S14. For general comparisons of convex divergences see [Sason and Verdú](https://arxiv.org/abs/1508.00335). The calculations below specialize the criterion to these trajectories.

Let $z=e^{-t}$ and write the six likelihood ratios as $1+zU_i^p(z)$, with $U_i^p(z)=(a_i^p+zb_i^p)/\pi_i$ affine in $z$. Each triple has weighted mean zero. Define

$$
H(z,s)=\sum_i\pi_i\left[(U_i^X(z)-s)_+-(U_i^Y(z)-s)_+\right].
$$

At each fixed $z>0$, all convex divergences order $X_t$ at least as far from equilibrium as $Y_t$ if and only if $H(z,s)\ge0$ for every $s$. For necessity take the convex hinge at likelihood $1+zs$, subtracting its value at one. For sufficiency, linearly interpolate $f$ on the six likelihoods. The interpolant has nonnegative slope jumps, so it is affine plus a nonnegative linear combination of these hinges on the relevant range. Only the six values of $H$ at $s=U_i^p(z)$ need checking. Between them $H$ is linear and it vanishes outside their span. This is equivalent to the absolute-value test since the means coincide.

**Finite-time boundary.** Put
$$z_*=\frac{378914443729186976}{7493313540996901135}.$$

* For $z_*\le z\le1$ all six heights are nonnegative. Thus the hotter law thermomajorizes the warmer one, in the convention where greater spread of likelihood ratios means farther from the bath.
* For $0<z<z_*$ the height at $s=U_2^X(z)$ is strictly negative. A positive height also exists because $\int H(z,s)\,ds$ is strictly positive, as verified below. Neither law thermomajorizes the other.
* This boundary is the first TV crossing, $t_*=-\log z_*\simeq2.98446$. The tie is included on the ordered side. At equilibrium itself both laws coincide. Quantities evaluated at $z=0$ below are **scaled limits**, not nonzero deviations at equilibrium.

There are two different quantifiers. For each instant after $t_*$ there exists a convex comparison placing the hot law closer. A hinge found this way can depend on the instant. A single fixed comparison for an entire run requires a further argument. The [construction](Construction.md) supplies such comparisons.

## Integrating the hinge differences

Write $P(z)=\int H(z,s)_+\,ds$ and $N(z)=\int(-H(z,s))_+\,ds$. Here $P$ denotes an area, unrelated to the spectral projector. For any twice continuously differentiable generator, integrating its second derivative against the hinge representation gives

$$
\frac{D_f(X_t\Vert\pi)-D_f(Y_t\Vert\pi)}{z^2}
=\int f''(1+zs)H(z,s)\,ds .
$$

Indeed the constant and linear terms at any common lower endpoint cancel. One factor of $z$ comes from the hinge, the other from the change of variables. For $f(r)=(r-1)^2$, twice the signed area is $\sum_i\pi_i[(U_i^X)^2-(U_i^Y)^2]$, the Pearson gap divided by $z^2$.

**Sharp bound for this experiment.** With
$$
K_*=\frac{P(0)}{N(0)}
=\frac{5876087825680996590085398953224331611}
{2519086479944944332121657336064966656}
\simeq 2.3326264788692055,
$$
we obtain $P(z)-K_* N(z)>0$ on $0<z\le1$. In particular $P(z)>N(z)$ there. Whenever $0<m\le f''\le M$ on the interval between the six likelihoods and $M/m\le K_*$, the reduced difference is at least $m(P-K_* N)>0$. The bounds can be local to a given observation. For a guarantee over the whole run, they must hold at every otherwise incomparable time. Above this constant, no universal guarantee based on the curvature ratio alone survives, even for analytic functions. See the [sharp converse](Construction.md).

## Exact rational certificate

The implementation uses no logarithms for this classification.

1. Split $[0,1]$ at all interior pairwise intersections of the six affine $U$ lines. There are ten endpoints including zero and one. Within each cell their order is fixed and each of the six hinge heights is affine in $z$. Insert any interior zeros of these heights. There are now twelve endpoints and eleven cells. Linear functions with endpoint values of the same weak sign cannot change to the opposite sign inside.
2. Check the signs at every endpoint, specifically nonnegativity on the ordered side and strict negativity of the second hot height on the other side. At the common edge $z_*$ the latter height vanishes. The recorded interior signs are for readability. Continuity and the cell argument cover the whole interval.
3. For consecutive ordered abscissae separated by $w$, and heights $a,b$ of like sign, the area is the trapezoid $w(a+b)/2$ with its sign. For $a<0<b$ the negative and positive areas are $wa^2/[2(b-a)]$ and $wb^2/[2(b-a)]$. Exchange the endpoints if needed. Although the formulas display a division, $(b-a)/w$ is the constant slope in $s$, determined by the active coordinates and the fixed bath weights. It cannot be zero for opposite signs. Hence both areas are quadratic or lower in $z$ on each cell. Coincident knots at endpoints are covered by continuity.
4. Let $F=P-K_*N$. On $[l,r]$ its Bernstein coefficients are $A=F(l)$, $B=2F((l+r)/2)-(F(l)+F(r))/2$, $C=F(r)$. The resulting polynomial at normalized position $x$ is $A(1-x)^2+2Bx(1-x)+Cx^2$. Exact fractions give $(0,+,+)$ on the first cell and $(+,+,+)$ on all ten others. The [Lean lemma](lean/Signal.lean) verifies the implication from the coefficient signs. The rational program supplies the actual coefficients. This proves strict positivity away from zero, including cell boundaries.

## Conventional comparisons

For $0\le z\le z_*<0.051$, the endpoint bounds on the affine $U$ show $|zU_i|\le 0.002$. This uses the enclosing interval $[0,0.051]$. For earlier times the hinge order already suffices. Strictness for positive curvature there follows from the positive signed area.

Consequently every generator with $f''(r)=r^{\alpha-2}$, for $-209\le\alpha\le213$, keeps the hotter distribution strictly farther at every finite time. Indeed $(501/499)^{211}<K_*$ by integer comparison. This sufficient range is not a classification outside the interval. It includes relative entropy ($\alpha=1$), reverse relative entropy ($0$), squared Hellinger ($1/2$) and Pearson chi-squared ($2$), up to positive scales and affine terms. Monotone transformations preserve these orderings. In particular the excess free energy at the bath temperature, proportional to forward relative entropy, never switches order here.

For any one fixed twice continuously differentiable $f$ with $f''(1)>0$, the reduced gap tends to $f''(1)(P(0)-N(0))>0$ by bounded convergence. Thus such a comparison eventually favors the warm preparation. This is consistent with pointwise incomparability at every late finite time.
