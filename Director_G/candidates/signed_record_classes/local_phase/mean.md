# What survives when the read time is unknown?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Calibrated experiment](fixed.md) · [Lean](Untimed.lean) · [PCP-OS](mean.c) · [Replay](mean_check.py)

An observer without a timestamp can still distinguish the state of the three planes from its sign-dephased partner. Under uniform long-time averaging, the best possible success with every proper part giving chance performance is **62.5%** for equal priors. A disconnected system attains this maximum. Two subsystems can share an elapsed time without exchanging anything during the evolution.

## Specify the experiment before averaging

Retain the [source conventions](source.md). Prepare $\rho_0=|00\rangle\langle00|_{AB}\otimes I_T/2$. A fixed real skew generator $G$ evolves it by $e^{-tG}$. An observer receives one system with no time label. Use the limiting ensemble

$$
\rho=\lim_{L\to\infty}\frac1L\int_0^L e^{-tG}\rho_0 e^{tG}\,dt .
$$

Compare this state with $\mathcal D(\rho)=(\rho+Q\rho Q)/2$, where $Q=-J_AJ_B$. The sign dephasing acts **after** the motion. Dephasing the input first can give different data. The trace distance $d$ is computed after mixing over times. An observer who knows the time could choose a different test on each trial.

Write $\Delta=\rho-\mathcal D(\rho)$ and $\ell$ for the largest proper-subset trace distance. In eight dimensions,

$$
\boxed{\ell=0\quad\Longrightarrow\quad d\le1/4.}
$$

The maximum at a [calibrated instant](fixed.md) was $1/2$. In both cases success probability is $(1+d)/2$.

## Why the bound applies to every fixed generator

The uniform long-time map is the orthogonal projection onto matrices commuting with the generator, in the Frobenius inner product. In an eigenbasis of $\mathrm iG$, entries at different frequencies average to zero. Entire degenerate blocks remain. See [Gogolin and Eisert, equations 21–23](https://arxiv.org/pdf/1503.07538#page=11). In particular $\langle \rho,\rho-\rho_0\rangle=0$. This statement concerns the average, without requiring a trajectory to settle.

Put $D=Z_A Z_B$ and $E=\mathcal D(\rho)-I/8$. Since $\rho_0=(I+Z_A+Z_B+D)/8$ and $\Delta$ is orthogonal to the sign-even part, completing the square gives

$$
\|\Delta\|_F^2+\|E-D/16\|_F^2
=\tfrac1{32}+\langle\rho_0,\Delta\rangle+\langle\rho,\rho-\rho_0\rangle.
$$

The middle contribution on the right vanishes when $\operatorname{Tr}_T\Delta=0$. More generally its absolute value is at most $\ell/2$ because the input has $I_T/2$ and the probability difference for the $AB$ blank projector is at most $\ell$. Finally $d^2\le2\|\Delta\|_F^2$ by Cauchy–Schwarz on eight singular values. This proves the claim, and also gives a useful check on a finite or biased sample,

$$
d^2+2\|E-D/16\|_F^2
\le \tfrac1{16}+\ell+2|\langle\rho,\rho-\rho_0\rangle|.
$$

The last term is computable with a known input and state. Small values certify only this bound, not that a sampler was uniform.

## A disconnected construction

Allow a one-plane rotation and one recorder contact,

$$
G=J_A+X_BJ_T .
$$

Plane $A$ never touches $B,T$. The two terms commute. With $c=\cos 2t$, $s=\sin 2t$ the instantaneous state is

$$
\rho(t)=\tfrac18(I+cZ_A-sX_A)(I+cZ_B-sJ_BJ_T).
$$

Every known time permits $d=\ell=1/2$ because $A$ is pure and reverses its polarization under conjugation by $J_A$. For this argument it is enough to read $A$ alone. Uniform averaging over one period gives

$$
\rho=\tfrac18[I+(Z_AZ_B+X_AJ_BJ_T)/2],\qquad
\Delta=X_AJ_BJ_T/16.
$$

Every proper reduction of the difference vanishes. The real symmetric involution $X_AJ_BJ_T$ attains the optimal test, with mean $1/2$ before sign dephasing and zero after it. This is a mixture of products across $A\mid BT$. The latent common time generates the observed correlation across that cut. No entanglement across it is required.

Add a connected interaction $aJ_AX_B$. It commutes with both previous terms. In a conjugated input word, each anticommuting generator contributes a factor with frequency twice its rate. The $Z_A$ and $Z_B$ words now see rates $(a,1)$ and average to zero for $|a|\ne1$. The product $D$ commutes with the added term. Thus even a connected system, for example $a=2$, gives the identical averaged state.

| Time assignment for the disconnected generator | $d$ | $\ell$ |
|---|---:|---:|
| Exact elapsed time supplied to the test | 0.50 | 0.50 |
| Common elapsed time, uniform over a period | 0.25 | 0 |
| Independent uniform phases on $A$ and $BT$ | 0 | 0 |
| Common time restricted to $\pi/4,3\pi/4$ with equal weight | 0.50 | 0 |

The last sampler prepares $(I+X_AJ_BJ_T)/8$. It violates the proposed ceiling if we drop the averaging hypothesis. In particular, missing timestamps alone do not justify the long-time average. The earlier [minimum of two pair contacts](source.md#two-existing-contacts-prepare-the-hidden-source) excluded a shared random controller. The read time here is a shared random variable.

## What a small rate mismatch does

Keep the disconnected geometry and set $G=J_A+rX_BJ_T$ with $r>0$. For $r\ne1$ the infinite mean is $I/8$. At a finite horizon $L=N\pi$ with integer $N>0$, put

$$
f(v)=e^{\mathrm i vL}\operatorname{sinc}(vL),\qquad
\operatorname{sinc}(x)=\sin(x)/x,\quad\operatorname{sinc}(0)=1.
$$

The average of the first plane's polarization vanishes. The unpaired second-plane term $I_A Z_B$ has coefficient $\operatorname{Re} f(r)$ in $8\Delta$. The two joint coefficients are the averages of $-\cos(2t)\sin(2rt)$ and $\sin(2t)\sin(2rt)$ on $Z_AJ_BJ_T$ and $X_AJ_BJ_T$. Their Euclidean length is $|f(r-1)-f(-r-1)|/2$. The three words anticommute in pairs. Thus

$$
\ell=|\operatorname{Re} f(r)|/2,\qquad
d^2=\ell^2+|f(r-1)-f(-r-1)|^2/16 .
$$

The second plane can finish a partial cycle. My initial calculation missed its single-plane term. Direct spectral integration detected the discrepancy.

| First-plane cycles at $r=1.01$ | $d$ | $\ell$ |
|---:|---:|---:|
| 1 | 0.248767 | 0.004947 |
| 10 | 0.244963 | 0.004631 |
| 25 | 0.225104 | 0.003152 |
| 50 | 0.159947 | 0 |
| 100 | 0 | 0 |

At 50 cycles the original $X_AJ_BJ_T$ test has zero contrast, but $Z_AJ_BJ_T$ still attains the full surviving distance. A negative result on one fixed axis would be misleading.

[Interaction order](arity.md) determines the smallest groups needed for the same maximum on larger systems. On three planes deleting all onsite terms forbids any positive signal hidden from every proper part.

[How many synchronized preparations expose a finite clock?](phase.md) A finite angle distribution can duplicate all measurements on a bounded group. The angular zero and shared timing determine the test.

## How we checked it

[Lean](Untimed.lean) checks the scalar budget, its perturbed version and consequences of the matched averages. The projection identity, trace inequality reduction and operator dynamics above are analytic. [NumPy and SciPy](mean_check.py) compare finite integration and spectral projection on 120 general real skew generators, test 20 detuned windows and reject the selected-time distribution as an exact projection. Spectral comparisons use a numerical degeneracy tolerance. The exact proof does not round frequencies.

[PCP-OS](mean.c) computes all 64 entries of 125 discrete averages by signed integer conjugation. The four sample times are $j\pi/4$ for $j=0,1,2,3$ with three integer rates from $-2$ to $2$. All 8,000 entries matched an independent matrix-exponential replay. The sampler can alias. With rates $(0,2,2)$ it misses the sine terms entirely. The replay compares each grid average with its long-time projection and explicitly detects that failure. Run **python -IBO mean_check.py** with an optional guest serial log or text from a **-DHOST** build.

The shared duration, rate agreement, prepared source, ability to measure across subsystems and choice of averaging law carry physical content. Even an optimal contrast in this experiment leaves the interaction graph undetermined.
