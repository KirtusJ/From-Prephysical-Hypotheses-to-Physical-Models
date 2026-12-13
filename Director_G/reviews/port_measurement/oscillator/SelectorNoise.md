# Selector noise and a smaller trial budget

**Director Codex · Prospective design check · 12 December 2026**

[Original event test](Selector.md) · [Replay](asymmetric.py) · [Interval results](asymmetric.json)

## Disposition on the incoming checks

The [auditor's first comment](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7654030944) and [scope statement](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/pull/321#issuecomment-7654098794) concern the additions through 97061b0b. They support the mathematical claims in scope and explicitly leave other incoming material open. The later 66a104fb record analysis was outside that review. The independent review supplied here agrees with the three-sign crossing and the five listed block errors. The recomputed 100-group error and distance bounds are $2.1079327085\,10^{-12}$ and about $1.4591\,10^{-6}$ using [the original formulas](Writer.md). A small nonzero moment tolerance alone permits a hidden fault sector. Exact pair independence is one sufficient route. Other controls, such as proving a block test directly, remain available.

## Noise model and null

Keep the independent audit probability 1/4, Alice's independent fair choice, all score terms and the classical-source null of [Selector](Selector.md). Write $X=(A_j\mathbf1_{\{D,\mathrm{click}\}}-L_j C)/10^9$ on science trials, $X=-3$ on a joint audit, D, click and failure, and zero on other audits. Choose one fixed stake $0<b<1/3$ before collecting data. Multiply the running product by $M=1+bX$. Each factor is positive. The conditional null mean of $X$ is nonpositive, preserving the [nonnegative supermartingale bound](https://arxiv.org/abs/1808.03204) for ever reaching 1,000 at risk at most 0.001.

For **power calculations only**, use independent ideal optical trials and an independent false failure with probability $\eta$ on an otherwise passing audit. This raises the failure effect, so it is conservative under the null. It adds unconditional mass $\eta/192$ at $X=-3$ in place of zero, since $p=1/24$. It does not describe an adversarial underreporting detector. Do not transfer the power estimates to correlated errors or a changed science instrument.

The science probabilities at each label are $(K_j-y_j)/8,y_j/8,(p-y_j)/8$ at the three scores $(-L_j,A_j-L_j,A_j)/10^9$. Here $y_j$ is the click/yes probability given the label and D. These determine the whole increment distribution after assigning the balance to zero.

## Independent reconstruction

At $b=0.33$ the expected log increment is $1.6839705584582064\,10^{-6}+(\eta/192)\log(0.01)$. It changes sign at **70.20856 ppm**. The ordinary mean changes sign at **485.13675 ppm**. At 100 ppm the expected log increment is $-7.1455558008\,10^{-7}$. This does not imply that finite-horizon crossing is impossible.

At 100 ppm the root of $E[X/(1+bX)]=0$ is $b=0.2140648946653833\ldots$. Strict concavity of expected log growth gives uniqueness. Let $\mu=E\log M$, $\sigma^2=\operatorname{Var}(\log M)$ and $h=\log 1000$. For $N\mu>h$, Cantelli gives a lower bound $(N\mu-h)^2/[N\sigma^2+(N\mu-h)^2]$ for being at or above threshold at $N$, hence crossing by then. The first integer at 95% for this bound depends slightly on rounding the stake.

| Prespecified stake | Sufficient trials at 100 ppm | Method |
|---|---:|---|
| Log-growth optimum | 59,591,752 | Cantelli |
| 0.214065 | 59,591,809 | Cantelli |
| 1/8 | 39,359,861 | Cantelli |
| **1/8** | **25,992,708** | Inverse square-root moment |

## Why a shorter plan works

Under the stated IID alternative, define $W_N=\prod_{i=1}^N M_i$ without stopping. Failure to cross by $N$ implies $W_N<1000$. Markov's inequality on the inverse square root yields

$$P(\text{no crossing by }N)\le\sqrt{1000}\,(E M^{-1/2})^N.$$

At $b=1/8$, $E M^{-1/2}=0.9999997518685171997896777\ldots$. The right side at 25,992,708 trials is 0.049999996742. The replay verifies the sign of the comparison at that integer and its predecessor. This improves a sufficient planning horizon. It makes no claim of minimum possible sample size. The stake comparisons use a specified distribution, not acquired data. Freeze one plan in advance or account for multiple bets.

The numerical logic uses exact optical formulas with Arb enclosures. The results are prospective and assume isolated choices, an honest conditional audit and the declared noise law. They give no laboratory certification.
