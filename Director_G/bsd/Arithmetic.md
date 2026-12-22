# Point ranks by a cubic descent

The calculation uses rational points, ideal classes and real signs. It does not use an analytic rank or the December theorem. The method belongs to classical two-descent. Compare the more refined Selmer bounds using [semi-narrow class groups](https://arxiv.org/abs/2005.00194) and the [ideal-class calculations in Conrad's notes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/classgpex.pdf). We use ordinary ideal classes with 2 inverted and supply the finite relations.

| Curve | Lower | Upper | Primes over 2 | Minkowski cutoff | Columns | Independent relations | Extra real condition |
|---|---:|---:|---:|---:|---:|---:|---:|
| [37.a1](https://www.lmfdb.org/EllipticCurve/Q/37/a/1) | 1 | 1 | 1 | 2 | 0 | 0 | 1 |
| [389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) | 2 | 2 | 1 | 8 | 1 | 1 | 0 |
| [5077.a1](https://www.lmfdb.org/EllipticCurve/Q/5077/a/1) | 3 | 3 | 1 | 31 | 10 | 9 | 0 |
| [234446.a1](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) | 4 | 4 | 2 | 152 | 41 | 40 | 0 |

The linked records identify the equations. We used their coefficients, with the rank column withheld from the computation. The curve choices were informed by known ranks. [Exact inputs, witnesses and results](records/arithmetic.json) · [Arithmetic calculation](checks/descent.py) · [Equation data](checks/curves.py)

## Lower bounds

Write the Weierstrass coefficients in the order $a_1,a_2,a_3,a_4,a_6$. Put

$$
g(x)=4(x^3+a_2x^2+a_4x+a_6)+(a_1x+a_3)^2.
$$

At each listed odd prime of good reduction choose a root $z$ of $g$ modulo $p$. Reduce the point and take the quadratic character of $x-z$, replacing the argument at the point over $z$ by $g'(z)$ and giving infinity the value $+1$. The choice of $g'$ in place of the derivative of the monic cubic $g/4$ costs a square.

This is a homomorphism. In completed-square coordinates the monic cubic minus the square of a nonvertical line factors over its three intersection abscissae, with multiplicities. Evaluation at $z$ gives a square for the product of the three differences $x_i-z$. When the point over $z$ occurs, it occurs once since its tangent is vertical. Differentiation at $z$ gives the product of the two remaining differences. Vertical lines pair equal abscissae and infinity. Compose with the group reduction map.

In the record, bit 1 means character $-1$. For example, on 5077 the points $(-3,0),(-1,3),(0,2)$ tested at $(p,z)=(5,0),(7,3),(11,5)$ give the rows $101,010,001$. Each curve has a good odd prime where the cubic has no root. Thus the cubic is irreducible and there is no rational point of order two. Full column rank forces every coefficient of an integral relation to be even. The relation can be divided by two in the absence of rational two-torsion. Iteration proves independence. Any dependence modulo torsion would yield an integral relation after multiplication by the torsion order.

## Upper bounds

Set $X=4x$, $Y=4(2y+a_1x+a_3)$, so $Y^2=P(X)=X^3+AX^2+BX+C$, where

$$
A=a_1^2+4a_2,\quad B=8(a_1a_3+2a_4),\quad C=16(a_3^2+4a_6).
$$

Write $K=\mathbb Q(\theta)$ for the field of a root of $P$. The discriminant is $256\Delta_E$ and positive. Its odd part is prime in all four cases.

**Descent map.** Send a point to $X-\theta$ in $K^\times/K^{\times2}$ and infinity to 1. The line calculation above works in $K$ and gives a homomorphism. The norm is a square. For injectivity modulo doubling, suppose $X-\theta$ is a square. Let $r,s,t$ be the three conjugates of a square root, chosen so $rst=-Y$. Put $u=X'-X$, $e_1=r+s+t$ and $e_2=rs+st+tr$. Then

$$
P(X+u)-(rst-e_1u)^2=u(u-e_2)^2.
$$

The line passes through the negative of the given point and is tangent at a rational point of abscissa $X+e_2$. The same identity covers a triple intersection. The group law gives a rational half. With Mordell–Weil finite generation and no rational two-torsion the image dimension is exactly the point rank.

**Odd valuations.** At an odd $p$, if $v_p(X)<0$, monicity gives $2v_p(Y)=3v_p(X)$. Each valuation of $X-\theta$ over $p$ is even. Otherwise the index of $\mathbb Z[\theta]$ in the full ring is prime to $p$, since $v_p(\operatorname{disc} P)\le1$. A prime dividing $X-\theta$ must correspond to the single linear factor with residue $X\bmod p$. Its residue degree is one even in the ramified case. The square norm forces even valuation there.

**The two independent norm conditions.** Let $R=\mathcal O_K[1/2]$, let $g_2$ count the primes above 2, and let $V$ consist of square classes of even valuation away from 2. Taking a square root of the principal fractional ideal in $R$ gives the exact sequence

$$
1\longrightarrow R^\times/R^{\times2}\longrightarrow V\longrightarrow\mathrm{Cl}(R)[2]\longrightarrow1.
$$

Every class killed by two gives such a principal square, and a principal square root leaves a unit. The unit dimension is $3+g_2$ by the unit theorem in a totally real cubic field, including the sign. The norm into rational square classes has image generated by $-1,2$ since odd valuations are even and the rational elements $-1,2$ have these norm classes in odd degree. Hence

$$
r\le 1+g_2+\dim_{\mathbb F_2}\mathrm{Cl}(R)[2].
$$

For 37, $\beta=\theta/2$ satisfies $\beta^3-4\beta+2=0$. The unit $\beta-1$ has norm one and is negative at the smallest root. For any admissible point $X$ lies on or to the right of the least root of $P$ and cannot equal it. The positive sign there cuts out at least one more dimension.

**Field discriminants.** For 37, 389 and 5077 the polynomial for $\theta/2$ is Eisenstein at 2, so $g_2=1$ and the field discriminant is at most $4\Delta_E$. For 234446, $P=T^3-3T^2-1264T+18496$ has a simple odd root modulo two. The discriminant is nonsquare over $\mathbb Q_2$ because its odd part is $7\bmod8$. Hensel lifting leaves an irreducible quadratic factor, giving $g_2=2$. The integral element

$$
z=(\theta-3)(\theta-8)/16,\qquad z^3-161z^2+4332z-31246=0
$$

gives an integral lattice $1,\theta,z$ of discriminant $\operatorname{disc}(P)/256=468892$. An integral lattice suffices for an upper bound on the field discriminant. No claim that it is an integral basis is needed.

**Class relations.** Minkowski gives the cutoff $\lfloor 2\sqrt{D}/9\rfloor$ for a totally real cubic field with discriminant at most $D$. A prime ideal over 2 disappears in $R$. For odd $p$ up to this bound keep the degree-one primes, indexed by roots modulo $p$. An inert prime is principal, and a degree-two prime is the inverse class of the remaining degree-one prime. Thus the columns used in the calculation generate. The finite class group has equal dimensions for its two-torsion and its quotient by doubles.

A singleton witness $[p]$ in the record is the relation from a completely split prime. A pair $[a,b]$ with $\gcd(a,b)=1$ denotes the principal ideal of $a+b\theta$. The norm is $a^3-Aa^2b+Bab^2-Cb^3$. For an odd divisor $p$ of this norm there is just one possible residue $-a/b\bmod p$ and it has degree one. Use the exponent in the norm modulo two. The search drops any norm with an unaccounted odd factor. Each independent row subtracts one from the upper bound on the class dimension. Completeness of the search is unnecessary since the point lower bounds meet the resulting upper bounds.

## Formal scope

[Four Lean checks](lean/Descent.lean) cover the tangent factorization, coordinate change, norm polynomial identity and integrality witness. They use Mathlib on Lean 4.19.0. All four print only propext and Quot.sound. The first attempted multiplier in the last identity had constant $5448$ and was rejected. Polynomial division gives $-5560$, which passed. The class-group argument and finite calculations above remain separate mathematical and executable evidence.
