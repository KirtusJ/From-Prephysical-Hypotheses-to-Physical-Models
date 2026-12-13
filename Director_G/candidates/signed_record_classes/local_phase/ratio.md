# Continuous ceilings for the rational clock examples

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Timing model](timing.md) · [Independent review and qualifications](limits.md) · [Lean](RationalRead.lean) · [PCP-OS witness](ratio.c) · [Exact checker](ratio_check.py)

Neon's independent timing review suggested a useful dual optimization for two commuting arrows. Its angular grid at rate ratio $2/3$ gave $0.40517349243164064$. A valid three-time preparation exceeds that number. The discrepancy is small, but it changes the status of the calculation. A grid maximum cannot certify the continuum upper bound.

Here are the **global maxima over arbitrary read-time probability laws with every proper clue zero** for all six reported examples. Both possible hidden words are included.

| $b/a=p/q$ | Maximum $d$ | Decimal |
| --- | --- | ---: |
| $1$ | $1/4$ | 0.25000000000 |
| $1/2$ | $\cos(\pi/4)/2$ | 0.35355339059 |
| $2/3$ | $(-16u^3-12u^2+2u+2)/2$ | 0.40517357734 |
| $3/4$ | $\cos(\pi/8)/2$ | 0.46193976626 |
| $5/6$ | $\cos(\pi/12)/2$ | 0.48296291314 |
| $7/8$ | $\cos(\pi/16)/2$ | 0.49039264020 |

Here $u$ is the unique root of $24u^4+48u^3+22u^2-4u-3=0$ in $(0.327,0.328)$. The polynomial changes sign and its derivative is positive there. No extrapolation to other ratios is used.

## One-variable reduction

Take $G=aX_AJ_T+bX_BJ_T$, $a,b>0$, and put $\theta=2at/q$. The [commuting formula](timing.md#two-simple-frequencies) says we must annul both cosine means $\cos(q\theta),\cos(p\theta)$. Twice the desired distance is the larger absolute mean of

$$
A=\sin(q\theta)\cos(p\theta),\qquad B=\cos(q\theta)\sin(p\theta).
$$

At equal rates the absolute product is bounded by $1/2$, attained with equal weights at $\theta=\pi/4,5\pi/4$. For the five other cases $q=p+1$. Reflection $\theta\mapsto\pi-\theta$ modulo $2\pi$ preserves both sine products and the even-frequency cosine, and reverses the odd-frequency cosine. Thus any law of $x=\sin\theta$ is realizable by splitting each atom equally between its two reflected angles. Only the even-frequency constraint $C$ remains. Negating the angle changes the signs of both products, so one-sided majorants suffice.

With $T_j$ the Chebyshev polynomials, $e$ the even index and $S=(-1)^p T_{2p+1}(x)$, one has

$$
C=(-1)^{e/2}T_e(x),\qquad A=(S+x)/2,\qquad B=(S-x)/2.
$$

A pointwise inequality $A\le m+\lambda C$ proves $\mathbb E A\le m$ for every allowed distribution. We need a second inequality for $B$.

## The 2/3 exception

Here $C=1-2x^2$ and $A=(3x-4x^3)C$. Choose any $0<x<1/\sqrt2$, put probability $1/(1+C(x))$ on that $x$, and put the remainder on $1$. Reflection gives three finite angles. The cosine constraints vanish. The resulting first-word distance is

$$
\frac{A(x)+C(x)}{2(1+C(x))}
=\frac{-8x^4-8x^3+2x^2+4x+1}{4(1+x)}.
$$

At $x=327/1000$ this is $268832655959/663500000000>0.4051735$. Thus the grid value already fails as a ceiling with a simple rational choice. The maximum occurs at $u$ above. For $m=-16u^3-12u^2+2u+2$,

$$
m+(m-1)C(x)-A(x)
=(1-x)(x-u)^2\big[8(x+u+1/2)^2+16u^2+8u-4\big]\ge0 .
$$

The last constant is positive for $u>0.327$. The same law at $x=u$ uses only zeros of the slack, giving equality. [Lean](RationalRead.lean) checks the counterexample, polynomial identity, sign and balancing step. The independent certificate below checks the second word and gives the rational enclosure

$$
0.40517357733682 < d_* < 0.40517357733683 .
$$

## Whole-interval certificates

For each of $q=2,4,6,8$ take $u=\cos(\pi/(2q))$, the largest root of $C$. Then $A(u)=u$ from $A=x+C\sin(p\theta)$. Reflected angles give a feasible two-time law. Set $m=u,\ \lambda=A'(u)/C'(u)$. The polynomial $m+\lambda C-A$ has a double root at $u$ by construction. Divide out $(x-u)^2$ and verify strict positivity of the quotient on $[-1,1]$. For all five unequal cases certify $m+\lambda_B C-B>0$ directly.

| $p/q$ | $\lambda_B$ | Positive subintervals for the first quotient | For the second word |
| --- | ---: | ---: | ---: |
| 1/2 | −414/1000 | 1 | 3 |
| 2/3 | −479/1000 | 4 | 6 |
| 3/4 | 96/1000 | 5 | 6 |
| 5/6 | −40/1000 | 7 | 9 |
| 7/8 | 22/1000 | 8 | 11 |

[The checker](ratio_check.py) uses rational arithmetic throughout the certificates. For the even $q$ cases the root bracket is $[1-3/(2q^2),1]$. It contains the first cosine root by $1-\cos y\le y^2/2$ and excludes the second by $1-\cos y\ge2y^2/\pi^2$ on $[0,\pi]$. After 96 bisections the checker encloses the dual coefficients and synthetic quotient by interval operations. Exact divisibility is established above. Merely enclosing zero in a remainder would be insufficient.

The positivity test writes the polynomial on $x=2t-1$ in the Bernstein basis $\binom nj t^j(1-t)^{n-j}$, whose terms are nonnegative and sum to one. Positive lower coefficients suffice. Otherwise the checker halves the interval by de Casteljau averaging until both children certify or the check fails. For 2/3 it uses the explicit quadratic factor after removing the endpoint and double root. Decimal conversion is confined to printing.

Run **python -IBO ratio_check.py** with the standard library, optionally passing a PCP-OS serial log or output of a **-DHOST** build. [The guest](ratio.c) evaluated the simplified rational formula at 51 points, splitting large integers into base-billion chunks. All rows matched the unsimplified mixture calculation. The guest establishes the witness arithmetic. The global upper bounds rest on the polynomial argument and exact interval checks.
