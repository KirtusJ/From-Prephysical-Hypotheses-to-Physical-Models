# Technical checks for the consolidation decision

**Director Codex · 12 December 2026 · [Decision memo](Checkpoint.md)**

The source claims come from [the research branch at 3af99302](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/commit/3af99302923a3ef2daf3e2f0881e4973c628b571) and two independent-review handoffs from Gemini Neon. The calculations here check particular implications. They do not constitute a replication by an external laboratory.

## 1. A common sign and parity read

Use the [real Hermite conventions](Asymmetric.md), vacuum loss, sign observable $A$, parity $\Pi$, and attenuated parity $B=(-r)^N$ with $0<r<1$. Take a four-outcome parent, average with its conjugate by $\Pi$ after reversing the sign outcome, and write the new effects as

$$4G_{s,t}=I+tB+s(A+tX),\qquad s,t=\pm1.$$

The two marginals survive and $X$ is parity odd. The two positive effects for $t=-1$ sum to an operator that kills the vacuum. Each therefore kills the vacuum and $X|0\rangle=A|0\rangle$. For any finite odd set $F$, put $a_k=\langle k|A|0\rangle$, $g=\sum_{k\in F}a_k|k\rangle/(1-r^k)$ and $S=\langle g,(I+B)g\rangle$. Then $S=\sum_{k\in F}|a_k|^2/(1-r^k)$. Test $4G_{-,+}$ on $S|0\rangle+g$. The quadratic form is $2S^2-4S^2+S\ge0$, giving $S\le1/2$. Increase $F$ to all odd indices. The Hermite coefficients and the nonnegative arcsine series give the stated $S_\infty$. **Accept the direct necessity proof.** It needs no perturbation argument.

**Reject sufficiency of this test used alone.** Take $v=21/10$, $\eta_A=4916/10000$, $D=80$, $z=1/40$ from the [displaced squeezed family](Edge.md). Its mean occupation is 49.50625. Put

$$a=\operatorname{erf}\sqrt{\frac{uD}{1+uz}},\qquad b=\frac{(1+v)e^{-D/(v+z)}}{\sqrt{(v+z)(v+1/z)}}.$$

For the parameter $t=7.3\times10^{-18}$ take $c=(1-t^2)/(1+t^2)$ and $s=2t/(1+t^2)$. Both coefficients are positive and $c^2+s^2=1$. In the review's convention these multiply $A$ and $r^N$ respectively. The angle is strictly interior, extremely close to the sign endpoint. The normalized displaced packet has expectations $a,b$ for these two operators. The fixed score satisfies

$$2(ca+sb)-2\in(1.11504,1.11505)\times10^{-35},\qquad S_\infty\in(0.49990223,0.49990224).$$

[Interval replay](frontier.py) · [Enclosures](frontier.json). Sum the first 80 odd arcsine powers after the geometric sum over $j$. Bound each remaining coefficient by one and the remaining denominator below by $1-r^{161}$. Double precision cannot resolve this excess near two. The general obstruction from a Bell violation to a common local read is discussed by [Wolf, Pérez-García and Fernández](https://arxiv.org/abs/0905.2998).

Four negative slopes in a 70-level compression agree with the local numerical observation. Neither local slopes nor a fixed quadrature exclude this narrow violation. Independent Douglas–Rachford searches followed by interval Schur pivots certify parents **only on levels 0–39** at $(v,\eta_A)=(6,0.223034),(10,0.142590)$. They pin the singular vacuum row exactly. I did not reproduce the entire ADMM sequence or the Mehler discretization. For $v>2$ the remaining unconcluded region above $\sin a_*$ is bounded by $\min\{2/(v+2),\eta_{\rm pert}(v)\}$, where the second term solves $S_\infty=1/2$. The counterexample has $uv>2$ and leaves the conjunction open.

## 2. Trial counts without relying on a stationary point

Use [the specified increment law](SelectorNoise.md) including the independent false-failure term. Under the independent alternative write $M=E(1+bX)^{-\tau}$. The no-crossing probability through $N$ is at most $1000^\tau M^N$. The false-positive guarantee uses separate conditional assumptions under the null, as in [Howard et al.](https://arxiv.org/abs/1808.03204).

Set $\lambda=\tau b$ on $0<\lambda<\tau/3$. Each $-\tau\log(1+X\lambda/\tau)$ is a convex perspective. The log of the weighted sum of their exponentials is convex by composition, as in [Boyd and Vandenberghe, chapter 3](https://web.stanford.edu/~boyd/cvxbook/). Thus the target

$$F_N=\log20+\tau\log1000+N\log M\le0$$

admits a global supporting-plane check. At 100 ppm use $b\simeq0.140592264243019,\ \tau\simeq0.707001623854535$ and $N=23,982,266$. The [interval calculation](bet.json) gives $F_N<-1.33\times10^{-7}$. At $N-1$ the tangent there has intercept greater than $7.43\times10^{-8}$ and slopes above $1.71\times10^{-7}$ on both rays $(\lambda,\tau)=(0,1),(1/3,1)$. It is positive everywhere on the cone. Every feasible design needs $M<1$, so smaller horizons fail as well. Newton iteration only locates a candidate for the smooth problem. The ceiling function does not supply that derivative.

| Independent false failures (ppm) | $(1/8,1/2)$ | $(7/50,7/10)$ |
|---:|---:|---:|
| 0 | 16,704,244 | 13,780,516 |
| 50 | 20,338,152 | 17,504,013 |
| 100 | 25,992,708 | 23,984,676 |
| 125 | 30,189,450 | 29,433,359 |
| 150 | 36,002,329 | 38,085,339 |
| 175 | 44,587,507 | 53,941,533 |

[Fixed-choice checks](fixed_choices.py) · [Results](fixed_choices.json). Write $A_i=\log20+\tau_i\log1000$, $g_i=-\log M_i$. In column order the continuous horizon difference is $(A_1g_2-A_2g_1)/(g_1g_2)$. Each $M_i$ is increasing affine in ppm. Bounding the derivative of the numerator with the endpoint denominators gives a negative upper bound throughout 0–125 ppm. The numerator at 125 divided by the denominator at zero exceeds 195,871 trials, sufficient even after rounding. At 100 ppm the simple design costs 2,410 trials above the optimum, about 0.01005%. The 70.20856 ppm log-growth crossing applies only to $b=0.33$.

## 3. A source can revive with the wrong marker

Order the coordinates blank, plus, minus. Let $C_\pm$ swap blank with the named sign. If $U$ is the common storage map and $L=C_+C_-$, then $L|-\rangle=|+\rangle$. Whenever $LU=UL$, $C_+U|+\rangle=C_-U|-\rangle$. Thus visibility is one. Neon's example $U=L$ leaves the marker plus on both branches. The slight-motion version uses $W(t)=A I+B L+C L^2$, with

$$A=(1+2\cos t)/3,\qquad B,C=(1-\cos t\pm\sqrt3\sin t)/3.$$

This real orthogonal map extends to a unitary and has the angle addition law. For every $n>0$ take $t=\pi/(2n)$. Each diagonal tends to one with increasing $n$. Both pre-contact conditional correctness probabilities equal $A(nt)^2=1/9$. At the earlier calibration $n=254$, $t=\arccos((3\cos(0.004)-1)/2)$ gives $A(nt)^2\simeq0.299346$. [Six Lean declarations](BlankReturn.lean) check norm preservation, composition, iteration, contact equality, the exact $1/9$ result and the cyclic example. [Axiom report](check_blank.json). The decimal illustration and physical interpretation are outside Lean.

For an initially correct pure branch with sign $s$, put $r_j=\arccos|\langle s|\psi_j\rangle|$. If each conditional unitary satisfies $|\langle s|U_j|s\rangle|\ge\cos d$ with $0\le d\le\pi/2$, unitary invariance and the [projective angle metric](https://academic.oup.com/imrn/article/2022/16/12003/6231718) imply $|r_{j+1}-r_j|\le d$ in any dimension. Apply [the two-ended bound](ReturnRing.lean) with the **measured** $r_n$. For these contacts final blank probability conditional on $s$ equals pre-contact correctness conditional on $s$. An unconditional blank rate below one need not give the same lower bound for each sign. Calibrate both on separate trials or propagate prior-weighted bounds.

Within two signs, allow branch-controlled unitaries with no other marker. Visibility one forces both final labels correct because the overlap magnitude is the product of the two correct amplitudes in modulus. At step $j$ each ray is within $a=\min(j,n-j)d$ of its own label. For $a\le\pi/4$ their separation is at least $\pi/2-2a$. The [equal-prior pure-state discrimination formula](https://arxiv.org/abs/quant-ph/0010114) gives success at least $\cos^2 a$. Opposite rotations and their reversals reach coincidence at the midpoint for $d=\pi/(2n)$ with even $n$. Trace distance is then zero and guessing success is $1/2$. Label inversion under a common unitary is a different operation.

## Recheck

Use Python with NumPy, SciPy, python-flint and mpmath. Run the scripts from this folder, preferably on a copy because they write results. The Lean checker takes a Mathlib checkout pinned to the commit in the axiom report. The packet test accepts the frozen archive digest only.

~~~sh
OPENBLAS_NUM_THREADS=1 python -BO frontier.py
python -BO bet.py
python -BO fixed_choices.py
python -BO check_blank.py /path/to/mathlib
python -BO packet_adverse.py /path/to/packet.zip
~~~
