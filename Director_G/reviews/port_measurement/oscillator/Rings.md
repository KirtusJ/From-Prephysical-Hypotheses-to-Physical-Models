# What a Poisson clock can reproduce

**Adversarial review of the timed-port manuscript, § on Markov clocks.** Fix a binary readout and a continuous-time chain independent of the chosen delay. A first report can reset hidden states within its sign. The two-state assertion needs a marginal assumption. The ring minimum survives a stronger test than the grid search. Neither result is a lower bound of 48 for general chains.

## Two states

For rates $a$ from plus to minus and $b$ in reverse, the generator acts on the sign vector as $Gf=-(a+b)f+(b-a)\mathbf 1$. For initial mean sign $u$ and $a+b>0$,

$$C(t)=e^{-(a+b)t}+u\frac{b-a}{a+b}(1-e^{-(a+b)t}).$$

The zero generator gives one. Fair first signs or symmetric rates suffice for the pure exponential. With $a=3,b=1$, initial plus probability $3/4$ and $t=\log(10)/4$, the correlation is $-1/8$. The simulation averages both signs equally. If the comparison must reproduce the fair marginal, its two-state exclusion holds.

The four-state reset gives the stated $-7/8$ passive-history inequality value. A reset is invasive. The six-state Erlang fit already misses the second separation by about $0.00229$ in agreement probability. Its header claims a tolerance of 0.00016. The code actually checks 0.003. Keep the fixed-start and ideal free-gap targets separate. Specify whether the classical clock advances during a read. An exact first failure at tick three does not follow.

## A continuous-rate certificate

For even $K=2m$ use constant forward rate $\lambda$ on a cycle and signs $+^m-^m$. Put $x=\pi\lambda$. Repeatability allows any initial mixture supported on the reported sign. A negative start is the half-turn of a positive start, with sign reversed. Thus test all $0\le j<m$ and take convex combinations. With $\zeta_r=\exp(2\pi i r/K)$ the Poisson generating function gives

$$C_n(j,x)=\sum_{r\ {\rm odd},\,1\le r<K}\frac{4\,\zeta_r^j}{K(1-\zeta_r^{-1})}\exp(nx(\zeta_r-1)).$$

This is just the inverse discrete Fourier transform of the square wave after random forward jumps of mean $nx$. The real frequency $r=m$ is counted once when odd.

Both target pairs, the paper's rounded inequalities and the exact ideal cosines, require $C_3-C_2>1.58146$. Run [ring.py](ring.py) using python-flint 0.9.0. For every even $2\le K\le46$ it proves a strict upper bound of 1.58146 for that difference, uniformly over the rate and start. This linear separation even permits mixing the tested clocks. The code uses 100-bit Arb ball arithmetic, tests the sign orientation at zero, encloses the full complex Fourier sum on closed intervals, and bisects a dyadic interval only when the enclosure is inconclusive. The largest depth is 21. Dyadic centers and radii here are exact in binary64. The [receipt](ring.json) records counts and enclosures. For $x\ge K^2/2$, use $1-\cos(2\pi/K)\ge 8/K^2$ and Fourier coefficient modulus at most one. The difference is bounded above by $2K e^{-8}<1$.

At $K=48,j=0,x=18.912$, the enclosed pair is $(-0.8628327262,0.7278431260)$. Hence **48 is minimal in this family**. This meets inequalities only. It does not match an entire history. The original 35-point sweep on $[0.28K,0.42K]$ has a passing witness at $x=18.974117647\ldots$, displayed to two decimals. It cannot exclude intervening rates alone. The proof above uses no spectral damping assumption for a sum of modes.

[Arb implementation and interval semantics](https://flintlib.org/doc/arb.html) · [Background on dimension inference from dynamics](https://arxiv.org/abs/0901.2542)
