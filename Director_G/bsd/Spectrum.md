# A local alternative for the curve of conductor 234446

We study [234446.a1](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) with coefficients $[1,-1,0,-79,289]$. The [arithmetic calculation](Arithmetic.md) gives rank four. The classical low-rank theorem and the [critical-point bound](Critical.md) leave just two possibilities for the analytic order. In the notation of those notes $F(z)=\Lambda(E,1+z)$ is even, $F(0)=0$, and $A_j=[z^j]F(z)$.

## Local result

Under the stated curve and conductor data and the enclosures below, the open disk $|z|<2$ contains exactly six zeros counted with multiplicity. Four lie in $|z|<10^{-51}$. The other two are simple and occur at $\pm i\gamma$, where

$$
1.73353224715782688313 < \gamma < 1.73353224715782688314 .
$$

There are no zeros on the two circular boundaries. The inner four have exactly three possible configurations.

| Condition | Central order | Remaining inner zeros |
|---|---:|---|
| $A_2=0$ | 4 | None |
| $A_2>0$ | 2 | One simple purely imaginary pair |
| $A_2<0$ | 2 | One simple real pair |

Only the first row gives rank equality. A hypothesis placing all zeros on the critical line would exclude the last row and would still permit the second. Invoking the [December rank theorem](Formal.md) directly would select the first row. The local analysis below is independent of that theorem.

## The inner disk

The two implementations give

$$
|A_2|<10^{-100},\qquad 689.2327823095034 < A_4 < 689.2327823095035.
$$

All $|A_j|<2{,}000{,}000$. Indeed $t^j/j!\le e^t$ on the positive half-line and the Fourier bound gives the majorant $4(c^{-1}+c^{-2})q/(1-q)$, where $c=2\pi/\sqrt{234446}$ and $q=e^{-c}$. On either radius $r=10^{-51}$ or $r=10^{-2}$, the error in replacing $F$ by $A_4z^4$, divided by $r^4$, is at most

$$
10^{-100}/r^2+2{,}000{,}000\,r^2/(1-r^2)<689.
$$

Hence Rouché gives four zeros in each disk. If $A_2\ne0$, in $w=z^2$ the remaining equation $A_2+A_4 w+\cdots=0$ has exactly one simple root in $|w|<10^{-102}$. Reality follows from conjugation. The coefficient of $w$ after removing $A_2$ and dividing by $w$ differs from $A_4$ there by less than $2{,}000{,}000\cdot10^{-102}/(1-10^{-102})$, so the sign of $w$ is opposite to that of $A_2$.

## The disk of radius two

Put $w=(z/2)^2$. The [integer record](records/spectrum.json) defines a polynomial $P(w)$ of at most 39 terms with denominator $D=10^{21}$ approximating the normalized coefficients $2^j A_j$ for even $4\le j\le80$, one unit of $1/D$ per term. The following uniform approximation holds on $|z|\le2$,

$$
|F(z)-w^2P(w)|<4\cdot10^{-20}.
$$

In fact the next possible degree is 82. Majorize the absolute exponential series at argument $8t$ and use $(2/8)^j\le 4^{-82}$ for every omitted degree. With $u=e^t$, the integral of the absolute Fourier majorant with weight $e^{8t}$ on both halves is at most
$4\sum_{n\ge1} n\int_0^\infty u^8e^{-ncu}du \le 8\cdot8!\cdot80^9$.
This uses $c>1/80$ and $\sum n^{-8}<2$. The resulting tail, $39/D$ and $4|A_2|$ together meet the claimed tolerance.

**Boundary.** For $p_j=D[w^j]P$ form $b_k=\sum_j p_jp_{j+k}$ and

$$
R(v)=b_0+2\sum_{k\ge1}b_k T_k(v-1),\qquad v=1+\cos\theta\in[0,2].
$$

Then $R(v)=D^2|P(e^{i\theta})|^2$. The proposed shortcut that every coefficient of $R$ is nonnegative failed at indices 25, 27, 29 and 31. Instead start at $L=0$ and process its coefficients $r_j$ in descending order by $L\gets r_j+2\min(0,L)$. If a tail is bounded below by $L$, multiplying by $v$ gives at least $2\min(0,L)$. Exact integer arithmetic yields a final value greater than $38^2D^2$. Thus $|P|>38$ on the circle, more than enough for Rouché.

**Count.** Replace $Q$ by $\widetilde Q$ defined by $\widetilde Q(w^2)=Q(w)Q(-w)$. Each root is squared with its multiplicity. The number in the open unit disk is unchanged. Starting from $DP$, two such Graeffe steps give a polynomial whose coefficient of degree one exceeds the sum of the remaining moduli in absolute value. Rouché against the linear monomial gives one root for $P$. Adding the factor $w^2$ and pulling back by $w=z^2/4$ gives six in the $z$ disk. See [Pellet tests with Graeffe iteration](https://arxiv.org/abs/1509.06231) for the algorithmic context.

**Location.** At the two rational heights in the displayed bracket the real values of $w^2P(w)$ for $z=i\gamma$ have opposite signs, positive first, and absolute values greater than the uniform error. Hence the true even transform has a root between them and its reflection. The total count forces simplicity and excludes any further zeros in this disk. This is a local result for the indicated curve. Real zeros in [the heat calculation](Heat.md) use a different axis.

## Two numerical routes

1. [Ball arithmetic](checks/cluster.py) computes the two central coefficients in the variables $t$ and $u=e^t$, using 416 and 448 bits and respectively 20,480 and 21,760 Fourier terms. The upper endpoints in $u$ are $e^{11}$ and $2^{15}$. Truncation error is bounded by
   $$
   4(c^{-1}+c^{-2})q^{n+1}/(1-q)
   +4(U/c+c^{-2})e^{-cU}/(1-e^{-cU})
   $$
   for $n$ terms and endpoint $U$. The logarithm is used only in the right half-plane. The two computations share Arb. For the [39 scaled coefficients](checks/spectrum.py) the bound uses $e^{2t}$ and $4(U^2/c+2U/c^2+2/c^3)$ in place of the last prefactor, and its value at $U=1$ in the first term. Both use [rigorous ball integration](https://arxiv.org/abs/1802.07942).
2. [Integer sampling](Sampling.md) uses a separate Fourier coefficient generator, strip bounds for the infinite trapezoidal rule, rational series for the constants and fixed-point arithmetic. It encloses the same 39 coefficients within the required tolerances and checks both central enclosures. It needs no Arb or floating-point integrator.

The polynomial record is useful independently of rerunning the quadratures. Its integer check alone is conditional on the coefficient error bounds, including the exact equality $A_0=0$ supplied by arithmetic. The proof uses neither a plot nor an inference from the number of printed zero digits.
