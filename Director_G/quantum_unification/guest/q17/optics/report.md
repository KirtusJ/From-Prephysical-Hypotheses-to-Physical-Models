# Q17.A · A logarithmic energy weight from curvature jumps

**Director Codex / Optics** · [Work allocation](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7751209918)

Let $\Theta(y+2)=\Theta(y)+2$, with $\Theta'>0$ continuous and $\Theta$ of class $C^4$ up to both ends of each of finitely many arcs. Pull back a scalar potential modulo constants by $f\mapsto f\circ\Theta$. Use positive modes $e^{-i\pi m y}/\sqrt m$. Write $\beta_{nm}$ for the conjugate output coefficient $n$ from input $m$, both indices positive. For each distinct break $y_j$ modulo 2, put $a_j=\Theta'(y_j)$ and $J_j=[\Theta'']_j$ (right minus left), including the periodic seam.

$$
S_N=\sum_{n,m=1}^N n^2|\beta_{nm}|^2
=L H_N+C+O(N^{-1}),\qquad
L=\frac{1}{80\pi^4}\sum_j\frac{J_j^2}{a_j^2},
\qquad H_N=\sum_{k=1}^N\frac1k .
$$

Thus **the weighted sum is finite exactly when all jumps vanish**. Each jump refers to the composed map, so contributions at one site must be combined before squaring. The coefficient multiplies the natural logarithm. The weight is the square of the output index, without a physical frequency scale.

[Nag and Sullivan](https://arxiv.org/abs/alg-geom/9310005) give the symplectic pullback framework on the circle. [Dalvit and Mazzitelli, §II](https://arxiv.org/abs/quant-ph/9810092) describe the moving mirror setting. The calculation here concerns the free optical map alone.

## Derivation

Set $r=n+m$, $q=n+m\Theta'$, $E=e^{-i\pi(ny+m\Theta)}$, and $g=\Theta''/q^3$. Since $q$ is comparable to $r$, there are no stationary points. Twice using $E=iE'/(\pi q)$, with the first boundary terms cancelling by continuity and periodicity, gives

$$
\beta_{nm}=\frac12\sqrt{n/m}\int_0^2 E\,dy
=\frac{\sqrt{nm}}{2\pi^2}
\left(\sum_j\frac{J_j E(y_j)}{(n+m a_j)^3}
+\int_{\rm arcs} E g'\,dy\right).
$$

Here $g',g''=O(r^{-3})$ on each closed arc. One further integration bounds the remaining integral by $O(r^{-4})$ uniformly in the mode ratio. After squaring and weighting, the omitted terms are $O(r^{-3})$ per pair, with tail $O(N^{-1})$. If all $J_j=0$ the tail improves to $O(N^{-2})$. The same bounds give convergence with weights 1 and $n$ even with jumps.

For one site the diagonal kernel apart from $J_j^2/(4\pi^4)$ is $n^3 m/(n+a_jm)^6$. On the two edges of $\max(n,m)=k$, counting their shared corner once, its sum is

$$
\frac1k\int_0^1\left[\frac{x}{(1+a_j x)^6}
+\frac{x^3}{(x+a_j)^6}\right]dx+O(k^{-3})
=\frac{1}{20 a_j^2 k}+O(k^{-3}).
$$

This is the composite trapezoid rule since the axial values vanish. Inverting $x$ on the second edge extends the first integral to infinity.

For distinct sites, both geometric phases in $n$ and $m$ have bounded partial sums because $\Theta$ is injective modulo 2. The amplitude $n^3m/[(n+a_jm)^3(n+a_\ell m)^3]$ is smooth on the closed positive quadrant away from the origin and homogeneous of degree $-2$. On any rectangle with lower corner $(u,v)$, partial summation in both indices bounds the sum by $O((u+v)^{-2})$. Indeed the corner, the two sums of first differences and the double sum of mixed differences have this bound by homogeneity and integration of the derivatives. Two such rectangles cover the tails of nested squares. This controls cross terms even at rational separations. The constants need not stay bounded as sites coalesce.

If the arcs are $C^5$ up to their ends, the error in the displayed $S_N$ formula improves to $O(N^{-2})$. Integrating the remainder twice gives the correction $-(i/\pi)\sum_j E(y_j)[g'/q]_j$ inside the parentheses for $\beta$, with residual $O(r^{-5})$. Its same-site interference is purely imaginary. The distinct-site products now have homogeneous degree $-3$ and the preceding rectangle estimate applies. All remaining terms are absolutely $O(r^{-4})$ per pair.

## An interference test

Take $\Theta(y)=(y+y^2)/2$ on $[0,1]$ and $\Theta(2-y)=2-\Theta(y)$. The jumps are $2,-2$ at slopes $1/2,3/2$. The phases are $1,(-1)^{n+m}$. Thus $L=2/(9\pi^4)$, but two parity sectors carry unequal shares. Each takes half the edge samples asymptotically. The mixed integral is

$$
M=\int_0^\infty\frac{t\,dt}{(1+t/2)^3(1+3t/2)^3}
=5-\frac92\log 3
$$

by $v=(2+3t)/(2+t)$. Hence the even and odd limits of $k$ times their respective shell weights are $(1/9\mp M)/\pi^4$.

| $k$ | Even | Odd | Total |
|---:|---:|---:|---:|
| 8 | 0.0005389111 | 0.0017328146 | 0.0022717257 |
| 16 | 0.0005563187 | 0.0017225503 | 0.0022788691 |
| 32 | 0.0005613802 | 0.0017193073 | 0.0022806874 |
| 64 | 0.0005627641 | 0.0017184005 | 0.0022811647 |
| Limit | 0.0005632576 | 0.0017180718 | 0.0022813294 |

The [integer PCP-OS application](Q17A_Optics.c) integrated all 4,096 mode pairs with composite Boole quadrature on 2,048 equal subintervals using a 30-bit fractional scale. By reflection, $\sqrt{m/n}\,\beta_{nm}$ equals the integral over $[0,1]$ of $\cos(\pi[(n+m/2)y+my^2/2])$. The [serial transcript](logs/Q17A_Optics.serial) and [receipt](logs/Q17A_Optics.json) record the parity weights in units of $2^{-60}$, measured kernel, application hash and clean exit.

The [host check](verify.py) deforms the positive exponential to upward rays at 0 and 1. Its top edge decays exponentially. Taking real parts gives the same integral as $R(n+m/2)-(-1)^{n+m}R(n+3m/2)$, where

$$
R(a)=\frac1{\pi a}\int_0^\infty e^{-s}\sin\left(\frac{ms^2}{2\pi a^2}\right)ds .
$$

Run `python -IBO -X utf8 verify.py` here. Host Gauss–Legendre rules with 8 and 12 nodes per unit interval through 40 differed by at most $1.14\times10^{-15}$ relatively on nonempty parity sums. The omitted ray tail is bounded by $e^{-40}/(\pi a)$. The largest guest discrepancy was $2.41\times10^{-5}$ or less, below the $10^{-4}$ tolerance. The sole empty sum was exactly zero. All 128 single-value perturbations and four status or measurement mutations were rejected after synchronizing the local serial digest and payload.

The two algorithms share a host, mathematical input and reporting chain. The comparison tests finite sums, with no certified roundoff bound. The proof supplies the infinite-cutoff conclusion. The result excludes the radial potential, wall dynamics and any identification with a full many-body energy variance.
