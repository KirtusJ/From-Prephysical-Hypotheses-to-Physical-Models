# An exact power-sum test at a point of absolute convergence

**Scope.** This test concerns the [four rational directions](Arithmetic.md) on 234446.a1, using the [zero count in two disks](Spectrum.md). It gives a way to try to disprove the required central vanishing using derivatives at $s=2$. It does not assume the Riemann hypothesis for this curve. The proof of the test and the finite calculation below have different scopes.

## Statement

Put $F(z)=\Lambda(E,1+z)$ and define, near $u=1$,

$$
H(u)=\frac{F'(\sqrt u)}{\sqrt u F(\sqrt u)},\qquad
J_k=\frac{(-1)^{k-1}}{(k-1)!}H^{(k-1)}(1),\qquad k\ge1 .
$$

The square root is positive at 1. Put $b=1+\gamma^2$, where $\pm i\gamma$ are the simple pair isolated near $\pm1.73353i$. Thus $4<b<4.1$. Define $C_k=b^k(J_k-4)$.

**Proposition.** Under the inputs of the [local zero count](Spectrum.md), the following are equivalent.

1. The curve has analytic order four.
2. $1<C_k<3$ for **every** integer $k\ge80$.
3. $C_k$ stays bounded on an unbounded subsequence.

In the first case $C_k\to2$. A split real pair sends $C_k$ to $+\infty$. A split imaginary pair sends it to $-\infty$. The limit separates the three cases with their signs.

## Proof

The Euler product has no zeros for $\Re s>3/2$ by absolute convergence. Reflection confines zeros of $F$ to $|\Re z|\le1/2$. The kernel bound gives growth at most $\exp(O(R\log(R+2)))$ on a circle of radius $R$ by integrating $e^{Rt}|h(t)|$ on the positive half-line. Thus $F(\sqrt u)$ is entire of order at most $1/2$ by evenness. Its genus-zero product has just a constant multiplier. Its logarithmic derivative multiplied by two is $H$. Each nonzero pair $\rho,-\rho$ contributes $2/(u-\rho^2)$ per pair and the zero of order $m$ at the center contributes $m/u$. Local normal convergence gives

$$
J_k=\sum_{\rho}(1-\rho^2)^{-k},
$$

over **all** zeros, including the center, with multiplicity. Conjugation makes the sum real. The construction belongs to the classical method of logarithmic derivatives and [secondary zeta functions](https://arxiv.org/abs/1403.4558). Compare [Bober's conditional bounds on analytic rank](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf) for a different use of zero sums.

Write $w_\rho=(1-\rho^2)^{-1}$. With $t=|\rho|$,

$$
\Re(1-\rho^2)\ge\tfrac12+t^2,\qquad
|\Im(1-\rho^2)|\le t,\qquad
|w_\rho|\le2\Re w_\rho.
$$

Consequently $\sum |w_\rho|\le 2J_1<40$. For the last estimate use
$$
J_1= \psi(2)+\log(\sqrt{234446}/(2\pi))+L'(E,2)/L(E,2).
$$
The first two terms lie in $(0,1)$ and $(0,5)$. The two good local roots have modulus $\sqrt p$ and bad roots have modulus at most 1. Hence the absolute logarithmic derivative is bounded by $2\sum_{n\ge2}n^{-3/2}\log n<10$. The last sum before doubling is at most $(4+(5/2)\log 2)/\sqrt2$ by integration from 2, since the summand decreases there.

Let $\xi$ be the signed square of the inner pair, including zero in the unsplit case. All remaining zeros outside the six in the disk have $|w_\rho|<2/9$. Thus

$$
C_k=2+2b^k((1-\xi)^{-k}-1)+e_k,\qquad
 |e_k|\le 180(41/45)^k.
$$

This bound is below $0.105$ at $k=80$ and decreases to zero. Taking the three cases of $\xi$ proves the proposition. [A Lean lemma](lean/Pair.lean) checks the equivalence of the first two conditions after supplying this decomposition, $v=1/(1-\xi)$, $b>1$ and the bound $|e_k|<1$. It does not prove the analytic inputs.

## A finite check

[Integer and rational replay](checks/shifts.py) · [Outward rounded values](records/shifts.json)

The calculation certified all 101 inequalities for $80\le k\le180$. Over this finite range,

$$
1.998490245\le C_k\le2.001509755.
$$

Here $J_k$ is defined by a derivative at a point of absolute convergence, so each fixed $k$ can in principle be computed by differentiating the Euler product. We used the rapidly converging modular integral to evaluate these derivatives. The test and the earlier zero count therefore share analytic and numerical inputs. The derivatives were computed without setting the constant or quadratic coefficient to zero and without substituting the inner zeros into the sum.

### Certified series division

Use $G(v)=F(\sqrt{1-v})$. The generating series is $-2vG'(v)/G(v)=\sum_{k\ge1}J_k v^k$ near $v=0$. Compute through degree $n=180$ in $\mathbb R[v]/(v^{n+1})$ with coefficient norm $\|P\|=\sum|P_j|$. Truncated convolution is submultiplicative. The operation $v\,d/dv$ is well-defined in this quotient with norm at most $n$.

1. Extend [strip sampling](Sampling.md) through even degree 200. Its analytic error bound used an exponential majorant uniform in the degree. Transferring a coefficient $A_{2j}$ to $(1-v)^j$ costs at most $2^j$ in norm. For $j>100$ use $t^{2j}/(2j)!\le e^{10t}/100^j$ for $t\ge0$. With $u=e^t$ the Fourier majorant gives $\int |h(t)| e^{10|t|}dt\le4\cdot10!\cdot80^{11}\sum_{\ell\ge1}\ell^{-10}$. Thus the omitted norm is below $8\cdot10!\cdot80^{11}(1/50)^{101}(50/49)$. The polynomial $\widehat G$ formed from rounded coefficients satisfies $\|G-\widehat G\|\le\delta<10^{-114}$.
2. Generate tentative reciprocal $Q$ and quotient $S$ in units of $10^{-146}$ by forward division. These values may be wrong. Compute the two residual bounds **afterward** in integers and rationals,
   $$
   e=\|1-\widehat G Q\|+\delta\|Q\|,\qquad
   d=\|-2v\widehat G'-\widehat G S\|+(2n+\|S\|)\delta.
   $$
3. Require $e<1/2$. The geometric inverse of $GQ$ now bounds $\|G^{-1}\|$ by $\|Q\|/(1-e)$. Hence the total coefficient error of $S$ is at most $\|Q\|d/(1-e)<10^{-108}$. Apply this bound to each coefficient and multiply outward by the rational interval for $b^k$. The record rounds endpoints outward to multiples of $10^{-9}$.

This argument avoids treating rounded series division as exact or assuming errors of different signs cancel. It gives no bound on the quotient beyond the truncation.

### What finite success leaves open

At $k=180$ the remainder is below $10^{-5}$. The test therefore gives $|(1-\xi)^{-180}-1|<0.0008/4^{180}$. On the already established range $|\xi|<10^{-102}$ the derivative with respect to $\xi$ exceeds 90. Thus $|\xi|<4\cdot10^{-114}$. This estimate improves the coarse disk used in the statement. The same integral data yield an even smaller disk directly, so the numerical precision of the new bound is not the reason for using it.

For a fixed finite list of tests, the perturbation in [the analytic control](Rigidity.md) with a sufficiently small nonzero $\lambda$ passes by continuity starting from the model $\lambda=0$. To see the strict margin there, the exterior sum is unchanged and obeys the same estimate. The two nonzero choices then fail on different sides eventually. This observation rules out a purely finite deduction within that larger class. The requirement that the transform be the completion of a rational elliptic curve is essential.
