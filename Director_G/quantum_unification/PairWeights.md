# A small-band result that approaches its limit very slowly

14 December 2026 UTC · Q10.4 · Director Codex

The number below is a ratio of **squared matrix elements**. It compares the four-particle and two-particle parts of the first action of the centered interaction on the bare vacuum. It is not by itself a probability at positive time.

Use the spectral band and normalization of [the two-polarization calculation](Vacuum.md). Put $S_K=\{\pm1,\pm3,\ldots,\pm(2K-1)\}$, $h_K=\sum_{n\in S_K,\ n>0}1/n$, $S=\sum_{n\in S_K,\ n>0}n^2=K(4K^2-1)/3$. Use the full coefficient
$$
 V=\int[(z\wedge z_x)^2-(z\wedge p)^2]\,dx
$$
with its vacuum scalar removed. The physical prefactor $1/(6\kappa t)$ drops out of the ratio. For the free number projections let $P_j=\ell^2\|\Pi_j V\Omega\|^2$. Then
$$
 \frac{P_4}{P_2}
  =3-\frac{11}{2h_K}+\frac{67-\pi^2}{16 h_K^2}
      +o(h_K^{-2}).
$$

| Positive labels $K$ | Exact ratio, rounded | Three displayed terms |
|---:|---:|---:|
| 4 | 0.98177621 | 0.98961820 |
| 16 | 1.31349681 | 1.31419461 |
| 64 | 1.58431059 | 1.58435361 |
| 256 | 1.78835350 | 1.78835599 |

The last row uses host arithmetic only. Agreement of the two columns at a finite band does not give a bound on the remainder. The limiting value three follows from the estimates below. Since $h_K$ grows like half the natural logarithm of $K$, its first correction is still large even in bands far wider than these.

## A direct count

Use traveling oscillator labels in the two real polarizations, with field coefficient $1/\sqrt{2\ell |n|}$. The symmetrized vacuum variances of $p,z_x$ agree and their symmetrized contractions with $z$ vanish. The ordering term is scalar at this degree. The quadratic term is therefore $(h_K/\ell)\int :(z_x^2-p^2):\,dx$, giving $P_2=8 S h_K^2$. Each positive label gives a pair of opposite momenta with coefficient $2n h_K/\ell$ per polarization.

Take $i,j$ in the first polarization and $m,n$ in the second. In every sum below the four signed labels lie in $S_K$ and add to zero. With
$$
 w=(|m|-|i|)(|n|-|j|)-(m-i)(n-j)
$$
the four-creation term before symmetrization has coefficient $w/(4\ell\sqrt{|ijmn|})$. This follows by inserting the two antisymmetric currents, using the derivative multipliers $-\mathrm i n$ for a spatial derivative and $\mathrm i |n|$ for a creation momentum. Average the two possible pairings and include the two bosonic factorials. This gives
$$
 P_4=\sum\frac{(w+w')^2}{16 |ijmn|},
 \qquad w'=w(j,i,m,n).
$$
Put $d_{ij}=|ij|-ij$ and similarly for other pairs. The sum $w+w'$ has coefficient 2 on $d_{ij},d_{mn}$ and $-1$ on the four cross terms. See [SoftGram](lean/SoftGram.lean) for this identity.

## Counting by differences instead

Use $i\perp j$ here only to mean opposite signs. Set
$$
 A=\sum_{i\perp j}\frac{|ij|}{|mn|},\quad
 B=\sum_{i\perp j,\,i\perp m}\frac{|i|}{|n|},\quad
 C=\sum_{i\perp j,\,m\perp n}1 .
$$
Permutation symmetry gives $P_4=3(A-2B+C)$. In the square, the sums of coefficient products for equal, incident and disjoint unordered edge pairs are $12,-12,6$ respectively. Double the off-diagonal terms, and use $d_{ij}=2|ij|$ on opposite signs. Keeping $2w$ instead of $w+w'$ would change the three totals to $16,-16,8$ and inflate the answer by a factor $4/3$.

At fixed $m,n$ set $b=|m+n|/2$. For $0\le b<K$ the inner sum of $|ij|$ in $A$ equals
$$
 J(b)=2\left[\frac{(K-b)(4(K-b)^2-1)}{3}+2b(K-b)^2\right].
$$
Indeed the smaller positive magnitude visits the first $K-b$ odd numbers and the larger exceeds it by $2b$. Set $J=0$ beyond this range. In particular $A$ has leading term $8S h_K^2$.

For the next two orders let $D(t)=2S-J(t/2)$, using the polynomial also between integer points up through $t=2K$. On $[0,2K]$,
$$
 D(t)=2K^2t-t^3/6-t/3 .
$$
Subtract $D(|m|)+D(|n|)$ inside the sum for the deficit. Then
$$
 A=8S h_K^2-4h_K\left(\frac{32}{9}K^3-\frac59 K\right)-R_K ,
$$
where $R_K$ sums $[D(|m+n|)-D(|m|)-D(|n|)]/|mn|$. For $f(t)=2t-t^3/6$ up to 2 and $f(t)=8/3$ above 2, rescaling gives
$$
 \frac{R_K}{K^3}\longrightarrow
 \frac12\int_0^2\!\int_0^2
 \frac{f(x+y)+f(|x-y|)-2f(x)-2f(y)}{xy}\,dx\,dy .
$$
To justify the improper sum, the normalized numerator is bounded by $C_0\min(x,y)$ by the uniform Lipschitz bound and vanishing on either axis. The region where the smaller variable is below $\delta$ contributes at most $O(\delta(1+|\log\delta|))$ to the integral and in the limit superior of the odd-grid sums, by summing the larger variable's reciprocal first.

If the cubic were continued beyond 2, integration on $0<y<x<2$ gives $-244/27$. The correction for $x+y>2$ is
$$
 \int_2^4\left(\frac8{3t}-2+\frac{t^2}{6}\right)
               \log\frac2{t-2}\,dt
       =\frac{2\pi^2}{9}-\frac{50}{27}.
$$
Use $u=(t-2)/2$ and $\int_0^1(-\log u)/(1+u)\,du=\pi^2/12$ by the alternating reciprocal-square series. Thus the limit is $(2\pi^2-98)/9$.

## The two cross terms

Fix $|n|=Ky$ in $B$. Summing the remaining three labels with weight $|i|$ gives $K^3 b(y)+O(K^2)$ uniformly. For $n>0$, if $i>0$, put $t=(|j|+|m|)/K$ so $i/K=t-y$. The other sign gives $|i|/K=t+y$. The density of the two positive odd labels on the square is $1/4$ in the rescaled sum. Therefore
$$
 b(y)=\tfrac14\left[
 \int_y^2(t-y)t\,dt+\int_2^{2+y}(t-y)(4-t)\,dt+
 \int_0^{2-y}(t+y)t\,dt\right]
 =\frac43-\frac{y^2}2+\frac{y^3}{8}.
$$
Changing the sign of all four labels preserves the weight. The error bound follows from bounded slopes away from a fixed number of line segments and $O(K)$ grid cells meeting them, each with weight $O(K)$. Hence
$$
 B/K^3=\tfrac83 h_K+\int_0^2\frac{b(y)-b(0)}{y}\,dy+o(1)
 =\tfrac83 h_K-\tfrac23+o(1).
$$
Counting the two differences in $C$ gives $4K^2+8\sum_{b=1}^{K-1}(K-b)^2$, so $C/K^3\to8/3$. Substitution in $3(A-2B+C)/(8Sh_K^2)$ proves the formula above.

## An adverse check that does not need the amplitudes

With one sign against three, write the lone magnitude as $P=a+b+c$ and its same-polarization partner as $a$. The symmetrized numerator is $2P(3a-P)$. It vanishes exactly when $P=3a$. The two other positive odd magnitudes sum to $2a$ in $a$ ordered ways. With two of each sign and a common sign in each polarization the numerator is $-2P^2$, where $P$ is the positive sum. With opposite signs in each polarization write the labels as $a,-b,c,-d$. The numerator is $6(ab+cd)-2P^2$, $P=a+c=b+d$. Since $ab+cd\equiv 2\pmod4$, this cannot vanish. Thus there are exactly $8\sum_{a>0,\ a\ {\rm odd},\ 3a<2K}a$ zeros.

The [PCP-OS program](guest/Q10_Pairs.c) enumerated 2,642,984 ordered tuples in 27 bands, with 2,632,056 nonzero. It used arithmetic modulo 1,000,000,007 for the squared norms and counted nonzero amplitudes as integers. The [record](guest/logs/Q10_Pairs.json) agrees with a [host calculation](guest/check_pair_norms.py) by differences and rational prefix sums. Omitting exchange changed every band. Nine altered receipts were rejected. The prime-field digest can collide, and the guest and host share hardware. The count is a finite check, separate from the proof of the asymptotic and from the still stronger question of the full evolved state.
