# An optimal distribution of delays for a specified gap

**S10 · 17 December 2026 UTC.** The timing assumption in the [preparation bound](Prepared.md) concerns an ensemble of repetitions, not an inference from one event. This note solves the associated approximation problem with the incoming energy bounded below and no upper cut. We give the mathematical argument independently of any claim to priority.

## Criterion

Fix $T,g>0$. A probability law for $W$ is supported in $[0,T]$. Put
$$
 M(W)=\sup_{x\ge g} |\mathbb E e^{2ixW}|.
$$
Then
$$
 \min_W M(W)=\frac{1}{\cosh(Tg)} .
$$
There is a unique minimizing law. It includes two point masses, each $1/(2\cosh(Tg))$, at the ends. The criterion asks for uniform damping of every coherence across a gap of at least $2g$. It is stronger than an integrated criterion for a given spectrum. In particular, this is no lower bound on the time needed to identify the two particle lists.

### Lower bound

Let $Y=2W-T$ and define
$$
 H(z)=\mathbb E\cos(Y\sqrt{z^2+g^2}).
$$
This is an even entire function by the power series. Its type is at most $T$, since $|\operatorname{Im}\sqrt{z^2+g^2}|\le|\operatorname{Im} z|$ by $|z^2+g^2|\le |z|^2+g^2$. On the real axis $|H|\le M(W)$ by taking the real part of the centered characteristic function. The classical [Bernstein inequality for entire functions](https://doi.org/10.1017/S1446788700038052), iterated since derivatives have the same type bound, gives
$$
 |H^{(2k)}(0)|\le M(W)T^{2k}.
$$
Consequently $1=H(ig)\le M(W)\cosh(Tg)$. Equality forces equality term by term in the Taylor expansion at $ig$, so $H(z)=\cos(Tz)/\cosh(Tg)$.

### Attainment and sampling

Start a velocity $V$ at either sign of one with equal probabilities. Flip its sign at the times of a Poisson process of rate $2g$. Condition on an even number of flips in $[0,T/2]$ and put
$$
 W=\frac T2+\int_0^{T/2} V(s)\,ds.
$$
To see the law, weight each path by $\exp(2ix\int V)$ before conditioning. Resolving by current sign over a short interval gives the tilted generator
$$
 -2g I+2\begin{pmatrix}ix&g\\ g&-ix\end{pmatrix}.
$$
Returning to the starting sign selects diagonal entries of its exponential at $T/2$, averaged over starts. Divide that half-trace by its value at zero. The displayed traceless matrix squares to $(g^2-x^2)I$, hence
$$
 \mathbb E e^{ixY}=\frac{\cos(T\sqrt{x^2-g^2})}{\cosh(Tg)}.
$$
The numerator for $|x|<g$ is interpreted by its entire series. This proves attainment.

An equivalent sampler draws $2k$ from a Poisson law of mean $Tg$ conditioned to be even. For zero flips take $0$ or $T$ equally. For $k>0$ draw $W/T$ from the beta law with parameters $(k,k)$. Indeed the $2k$ ordered uniform times divide the duration into $2k+1$ uniform spacings on the simplex. The fraction of time with positive velocity has parameters $(k+1,k)$ or $(k,k+1)$ according to the start. Their equal mixture has parameters $(k,k)$. The atoms are the probability of zero flips split between the ends.

### Uniqueness

Suppose equality holds. The cosine transform of $Y$ is fixed by the equality case. At $x=\pm\sqrt{g^2+(k\pi/T)^2}$, $k=0,1,\ldots$, this real part reaches plus or minus the full permitted modulus. Therefore the entire sine transform $J(z)=\mathbb E\sin(zY)$ vanishes at these points. They are exactly the zeros of
$$
 B(z)=\sqrt{z^2-g^2}\sin(T\sqrt{z^2-g^2}).
$$
All zeros are simple, including $\pm g$ by the leading term $T(z^2-g^2)$ there. Thus $J/B$ is entire. On the boundaries of the squares $|\operatorname{Re} z|,|\operatorname{Im} z|\le R_n=(n+1/2)\pi/T$ take the square root asymptotic to $z$. It equals $z+O(1/R_n)$ uniformly there. On the vertical sides $|\sin(Tz)|=\cosh(T\operatorname{Im}z)$, and on the horizontal sides it is at least $\sinh(TR_n)$. The small shift of the argument costs $O(e^{T|\operatorname{Im}z|}/R_n)$. Hence for large $n$,
$$
 |B(z)|\ge c R_n e^{T|\operatorname{Im}z|},\qquad
 |J(z)|\le e^{T|\operatorname{Im}z|}.
$$
The maximum modulus principle gives $J=0$. The full characteristic function, and thus the law, is unique.

## Consequences and checks

* With $g=.79$, the least duration for a ceiling of $10^{-4}$ is $\operatorname{arcosh}(10^4)/g$ in $(12.536060189,12.536060190)$. Use $T=13$ to obtain a ceiling about $.00006931475$. These are conformal times in the reference mass units. In the specific model the true lower energy exceeds .79, so this is a deliberately conservative gap.
* A simpler schedule is a sum of four independent uniforms on $[0,13]$. It has support $[0,52]$ and $M\le(13g)^{-4}<10^{-4}$ for this gap. This is the schedule used for the elementary fourth-power check in Lean. The shorter law solves the ideal problem above. It needs a continuous component and permission to use the two endpoint times.
* Every purely atomic clock, even a countable one, gives $M=1$. Simultaneous approximation makes finitely many phases arbitrarily close to one at arbitrarily large frequencies. To see this, apply the pigeonhole principle to integer multiples of the vector of times divided by $\pi$, modulo one. The differences that approach zero are unbounded or there is an exact simultaneous return whose multiples work. Choose the finite subset to have mass arbitrarily close to one. This result covers exact finite delay grids however fine. It does not imply that a law with even one atom fails. The optimizer itself illustrates the distinction.
* A density alone cannot attain the minimum, by uniqueness. Densities can approach it. Shorten the optimal clock by $\xi\in(0,T)$ and convolve with a smooth probability density supported on $[0,\xi]$. The extra factor in the characteristic function has modulus at most one, and $\operatorname{sech}((T-\xi)g)$ tends to the optimum.
* In a known band $[g,L]$, rounding each wait to a grid with maximum displacement $b$ costs at most $2Lb$ in the characteristic function. There is also a simple finite quadrature. With $m$ equally weighted times $j\Delta$, $0\le j<m$, $0<\Delta<\pi/L$, the modulus is at most $1/(m\min(\sin(g\Delta),\sin(L\Delta)))$. The duration then grows with $m$ at fixed $\Delta$. A continuous spectrum integrated against a specific measure gives a different problem. Failure of the uniform pointwise guarantee does not by itself imply failure of the bin test.

The control covers common random translation of the whole external history relative to the same incoming phase reference. It does not control underresolved or outcome-dependent timing, a reset of the source clock by the pulse, a displacement of the electric drive alone or the accuracy of estimating an ensemble mean.

## Relation to earlier work

The characteristic-function method and independent repetitions of a free evolution appear in [Boixo, Knill and Somma, Sec. II](https://arxiv.org/pdf/0903.1652). The cosine of a square root is an established continuous limit of the Dolph–Chebyshev pattern. See [Bhattacharyya, *Phased Array Antennas*, Sec. 1.4.4, Eq. (1.109)](https://catalogimages.wiley.com/images/db/pdf/9780471727576.excerpt.pdf#page=39) and the [chapter record](https://doi.org/10.1002/0471769126.ch1). The nondecaying extrema conflict with an integrable source density. Probability laws here may contain atoms. We give the law, the uniqueness argument without assuming time symmetry, and the application to the two-band estimate, without claiming historical priority for these steps.

## Replay

[phase_law.py](simulation/phase_law.py) bounds the hyperbolic cosine using a rational series with a geometric tail. It checks the characteristic function against a tilted matrix exponential and quadrature of the beta mixture at ten frequencies. The latter checks are numerical. It also tests the consequence of incorrectly dropping the endpoint atoms at the fifth nonzero extremal frequency, where the absolute centered transform then exceeds $.000138$. The first nonzero extremum alone would miss this defect.

```sh
python -IBO simulation/phase_law.py
python -IBO simulation/prepared.py
```

The run used Python 3.14.7, NumPy 2.5.5 and SciPy 1.18.1. No random samples are used to prove the envelope or the criterion.
