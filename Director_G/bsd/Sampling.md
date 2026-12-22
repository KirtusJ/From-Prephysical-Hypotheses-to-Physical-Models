# Fixed-point verification by strip sampling

[Implementation](checks/sampling.py) · [Result](records/sampling.json) · [Application to the six zeros](Spectrum.md)

This second calculation concerns curve 234446.a1. The entire numerical part uses Python integers and fractions. The analytic input is the modular reflection and Fourier decay described in [the critical-point calculation](Critical.md).

## Uniform bound on sampling error

For each even $j$ from 0 through 80, integrate $g_j(t)=h(t)(2t)^j/j!$ on the real line. The result is $2^j A_j$. The Fourier formula defines $h$ in the strip $|\Im t|<\pi/2$. The even reflection extends there by analytic continuation. For $t=x+iy$, $x\ge0$ and $|y|\le1$, write $u=e^x$. Use

$$
|(2t)^j/j!|\le e^{2|t|}\le e^2u^2,\qquad
|h(t)|\le 2u\sum_{n\ge1}n e^{-n u/160}.
$$

Here $c>1/80$ and $\cos(1)>1/2$. These bounds give uniform decay and bound the integral along each horizontal line by $16\cdot9\cdot160^3$, using $\sum n^{-2}<2$ and reflection. By the [strip trapezoidal rule, Trefethen and Weideman, Theorem 5.1](https://people.maths.ox.ac.uk/trefethen/sirev56-3_385.pdf), the infinite mesh of step $1/50$ therefore has absolute error at most

$$
\frac{2\cdot16\cdot9\cdot160^3}{e^{100\pi}-1}<10^{-120}.
$$

The last inequality already follows from $\pi>3$ and $e^3>20$.

## Both truncations

Use nodes $k/50$ for $0\le k\le550$, with doubled positive weights. Beyond 11 the majorant $2u^3 e^{-u/80}/(1-e^{-u/80})^2$ decreases. Bound the omitted sum by the doubled integral from 11. Since $e^{11}>50000$, the integral is at most
$4(1-e^{-625})^{-2}\int_{50000}^{\infty}u^2e^{-u/80}du<10^{-250}$.

At each retained node, round $u$ down to a positive enclosure endpoint $u_-$ and take $n=\lceil27000/u_-\rceil$. We have $u_-\ge1$, $n\le27000$, $ncu>337.5$ and $(1-e^{-cu})^{-1}<81$. By $|a_l|\le2l$, the omitted terms over all nodes, including the polynomial weights, have absolute contribution at most

$$
23\cdot2\cdot27001\cdot81^2\cdot(3^{11})^3/20^{112}<10^{-119}.
$$

The program enlarges every result by $10^{-116}$ on each side for all three analytic errors combined.

## Rounding, data and independence

The scaled integers use denominator $10^{154}$. We enclose $\pi$ from $4(\arctan(1/2)+\arctan(1/3))$, a square root by integer square root, and $e^{1/50}$ by 73 Taylor terms with a geometric remainder. Powers give node enclosures by positive interval multiplication. Exponentials with negative arguments use division of the absolute argument by 1024, an alternating expansion through degree 120 and ten squarings. The omitted Taylor term after reduction is at most $1/121!<10^{-154}$. The actual argument range is checked. All nonexact products and divisions round outward.

The prime traces come from finite differences of $4x^3-3x^2-316x+1156$ modulo odd primes. Its initial value and first three forward differences are $1156,-315,18,24$. The only bad prime below the largest Fourier index is 2. Its affine count is three. A least-prime-factor sieve constructs the composite coefficients. This implementation does not read the earlier coefficient array. It meets the polynomial record only after computing all 41 enclosures.

The two routes share the mathematical curve input, functional equation, Python runtime and host. Agreement tests discretization, analytic tails, numerical operations and indexing. It cannot establish exact vanishing of the quadratic coefficient.

## Sharper bounds from this method alone

Keeping the full rounding reserve gives $|A_2|<2.6\cdot10^{-117}$ by integer comparisons. The [scale checks](checks/scales.py) verify three consequences with this bound. These refinements use the fixed-point calculation alone. The coarser bounds in the other notes continue to apply when one uses only the common precision of both integrations.

* With $r_0=2\cdot10^{-60}$, the bound $|A_2|/r_0^2+2\cdot10^6 r_0^2/(1-r_0^2)<689$ gives four zeros in $|z|<r_0$ by the same circle comparison as in [the local count](Spectrum.md). In particular $|\xi|<4\cdot10^{-120}$.
* If $A_2>0$, the [heat collision](Heat.md) is later than $3\cdot10^{119}$ in ordinary dimensionless heat time. Substitute $\tau=1/(12\cdot10^{119})$ in the Taylor lower bound.
* The [height comparison](Energy.md) is strictly decreasing through $5\cdot10^{60}$ in its scale $T$, four times the heat time. The strict comparison uses $8(2.6\cdot10^{-117})^2(5\cdot10^{60})^4<46080\cdot860^2$.

The narrower circle does not decide whether the four zeros coincide. The [shifted derivatives](Shifts.md) use the same mesh through degree 200, with the identical error majorant.
