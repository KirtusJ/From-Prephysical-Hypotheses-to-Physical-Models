# Analytic bounds from the modular form

## Inputs and conventions

Use a minimal rational elliptic curve $E$ of conductor $N$. The conductor and equation are inputs, with sources in the table below. We use the modularity theorem and the normalized weight-two newform $f_E(q)=\sum_{n\ge1}a_nq^n$ with the curve's Euler factors. See [Cremona, Algorithms for Modular Elliptic Curves](https://wstein.org/edu/Fall2003/252/references/cremona-algs/Cremona-Algorithms_for_modular_elliptic_curves.pdf) and [Wiles's description of BSD](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf). Throughout, $a_n$ is a Fourier coefficient. We use $A_j$ below for a Taylor coefficient, including its factorial.

Put $c=2\pi/\sqrt N$, $q(t)=\exp(-c e^t)$, and $h(t)=e^t f_E(q(t))$. For the root number $\epsilon=(-1)^\delta$, $\delta\in\{0,1\}$, the Fricke equation gives $h(-t)=\epsilon h(t)$. The substitution $u=e^t$ in the Mellin integral gives

$$
F(z)=\int_{\mathbb R}e^{zt}h(t)\,dt
= c^{-(1+z)}\Gamma(1+z)L(E,1+z).
$$

The equality holds first in the half-plane of absolute convergence, then everywhere by continuation. The integral defines an entire function by double-exponential decay at both ends. Completion does not change the order $m$ at $z=0$, since the factor there is $1/c$. For the Taylor expansion $F(z)=\sum A_jz^j$,

$$
A_{2j+\delta}=\frac{2}{(2j+\delta)!}\int_0^\infty t^{2j+\delta}h(t)\,dt,
\qquad A_{2j+1-\delta}=0.
$$

## The sign bound and its limitation

Suppose $h$ changes sign exactly $k$ times on $t>0$, at $t_i$. The integral of

$$
t^\delta h(t)\prod_{i=1}^k(t^2-t_i^2)
$$

is positive because the sign at the far right is positive. Hence the first $k+1$ displayed moments cannot all vanish. We obtain $m\le 2k+\delta$. If equality holds, expansion of the product gives $A_m>0$. This is the classical fundamental-critical-point argument of Mazur and Swinnerton-Dyer. See [Fearnley's account](https://spectrum.library.concordia.ca/id/eprint/125/) and [the discussion identifying 990.e2 as a test](https://mathoverflow.net/questions/461466/does-the-number-of-roots-of-the-modular-form-associated-to-an-elliptic-curve-on). We give an independent enclosure on that example.

| Curve | Fourier terms | $\epsilon$ | Interior changes $k$ | Analytic upper | Analytic order established here | Arithmetic rank |
|---|---:|:---:|---:|---:|:---:|---:|
| [11.a1](https://www.lmfdb.org/EllipticCurve/Q/11/a/1) | 44 | + | 0 | 0 | 0 | 0 |
| [37.a1](https://www.lmfdb.org/EllipticCurve/Q/37/a/1) | 77 | − | 0 | 1 | 1 | 1 |
| [389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) | 220 | + | 1 | 2 | 2 | 2 |
| [990.e2](https://www.lmfdb.org/EllipticCurve/Q/990/e/2) | 352 | + | 1 | 2 | 0 | 0 |
| [5077.a1](https://www.lmfdb.org/EllipticCurve/Q/5077/a/1) | 792 | − | 1 | 3 | 3 | 3 |
| [234446.a1](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) | 5335 | + | 2 | 4 | 2 or 4 | 4 |

The roots at $t=0$ in the two odd cases are simple. They enter via $\delta$, never as an interior change. [Machine-readable bounds](records/critical.json) · [Integer and rational calculation](checks/curves.py) · [Arithmetic descent](Arithmetic.md)

The extra ingredient is the classical Gross–Zagier and Kolyvagin implication $m\le1\Rightarrow r=m$ over the rationals, using modularity. Its contrapositive excludes $m=0,1$ whenever two independent rational points are exhibited. Consequently the count and parity settle 389 and 5077. For 234446 the same argument still allows $m=2$. A numerical interval around zero cannot eliminate that case.

For an even sign, the series for $F(0)$ is especially simple,

$$
F(0)=\frac2c\sum_{n\ge1}\frac{a_nq(0)^n}{n}.
$$

For 990 the sum **before** multiplication by $2/c$ lies between 0.49636 and 0.49638. Hence $m=0$ and $r=0$, despite the two sign changes. This calculation uses no December theorem.

## Verification of the count

1. Count affine points at each prime using the discriminant of the quadratic in $y$ and a separate enumeration at 2. For a minimal equation $a_p$ is $p$ minus the affine count, including the singular point in the bad-reduction count. Multiply across coprime indices and use the Euler factor to form prime powers. Hasse's bound and the good-prime quadratic recurrence give $|a_n|\le d(n)\sqrt n\le2n$, also valid at bad primes.
2. For $P(q)=f_E(q)/q$ truncate at Fourier index $n$. On $[0,v]$ with $v<1$, errors for $P,P'$ are bounded respectively by
   $$
   \frac{2(n+1)v^n}{(1-v)^2},\qquad
   \frac{2n(n+1)v^{n-1}}{(1-v)^3}.
   $$
   For the derivative, majorize $(n+1+j)(n+j)$ by $n(n+1)\binom{j+2}{2}$. For the integrated sum the tail is at most $2v^{n+1}/(1-v)$.
3. All endpoints are outward rounded integers in units $2^{-64}$. The center is bracketed by Machin's arctangent formula, integer square root and alternating exponential sums through degrees 39 and 40. The interval has width at most two units. Interval Horner operations round each endpoint outward. For the integrated sum, flooring $n$ coefficients costs at most $n$ units, restored on the upper side.
4. On the center bracket enclose both $P$ and $h'(0)/q(0)=P-c(P+qP')$. Parity forces one to vanish. Require exactly one enclosure to exclude zero. In the odd case also require $P'$ to exclude zero on the entire center bracket. The odd root is now isolated by the functional equation.
5. Subdivide the remainder starting at zero. Discard a cell only when its function interval excludes zero or a strict derivative sign and two strict endpoint signs certify the count. A monotone cell with opposite endpoint signs contributes exactly one simple root. Unresolved cells must subdivide or cause an error. The smaller brackets recorded after monotonicity are for location only.

The Fourier coefficients, counts and signatures use neither database rank values as inputs nor floating-point tests of equality. The calculation trusts the stated equations and conductors, standard mathematical results and the implementation of integer arithmetic.
