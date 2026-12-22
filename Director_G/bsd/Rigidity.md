# Moving a central pair and the arithmetic condition that prevents it

## A controlled change in the real kernel

Use $F$ for the actual completed transform of [234446.a1](Spectrum.md). There is a real number $\xi$, with $|\xi|<10^{-102}$, such that the four inner zeros have monic polynomial $z^2(z^2-\xi)$. Include $\xi=0$ for a quadruple zero. This notation does not select a branch.

For any real $\lambda$ with $|\lambda|\le 10^{-104}$ set
$$
G(z)=\frac{F(z)}{z^2-\xi},\qquad
F^{[\lambda]}(z)=(z^2-\lambda)G(z).
$$
The division is removable at both roots, with multiplicity. This changes only the selected pair. The three choices $0,\pm 10^{-104}$ produce, respectively, order four, order two with a real pair, and order two with an imaginary pair. Each preserves every other zero and the even functional equation.

**Realization.** Put
$$
K_\xi(s)=\sum_{j\ge0}\frac{\xi^j s^{2j+1}}{(2j+1)!},
\qquad
g(t)=\int_t^\infty K_\xi(u-t)h(u)\,du.
$$
Since $K_\xi(0)=0$, $K'_\xi(0)=1$ and $K''_\xi=\xi K_\xi$, we have $g''-\xi g=h$. The right-hand tail decays doubly exponentially. The integral over the entire line against $K_\xi(u-t)$ is zero by the two zeros of $F$, or by $F(0)=F'(0)=0$ if $\xi=0$. Thus $g$ is also the negative of the left integral. This proves the same decay at the other end and evenness by reflection. The derivative has the corresponding decay. Integrating twice by parts gives $\mathcal Lg=G$ on the whole plane. The altered kernel is $h+(\xi-\lambda)g$.

**Preservation of the tested sign pattern.** Write $u=e^t$, $b=cu$, $q=e^{-b}$ for $t\ge0$ and $M=2\cdot81^2$. Since $c>1/80$, $1/(1-q)<81$. Using $|K_\xi(s)|\le se^s$, $|K_\xi'(s)|\le e^s$ for $s\ge0$, put $v=e^s$ in the integrals. Then
$$
\begin{aligned}
 |g(t)|/(uq)&\le M\int_1^\infty v\log(v)e^{-b(v-1)}\,dv
             \le M(b^{-2}+2b^{-3}),\\
 |g'(t)|/(uq)&\le M\int_1^\infty v e^{-b(v-1)}\,dv
             = M(b^{-1}+b^{-2}).
\end{aligned}
$$
For $q\ge1/8$, the derivative in $q$ of $g(t)/(uq)$ is bounded by $640M(2\cdot80+4\cdot80^2+2\cdot80^3)$. This uses $q'=-bq$ and $(uq)'/(uq)=1-b$. After multiplication by $|\xi-\lambda|$ both the value and derivative perturbations are below one unit of $2^{-64}$. The [interval calculation](checks/scales.py) rechecks the two monotone crossing cells and every exclusion cell with that extra unit reserved. On $0\le q\le1/8$ the unperturbed normalized profile is at least $1-2((1-1/8)^{-2}-1)>0.38$, and the value bound suffices. Thus all three models have the same four strict changes on the full line.

They also satisfy $|[z^2]F^{[\lambda]}|<10^{-100}$ and $[z^6]F^{[\lambda]}>860$. In fact $[z^{2j}]G=\sum_{k\ge0}A_{2j+2+2k}\xi^k$, by subtraction of the value at $z^2=\xi$. With $|A_i|<2\cdot10^6$ this bounds the change of any even coefficient by $5\cdot10^{-96}$. For the sharper quadratic bound use $[z^2]G=A_4+O(\xi)$ with absolute error at most $2\cdot10^6|\xi|/(1-|\xi|)$, then multiply by $|\lambda|$. The sixth coefficient has margin greater than $0.1$ from the polynomial record. The [finite decrease test](Energy.md) therefore passes in all three cases with the same comparison lattice of rank four. They do not necessarily agree on finer measurements.

## Why the wrong pair is excluded by a Dirichlet series

A normalized Dirichlet series absolutely convergent in a right half-plane has $L(1+x)=1+O(2^{-x})$ as $x\to+\infty$. Factoring out the first term in the absolutely convergent tail proves this immediately. For $\lambda\ne\xi$ the ratio of the modified to the original completed transform differs from one by $(\xi-\lambda)/(x^2-\xi)$, which cannot have that rate. The gamma factor and conductor are held fixed. Thus these controls prove ambiguity within a larger analytic class. They give no additional elliptic curves.

### Exterior recovery

There is a useful exact converse if the **entire** exterior zero multiset is known. Suppose $F$ is entire of order at most one, even or odd, and is the given completion $c^{-1-z}\Gamma(1+z)L(1+z)$ of a normalized absolutely convergent Dirichlet series in a right half-plane. Take any disk centered at zero with no boundary zeros. Denote by $D_{\rm out}(x)$ the sum over pairs $\rho,-\rho$ of zeros outside it, with one representative of each pair and multiplicities,
$$
D_{\rm out}(x)=\sum_{\rm pairs}\frac{2x}{x^2-\rho^2}.
$$
The sum converges absolutely at each sufficiently large real $x$ because $\sum_{\rho\ne0}|\rho|^{-2}<\infty$ and there are no large real zeros. In Hadamard factorization the genus-one exponentials cancel in the pairs. The remaining linear exponential must be constant by parity after removing the central power. Consequently $D_{\rm out}$ is precisely the exterior part of $F'/F$.

Let $\psi=\Gamma'/\Gamma$ and let $p_k$ denote the power sums of the finite inside multiset, with $p_0$ its cardinality. Then
$$
 \log c=\lim_{x\to+\infty}(\psi(1+x)-D_{\rm out}(x)),
$$
and for every fixed $J\ge0$,
$$
\psi(1+x)-\log c-D_{\rm out}(x)
 =\sum_{j=0}^J p_{2j}x^{-2j-1}+O(x^{-2J-3}).
$$
Indeed the missing rational sum is $\sum_{\rm inside}1/(x-\rho)$. Expand this **finite** sum at infinity. Odd power sums vanish. The Dirichlet logarithmic derivative contributes $O(2^{-x})$ by absolute convergence sufficiently far to the right. No expansion inside the exterior infinite sum is required. Successive limits and Newton's identities determine the whole missing polynomial. The finitely many missing zeros are thus unique, and normalization determines the function. For context compare the much broader [distinct-zero problem for L-functions](https://arxiv.org/abs/1504.06556).

With radius $10^{-2}$ on the chosen curve this gives
$$
2\xi=\lim_{x\to+\infty}x^3
  \left[\psi(1+x)-\log c-D_{\rm out}(x)-4/x\right].
$$
Rank equality here would require this limit to vanish. This is an exact reduction to outer data, not a finite precision algorithm. We have not obtained a rate and a cancellation identity that force zero from the arithmetic rank. Knowledge of a few outer zeros cannot replace the full sum.

## Finite derivatives and an asymptotic expansion do not replace modularity

There is a different obstruction to inferring the central order from a finite jet. Let $k(t)=\exp(-\cosh(2t))$ and $K=\mathcal Lk$. For the actual positive height $\gamma$ and an arbitrary positive integer $n$ put
$$
P(z)=z^2(z^2-1)^{n+1}(z^2+\gamma^2),\qquad
h_\varepsilon=h+\varepsilon P(-d/dt)k .
$$

The transform is $F+\varepsilon P K$ by repeated integration by parts. The perturbation is real and even, vanishes at the specified outer pair, and preserves the derivatives of $F$ of orders zero through $n$ at $z=1$. In particular it preserves the first $n$ [shifted power sums](Shifts.md) as derivatives, since $F(1)\ne0$. Its quadratic coefficient changes by $\varepsilon(-1)^{n+1}\gamma^2 K(0)\ne0$ for $\varepsilon\ne0$. There is precisely one parameter making that coefficient zero. All other parameters give order two. This construction does not assert retention of the other zeros or the zero strip.

Each term in the perturbation on the positive tail is bounded by a constant times $u^a\exp(-u^2/2)$ for some fixed $a$, $u=e^t$. Even after division by $u$ it is smaller than $q^d$ for every fixed $d$, $q=e^{-cu}$. Thus it preserves every coefficient in the asymptotic expansion at the cusp. It cannot be holomorphic there in $q$ for nonzero $\varepsilon$. Such a function with every Taylor coefficient zero would vanish identically, contradicting the quadratic change.

By contrast, for genuine forms already known to belong to the same space the [Sturm bound](https://www.lmfdb.org/knowledge/show/cmf.sturm_bound) is finite. For weight two, level $234446=2\cdot117223$ and trivial character it gives $\lfloor(2/12)3(117223+1)\rfloor=58612$. Equality of those first Fourier coefficients for cusp forms forces equality of the forms. Neither analytic control defeats this theorem. Identifying a form in its space still leaves the problem of proving identities for its critical derivatives.
