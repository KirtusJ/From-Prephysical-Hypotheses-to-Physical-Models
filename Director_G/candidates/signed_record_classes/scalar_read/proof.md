# G6 candidate ontology — givens and stipulations, partial v0.1

## Fixed-mode determination of the resolved-port probability

**Theorem.** Let a real preparation have coordinates $z_i=a_i/\sqrt{2^t}$ for integers $a_i$ and a common nonnegative integer $t$, with $\sum_i a_i^2=2^t$. In the complex variant take Gaussian integer numerators and use $\sum_i |a_i|^2=2^t$. Allow all such unit vectors in the stated mode count. Each port has a real function $f_i$ of its own amplitude, independent of the other coordinates and of the preparation word. Assume $\sum_i f_i(z_i)=1$ for each state. Write $\beta_i=f_i(0)$ and $C=1-\sum_i\beta_i$.

For at least six real modes or four complex modes, every attained amplitude satisfies
$$
f_i(z)=\beta_i+C|z|^2.
$$
In particular, a dark, exhaustive probability read gives $f_i(z)=|z|^2$. Positivity, continuity, a common gain, phase invariance and an arbitrary amplitude-rescaling law are unnecessary for the uniqueness proof. The menu is defined by a quadratic norm on *preparations*. Calibration of the absolute port probability is the separate question.

### Removing port labels and signs

For a prescribed coordinate $z$ at denominator $\sqrt N$, fill the integer norm gap $N-|a|^2$ by four integer squares. In six real slots use the tuple consisting of $z$, a blank and four spectators. In four complex slots pack the same four squares into two Gaussian spectators. Swap $z$ and the blank. Subtracting the two normalization equations shows that $f_i(z)-\beta_i$ has one common value $g(z)$ for every named port. The same construction with $z$ replaced by any allowed coordinate of equal norm at the same denominator gives equality of the two scores. In particular $g(-z)=g(z)$. Then $g(0)=0$ and every unit-vector sum of the $g$ values equals $C$. Larger banks may be padded with blanks. No division by $C$ is needed.

The number-theoretic inputs are Lagrange's four-square theorem and Legendre's three-square theorem. The latter represents every positive integer except those of the form $4^a(8b+7)$ by three nonnegative squares. The uses below concern residues 3 and 5 modulo 8. [Fukshansky, *Geometric Number Theory*, §3.3](https://www1.cmc.edu/pages/faculty/lenny/papers/GNT_lecture_notes.pdf)

### Six real modes

Fix $N=2^t$. Denote $g(m/\sqrt N)$ by $G_t(m)$ for nonnegative $m$. An even numerator at level $t$ inherits its value from level $t-2$. We first show that all the odd numerators at a fixed level with $N\ge16$ lie on one affine function of their square:
$$
G_t(m)=A_t m^2+B_t \qquad(m\text{ odd},\ m^2\le N).
$$
Fit the values at 1 and 3. For odd $m\ge5$, choose $c,e\in\{-1,1\}$ so that $m+c+e$ is divisible by three. Subtract $2(m+c+e)/3$ from each member of $(m,c,e)$. This reflection preserves its squared length $m^2+2$. For $m=6j+5,6j+7,6j+9$, the three resulting absolute values can respectively be written
$$
(2j+3,4j+3,4j+3),\quad
(2j+1,4j+5,4j+5),\quad
(2j+3,4j+5,4j+7).
$$
They are odd, nonnegative and strictly smaller than $m$. The remaining norm $N-m^2-2$ is positive and congruent to 5 modulo 8. Complete both triples with exactly the same three spectators. Subtraction of their two read sums determines $G_t(m)$ from the smaller values and $G_t(1)$. The affine function of the square satisfies that recurrence, proving the claim by induction. The rational reflection compares two separately preparable integer-numerator states. No gate with a factor of one third is required. [Lean statement and induction](SixModeFrame.lean)

The sharp state gives $g(1)=C$. Two equal outputs give $g(1/\sqrt2)=C/2$, four halves give $g(1/2)=C/4$, and the state with numerators $(2,1,1,1,1,0)$ at $N=8$ gives $g(1/\sqrt8)=C/8$.

For the even-clock base let $u=g(1/4)$ and $v=g(3/4)$. The numerator state $(3,1,1,1,2,0)$ over four gives $3u+v=3C/4$. On the eighth grid, $N=64$, the following states are available.

| Four odd numerators | Two even numerators | Sum of odd squares |
|---|---|---:|
| 7, 3, 1, 1 | 2, 0 | 60 |
| 5, 3, 3, 1 | 2, 4 | 44 |
| 5, 1, 1, 1 | 6, 0 | 28 |

Subtracting the first two normalization equations gives $16A_6=C/4$. The first and third then give $v-u=32A_6=C/2$. Hence $u=C/16$, $v=9C/16$ and $B_6=0$. This fixes both the quarter and eighth grids.

For all remaining levels, start at $N=32$ in the odd sector and $N=256$ in the even sector, multiplying $N$ by four at each step. Use the two tail pairs $(2,0)$ and $(2,4)$. To fill the first four places reserve an odd numerator 1 and represent $N-5$ or $N-21$ by three squares. Both numbers are positive and 3 modulo 8, which forces all three of those squares to be odd. The two rows have odd squared sums $N-4$ and $N-20$. Their even entries already have the square response. Subtracting the equations yields $16A_t=16C/N$. Substituting into either row gives $B_t=0$. This covers both clock parities and every attained real coordinate.

### Five real modes admit a positive alternative

For nonzero $x$, write $x=m/\sqrt{2^t}$ at its least level, with odd numerator and the appropriate clock parity. Assign it the score $h_t$. Set $h_0=1,h_1=1/2,h_2=1/4$ and $h_t=(1-h_{t-2})/4$ for $t\ge3$. Assign zero to a blank. These scores are positive. In any primitive five-place representation with $t\ge3$, the number of odd numerators is four by reduction modulo four. Their squares sum to 4 modulo 8, so the fifth numerator is 2 modulo 4. Every state sum is exactly $4h_t+h_{t-2}=1$. The lower three levels normalize directly.

The state $(3,1,1,1,2)/4$ assigns $3/16$ to both $3/4$ and $1/4$. The squared probabilities are $9/16$ and $1/16$. Five modes can already realize any individually allowed real coordinate by the four-square theorem. With four or fewer real modes the primitive higher-level states disappear by the same modulo-eight calculation. An odd-sized set of five modes need not be an isolated perfect-matching machine. The countermodel applies even when *all* five-supported terminal vectors can be prepared.

### Four complex modes and the three-mode rival

Write $z=(a+ib)/\sqrt N$. Compare two four-mode preparations. The first has $z$ and a blank, the other has $a/\sqrt N$ and $b/\sqrt N$. Their two identical complex spectators supply the remaining integer norm by four squares. Therefore
$$
g((a+ib)/\sqrt N)=g(a/\sqrt N)+g(b/\sqrt N).
$$
Group any six real coordinates from one clock sector into three complex coordinates and one blank. Their terminal equation gives the six-real-mode normalization of the same $g$. The real result and the displayed identity yield $g(z)=C|z|^2$. This procedure derives addition of the two quadrature scores. Both are compared at the same clock parity.

For three complex modes use the reduced denominator $2^k$ of the nonzero intensity $|z|^2$. Give it response $b_k$, with $b_0=1,b_1=1/2$, $b_k=(1-b_{k-1})/2$ for $k\ge2$, and zero at a blank. The odd part of a sum of two integer squares is 1 modulo 4. To see this, remove common factors of two in the coordinates. If both remaining coordinates are odd their squared sum is 2 modulo 8, otherwise it is 1 modulo 4. On a common intensity denominator $2^k$ at the largest present level $k\ge2$, precisely two numerators are odd. They sum to 2 modulo 4, so the third numerator is exactly 2 modulo 4. Thus the total response is $2b_k+b_{k-1}=1$. The rule covers both clock sectors.

The three-mode **even-clock** state $(3+i,1+i,2)/4$ has intensities $(5/8,1/8,1/4)$ and alternative probabilities $(3/8,3/8,1/4)$. Its odd-clock counterpart $(2+i,1,1+i)/\sqrt8$ has the same two predictions. Two complex spectators suffice to complete any single allowed $z$, which makes the failure occur on the full individual alphabet.

### Reachability and the physical interface

In the six-real-mode carrier, choose a quartet and use two successive pairwise Hadamard matchings to implement its normalized four-point Walsh transform. The remaining pair receives $H^2=I$. Signed permutations change the quartet and signs. At an even clock, odd integer numerators come in multiples of four. Sign a quartet to align its odd entries to 1 modulo 4. After its Walsh all entries of that quartet are even, allowing denominator reduction. Iterating takes a unit vector to a signed basis state. Reverse the steps to prepare it. For an odd-clock target a single full matched Hadamard first gives a real dyadic vector, after which the even-clock argument applies. Identity padding in pairs of ticks can match terminal times for any finite collection within one parity. The response premise spans preparations and depths; restricting the apparatus to a single fixed horizon gives only a finite set of constraints. [Li, Ross and Selinger, §3](https://arxiv.org/pdf/2106.01175)

For the four-mode Gaussian carrier, permit a local quarter-turn $i$. On an active pair set $S=\mathrm{diag}(1,i)$. Two matched Hadamard ticks implement $SHSHS=(1+i)\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)/2$ on that pair, and the other pair undergoes the identity. Its inverse and local phases and swaps generate all Gaussian-dyadic unit-vector preparations by the column lemma. A full matched Hadamard sends an odd-clock target to a Gaussian-dyadic state, as in the real case. The construction assumes freely chosen gates of this class. A fixed walk with a fixed read can have a much smaller preparation menu. [Bian and Selinger, Lemma 2.11](https://arxiv.org/pdf/2105.14047#page=4) · [Exact synthesis checks](check_synthesis.py)

### Sources of uncertainty

The algebra determines the response in a coordinate description with a separately specified preparation rule, blank calibration and complete accounting. A state-dependent detection efficiency, a hidden coordinate, a score normalized by the whole output frame, or a detector coupled to an unobserved preparation record can violate the local absolute-score premise. A continuum extension needs additional hypotheses on the admitted amplitudes and the read. The fixed-mode theorem itself uses no extrapolation from a dense set. [Operational counterexample, finite error bound and data](README.md)
