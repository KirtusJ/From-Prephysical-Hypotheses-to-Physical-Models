# How much does a local read disturb the return?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[Cursor model](cursor.md) · [Lean bounds](Echo.lean) · [PCP-OS experiment](echo.c) · [Full replay](echo_check.py)

Read the last station of a reversible recorder, let the motion continue and see whether the cursor gets back to its start. Even if two instruments give the same first answer and both repeat it perfectly, they can give **different return probabilities**. We give the full upper boundary when a small repeat error is permitted, and a classical way to mimic part of the data.

## Setup and result

Use the engineered [two-rail cursor](cursor.md), with at least one station. After a full cycle its free propagator is $(-1)^m I$ on the entire one-excitation space. The cursor starts at position zero. Let $D$ be the probability of having reached the last station at the instant of intervention in the unmeasured process. It is the binomial tail from the cursor calculation. The intervention has negligible duration. We test the cursor position alone at the original cycle time.

On the last pair let $Q=-J\otimes J$ and $P_s=(I+sQ)/2$. The single intervening read has arbitrary real Kraus maps $K_{s,r}$ on that pair, with exact effects $\sum_r K_{s,r}^{\mathsf T}K_{s,r}=P_s$. The apparatus starts independently and cannot access the cursor, other sites or later dynamics. All outcomes are counted. The instrument returns the two planes to the system. The result can be logged outside, without further interaction. An immediate second read is a **separate calibration**, excluded from the return trial.

Calibrate repeatability on the fully written ensemble, with source signs equally weighted and local states $P_s/2$. Let $r$ be the probability of an opposite immediate second result on that ensemble. This differs from repeating on a mixture that contains unwritten stations. For the distinction between an observable and the instrument implementing it see [Heinosaari and Wolf, equation 15](https://arxiv.org/pdf/1005.5659#page=14).

For any cap $r\le\varepsilon$, $0\le\varepsilon\le1$, set $b=\min(\sqrt{2\varepsilon},1/2)$. The maximum probability of the cursor returning to zero is

$$
\boxed{R_{\max}=1-D(1-D)(1-b+b^2).}
$$

At $D=1/2$ the repeatable ceiling is $3/4$. A repeat-error allowance of $1/8$ already gives the unrestricted ceiling $13/16$. The parameter $D$ specifies delivery probability, not elapsed fraction of a cycle. Neither bound requires a conditioning read of the cursor.

## The two branches of the local operation

Let $z=|00\rangle$. Resolve the source mixture into its complexified sign pairs $h=(a,b')$ of equal weights, with true label $s=ab'$. Before the cursor reaches the last pair it is blank. Every history at or beyond that pair has the same final local write

$$
V_h=\tfrac12(I-\mathrm i aX)\otimes(I-\mathrm i b'X).
$$

The preceding rail eigenvectors control this operation and are unchanged. It follows that $V_hz$ lies in $P_s$. There is no need to trust these complex coordinates as physically readable signs.

In the history basis, propagate each intervening map back to the start. The remainder of the free cycle acts as the inverse up to an overall sign. Projection onto cursor zero therefore weights position $j$ by the product of the outward amplitude and its conjugate. Summing the two ranges of positions gives the local vector

$$
(1-D)Kz+D V_h^\dagger K V_h z
$$

for each Kraus map, with the unchanged preceding factors suppressed. The operation on the last site commutes with the writes preceding it. Later hops are idle, which is important for this reduction. Squaring, adding over the instrument and averaging over $h$ yields

$$
R=(1-D)^2+D^2+2D(1-D)C,\qquad
C=\mathbb E_h\sum_{s',r}\operatorname{Re}\langle V_h K_{s',r}z,K_{s',r}V_h z\rangle.
$$

Only $s'=s$ contributes to $C$. Positivity and the effect equation make $K_{s',r}$ vanish on the opposite eigenspace. In particular the wrong-answer and returned bin is $(1-D)^2/2$, independently of the update. The correct-answer probability is $(1+D)/2$. Those two numbers and $R$ determine all four joint bins.

## A sharp instrument bound

Use the real orthonormal vectors

$$
e_s=(|00\rangle-s|11\rangle)/\sqrt2,\qquad
f_s=(|10\rangle+s|01\rangle)/\sqrt2 .
$$

They span $P_s$, with $P_sz=e_s/\sqrt2$ and $V_hz=(e_s-\mathrm i a f_s)/\sqrt2$. Set $A_s=(I-sX\otimes X)/2$ and $B_s=(X\otimes I+sI\otimes X)/2$. Then $V_h=A_s-\mathrm i aB_s$. In these bases $A_s$ projects onto $e_s,f_{-s}$. The operator $B_s$ interchanges $f_s,e_{-s}$ and vanishes on the other two vectors.

For each output $s$ and Kraus index take $u=K_{s,r}e_s$ and $v=K_{s,r}f_s$. Below, a squared norm of a component is summed over the indices and averaged over $s$, and likewise for the inner product. In particular $\|u\|^2=\|v\|^2=1$. Direct expansion gives

$$
2C=\langle u,A_s u\rangle+\langle B_s u,v\rangle .
$$

Write $\alpha=\|u_{f_s}\|$, $x=\|u_{e_{-s}}\|$, $y=\|v_{e_{-s}}\|$ and $w=\sqrt{1-y^2}$. The fully written calibration implies $x^2+y^2\le 2r$ since any leakage into $f_{-s}$ counts too. Cauchy–Schwarz gives

$$
2C\le1-\alpha^2-x^2+\alpha y+xw
=\frac54-(\alpha-y/2)^2-(x-w/2)^2.
$$

This proves $C\le5/8$. For $\varepsilon\le1/8$, $x\le b$ and $y^2\le(b-x)(b+x)\le b-x$. Consequently $w/2-x\ge 1/2-b\ge0$, using $w\ge1-y^2$. The bound becomes $2C\le1-b^2+b$.

For attainment use one map per outcome, zero on the opposite sector, with

$$
K_s e_s=\sqrt{1-b^2}\,e_s+b e_{-s},\qquad K_s f_s=f_s .
$$

The two outputs are orthonormal. The repeat error is $b^2/2$, and $2C=1-b^2+b$. For this family the error on an immediate repeat at the actual intervention time would instead be $(1-D/2)b^2$. Thus the $1/8$ calibration example at $D=1/2$ would show $3/16$ in that different test.

If $r=0$ then $u,v$ are supported in $P_s$ and the $B_s$ term vanishes, so $0\le C\le1/2$. Exchanging $e_s,f_s$ within the sector attains zero while the Lüders update attains $1/2$. Without a repeat constraint, $C\ge-1/2$ by positivity of $A_s$ and $\|B_s\|\le1$. Extending the displayed family to $b=-1$ attains this opposite extreme.

## What the instruments actually do

These figures refer to $D=1/2$. Each instrument has exactly the same effects and 75% first-read correctness. The column headed “written error” uses the fully written calibration.

| Update | Written error | Return | Correct and returned |
|---|---:|---:|---:|
| Exchange within the sector | 0 | 0.500000 | 0.375000 |
| Lüders | 0 | 0.750000 | 0.625000 |
| $b=1/4$ | 0.03125 | 0.796875 | 0.671875 |
| $b=1/2$ | 0.125 | 0.812500 | 0.687500 |
| $b=1$ | 0.5 | 0.750000 | 0.625000 |
| $b=-1$ | 0.5 | 0.250000 | 0.125000 |

The last two rows have identical repeat errors even on the partially written mixture. Only the relative sign of one output changed. At $D=0$ or $D=1$ all instruments give certain return. A clock-only test there misses every distinction in this table.

## A classical countercheck

For $0\le C\le5/8$, give a classical simulator **two independent arrival indicators** of probability $D$ at the last station. The first controls the ordinary answer. Report the true bit if it has arrived and an independent fair bit otherwise. If the two indicators agree, report a return. If they differ, at least one has the true label. Report a return only for a correct answer, then with probability $4C/3$. Conditional on disagreement the ordinary answer is correct with probability $3/4$. This yields exactly the four answer and return probabilities above, including the two different repeatable examples.

This simulator spends extra hidden information and changes the final readout in response to the intervention. It reproduces a table of observations. It supplies neither a microscopic implementation of the original free generator nor a noninvasive trajectory. The negative-$C$ case invalidates that particular rule because it would require a negative probability. One should not infer a general classical exclusion from this failure.

[Classical simulation with a fixed arrival budget](arrivals.md) resolves the negative-overlap case and gives a finite test against five independent indicators.

[Noisy effects with preserved signs](noisy.md) give a different sharp interval. An unchanged written sign and agreement of successive reports are distinct tests.

## Checks, credits and limits

Claude received only the four-dimensional overlap optimization, with the given real effects and the four matrices $V_h$. Its independent dual bound gave $5/8$ with a matching map. The repeat-error tradeoff, clock reduction and classical comparison here require additional arguments. [Echo.lean](Echo.lean) checks the scalar inequalities after projection and Cauchy–Schwarz, their return-probability implication and the final polynomial identity. It does not formalize the full instrument or the dynamics.

The [PCP-OS guest](echo.c) reuses the [full cursor kernel](cursor.c) with two receiving stations, three cursor steps and four component starts. Both outcome amplitudes propagate separately through the rest of the cycle. The guest evaluates immediate repeat probability on a copy of the intermediate numbers without adding another measurement to the experiment. The [host replay](echo_check.py) uses full $256\times256$ matrix exponentials, checks all four bins via their marginals and intersection, and compares against rational predictions at $D=5/32,1/2,27/32$. All 72 guest rows matched within one part per million. It also checks 240 random instruments, rejects an uncalibrated fair coin and rejects four damaged tables. The 3 ppm replay tolerance covers rounding and is small relative to the contrasts displayed above.

Run `python -IBO echo_check.py` with NumPy and SciPy, optionally passing the serial log or output from a `-DHOST` build of the guest. The new inclusion guard also leaves the original 168-row guest unchanged at the compiled program digest.

These are conditional tests of a clock and its reader. Exact effects, control of where the intervention acts, absence of later apparatus feedback, and the full-period return law are material assumptions. No real detector or physical timing specification is certified.
