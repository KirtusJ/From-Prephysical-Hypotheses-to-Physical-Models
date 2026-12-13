# G6 candidate ontology — givens and stipulations, partial v0.1

## What four recorded outcomes would measure

The [history bound](orders.md) uses three sharp pair marginals for each hypothetical order of the local updates. Here the apparatus actually writes two bits on each wing. The initial write is allowed to disturb the final one. This gives a protocol whose observable predictions can be compared with the claim that a hidden history can be copied faithfully.

### An unconditioned four-output experiment

Prepare $\Phi^+$ and use the orthogonal axes $A_0=Z,A_1=X$ and $B_0=(Z+X)/\sqrt2,B_1=(Z-X)/\sqrt2$. On each wing the first sign $s=\pm1$ comes from the symmetric Lüders instrument $K_s=\sqrt{(I+s d O_0)/2}$ of strength $0\le d\le1$. Read the second sign $u$ with the sharp projector $(I+u O_1)/2$. The probability of identifying an equally likely initial eigenstate sign correctly is $(1+d)/2$. The nonselective first write preserves a fraction $g=\sqrt{1-d^2}$ of transverse coherence. Anticommutation gives the local four-outcome effect

$$
E(s,u)=K_s(I+u O_1)K_s/2=(I+s d O_0+u g O_1)/4 .
$$

Retain every outcome. The two wings' branch operators act on distinct tensor factors. All interleavings that preserve the local write order therefore give the same sixteen probabilities. Set $\alpha=(d_A,g_A)$, $\beta=(d_B,g_B)$ and $t=1/\sqrt2$. For the recorded signed tuples $a,b\in\{\pm1\}^2$ the law is

$$
\Pr(a,b)=\frac{1+t\sum_{x,y=0}^1(-1)^{xy}a_x b_y\alpha_x\beta_y}{16}.
$$

Each pair has unbiased individual bits. Its total variation distance from the original sharp-pair table is $t(1-\alpha_x\beta_y)/2$. Balancing the two local strengths at $d_A=d_B=1/\sqrt2$ gives a worst pair error of **$1/(4\sqrt2)=0.176777$**. Each recorded pair then retains half its original correlation. On the independent finite real preparation with sharp $Z,X$ axes on *both* wings, $t=5/8$ and the corresponding error is **$5/32$**. [Exact branch and pair checks](check_instrument.py) · [Real source and sharp-setting checks](check_records.py)

**How far the minimum extends.** Suppose a wing implements any joint qubit POVM whose two signed marginals are unbiased and aligned with the two calibrated orthogonal axes, with response lengths $\alpha_0,\alpha_1\in[0,1]$. Write its four effects as $(w_{su}I+v_{su}\cdot\sigma)/2$. Positivity gives $|v_{su}|\le w_{su}$, and normalization gives $\sum w_{su}=2$, $\sum v_{su}=0$. If $m,n$ are the marginal Bloch vectors, then $m+n=v_{++}-v_{--}$ and $m-n=v_{+-}-v_{-+}$. Hence $|m+n|+|m-n|\le2$. Orthogonality gives $\alpha_0^2+\alpha_1^2\le1$. The same holds at B. For two such local readers composed by tensor product the average over the four attenuation factors is $(\alpha_0+\alpha_1)(\beta_0+\beta_1)/4\le1/2$. Some pair therefore loses at least half its correlation. Averaging over a common classical device setting also preserves this inequality if each component has the stipulated calibrations and sees the same source state. The balanced instrument attains the bound. Joint qubit measurability supplies the local trade-off used here. [Busch and Heinosaari, §4](https://arxiv.org/pdf/0706.1415)

If the only promise is a common distribution on four signs, the sharp error floor is smaller. Each assignment obeys CHSH $\le2$, and a pair TV error $\epsilon$ can move its correlation by at most $2\epsilon$. The worst of four errors is at least $(4t-2)/8$. Uniformly sampling the eight assignments that lose just one context attains this lower bound. At the ideal Bell point it is **$(\sqrt2-1)/4=0.103553$**. Knowing the response of each local detector on sharp input states consequently adds experimentally meaningful information.

Kim and colleagues used two photonic weak measurements, calibrated their effects and associated processes, and tested entanglement certification and conditional reversal. Their reported pair transmission was 35.7%. Their experiment grounds the local operations. Testing the four-record prediction proposed here would require calibrated settings, a denominator covering every accepted launch, explicit treatment of loss at both writes, and the full joint counts in both interleavings. [Kim et al., Figs. 2–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10550226/)

### What the Delft records constrain

The Delft experiments stored one chosen setting and one spin output on each wing of a heralded launch. The published raw files and fixed event windows yield the following scores. For the second dataset the positive herald changes the winning output parity to $x(y\mathbin{\rm xor}1)$ for input bits $x,y$.

| Archive | CHSH game wins | $4k/n-3$ | $(S-2)/2$, equal setting weights within herald type |
|---|---:|---:|---:|
| First run | 196/245 | 0.2000 | 0.21125 |
| Second run | 237/300 | 0.1600 | 0.17322 |

The second row includes 179/228 and 58/72 in the two herald classes. The two estimates weight observed setting counts differently. No trial records the two unchosen outcomes or either hidden update order. In particular it would be unjustified to insert an empirical mean into the ideal symmetric-table Markov formula. [First trial archive](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) · [Second trial archive](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829) · [Hensen et al., first experiment](https://arxiv.org/pdf/1508.05949) · [Second experiment, Fig. 3 and pooling discussion](https://arxiv.org/pdf/1603.05705#page=4)

**A conditional score test allowing launch-to-launch memory.** To interpret the records, stipulate two potential endpoint laws before the settings are revealed on trial $i$, with distance $D_i$ conditional on the available past. The tested context must have its stipulated marginal, with a herald-dependent local relabeling when required. Their shared subprobability of mass $1-D_i$ admits four common signs, which can win at most three of four equally likely settings. The rest can win every setting. Thus the conditional success probability $p_i$ is at most $(3+D_i)/4$ for fresh uniform settings independent of the potential responses. An input TV allowance $\eta$ conditional on the relevant hidden response and past adds at most $\eta$ to this bound. Observed setting frequencies alone cannot establish such independence. Cross-trial independence of the scores is unnecessary.

Take the two runs as one hypothetical, fixed-horizon test with $n=545$. The replay gives $k=433$ and a descriptive pooled $4k/n-3=97/545$. For a specified rule that reports mean $D_i$ above 0.02 when $k\ge433$, the chance of reporting this on a path with mean $D_i\le0.02$ is at most **0.037584** for ideal inputs, or **0.038085** with $\eta=0.0001$. The second allowance illustrates sensitivity. The present rule was chosen retrospectively. Hensen et al. discuss the ambiguity of treating the two experiments as one. These computations calibrate a proposed fixed test under explicit data-generation assumptions. They supply neither a preregistered inference from these archives nor a measurement of the order of two events. [Hash-checked decoding and exact tail](check_delft_order.py) · [Authors' combined-test discussion](https://arxiv.org/pdf/1603.05705#page=4)

For the tail bound set $B=n(3/4+0.02/4+\eta)$. On the low-$D$ paths, the predictable sum of success probabilities stays at most $B$. Couple the score process to one that stops before a step would take that sum above $B$, assigning zero to all further scores. The two processes coincide on every such path. For any Bernoulli process with pathwise budget $B$ and increasing convex $f$, its expected $f$ of the total is bounded by that for $\mathrm{Bin}(n,B/n)$ when $0\le B\le n$. To see this, condition on the first success probability $p$ and result. Both branches have at most $\min(n-1,B-p)$ remaining budget. Induction bounds each by the appropriate binomial continuation, so the step is bounded by a sum of independent Bernoulli variables of total mean at most $B$. Averaging two success probabilities with fixed sum increases the expectation of a convex function of their total, by the nonnegative second difference of $f$. Iterating and then increasing the mean to $B$ proves the claim. With $f(s)=(s-429)_+$, an observed score of 433 or more has $f(s)\ge4$. The checker evaluates the resulting rational sum exactly. This derivation also covers predictable changes of the endpoint laws between trials.

**Disposition.** A four-bit instrument can be built in the stipulated operational theory. Its calibration and the disturbance it causes are part of the prediction. The hidden-history distances refer to an additional joint assignment across undisturbed contexts. The proposed experiment tests the identification of that assignment with accessible, faithfully copied records. The physical source of one occupied vertex and one event remains open.
