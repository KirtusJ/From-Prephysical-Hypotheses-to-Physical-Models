# Real zeros under Gaussian damping of the modular integral

## The variable and the direction of time

Let $F(z)$ and $h(t)$ have the [modular normalization](Critical.md). The real variable $z$ here measures a displacement **along the real axis** from $s=1$. This distinction matters. The critical line corresponds to purely imaginary $z$.

For real $\tau\ge0$ define

$$
F_\tau(z)=\int_{\mathbb R} e^{zt-\tau t^2}h(t)\,dt.
$$

Let $u(x,T)$ be the ordinary heat convolution of $h$ at time $T>0$ with kernel $(4\pi T)^{-1/2}\exp(-x^2/(4T))$. Completing a square gives

$$
u(x,T)=(4\pi T)^{-1/2}e^{-x^2/(4T)}F_{1/(4T)}(x/(2T)).
$$

Increasing $\tau$ corresponds to decreasing physical heat time. The first equality is an analytic model of diffusion. It makes no claim about the physical origin of arithmetic rank.

## Counting identity

Assume $h$ is real, continuous, nonzero, with finitely many sign changes, strict constant signs in both tails and $\int e^{b t^2}|h(t)|\,dt<\infty$ for every $b>0$. Modular kernels satisfy these conditions by the first Fourier coefficient, reflection and real analyticity. Write $S$ for the number of strict sign changes on the whole line, and $Z(\tau)$ for the number of real zeros of $F_\tau$ with multiplicity. Write $d_{\tau,x}$ for a multiplicity. Then

$$
S=Z(0)+\sum_{\substack{\tau>0,\ x\in\mathbb R\\d_{\tau,x}\ge2}}
       2\left\lfloor d_{\tau,x}/2\right\rfloor .
$$

The sum is finite. In the modular case $Z(0)=m+2b$ where $b$ counts the strictly positive real zeros with multiplicity. In particular, one cannot interpret every surviving real heat zero as part of the central order without ruling out $b>0$.

**Proof.**

1. **Uniform upper bound.** The bilateral Laplace transform of a function of constant sign has no real zero. Bipartition at any sign change $a$ and multiply the integrand's density by $t-a$. This removes exactly one sign change. The new transform is $(\partial_z-a)F_\tau=e^{az}\partial_z(e^{-az}F_\tau)$. Rolle's theorem, including the multiplicities at the old zeros, gives $Z(\tau)\le S$ by induction. This argument applies to any finite list of zeros, so also rules out an infinite list. Zero intervals of the density can be crossed by choosing any point in the interval between opposite signs.
2. **No escape at finite $\tau$.** For $\tau$ in a compact interval $[0,B]$, take $R$ so both tails have their final signs. At $z>0$, the absolute contribution from $t\le R$ is at most $e^{zR}\|h\|_1$. A fixed interval $[R+1,R+2]$ contributes at least $e^{z(R+1)-B(R+2)^2}\int_{R+1}^{R+2}|h|$, with the sign of the right tail. Every other term beyond $R$ has that sign. Reflection gives a uniform left bound. Thus all real zeros stay in a common compact interval over finite parameter ranges.
3. **Local change at a multiple zero.** Differentiation under the integral gives $\partial_\tau F_\tau=-\partial_z^2 F_\tau$. If $x$ has order $d$ at $\tau_0$, write $a=F_{\tau_0}^{(d)}(x)/d!\ne0$. At $\tau_0+s$ and $x+\sqrt{s}\,v$, division by $a s^{d/2}$ gives, locally uniformly for complex $v$ as $s\downarrow0$,
   $$
   H_d(v)+O(\sqrt{s}),\qquad
   H_d(v)=d!\sum_{j=0}^{\lfloor d/2\rfloor}\frac{(-1)^j v^{d-2j}}{j!(d-2j)!}.
   $$
   This follows by Taylor expansion in both variables. Terms with weighted degree below $d$ vanish, since each time derivative replaces two space derivatives. These monic Hermite polynomials have $d$ distinct real roots by orthogonality with weight $e^{-v^2/4}$. On the other side $\tau_0-s$ the leading polynomial is $i^{-d}H_d(iv)$. Its roots are purely imaginary with just one real root if $d$ is odd and none if $d$ is even. Rouché's theorem on disjoint small circles around the scaled roots, then on a fixed circle around $x$, gives exactly these local counts. Conjugation makes a unique nearby root of a real simple root real. Thus the increase is $2\lfloor d/2\rfloor$ as $\tau$ increases. At the event itself the multiplicity count equals the right-hand count. Simple roots persist. Together with step 2 this excludes unobserved changes and accumulation of multiple events in compact parameter intervals. The event at zero, if present, is already included in $Z(0)$.
4. **Total count.** For small $T>0$ heat convolution preserves the signs at any fixed finite sequence of alternating nonzero sample points of $h$, by the approximate identity property. Thus $Z(\tau)\ge S$ for large $\tau$. The uniform bound forces equality. Each multiple event costs at least two of the available increase. This proves the formula.

For a modular kernel, any noncentral multiple event has a reflected partner and costs at least four. A discrepancy of just two is therefore especially restrictive.

## A test for missing real zeros

For $m>0$ put
$$
g(x)=\frac1{(m-1)!}\int_x^\infty (t-x)^{m-1}h(t)\,dt
$$
and use $g=h$ if $m=0$. The first $m$ bilateral moments vanish. They let us replace the right integral by the negative left integral, proving decay at both ends. Reflection gives even $g$, positive in both far tails. Integrating by parts $m$ times gives $\mathcal L g(z)=F(z)/z^m$ with the removable value at zero.

**Equivalence.** There are no noncentral real zeros of $F$ if and only if the heat convolution of $g$ is strictly positive on the whole line at some finite positive time.

Indeed, if $B(x)=F(x)/x^m$ has no real zeros it is positive by its tail sign, with the value at zero understood by continuity. Damped transforms of $g$ are positive uniformly in the tails for $0\le\tau\le1$ by step 2. On the remaining compact interval they converge uniformly to $B$ as $\tau\to0$, and its minimum there is positive. The heat identity proves sufficiency. Conversely the bilateral Laplace transform of a strictly positive heat convolution is positive on the real line and equals $e^{Tx^2}B(x)$. This proves necessity. This criterion requires the moment cancellations used in constructing $g$. Assuming them at the arithmetic rank would assume one of the very inequalities under investigation.

## An exact example with one collision

For 990.e2 the [critical-point calculation](Critical.md) gives $S=2$, $m=0$ and even $h$ with $h(t)<0$ for $0<t<a$ and $h(t)>0$ for $t>a$. Since $F(0)>0$, comparison of $\cosh(xt)$ to $\cosh(xa)$ yields $F(x)>0$ for every real $x$. Thus exactly two zeros are gained as $\tau$ increases. The only possibility is one double event at the center. Directly, $e^{\tau a^2}F_\tau(0)$ has strictly negative derivative and tends to $-\infty$.

[Ball arithmetic](checks/collision.py) gives the following outward enclosures. The parameter is the damping coefficient, with $T=1/(4\tau)$.

| $\tau$ | Lower bound for $10^{20}F_\tau(0)$ | Upper bound |
|---:|---:|---:|
| 6.6223660945076 | 87701 | 87702 |
| 6.6223660945077 | −13370 | −13369 |

Below the unique transition there are no real zeros. At the transition there is one double zero. Above it there are two simple real zeros. In ordinary heat time the two zeros merge and disappear.

The finite sum is entire in the integration variable. With $q=e^{-c}$ and $q_b=\exp(-c e^b)$, the absolute error for terms beyond $n$ or integration beyond $b$ is at most

$$
\frac4c\left(\frac{q^{n+1}}{1-q}+\frac{q_b}{1-q_b}\right).
$$

Use $|a_j|\le2j$, $e^{-\tau t^2}\le1$ and integrate in $e^t$. The runs used $(n,b)=(352,7)$ at 144 bits and $(400,8)$ on eight pieces at 176 bits. Both use [Arb integration](https://arxiv.org/abs/1802.07942). They share implementation risk. [Integer endpoint record](records/collision.json)

## Relation to prior work

[Angenent's account of nodal properties](https://projecteuclid.org/journals/rocky-mountain-journal-of-mathematics/volume-21/issue-2/Nodal-Properties-of-Solutions-of-Parabolic-Equations/10.1216/rmjm/1181072953.pdf) and [Ishii, Theorem 3.3](https://arxiv.org/abs/2109.14559) give the parabolic and Laplace-transform context, including the Hermite splitting and zeros moving on a linear scale. The argument above specializes those mechanisms with a uniform tail bound and an exact finite count. The [de Bruijn–Newman comparison for the extended Selberg class](https://arxiv.org/abs/2005.05142) and [recent certified collision work](https://arxiv.org/abs/2611.06245) concern related deformations with different axes or signs. None of their numerical constants is used here. We make no priority claim for the counting principle.

## A late transition under the order-two alternative

For [234446.a1](Spectrum.md), $h$ is even with strict signs $+,-,+$ on the positive half-line. Let $\alpha,\beta$ be the **squares** of the two crossing locations in increasing order. The integral of $h$ vanishes. For a strictly convex function $\phi(y)$ on $y\ge0$ with convergent integrals, its interpolating line through $\alpha,\beta$ has slope $d$. The residual has the signs of $h(\sqrt y)$. Thus
$$
\int_{\mathbb R}\phi(t^2)h(t)\,dt > 2d A_2 .
$$
Use $\phi(y)=\cosh(x\sqrt y)$ for $x\ne0$ or $\phi(y)=e^{-\tau y}$ for $\tau>0$, whose slopes have opposite signs.

* If $A_2=0$, the order is four and the counting identity leaves no positive damping event.
* If $A_2<0$, there is a real pair by the local zero count. The total real count is already four and there is no event. The chord also gives $F_\tau(0)>0$.
* If $A_2>0$, the chord gives $F(x)>0$ for all real $x\ne0$. The initial real count is two. One double event at the center is forced, with no noncentral event possible. Evenness excludes odd multiplicity there.

In the last case the unique positive crossing satisfies $0<\tau_*<1/(4\cdot10^{103})$. Indeed $F_\tau(0)/\tau$ tends to $-2A_2<0$, while Taylor's theorem for $e^{-v}$ at $v\ge0$ gives
$$
 F_\tau(0)/\tau\ \ge\ -2A_2+12 A_4\tau-120\cdot2{,}000{,}000\,\tau^2 .
$$
The same **absolute** moment estimate used in the inner disk bounds $\int |h(t)|t^6\,dt/720$. The right side is positive at $1/(4\cdot10^{103})$ by [rational arithmetic](checks/scales.py). Thus the ordinary heat time of this hypothetical merger exceeds $10^{103}$ in the dimensionless normalization. It is not an observed event. In particular an exact fourth-order zero would have no such merger.
