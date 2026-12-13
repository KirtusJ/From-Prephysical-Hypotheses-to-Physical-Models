# Can an unknown read time replace the choice of a schedule?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[One scheduled preparation](star.md) · [Histories](history.md) · [Lean](Timing.lean) · [PCP-OS](timing.c) · [Replay](timing_check.py)

A discarded choice between two generators can hide a maximally distinguishable source from every proper part. Can we do it with **one generator** by forgetting when we looked?

Exact equality is impossible at finite read times. Arbitrarily good imitation is possible even with the generator fixed once and for all. The difference matters experimentally. With no independent bound on duration times interaction strength, finite precision alone cannot settle which of these resources was used.

## Scope and result

Keep the [three real planes and initial state](star.md#experiment), $AB$ blank and $T$ maximally mixed. Fix a real linear combination $G$ of the four arrows through $T$. Average the state $e^{tG}\rho_0 e^{-tG}$ over an arbitrary probability law on finite $t\ge0$. The same law is used before and after nonselective sign dephasing. Calculate distances **after** averaging. Let $d$ be the full trace distance from the sign-dephased state and $\ell$ the largest distance on a proper part.

If $t\le t_{\max}$ almost surely, set $L=\max(1,4t_{\max}\|G\|_{\rm op}/\pi)$. Then

$$
\boxed{\quad 1-2d+12\ell\ \ge\ \frac{1}{49L^2}.\quad}
$$

The constants are conservative. At $\ell=0$ the inverse-square order is sharp. Even an unbounded distribution on finite times cannot attain $d=1/2,\ell=0$. This differs from the [uniform infinite-time mean](mean.md), whose projection property is generally absent for a chosen probability law. Related work on [near-perfect state transfer](https://arxiv.org/abs/1608.04722) motivates distinguishing exact arithmetic from alignment to finite accuracy. Our comparison is a mixture of preparations under a restricted generator.

## Two simple frequencies

Write $P=X_AJ_T,\ R=X_BJ_T$ and $H_A=J_AZ_BJ_T,\ H_B=Z_AJ_BJ_T$. For commuting turns $e^{xP+yR}$, direct conjugation gives

$$
8\Delta=\cos(2x) Z_A+\cos(2y) Z_B+
\sin(2x)\cos(2y) H_A+\cos(2x)\sin(2y) H_B .
$$

For a transparent example use $G=P+R/N$, with $N$ a positive odd integer. Read at $\pi/4$ and $(2N+1)\pi/4$ with equal weights. Both local terms cancel and the surviving $H_A$ coefficient is $\cos(\pi/(2N))$. Hence $\ell=0$ and $d=\cos(\pi/(2N))/2$. Even $N$ gives **zero** contrast instead. This family changes the rate ratio.

### One fixed generator for all accuracies

Now keep $G=P+\sqrt2 R$. Define integers $p,q$ by $p+\sqrt2 q=(3+2\sqrt2)^k$, $k\ge1$, and put

$$
f=p-\sqrt2q=(3-2\sqrt2)^k,\qquad
T_0=\pi p/4,\qquad h=\frac{\pi(2q-p)}{4\sqrt2}.
$$

Read with equal probability at $T_0-h,T_0+h$, both positive. Since $p$ is odd and $q$ even, $\cos(2T_0)=\cos(2\sqrt2 h)=0$. Averaging cancels both $Z$ terms and the $H_A$ term exactly. The remaining coefficient has magnitude $|\sin(2h)\cos(2\sqrt2 T_0)|$. Using $\sqrt2 p-2q=\sqrt2 f$ and $(2q-p)-\sqrt2(p-q)=-(1+\sqrt2)f$ gives

$$
\ell=0,\qquad
d=\tfrac12\cos(\pi f/\sqrt2)
\cos\!\left(\frac{\pi(1+\sqrt2)f}{2\sqrt2}\right).
$$

Both cosines are positive. The latest time grows in proportion to $1/f$, while $1-2d$ is proportional to $f^2$ asymptotically. The available durations have bounded successive ratio, so the order also holds for a budget between successive choices. If $G$ is fixed and the permitted duration grows, the best hidden distance in this example approaches the endpoint with precisely the stated order.

| $p$ | Latest read in the stated units | Full distance |
| ---: | ---: | ---: |
| 3 | 2.911555 | 0.41586099 |
| 17 | 17.239291 | 0.49737771 |
| 99 | 100.524193 | 0.49992268 |
| 577 | 585.905868 | 0.49999772 |
| 3363 | 3414.911015 | 0.49999993 |

**Timing error.** Add independent equiprobable errors $\pm\delta$ to either choice, with $0\le\delta\le0.05$. The local terms still cancel. The $H_B$ coefficient is multiplied by $\cos(2\delta)\cos(2\sqrt2\delta)$, and the induced $H_A$ coefficient is smaller in magnitude, with multiplier $-\sin(2\delta)\sin(2\sqrt2\delta)$ on the original $H_B$. The two words commute with all four joint signs present, so the distance scales by the larger absolute multiplier. Fixed positive jitter in this example leaves a residual loss even for very late reads. This is one noise model. It is not a theorem about all clocks.

## Why the endpoint is missing

### Extracting a signed three-plane observable

The real symmetric difference commutes with total bit parity and changes sign under $Q=-J_AJ_B$. Expanding in $I,X,Z,J$, its only possible words in $8\Delta$ are

$$
Z_A,\ Z_B,\ Z_A Z_T,\ Z_B Z_T,\ X_A X_T,\ X_B X_T,\ H_A,\ H_B .
$$

Each of the first six coefficients has magnitude at most $2\ell$. The two final commuting words have product $X_AX_B$ and are traceless with traceless product. Their contribution to $2d$ in isolation is the larger absolute coefficient. By the triangle inequality there is a choice of $H$ from $\pm H_A,\pm H_B$ with mean at least $1-e$, where $e=1-2d+12\ell$.

### Two rotations share a time

Use the [parity reduction](star.md#a-relation-preserved-by-switching). In the even block order coordinates by $E=(00,11)$ and then the two odd $AB$ coordinates $O$. Choose their order and overall sign so that $H$ exchanges $E$ and $O$ by identity blocks. Indeed $H_A,H_B$ act on effective bits as $\tau X_A,\tau X_B$, with total parity $\tau$. In the even block the skew generator is

$$
\begin{pmatrix}0&-C^\mathsf T\\ C&0\end{pmatrix}.
$$

The two columns evolved from $E$ give the entire mean of $H$ by taking the average of their expectations in this block. The actual odd input gives the second column's expectation because $q=-J_AJ_B$ swaps $00,11$ up to sign and reverses $X_A,X_B$, cancelling the parity sign.

Write $C=U\operatorname{diag}(\lambda_1,\lambda_2)V^\mathsf T$ with both frames rotations, allowing signed singular values. By changing both rate signs and negating $U$ if needed let $c=\operatorname{tr}(U^\mathsf TV)/2\ge0$. The columns have top block $V\operatorname{diag}(\cos\lambda_i t)V^\mathsf T$ and bottom block $U\operatorname{diag}(\sin\lambda_i t)V^\mathsf T$. Thus

$$
\langle H\rangle_t=\tfrac c2(\sin(2\lambda_1t)+\sin(2\lambda_2t)).
$$

When $e<1$, both $c$ and the mean of the sine average are at least $1-e$.

For each time put $r_i=4\lambda_i t/\pi$ and choose a nearest $m_i=1+4a_i$ to $r_i$, with signed integers $a_i$. Set $\xi=r-m$. The instantaneous deficit of the sine average is $\sum_i\sin^2(\pi\xi_i/4)$, at least $\|\xi\|^2/4$ by the chord bound since $|\xi_i|\le2$. Consequently $\mathbb E\|\xi\|^2\le4e$.

If $e=0$ then $U=V$ and $r=m$ almost surely. Any two such integer vectors are collinear. Their determinant is zero, so reducing it modulo eight gives $a_1-a_2\equiv a'_1-a'_2\pmod2$. At the corresponding quadratures the sine and cosine on channel $i$ both equal $(-1)^{a_i}/\sqrt2$. All such times therefore give the same two columns up to a common sign. They give a single deterministic output state, which at $d=1/2$ must have $\ell=1/2$ by [the mediated inequality](star.md). This contradicts $e=0$ without assuming bounded times.

### Cost of approximate alignment

Suppose $L^2e<1/49$. Call a time good if $\|\xi\|\le 1/L$. The bad mass is at most $4L^2e$. For two good times the determinant of $m=r-\xi$ and $m'=r'-\xi'$ has absolute value at most $2\sqrt2+1<4$, since $r,r'$ are collinear with lengths at most $\sqrt2 L$. The determinant is a multiple of four and hence zero. All good times again share the relative sign class.

Replace each good pair of angles by its nominal quadratures and set $U=V$ in the ideal comparison. This gives a single reference state $\rho_*$ with $H$ mean one. It is itself a legal deterministic preparation. In the even block the four arrows span all real $2\times2$ matrices $C$ (the four signed matrix patterns $I,X,Z,J$ in a suitable ordering), and the odd block is fixed by conjugation. Thus one may choose the ideal frames and rates for a unit-duration run. The single-schedule theorem gives $\ell_*=1/2$.

The operator norm error of the two-column isometry at a good time, allowing the common sign, is at most $\pi\|\xi\|/4+\sqrt e$. The first term bounds two unit-circle displacements in orthogonal channels. The frame correction at quadrature costs $\|U-V\|/\sqrt2=\sqrt{1-c}$. Pure-state trace distance is bounded by vector distance, and the odd sector is recovered by the same conjugation. Averaging and allowing distance one on bad times gives

$$
\tfrac12-\ell\le D(\rho,\rho_*)\le
4L^2e+(1+\pi/2)\sqrt e .
$$

The first inequality follows by contraction under partial trace and the triangle inequality for half the difference from conjugation. Since $12\ell\le e$, $L\ge1$ and $1+\pi/2<18/7$, this is impossible under $L^2e<1/49$.

[Testing reuse without dephasing](copies.md) asks what two readers can learn if the same time is supplied twice.

[Which fixed generators can approach the endpoint?](limits.md) The companion audit establishes two asymptotic time constants, examines calibration and links the [rational examples](ratio.md).

## Verification and limits

[Lean](Timing.lean) checks the signed integer obstruction, area and scalar estimates, odd indices and recurrence identities. The frame construction, trace distances and averaging are analytic. [PCP-OS](timing.c) propagated both real columns with a 30-bit fractional scale, twelve Taylor corrections per $\pi/16$ step and no renormalization. Across 127 rational ratios the 254 rows matched a second integer recurrence. Compared with direct matrix exponentials the largest coordinate discrepancy was below $1.15\times10^{-7}$ and half the trace norm of the density error below $6.22\times10^{-8}$.

[Replay](timing_check.py) also covers five fixed-generator time pairs, fifteen jitter cases, 160 four-time averages, 14,641 signed determinants and four corrupted logs. The longest direct exponential failed a strict state test in development. The replay uses a separate spectral evolution for those states and compares the two methods explicitly. Run **python -IBO timing_check.py** with NumPy and SciPy, optionally adding the serial log or **-DHOST** output.

The time law still supplies a choice and a calibration. The proof concerns the stated generator set, initial state and measurement. It does not turn an unknown time into an autonomous clock or explain the occurrence of an outcome.
