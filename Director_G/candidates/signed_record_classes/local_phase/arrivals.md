# The information lost by reporting only a return rate

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Clock and local instrument](echo.md) · [Exact Lean statements](Arrival.lean) · [Integer guest](coins.c) · [Rational replay](arrival_check.py)

In the prior experiment one trial gives both an answer about a known input label and a yes/no clock return. **Keep their pairing.** For the most disruptive allowed update a classical simulator can match the return curve with three independent arrival indicators. It takes six to match the joint distribution over all read times. A scalar test of just one joint probability suffices to exclude five in the specified class.

This is a resource comparison. It does not exclude classical physics, nor imply that six physical clocks operated in an experiment.

## A precise competitor

The experimenter varies the time. The last-site delivery probability $p$ (called $D$ in the previous note) ranges over $[0,1]$ during the first outward sweep. For a fixed instrument write $C\in[-1/2,5/8]$ for the local overlap. The simulator knows the instrument, but its only information about $p$ is at most $n$ independent Bernoulli indicators of parameter $p$. A supplied positive indicator may carry the true label. The response can use private randomness independent of $p$, look at the indicators in any order, adapt and stop early, remember them and choose the final return flag invasively. The rule is fixed across the settings. We compare one trial at a time. No calibration stream, read clock, setting index, extra correlated control variable or previous-trial estimate is supplied.

For the lower bound we can even give the simulator the true label. For the constructive joint simulation, if no indicator is positive the label can remain unknown. The results concern the joint table averaged over the two equally likely source labels. For separate label tables apply the same construction to the individual overlap for each label carried by a positive indicator. The two extreme instruments used below are sign symmetric.

This is the fixed worst-case input version of a [Bernoulli factory](https://arxiv.org/pdf/math/0309222#page=2). A bound on the expected number of indicator calls would pose another question. The arrival indicators abstract the information supplied at readout. We impose no additional constraints from implementing their dynamics along a common path.

## Exact classification

Rows below are in the order correct and returned, wrong and returned, correct without return, wrong without return. From the two-branch calculation the row vector is

$$
F(p)=\left(p^2+\tfrac12(1-p)^2+2Cp(1-p),\quad
\tfrac12(1-p)^2,\quad
(\tfrac32-2C)p(1-p),\quad \tfrac12p(1-p)\right).
$$

After $n$ throws let $j$ be the count of positive indicators. Conditional on the count, every ordering is equally likely, independently of $p$. Even an early-stopping algorithm can be padded with unused throws. Each output probability therefore has the form

$$
\sum_{j=0}^n {n\choose j}p^j(1-p)^{n-j} q_j,\qquad q_j\in[0,1].
$$

The coefficients are unique. Divide by $(1-p)^n$ and compare powers of $p/(1-p)$. One indicator cannot match the quadratic wrong-and-returned bin. For $n\ge2$ replace $p^2,(1-p)^2,p(1-p)$ in $F$ by

$$
A_j=\frac{j(j-1)}{n(n-1)},\qquad
B_j=\frac{(n-j)(n-j-1)}{n(n-1)},\qquad
H_j=\frac{j(n-j)}{n(n-1)}.
$$

These are conditional probabilities for an ordered pair of distinct sampled indicators. The resulting four coefficients sum to one. All except the first are nonnegative throughout the physical range of $C$. The only condition is therefore $A_j+B_j/2+2C H_j\ge0$ for every count. A valid coefficient row gives a simulator directly. If one designated primary flag must supply the ordinary answer, use its actual label or a fair guess in its absence. Its conditional correctness probability is $(1+j/n)/2$, exactly the sum of the two correct bins. Choose the return flag from the corresponding conditional row. At $j=0$ the answer is fair and return certain. No knowledge of the label is needed there.

| Number of indicators | Necessary and sufficient lower bound on $C$ | Count attaining the constraint |
|---:|---:|---:|
| 2 | $0$ | 1 |
| 3 | $-1/4$ | 1 |
| 4 | $-3/8$ | 2 |
| 5 | $-5/12$ | 2 |
| 6 | $-1/2$ | 2 and 3 |

Each threshold is the largest of $-[2j(j-1)+(n-j)(n-j-1)]/[4j(n-j)]$ over $0<j<n$. At $C=-1/2$, achieved by the negative-sign update in the [instrument family](echo.md), the first bin for $n=5,j=2$ would have conditional probability $-1/20$. For six indicators the corresponding coefficient at **every** count is $(j-2)(j-3)/12$. It is nonnegative on the integers and increases weakly with $C$ from this worst case. This proves sufficiency as well as necessity.

**If one reports only return**, the desired curve is $p^2+(1-p)^2+2Cp(1-p)$. For three indicators, return with certainty at counts zero and three, and with probability $(1+2C)/3$ at counts one and two. This always works. At $C=-1/2$ even two indicators cannot suffice. The two endpoint coefficients must be one, giving at least $1/2$ at $p=1/2$, where the target is $1/4$. The answer alone has correctness $(1+p)/2$ and needs only one indicator. Recovering the marginals separately does not recover their association.

## A finite test against five indicators

Fix $C=-1/2$. Write $f(p)$ for the first bin, correct and returned. Form a signed contrast $L(f)=\sum_i w_i f(p_i)$.

| $p_i$ | 0 | $1/10$ | $7/20$ | $13/20$ | $9/10$ | 1 |
|---|---:|---:|---:|---:|---:|---:|
| $w_i$ | $9757/4095$ | $-2053/396$ | $18064/3003$ | $-11056/3003$ | $1037/396$ | $-4712/4095$ |

The contrast extracts the degree-five coefficient at $j=2$. This can be verified by substitution on all six basis terms. Every allowed five-indicator response gives $L\ge0$, while the target gives $L=-1/20$. Since $\sum_i|w_i|=631/30$, at least one absolute probability error is at least $3/1262$, about 0.2377 percentage points. The settings are specified by delivery probabilities. For the [engineered clock](cursor.md), invert the continuous monotone binomial tail on the outward sweep to choose the corresponding times.

A calibration check matters. If each supplied indicator's parameter may be off by at most $\delta$, independent coupling to the nominal flags changes any single bin by at most $5\delta$ by a union bound. Thus a measured uniform discrepancy $\eta$ from the **nominal** target would exclude these responses only with a justified error allowance. For instance, if the per-setting statistical and instrument uncertainty is at most $u$ simultaneously, the sufficient condition is $\eta+u+5\delta<3/1262$. No finite-sample confidence level or experimental exclusion is asserted here.

## A sharp single-bin distance

For the correct-and-returned indicator by itself, allow a simulator to know the label and synthesize that Boolean event without fixing the other marginals. Its best uniform error with five throws is exactly $1/420$. This is a minimax result for the scalar event. A full four-bin approximation has additional constraints.

Use the six settings $p_i=(1-\cos(i\pi/5))/2$, $i=0,\ldots,5$. Again let $L$ be the interpolation functional extracting the degree-five Bernstein coefficient at count two. Its Lagrange weights alternate in sign, beginning positive. To see this for the $i$th cardinal polynomial substitute $p=x/(1+x)$ and multiply by $(1+x)^5$. The numerator becomes $\prod_{r\ne i}[(1-p_r)x-p_r]$. Its quadratic coefficient is negative since every nonzero contribution has three negative factors. The denominator $\prod_{r\ne i}(p_i-p_r)$ has sign $(-1)^{5-i}$. Dividing by $\binom52$ preserves the sign.

The polynomial $E(p)=-T_5(2p-1)$ with $T_5(\cos t)=\cos(5t)$ takes exactly those alternating signs. It has Bernstein coefficients $(1,-9,21,-21,9,-1)$ by expanding $T_5(x)=16x^5-20x^3+5x$. Hence $\|L\|_1=L(E)=21$ on these six samples. The same negative coefficient forces error at least $1/(20\cdot21)$. Conversely $f+E/420$ has coefficients

$$
(211/420,\;11/140,\;0,\;0,\;59/140,\;419/420).
$$

Each is a legal conditional probability. Since $|E|\le1$, this simulator attains the lower bound on the entire interval. It uses the stronger label-informed permission at zero arrivals, where its success-event probability exceeds $1/2$.

## What breaks the interpretation

A simulator given the setting can draw directly from $F(p)$ with no arrival indicators. Correlated copies can change the count law, and an unknown number of calls with only an average bound is a different resource. A return flag can also be synthesized without a physical clock. No observation here selects a unique dynamics, and a six-flag simulation of this one trial does not imply a consistent account of a succession of interventions.

## Checks

[Arrival.lean](Arrival.lean) checks the rational coefficient extraction, its negative value and finite error floor, the key nonnegative six-count inequality, the six-throw polynomial identity for the first bin, and the three-versus-two return comparison. Conditional reduction, the remaining bins and the minimax argument are analytic. The [integer guest](coins.c) counts ordered pairs inside all bit masks for two through six flags. Its 35 signed minima and 42 four-bin totals matched the [independent fraction replay](arrival_check.py) exactly on PCP-OS. A negative value in a proposed conditional row rejects that simulator. Passing the coefficient test uses the whole count-conditioned row, never individual signed contributions.

Run `python -IBO arrival_check.py` with the optional serial log or output from a `-DHOST` build. The replay evaluates the seven overlap values spanning all thresholds, checks the degree-five polynomial identities at six distinct points, and rejects four damaged payloads including a total-preserving bin swap. These are calculations on stipulated data laws, without sampled experimental counts.
