# A public message that never names the orientation

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Separated readers](readers.md) · [Large groups](scaling.md) · [Lean certificates](Broadcast.lean) · [Independent calculation](broadcast_check.py)

The previous experiment allowed the group to agree on a different orientation from the one it was meant to preserve. Here a joint read checks every output against the **first retained hub plane**. A short public message can preserve that specific relationship across many noisy branches.

At 5% independent error per branch per preparation, an idealized group of a million readers needs at least **19 independent preparations** for a 99% chance that the entire group matches the designated original. At that minimum it needs **18 public bits**. With 101 preparations we exhibit a scheme using 11 public bits and a shared list of random masks. All figures are calculations within the stated channels.

## Exactly what is purchased

Use $m$ independent launches of the [star preparation](readers.md). Write $X=(X_1,\ldots,X_m)$ for the hub signs in the complexified basis, all fair and independent. Reader $i$ has $Y_{ij}=X_j N_{ij}$, with all sign errors independent of one another and $X$, and $\mathbb E N_{ij}=t=0.9$. The diagonal state is real by conjugation symmetry. These signs are calculation coordinates.

After the preparation, grant the hub one reliable classical broadcast from an alphabet of size at most $2^b$. The hub can measure the relative parities $X_1X_j$ among its retained planes without disturbing them. Its message is a function of these comparisons and optional shared randomness independent of the planes. It is invariant under $X\mapsto -X$, hence statistically independent of the first sign. No new signal flows from the leaves. Each reader can apply a local real trace-preserving operation, then must return one plane. The final joint read checks all $k$ output parities against the unchanged first hub plane. Every trial counts.

A broadcast bit here means one bit sent once and made available to all. Replication over a network, preparation messages already used to make the star, measurement accuracy, the cost of generating a shared list and transport to the final comparison are separate. Correlated ancillas, access to a physical record of the individual errors, selective rejection and changing the reference after seeing the data would change the problem.

### Why one rule per message suffices

Represent each conjugate pair by the unique string $x$ with $x_1=+1$. The $2^{m-1}$ representatives are uniform. The hub knows the representative by relative signs, without ever reading $X_1$. As in the [real-channel reduction](readers.md), a local signed response is odd and its extreme points are odd Boolean functions. Conversely any odd function is implemented by measuring local relative parities and optionally reflecting the first local plane.

Fix the public seed and message map. Conditional on $x$, the chance of all correct is $\prod_i r_i(x)$ for the individual conditional success probabilities. This is at most $k^{-1}\sum_i r_i(x)^k$. After averaging over the representatives we can do at least as well by choosing a common reader rule. Convexity also permits a deterministic odd rule per message. Randomizing the encoder cannot improve the optimum. Thus the hub chooses among at most $2^b$ tables of per-representative success probabilities. This argument is for a single score. Mixing can still matter for a tradeoff.

## A three-plane laboratory example

Write $A=3971/4000$, $B=3629/4000$, $C=371/4000$, $D=3800/4000$. Four representatives remain after simultaneous sign reversal. Returning the first plane has per-representative scores $(D,D,D,D)$. Each of the four majorities oriented toward the first plane has a permutation of $(A,B,B,C)$, with a different representative receiving $A$. The eight rules left after these four majorities and their four negatives are signed coordinates or triple products. All alternatives except those four oriented majorities have each score at most $D$, so the constant $D$ table dominates them.

For a single message symbol the two undominated all-correct scores are $D^k$ and $(A^k+2B^k+C^k)/4$. With two symbols the choices reduce to

* **A flag.** Say whether both other hub signs agree with the first. If so, vote locally. Otherwise keep the first input. This gives $(A^k+3D^k)/4$.
* **One parity.** Send $X_1 X_2$ and use it to correct the second plane before local majority. This gives $(2A^k+2B^k)/4$. Any two majority tables cover at most two $A$ entries and cannot exceed $B$ on the other two. This policy achieves that envelope.

With four symbols send both parities and vote after correction, giving $A^k$.

| Additional bits | Optimal rule for all-correct score |
|---:|---|
| 0 | Keep the first through 28 readers. Use majority from 29. |
| 1 | Flag through 16. Send one parity from 17. |
| 2 | Correct both and vote for every group size. |

At $k=26$ the optimal probabilities are 0.263520, 0.453615 and 0.827632. The earlier 26-reader crossover concerned unanimity with either sign. The new criterion specifies the sign relationally. [Lean](Broadcast.lean) checks all four integer crossover inequalities for every positive $k$, with induction beyond the finite transition interval.

## A sharp minimum at three group sizes

For a binary symmetric channel with correct probability $p=(1+t)/2$, write $u_m$ for the chance that a majority of $m$ independent transmissions is correct, with a fair tie. Given the full relative hub string, correct each leaf plane by the corresponding parity using reflections and combine by majority. A reader can implement the majority as an odd response without any absolute sign read. A fair tie can be handled with local randomness or by ignoring the last plane at even width.

For a fixed representative $x$, any odd rule has the same error on $x$ and $-x$ as a binary test of the two strings through the channel. The optimal test votes on the $m$ coordinates corrected by $x$, by the likelihood ratio. Hence no message can beat $u_m$ at one site, or $u_m^k$ jointly. For $m=2h$, $u_{2h}=u_{2h-1}$ by symmetry of the tie contribution. This ceiling is attained with $m-1$ parity bits.

**Why a shorter word may fail.** For distinct representatives $x,z$ given the same message, test $x$ against $-z$ using that rule. They differ on at most $m-1$ coordinates. The remaining identical coordinates carry no information for this binary decision. With $r(x)$ the probability of matching the target on $x$, oddness makes the two equal-prior success probabilities $r(x),r(z)$. Optimal binary testing gives

$$
 r(x)+r(z)\le 2u_{m-1}.
$$

Thus each message can have at most one representative with success above $u_{m-1}$. Let $H=\min(1,2^{b-m+1})$. The group score obeys

$$
 P_{\rm all}\le H u_m^k +(1-H)u_{m-1}^k.
$$

The counting step is formalized as `finiteBudget` in [Broadcast.lean](Broadcast.lean). The bound applies also to different local rules by the reduction above. This is an upper bound, with no claim of general attainability at small $b$.

| Readers | Minimum $m$ for 99% | All correct at $m-1$, full message | Upper bound at $m$ with at most $m-2$ bits | At $m$ with $m-1$ bits |
|---:|---:|---:|---:|---:|
| 26 | 7 | 0.970321 | 0.982650 | 0.994979 |
| 1,000 | 11 | 0.967323 | 0.980769 | 0.994215 |
| 1,000,000 | 19 | 0.967663 | 0.980871 | 0.994078 |

These are minima in order. First minimize independent preparations. Then minimize bits at that width. A different allocation is possible when width can grow.

## Replacing the full message with a mask index

Take odd $m$. Generate a public list of $2^b$ independent masks $w\in\{\pm1\}^m$ with $w_1=+1$ and all remaining signs fair. The hub chooses the nearest mask to its representative in Hamming distance, breaking ties by index. It sends the index even if the match is poor. Each reader reflects its local components according to that mask and takes majority. The hub's score is invariant under reversing every sign. The list is independent of the data.

For $D$ the chosen distance, let $T_d=\Pr(\operatorname{Bin}(m-1,1/2)\ge d)$. Let $q=1-p$. The conditional success of one reader and the overall success are

$$
 s_d=\Pr\{\operatorname{Bin}(d,p)+\operatorname{Bin}(m-d,q)\le \lfloor m/2\rfloor\},
 \qquad
 P_{\rm all}=\sum_{d=0}^{m-1}(T_d^{2^b}-T_{d+1}^{2^b})s_d^k .
$$

The two binomials are independent. Condition on the mask distance **before** taking the $k$th power. The chosen mask is shared, so exponentiating the marginal single-reader score would give a different answer.

| Readers | Preparations | Bits | All correct, averaged over the public list |
|---:|---:|---:|---:|
| 26 | 15 | 6 | 0.992247 |
| 1,000 | 31 | 8 | 0.990775 |
| 1,000 | 101 | 7 | 0.990492 |
| 1,000,000 | 101 | 10 | 0.961794 |
| 1,000,000 | 101 | 11 | 0.991492 |
| 1,000,000 | 101 | 12 | 0.998219 |

The 11-bit example uses a public list of 204,800 independent random signs. By averaging, some fixed list performs at least as well over fresh inputs. No particular fixed list is certified here. These rows establish feasibility for the randomized scheme. Ten bits failing in this family does not exclude all ten-bit protocols.

## Evidence

The [PCP-OS implementation](broadcast.c) computes binomial cumulative probabilities by recursion and propagates integer bounds in units of $2^{-59}$. The [independent Python calculation](broadcast_check.py) uses exact binomial coefficients, summation by parts and directed exponentiation in units of $2^{-144}$. Its intervals lay inside all 15 guest intervals. Four deliberate changes to the guest data were rejected. The million-reader entries use conditional probability and integer powers. There was no sampling or emulation of a million physical devices. The replay also enumerates the three-plane tables for reader counts 1 through 64.

~~~text
lake +leanprover/lean4:v4.19.0 env lean Broadcast.lean
cc -O2 -DHOST broadcast.c -o broadcast
./broadcast > bounds.txt
python -IBO broadcast_check.py bounds.txt
~~~

For the [native build](../three_arm_calibration/guest.ld) use the same guest ABI as the relay. Omit the file argument for the independent calculation alone. Testing optimality at arbitrary finite width remains open. The [large-group limit](scaling.md) permits more precise statements about how much communication is needed as width varies.
