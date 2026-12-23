# A quantitative limit on seeing five reversals

The count in [the classification](Classification.md) changes discontinuously. The observable signal can already be small on the side that still permits five reversals. Here is one way to quantify this without presuming a detector.

## Claim and quantifiers

Fix a time unit and a rate $a>0$. Consider three distinct real decay rates $a<b<c$. Put

$$h=a+b-c,\qquad w=2b-a-c=b-2a+h.$$

For two admissible preparations and six increasing finite times $0<t_0<\cdots<t_5$ giving strictly alternating distance orders, define the margin as the smallest $|D_+(t_j)-D_-(t_j)|$. Let $V(a,b,c)$ be its supremum over such times, all initial states, and all qubit GKSL generators with the specified rates and unique stationary state. Set $V=0$ if no such sequence exists. No fixed basis alignment is assumed.

**Local result.** For each fixed $b_0>a$ there are constants $0<C_1<C_2<\infty$ and a neighborhood of $(b,h)=(b_0,0)$ such that for admissible rates in it,

$$
 C_1\sqrt{h}\,|w|\ \le\ V(a,b,c)\ \le\ C_2\sqrt{h}\,|w|.
$$

The constants depend on the rate scale. For fixed $b\ne 2a$ this gives order $\sqrt h$. At fixed $b=2a$ it gives $h^{3/2}$. The exact interior coincidence is at $b=2a-h$, not at $b=2a$. Along $b=2a-h\pm h^2$ the order is $h^{5/2}$. The factors describe a local asymptotic law. They are not a universal numerical prediction for a laboratory.

### Upper bound uniform in the states and times

Use normalized real eigenvectors with Gram matrix $G=(g_{ij})$. Write $S$ for the eigenvector matrix. Positivity of $B$ from the classification implies, by two-by-two principal minors,

$$
|g_{13}|\le \frac{\sqrt{(b+c-a)h}}{b},\qquad
|g_{23}|\le \frac{\sqrt{(a+c-b)h}}{a},\qquad
|g_{12}|\le \sqrt{1-(b-a)^2/c^2}.
$$

Thus the first two overlaps vanish at least as fast as $\sqrt h$, while the third is uniformly below 1 in magnitude since $b_0>a$. Consequently $G\succeq \lambda I$ for a uniform $\lambda>0$ after shrinking the neighborhood. For example, subtract the absolute off-diagonal row sums from 1.

Write $x,y$ for initial displacement coordinates in that basis. Put $R_x(t)=|S\operatorname{diag}(e^{-at},e^{-bt},e^{-ct})x|$, likewise $R_y$, and $F=R_x^2-R_y^2$. Replace only the $13$ exponential in $F$ by $e^{-2bt}$ with its original coefficient. The resulting function $F_0$ contains at most five real exponentials, so it cannot have six strictly alternating signs. At one sample its sign disagrees with $F$ or it vanishes there. At that time $|F|\le|F-F_0|$.

For **all** $t\ge0$, the magnitude of the removed difference is

$$
2|g_{13}|\ |x_1 x_3-y_1 y_3|\ e^{-at}
    \left|e^{-ct}-e^{-(2b-a)t}\right|.
$$

Set $m=\min(c,2b-a)>0$. The last factor is bounded by $|w|t e^{-mt}\le |w|/(em)$. Each initial displacement has length at most 2, so $|x_3|,|y_3|\le2/\sqrt\lambda$ and $|x_1|e^{-at}\le R_x/\sqrt\lambda$, with the analogous bound for $y$. Therefore at the identified sample

$$
|D_+-D_-|=\frac{|F|}{2(R_x+R_y)}
 \le \frac{2|g_{13}|\,|w|}{em\lambda}.
$$

A strict sample has nonzero denominator. This cancellation is needed even if a maximizing sequence takes its last sample arbitrarily late. The estimate also explains why squaring distances and then taking an unqualified square root would give a weaker bound.

### Matching lower bound

Take $h>0$ and $w\ne0$. Fix six increasing positive times once and for all. Write $E(r)=e^{-rt}$. Interpolate $+1,-1,+1,-1,+1,-1$ on them in the basis

$$
 E(2a),\ E(a+b),\ E(2b),\
 \frac{E(a+c)-E(2b)}{w},\ E(b+c),\ E(2c).
$$

At $w=0$ the fourth element extends continuously to $tE(2b)$. The limit basis has the real exponential-polynomial zero property, so the evaluation matrix is invertible there as well. All coefficients in this basis stay bounded locally by continuity. Re-expand using the original six exponentials and call the coefficients $d_{ij}$, one per unordered pair. At the limiting point the coefficient on $E(2a)$ cannot vanish. Removing that function would permit at most four reversals. Thus $d_{11}$ stays bounded away from zero. At a limiting coincidence the divided-difference coefficient is likewise nonzero, by dropping that function. In that neighborhood $|d_{22}|$ and $|d_{13}|$ are of order $1/|w|$. The other four coefficients stay bounded.

With positive constants $k,L$ define

$$
 p=\frac{L}{\sqrt h |w|},\qquad
 u=(d_{11},d_{22}/k,p)^T,\quad v=(1,k,d_{33}/p)^T.
$$

Set $G_{ii}=1$, $G_{ij}=d_{ij}/(u_iv_j+u_jv_i)$ for $i<j$. Make the following local choices before taking $h$ small.

* If $b_0=2a$, take $k=1$. The growing $d_{22}$ dominates $d_{11}$ in the $12$ denominator. Then $g_{12}=O(|w|)$.
* Otherwise take a neighborhood separated from $w=0$. Choose a sufficiently large fixed $k$ there so $d_{11}k$ dominates $d_{22}/k$ and $|g_{12}|$ is as small as needed.

The distinction avoids a possible cancellation in $d_{11}k+d_{22}/k$. In both cases the $13$ and $23$ denominators are asymptotic to $p$ and $kp$, uniformly since $1/(|w|p^2)=h|w|/L^2$. Hence $g_{13}=O(\sqrt h/L)$ and $g_{23}=O(\sqrt h|w|/L)$. This makes $G$ positive definite. The leading two-dimensional block of $B$ is uniformly positive definite by the small choice of $|g_{12}|$. Its final diagonal is $h$ and its two couplings to the last coordinate are $O(\sqrt h/L)$. Choose $L$ large and fixed so their Schur-complement cost is at most $h/2$. This proves complete positivity without moving the rates.

Choose physical Bloch vectors $\epsilon S(u/p\pm v)$ about $I/2$. Both $u/p$ and $v$ are uniformly bounded, as is $S$, so one fixed $\epsilon>0$ suffices. By polarization, $F(t_j)=4\epsilon^2(-1)^j/p$. Since each radius is at most 1, each absolute trace gap is at least $\epsilon^2/p$. This proves the matching order. The equality cases $h=0$ or $w=0$ already have $V=0$ by the upper argument.

## Finite checks and measurement limits

[The ball-arithmetic replay](checks/margins.py) uses $a=1$, times $(1,4,8,16,24,40)/16$, $L=2^{18}$, and $h=2^{-n}$ for $n=12,20,40,80$. It checks leading minors of $G$ and $B$, state radii, direct propagated distances and sign changes for every row. It uses $k=64$ in the first row and 1 in all others.

| Path | $b$ | $w$ | Constructed margin divided by $\sqrt h \lvert w\rvert$ at $n=80$, approximately |
|---|---|---|---:|
| off | $3/2$ | $-1/2+h$ | $2.562\,10^{-10}$ |
| fixed | $2$ | $h$ | $6.223\,10^{-7}$ |
| other | $2-2h$ | $-h$ | $6.223\,10^{-7}$ |
| plus | $2-h+h^2$ | $h^2$ | $6.223\,10^{-7}$ |
| minus | $2-h-h^2$ | $-h^2$ | $6.223\,10^{-7}$ |

These ratios belong to specific conservative constructions. A small lower-bound constant says little about the best achievable constant. The asymptotic statement follows from the proof above.

An additive uncertainty of at most $\eta$ on each distance can change a signed gap by up to $2\eta$. If the margin exceeds $2\eta$, all six orders survive. Losing that guarantee does not imply experimental impossibility. Identifying a sample complexity requires an observation protocol, a noise law and a specified estimator. Neither the adversarial error convention nor the existence proof supplies those.
