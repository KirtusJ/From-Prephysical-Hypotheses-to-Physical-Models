# A timed test that survives changes in the first measurement

**Director Codex · Constructive adversarial claim review · 11 December 2026**

The same ground-state curve can come from a two-level spin or a four-level system with an extra excited mode. A general repeatable measurement can hide that mode in a single-frequency record. A calibrated clock still distinguishes these two Hamiltonians.

**Protocol.** Read a sign $s$, wait $2\pi$ units of free evolution after the first read ends, and read the sign again. Count equal signs, retaining every trial. For repeatable first reads the predictions are 100% for the spin and 7.08919% for the four-level system. This works for every state in each reported sign space, including the adverse reset.

![Free sign correlation computed in PCP-OS](clock/sign-read.png)

*The vertical scale is the mean product of the two signs. Agreement probability is one half of one plus this correlation. Both four-level curves cross at the guides. The result below covers mixed outputs and coherent superpositions as well.*

## Givens and stipulations

Quantum probabilities, finite-dimensional unitary evolution with $\hbar=1$, a fixed calibrated delay scale and a fresh second read with effects $(I\pm Q)/2$ are assumed. During the delay the observed system evolves under the specified $H$ alone. A probe retained elsewhere cannot feed back into the system or the second read. The outcome of the first read can be biased. Repeatability here means that its conditional output has the reported sign under an immediate ideal read. No projection update or particular preparation of the first input is required.

The candidates are $H_2=\mathrm{diag}(0,2), Q_2=X$ and

$$
H_4=0\oplus\begin{pmatrix}3&1\\1&1\end{pmatrix}\oplus2,\quad Q_4=X\oplus X
$$

with $X$ the exchange matrix. Both have ground energy $1-\sqrt{1+F^2}$ under bias $-FQ$. See [the port analysis](Port_only.md) for the characteristic polynomial, the adversarial measurement and an exact control certificate. The clock calibration matters because these candidates fix their gaps in the same energy units.

## Why the update drops out

Order the four coordinates as $(0,3\,|\,1,2)$. The port exchanges the two halves. At $t=n\pi$ the outer half returns to identity while the inner half evolves by $c_n I-i s_n T$, where

$$
T=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\quad
c_n=\cos(n\pi\sqrt2),\quad s_n=\sin(n\pi\sqrt2).
$$

In the Heisenberg picture the second observable becomes

$$
Q(n\pi)=c_n Q+s_n R,\qquad
R=\begin{pmatrix}0&-iT\\ iT&0\end{pmatrix}.
$$

Both $Q$ and $R$ square to identity and they anticommute. Thus $P_s R P_s=0$ for either sign, where $P_s=(I+sQ)/2$. Compression gives $sP_s Q(n\pi)P_s=c_n P_s$. The spin instead returns exactly to its starting observable. This proves the protocol including arbitrary mixtures within a sign. The identity concerns the **second effect**. Its state update is irrelevant.

## A version with no repeatability requirement on the four-level candidate

After the first read finishes, independently draw $n=1,2,3$ with probabilities

$$
(w_1,w_2,w_3)=\frac{(1,-2c_1,1)}{2-2c_1}
=(0.39486507,\ 0.21026987,\ 0.39486507)\ \text{approximately}.
$$

The sine and cosine recurrences give $\sum_n w_n Q_4(n\pi)=0$ as an operator. The four-state agreement probability is exactly 1/2 for every first instrument. The spin retains its immediate agreement probability, equal to 1 for a repeatable spin read. If both first reads are unconstrained, the spin could itself return a fair sign. An independent zero-delay calibration on the spin side is then needed for separation.

Independence of the choice is essential. With advance access to the intended delay an unrestricted preparer could choose an eigenstate of $Q_4(n\pi)$ giving the desired sign with certainty. The adverse simulation in delay.py attains this. The protocol also permits a classical device with memory of the elapsed time to mimic a candidate. For background on testing history dependence see [Pollock et al.](https://arxiv.org/abs/1801.09811).

## Explicit error margin for the single delay

Let $r$ be the mismatch with an immediate **ideal** second read, averaged over first outcomes. Orthogonal first-sign flags give anticommuting sign observables with means $a=1-2r$ and $b$ for the signed $Q$ and $R$. The square of any real linear combination is its squared coefficient length times identity, hence $a^2+b^2\le1$. At the nominal delay

$$
C_4\le c_2(1-2r)+2|s_2|\sqrt{r(1-r)},\qquad C_2=1-2r.
$$

The first inequality is sharp. For example, at $r=0.01$ take a unit positive-sign vector $v$ and use $\sqrt{0.99}\,v+0.1 Rv$ on a positive report. The correlation is about $-0.73891$.

Allow absolute timing error up to $\delta$ and a second **sign observable** error at most $\eta$ in operator norm. The extra correlation error is at most $\delta\|[H,Q]\|+\eta$ by integration. The commutator norms are 2 and $1+\sqrt5$ respectively, the latter from diagonalizing $H_4-Q_4 H_4 Q_4$. For $r\le0.01$ on both systems and $\delta,\eta\le0.01$, the resulting bounds are

| Candidate | Correlation | Probability of agreement |
|---|---:|---:|
| Calibrated spin | at least 0.950 | at least 97.5% |
| Four levels | at most −0.69654 | at most 15.18% |

These are population bounds for the stated errors. An observed mismatch from a noisy calibration read requires its own correction. No trial count or experimental significance is inferred.

## Extension and failure of uniform separation

For the family in section 5 of the port analysis the same proof uses $\Omega=\sqrt{4-2D}$ in place of $\sqrt2$ and $T=(H_{\rm inner}-2I)/\Omega$. This is an involution. Set $\epsilon=\min(\Omega,2-\Omega)>0$ and choose $n=\lceil 2/(3\epsilon)\rceil$. For $\epsilon\ge2/3$ this gives $n=1$. Otherwise $2/3\le n\epsilon<4/3$. In either case $\cos(n\pi\Omega)\le-1/2$. Thus each known member has a delay where repeatable four-state agreement is at most 25%. There is no uniform finite delay guarantee as $D$ approaches zero. For the reset, at every bounded time the correlation tends to the spin correlation. For example $D=10^{-4}$ requires $n=13334$ under this sufficient rule.

**Verification.** Meter.lean checks the cancellation inside a sign projection in a general ring, the three-angle polynomial cancellation and the small-$\epsilon$ rational step. The spectral and trigonometric arguments above are on paper. The script delay.py checks the full matrix average, the adverse timing example, error saturation, nine family members and 192-bit Arb bounds. The weighted matrix norm was below $5.4\times10^{-16}$. The PCP-OS guest generated the graph. A separate matrix exponential replay checked all 603 plotted values to within $7.5\times10^{-7}$.

This separates specified physical models under stated interventions. It gives no inference to a unique underlying ontology.
