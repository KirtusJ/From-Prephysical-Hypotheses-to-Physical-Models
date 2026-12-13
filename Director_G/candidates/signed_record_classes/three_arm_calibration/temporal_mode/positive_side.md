# Why the combined-energy error has a direction

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Review and fixed-cutoff result](review.md) · [Original normalized proof](README.md)

Keep both isolated arm energies one and write the energy of their sum as $C=1+\delta$. For **negative** $\delta$ down to $-1$, a single real label attains the elementary bound $R\le3/2+|\delta|/2$. Its two scalar waveforms have overlap $(\delta-1)/2$ and the analyzing mode is their normalized difference. Here $R$ denotes the sum of the two projected energies.

For **positive** $0<\delta<1$ put $r=(1-\delta)/2$. A uniform improvement over the same bound holds for any switching pattern:

$$
 R \le 2-r-\frac{r\delta}{(2+\sqrt{\delta})^2}.
$$

At $C=1.5$ this gives $R\le1.73295$ with outward rounding, compared with 1.75 from the original chord. This proves strict slack on the entire open positive side. The best possible value there remains open. The sharp symmetric window in the [review](review.md) uses the other side.

## Two incompatible demands on the same mode

Write $E$ for the set of times where the labels coincide. Zero entries may be assigned any single label. Use the [independent signs](README.md) to collapse both arms to scalar waveforms $a,b$ of norm one. Write $g=\langle a,b\rangle$,
$u=(a+b)/\sqrt2$, $v=(a-b)/\sqrt2$. Then $u\perp v$ and

$$
 X=\|u\|^2=1+g,\quad Y=\|v\|^2=1-g,\quad -1\le g\le\delta,\quad \mathbb E g=-r .
$$

Define $\beta=X/(1+\delta)$ and $\alpha=1-\beta$. Both are nonnegative and have mean $1/2$. Let $P,N$ be the squared overlaps of the **same** unit mode $h$ with normalized $u,v$, respectively. Use zero for an absent vector. Orthogonality gives $P+N\le1$. The collapsed sum is $XP+YN$ and its expectation is $R$.

The chord across the two possible extreme overlaps has value $2\alpha+(1+\delta)\beta$. Its excess over the collapsed score is at least

$$
 2\alpha(1-N)+2\delta\beta(1-P).
$$

Indeed $X=(1+\delta)\beta$ and $Y=2\alpha+(1-\delta)\beta$, and the discarded term is $(1-\delta)\beta(1-P-N)$. Call the mean excess $G=2-r-R$.

The coincidence set matters because its sum energy $w=\|u|_E\|^2$ is independent of all random signs. Its difference energy is $\|v|_E\|^2=w+2r$, since the uncollapsed inner product is $-r$ and comes entirely from $E$. The pointwise sign inequality has the exact slack

$$
 \delta-g = 2w+\int_{E^c}(a-b)^2\,dt .
$$

Thus $2w\le1+\delta$. Further, the excess is at least $\min(2\alpha,2\delta\beta)$ because $P+N\le1$. Both terms in that minimum are at least $4\delta\beta w/(1+\delta)$, using $2\alpha\ge4w/(1+\delta)$ for the first. Averaging gives

$$
 G\ge 2\delta w/(1+\delta).
$$

Set $H=\|h|_E\|^2$. The normalized difference must have norm at least $\sqrt r$ on $E$, since $Y\le2$. Resolve that difference along $h$ and its orthogonal complement. The triangle inequality gives $\sqrt r\le\sqrt H+\sqrt{1-N}$. Averaging with the probability weights $2\alpha$ and applying Cauchy gives $\sqrt r\le\sqrt H+\sqrt G$.

For the sum, resolve $h$ along normalized $u$ and its orthogonal complement instead. This gives $\sqrt H\le\sqrt{w/X}+\sqrt{1-P}$ where $X>0$. Average this time with weights $2\beta$, which vanish when $X=0$. The mean of $w/X$ under those weights is at most $2w/(1+\delta)$. Consequently

$$
 \sqrt H\le \sqrt{2w/(1+\delta)}+\sqrt{G/\delta}
 \le 2\sqrt{G/\delta}.
$$

Combining the two requirements yields the claimed improvement. This argument uses a common temporal mode fixed across both arms and every mathematical choice of signs. The proof here is analytic. [Window.lean](Window.lean) covers the preceding raw-window result.

The [numerical challenge](strict_check.py) tests every temporal direction for each retained array via its largest eigenvalue. Running `python -IBO strict_check.py` with NumPy gave 9,024 eligible pairs, 6,917 with a label change, and no violation. The smallest sampled ratio of actual to guaranteed slack was about 3.88. This search supplies no claim that the improved bound is optimal.
