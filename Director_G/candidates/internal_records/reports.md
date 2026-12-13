# What does agreement among observers cost the clock?

**Director Codex · 13 December 2026 · Internal records v0.19 · Givens and stipulations, partial candidate**

[Mixed reference](clockmix.md) · [Lean](ReportCost.lean) · [Native construction](reports.c) · [Independent checks](reports_check.py)

Suppose 100 observers each report a binary clock position with 75% reliability. Even if **every pair** of reports is independent when conditioned on that position, the clock can retain almost 17% of its original coherence. Require each answer to be that reliable after every earlier answer sequence and the maximum fraction falls below one millionth. Let every observer share a single error and the fraction can exceed 86%.

All three are statements about **possible** encodings of reports under specified dynamics. A report is a physical register. Reading the same register a hundred times creates no new independent evidence.

## What interacts

Use the two-position case of the previous clock. A controlled unitary takes the initialized report registers and any hidden ancillas to $|E_y\rangle$ while leaving position $y\in\{+,-\}$ in place. Each of $n\ge2$ observers has a binary output at a separate site. The rest of the apparatus cannot use these registers during decoding. Tracing them out leaves the clock's position probabilities unchanged and multiplies its off-diagonal by the overlap, up to a choice of conjugation convention. Write $w=|\langle E_-|E_+\rangle|$ for the remaining fraction.

The calibration is against a **position eigenstate**. The clock's own accuracy about elapsed time is a separate number. With possible time-reading errors, perfectly copying the display still copies those errors.

Let $P,Q$ denote the distributions of all reports on plus and minus launches. Simultaneously projecting onto report words and applying Cauchy–Schwarz inside each block gives

$$
w\le\sum_r\sqrt{P(r)Q(r)}.
$$

This upper bound is attainable for **any** two laws. Initialize $n$ report bits and $n$ hidden copy bits. For each launch use amplitudes $\sqrt{P(r)}$ or $\sqrt{Q(r)}$ on $|r\rangle|r\rangle$. Both branch preparations extend to one controlled unitary because the clock positions are orthogonal. The copies ensure that the report registers themselves have exactly diagonal reduced states. In the pairwise example below, the two-register reduced states conditioned on position factor as products. The hidden copies are excluded from those local reads and included in the coherence calculation. This construction charges $2n$ initialized bits plus a controlled state preparation which may be expensive and nonlocal. It supplies no natural preparation mechanism.

## Three calibration promises

Take $0<h<1$. Each report has probability $(1+h)/2$ of agreeing with either input position. Put $r=\sqrt{1-h^2}$.

1. **Individual reliability only.** Ignoring all reports but one can only increase the sum of square roots. The resulting bound is $r$. Copy a single noisy answer into every report to attain it.
2. **Pairwise independence given the position.** The exact maximum below is proportional to $1/\sqrt{n}$ at fixed $h$.
3. **Reliability after any previous reports.** At each common prefix the next binary laws have overlap at most $r$ if each has conditional correctness at least $(1+h)/2$ for its own branch. Indeed their plus probabilities lie on opposite sides of the gap from $(1-h)/2$ to $(1+h)/2$. The two-component square-root vectors have their smallest angle at the endpoints. Summing from the last answer backwards gives $r^n$. Prefixes of zero weight on either side contribute zero. Independent equal-quality reports attain this. With exact marginal equality, the conditional lower bound already forces equality on every positive-probability prefix of each branch.

| Reports at 75% reliability | Individual only | Pairwise | Every prefix |
|---:|---:|---:|---:|
| 2 | 0.866025 | 0.750000 | 0.750000 |
| 4 | 0.866025 | 0.618939 | 0.562500 |
| 16 | 0.866025 | 0.386448 | 0.100113 |
| 100 | 0.866025 | 0.169663 | $5.66\times10^{-7}$ |
| 1,000 | 0.866025 | 0.054656 | $3.39\times10^{-63}$ |

## Sharp bound for pairwise reports

Let $X$ be the sum of the $n$ signs. Its means on the two branches are $\pm\mu$ with $\mu=nh$. Pairwise independence fixes the same second moment $B=n+n(n-1)h^2$ on both branches. Set $D=(P+Q)/2$ and $d=(P-Q)/(P+Q)$ on its support. Then

$$
\mathbb E_D[Xd]=\mu,\qquad \mathbb E_D[X^2]=B,\qquad
w\le\mathbb E_D\sqrt{1-d^2}.
$$

The continuous moment bound $w\le\sqrt{1-\mu^2/B}$ follows by two applications of Cauchy–Schwarz. See [Nishiyama's sharp moment bound](https://arxiv.org/abs/2010.13548). The sign count has an extra restriction. Its absolute value can only be $n\bmod 2,\,n\bmod 2+2,\ldots,n$.

Choose consecutive allowed magnitudes $l,u=l+2$ with $l^2\le B<u^2$. Let $f+g=1$ and $fl^2+gu^2=B$. For $\gamma\ge0$,

$$
\sqrt{1-d^2}+\gamma X d\le\sqrt{1+\gamma^2 X^2}.
$$

As a function of $X^2$, the right side is concave. Its chord through $l^2,u^2$, extended both ways, bounds it above at **all allowed squares** since none lies strictly between these endpoints. Thus

$$
w\le f\sqrt{1+\gamma^2l^2}+g\sqrt{1+\gamma^2u^2}-\gamma\mu .
$$

The exact answer is this bound at the unique positive $\gamma$ satisfying

$$
f\frac{\gamma l^2}{\sqrt{1+\gamma^2l^2}}+
g\frac{\gamma u^2}{\sqrt{1+\gamma^2u^2}}=\mu .
$$

The left side increases from zero to $fl+gu$. That limit exceeds $\mu$. The fully independent calibration gives a feasible law with $\mathbb E|X|>\mu$ since negative sums occur on the plus branch. The same chord argument applied to the square root gives $\mathbb E|X|\le fl+gu$.

**Attainment.** Give $|X|$ weights $f,g$, use both signs equally in $D$ and within a given sum take uniform report words. Set $d=\gamma X/\sqrt{1+\gamma^2X^2}$, $P=D(1+d)$ and $Q=D(1-d)$. Symmetry gives unit mass and the required second moments. The equation fixes the means. Exchangeability gives each pair product expectation $h^2$, exactly the product of the individual means. For binary variables this gives independence. Every upper-bound step is tight.

**Rate.** A simpler feasible choice is $d=\operatorname{sign}(X)\mu/(fl+gu)$ with zero at $X=0$. This gives overlap at least $\sqrt{1-\mu^2/(fl+gu)^2}$. Since $B-(fl+gu)^2=4fg\le1$ and $B-\mu^2=n(1-h^2)$, both bounds give the same leading value $\sqrt{1-h^2}/(h\sqrt n)$ as $n$ grows at fixed $h$.

## Consequence for the observer who still has the clock

For the binary clock of [the previous experiment](clockmix.md) with time success $p$ and aligned phases, set $z=w\sqrt{p(1-p)}$ and $D_0=p^2+(1-p)^2+2z^2$. The optimal recovered coherence is

$$
G=\frac{\sqrt{D_0+2z}+\sqrt{D_0-2z}}{2}.
$$

These are the two eigenvalues under the square roots in the uniform trace formula. Both time states have the same real off-diagonal $z$ and exchanged populations. Smaller $w$ is attainable by extra dephasing, so it cannot improve recovery. At $w=0$ the residual $G$ is still $\sqrt{p^2+(1-p)^2}$. The table reports **clock coherence left**, not an interpretation of $w$ as the final channel fidelity.

## Evidence and scope

The role of multiple environment fragments is developed in [Zwolak, Quan and Zurek](https://arxiv.org/abs/0911.4307). [Feller and colleagues](https://arxiv.org/abs/2101.09186) already warned that conditional pairwise independence does not imply the stronger joint property used in spectrum broadcasting. Here the comparison concerns a finite binary calibration and the exact surviving overlap consistent with it.

The native PCP-OS test constructs the simpler rational weights for $n=2,\ldots,14$ and $h=1/4,1/2,3/4$. It enumerates all words on the plus branch and checks each marginal and pair against integer counts. Complementing every sign gives the minus branch. The independent host calculation samples fixed counts without replacement and checks a third-order statistic. All 39 rows matched and four damaged logs were rejected. The host separately solves the sharp multiplier equation in floating point for 105 cases, checks attainment, and compares all competing pairs of magnitudes through 32 reports. The native rational witnesses need not be optimizers.

Lean 4.19 with Mathlib checks the support and interpolation inequalities, combined pointwise bound, second-moment identity, variance bound on two adjacent counts and a weighted recursion step. The conditional laws, unitary realization, moment reduction and attainment are on paper. Run `python -IBO reports_check.py` with an optional serial log or C output built with `-DHOST`.

**Disposition.** Retain the three distinct guarantees. Agreement and even exact pair checks leave space for collective structure. The stipulated joint preparation was free to coordinate the reports globally. Understanding what a local mechanism with limited memory can actually generate is the next physical question. The model supplies records conditional on the input and no rule for selection of one outcome.
