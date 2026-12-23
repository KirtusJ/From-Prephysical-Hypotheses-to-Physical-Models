# How many direct measurements are necessary?

[Study](README.md) · [Rational checks](checks/limits.py) · [Numerical record](results/limits.txt)

## Experiment and target

One draw returns one of three labels from one newly prepared population at a chosen time, conditionally independent given that time, the arm and the prior record. The nominal data-generating laws are the [two specified cooling curves](Instrument.md). For **direct** evidence require validity over continuous probability paths with the same initial laws, reference and limit, even if both TV distances must strictly decrease. The analyst need not assume a two-mode kinetic law. Compare the signs of

$$
g(t) = \operatorname{TV}(X_t,\pi)-\operatorname{TV}(Y_t,\pi).
$$

An alternation is a switch of sign along an ordered subsequence of strict signs, with ties skipped. A tie interval contributes no sign of its own. The target for each $k$ is an assertion of **at least** $k$ alternations. Require probability at most 0.05 of making that assertion on **any** member with fewer than $k$, and at least 0.90 at the designated example. A time grid alone cannot certify an exact count on this broad class.

## Information needed even by an adaptive experiment

Use the three bounded sign intervals between the four roots and the final positive tail, indexed 1 through 4 in chronological order. Their largest absolute gaps $G_j$ and costs are as follows. The maxima are exact before display rounding. On each piece the gap is quadratic in $z=e^{-t}$, so the endpoints and interior stationary points suffice.

| Interval | Time of strongest signal | Signed gap in parts per million | Lower bound on mean draws there when claiming four |
|---|---:|---:|---:|
| 1 | 3.005763 | −2.182277 | 359,250,044,530 |
| 2 | 4.268292 | +0.402417 | 10,564,882,574,963 |
| 3 | 4.966418 | −1.798799 | 528,750,740,809 |
| 4 | 6.333021 | +0.238628 | 66,767,010,545,698 |

Here and below lower bounds are rounded down. The counts refer to single-arm observations, summed across arms. Each alternative agrees at all times outside one interval. It replaces both TV distances throughout that interval by their average. This preserves continuity at the splices, initial conditions and equilibrium limit. Both distances remain strictly decreasing, since the average of strictly decreasing functions is strictly decreasing and it matches the unmodified values at every finite splicing point. The original distances strictly decrease by strict contraction against a positive stochastic transition matrix on zero-sum deviations. Neither path reaches the bath at finite time.

**Bounded intervals.** For each law $p$ with radius $r=\operatorname{TV}(p,\pi)$ and target radius $m$, replace it by $p'=\pi+(m/r)(p-\pi)$. On three states, TV is the largest absolute coordinate deviation. Consequently $\operatorname{TV}(p,p')=|g|/2$. Both original laws have all components above 0.18 on this time range. The nearest component to this floor is bounded by the explicit coordinate test in the replay. For the expanded law use the same estimate with the maximum possible movement $G_j/2$ subtracted, as in the exact check. All new components are positive. The signed movement has zero sum, so its sum of squares is at most $2(|g|/2)^2$. Taylor's integral remainder for $\sum_i p_i\log p_i$ along the segment then gives

$$
D_{\rm KL}(p\Vert p')\le G_j^2/(4\cdot0.18).
$$

**Tail.** Here hot has signs $(-,+,+)$ relative to the bath, warm $(+,-,-)$. Thus $g=2\pi_1-X_1-Y_1=z(c-dz)$ with $c,d>0$ and maximum $c^2/(4d)$. Increase the first coordinate of each law by $g/2$ and reduce the others in their prior proportions. The hot excesses in coordinates 2 and 3 each exceed $cz/2$, by the affine endpoint checks after division by $z$. The signs persist and the radii agree at their mean. The conditional law within labels 2 and 3 stays fixed. The categorical divergence reduces exactly to Bernoulli divergence. Throughout the interpolation of first probabilities, $0.28<p_1<0.30$ and $p_1(1-p_1)>0.20$. Hence for either arm

$$
D_{\rm KL}(p\Vert p')\le G_4^2/(8\cdot0.20).
$$

**Combining the tests.** Write $P$ for the original sampling experiment, $P_j$ for alternative $j$ and $K_j$ for the relevant per-draw bound above. The adaptive change-of-measure principle used here is standard. See [Kaufmann, Cappé and Garivier, Lemma 1](https://arxiv.org/pdf/1407.4443#page=7). For continuous time choices a direct proof suffices. In a bounded sequential experiment, the conditional rules for selecting the next time and arm cancel in the likelihood ratio. Only draws in interval $j$ can distinguish $P$ from $P_j$. Applying the chain rule, then reducing the transcript to the claim event $E$, gives

$$
K_j\,\mathbb E_P N_j\ \ge\ D_{\rm KL}(P\Vert P_j)
\ \ge\ \mathrm{kl}(P(E),P_j(E))\ \ge\ \mathrm{kl}(0.90,0.05)>2.3762 .
$$

The binary divergence is in nats. The same proof extends to a stopping time finite almost surely under both experiments by using the event of asserting by step $m$, padding stopped experiments with a common constant and taking $m$ to infinity. The four interval counts sum to at most the total draws on each run. All expectations are under the same original law. This is why the four costs add. There is no independence assumption between the four tests.

| Assertion | Nulls used | Necessary expected total under the example |
|---|---|---:|
| At least one or at least two | Equalize both negative intervals together, leaving no alternation. Use the larger of the two caps. | >359,250,044,530 |
| At least three | Each bounded interval separately. Each null leaves two alternations. | >11,452,883,360,302 |
| At least four | The three bounded intervals plus the tail, whose removal leaves three. | >78,219,893,906,001 |

The argument already grants perfect labels, known bath and exact observation times. A common stochastic readout cannot increase information about the **latent** signs. With exogenous random timing, even shared jitter can be revealed to an augmented experiment, counting each observation where it landed. A different estimand such as signs of the blurred laws requires its own nulls. These costs do not apply to full paths, coupled hot/warm observations, or a family constrained by the exact generator. Our competing laws need not solve the stipulated Markov equation. That distinction is essential.

## A sufficient fixed design

Use the start and the four population maxima above, determined before drawing counts. Take independent three-category observations at each time within each arm. Each frequency is a mean of indicators. With $m$ prespecified times and known reference, use

$$
e_i=\sqrt{\log(12m/\alpha)/(2 n_i)},\qquad
|\widehat g_i-g_i|\le 2e_i .
$$

This holds simultaneously with probability at least $1-\alpha$ by [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) and a union bound over both tails of $6m$ frequencies. The factor two in the gap uses the three-state identity and the reverse triangle inequality. The argument still works for repeated frames of independent trajectories because it needs independence across trajectories at each time, with no independence required across times.

Report a sign only when the empirical gap exceeds this radius in absolute value. Skip undecided signs, count alternating certified signs in time order. With $\alpha=.05$, if $n_i>8\log(1200)/g_i^2$ at the five times, all five signs are certified on the same 95% event. This gives a conservative sufficient total of 2,751,579,176,942,676 draws for the direct independent-cohort design. Its power is at least 95% here. The size guarantee is uniform. The power calculation is for this example alone.

A separately measured bath shared across the five times contributes twice its own frequency radius. Use $\log(1320)$ in all radii, $n_i>32\log(1320)/g_i^2$, and a bath sample as large as the largest cohort. The sufficient total rises to 15,192,195,691,941,622. Neither bound estimates a typical laboratory cost. The lower and upper bounds answer different optimization questions, and the exact minimum is open.

## Systematic offsets

At the last peak, increasing the first bath component by $\delta$ increases the hot distance and decreases the warm distance, giving $g+2\delta$ while signs persist. A **negative** shift of about 0.119314 parts per million can therefore remove the positive sign at this best tail time. A smaller uniform bound on bath error alone cannot reverse this sign, by the same Lipschitz inequality. This is sensitivity to a mismeasured reference, with the two populations held fixed. A common stochastic channel changing all three laws is a separate experiment.
