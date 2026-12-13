# How many hidden choices does a history need?

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**

[One trial](star.md) · [Lean](History.lean) · [PCP-OS](history.c) · [Independent replay](history_check.py)

A fair bit can conceal one maximally distinguishable preparation from every proper part. Can the same bit do that twice? **Yes if the observer always loses the same plane. No if the observer can vary the missing plane.** The general answer below counts uncertainty in a discrete initial label. A law for drawing a new bit at each trial would be a further assumption.

## Experiment and sharp answer

There are $n\ge1$ trials. Each has a fresh blank pair $AB$ and mixed mediator $T$. A classical label $z$ with probabilities $p_z$ fixes all contact schedules. Given $z$, the output is a **product** of [deterministic mediated preparations](star.md), with no other memory joining trials. Write $\rho$ for their mixture. Compare it to $\mathcal D(\rho)$, where each triple is independently dephased by averaging identity and conjugation by $Q_i=-J_{A_i}J_{B_i}$. Denote trace distance by $D$.

Require full joint contrast $D(\rho,\mathcal D(\rho))=1-2^{-n}$, and identical reduced histories under the specified access. The observer can perform any real joint measurement on the retained factors. The observer may plan the entire pattern in advance.

| Which histories must agree? | Smallest label entropy in bits | Smallest number of positive-weight labels |
| --- | ---: | ---: |
| Every choice of one omitted plane per trial | $n$ | $2^n$ |
| Each of the three choices of the same omitted plane throughout | $\lceil n/2\rceil$ | $2^{\lceil n/2\rceil}$ |

Both minima hold simultaneously for Shannon and min-entropy. Both are attainable. Merely checking each single-trial reduction separately would miss the distinction.

## Proof of necessity

The dephasing average has $2^n$ equal terms, one of which is $\rho$. The other terms each have distance at most one from it. Convexity gives the stated global ceiling. Equality forces equality in every positive-weight conditional product and for every nonempty sign flip, including each individual flip. Thus every trial of every such label has full single-trial distance $1/2$ to its own dephasing.

By the [mediator bound](star.md), some proper part sees distance $1/2$. We can always use **AT or BT**. Indeed the input and every contact preserve total bit parity in the density matrix. After discarding $T$, the real symmetric difference on $AB$ can contain only the two words $Z_A,Z_B$ by parity and sign. Its distance is half the larger absolute single-plane mean. These single-plane tests are already available on $AT,BT$.

Fix one proposed label $z$. With varying access take a witnessing pair on every trial. With fixed access one of the two pairs witnesses at least half the trials, rounded up. Keep $m$ such tests, where $m$ is the entry in the entropy column. The selection may depend on **which atom we bound**. The reader never has to know the label of a particular draw.

For the chosen label the test on each retained pair distinguishes its state from the sign-conjugated state perfectly. Use the positive support of their difference as the hit projector. Sign conjugation exchanges positive and negative supports. On a reduced dephased history all $2^m$ translates of the joint hit projector therefore have equal probability and mutually orthogonal ranges. So the hit probability is at most $2^{-m}$. Before dephasing it is at least $p_z$. Equality of reduced histories gives

$$
p_z\le 2^{-m}.
$$

The reduced conjugations exist here because $Q_i$ factors across planes. A retained factor may square to $-I$, which still gives an involution by conjugation. A partial trace is well defined even for entangling operations, but this covariance argument would then require separate justification. Claude independently supplied the orthogonal-projector argument for the varying case. An initially suggested example using independent uniform mixtures of opposite one-bit states fails the global contrast condition, since that mixture is already dephased. The following constructions establish both upper bounds.

## A construction using only the four mediator contacts

Use the two single-trial states below, with bit $b$ and the second type obtained by swapping $A,B$ in the first.

$$
8\sigma_{0,b}=(I+J_AZ_BJ_T)(I+(-1)^b X_BX_T),\qquad
8\sigma_{1,b}=(I+Z_AJ_BJ_T)(I+(-1)^b X_AX_T).
$$

To prepare type zero, a turn $i\to j$ means $(I-J_iX_j)/\sqrt2$. Apply $T\to A$ once. For $b=0$ apply $T\to B$ twice, for $b=1$ apply $T\to A$ twice. Finish with $B\to T$. Conjugation of the initial projector gives the displayed states. Type one reverses the plane names.

Every state has a definite positive three-plane sign given by its first nonidentity word. The comparison flip reverses that sign independent of $b$. When the type on each trial is fixed beforehand, the $2^n$ global sign patterns have orthogonal supports, even after mixing the bits. This proves full contrast.

Only $BT$ for type zero, or $AT$ for type one, retains a clue. Call it the visible pair on that trial. Its state is $(I+(-1)^b X X)/4$ and the bit can be read perfectly. Other pairs are maximally mixed. Dephasing makes even the visible pair maximally mixed. Thus for any fixed observation pattern, the reduced distance is **exactly** the total variation distance of the bits on the observed visible pairs from independent fair bits. This follows by diagonalizing the orthogonal sign sectors. The unused factors are identical under both hypotheses.

- Independent fair bits hide the full history from every allowed pattern.
- Alternate types zero and one. Use the same fair bit for trials 1 and 2, a second independent bit for 3 and 4, and so on. Every fixed missing plane leaves at most one copy of each bit. This attains the second minimum. In two trials a reader keeping $BT$ then $AT$ can instead compare duplicates. They agree with certainty, versus probability $1/2$ after dephasing.

A **single common flip** of every sign would change the experiment. One fair bit repeated forever in this example hides all proper histories under that comparison. Complementing every observed bit preserves the law. The global ceiling for that comparison is only $1/2$.

## What the existing R8 rule can actually do

[R8, stipulated total ontology candidate v0.1](../../../../candidates/recurring_distinctions/README.md), remains an adverse reference. Its newest address bit reads **01011100** cyclically. Consecutive triples from the eight starts exhaust the binary triples, the [de Bruijn property](https://debruijnsequence.org/db/home). There is a second useful fact specific to this read. Triples at offsets $0,2,4$ give, in start order, $001,111,010,110,100,101,000,011$.

Take a uniformly counted starting phase, feed successive bits into the alternating construction, and start each run with type zero. For a varying reader the best choice keeps all $n$ visible pairs. A fixed reader sees at most $\lceil n/2\rceil$ alternating bits. For either optimum put $k$ equal to that count. The greatest proper-history distance is

$$
\max(0,1-8/2^k).
$$

Indeed the first three selected bits identify the start in both cases. Longer blocks have exactly eight equally weighted possibilities. Shorter blocks are uniform by projection. A reader who retains fewer visible pairs only discards information.

| Read length | Varying access | Fixed access |
| ---: | ---: | ---: |
| 3 | 0 | 0 |
| 4 | 1/2 | 0 |
| 6 | 7/8 | 0 |
| 7 | 15/16 | 1/2 |

**A timing trap.** Driving both the bit and the alternating type directly by absolute phase modulo eight biases the selection. On the even phases the bit is one only once in four. The odd phases have the opposite bias. Ignoring type gives a one-trial proper clue of $1/8$ in trace distance. That arrangement does not implement the experiment above.

There is a finite deterministic alternative. Use the existing second-level address $r_2=t\bmod64$. Begin runs at $0,7,14,\ldots,49$. Each run lasts seven ticks, alternating type by offset within the run. Positions 56 through 63 are idle. The eight starts visit all eight lower phases and their runs are disjoint. Whole-cycle counting **over starts** gives precisely the assumed law. The first level alone cannot provide eight disjoint seven-tick runs in a period. The trigger, wiring, reset inputs and counting convention are added stipulations. The runs are correlated. Knowing one three-bit start determines the next. This construction supplies no fresh entropy, no physical realization of the operations from the R8 rule, and no explanation of why one sign occurs.

## Finite errors

Let the full contrast fall short by $\epsilon$, and let every tested reduction have distance at most $\eta$. In a positive-weight conditional branch with weight $p$, write $d_i$ for the one-trial distance. Retaining only the singleton flips in the nonnegative deficit sum gives $p\sum_i(1-2d_i)\le 2^n\epsilon$. Select $m$ proper tests as before using the best of $AT,BT$ on each trial. If its distance is $\ell_i$, the sign of the reduced difference, zero on the null space, gives a binary effect with hit probability $1/2+\ell_i$ on that branch. Under the dephased history the joint hit probability is $2^{-m}$ by independent sign averaging.

By the one-trial inequality $(1/2-\ell_i)^2\le(1-2d_i)/2$. The product failure bound and Cauchy–Schwarz therefore give

$$
p\le 2^{-m}+\eta+\sqrt{m\,2^{n-1}\epsilon p}.
$$

This estimate can become useless quickly. With separate single-trial estimates replace $2^n\epsilon$ by the smaller of it and $\sum_i(1-2D_i)$, where $D_i$ is the unconditional single-trial distance to dephasing. Convexity gives this second bound directly.

[Lean](History.lean) checks the covering count, finite atom bound, local error reduction, product bound, scalar stability step and disjoint trigger arithmetic. The trace, entropy and preparation arguments remain analytic. [PCP-OS](history.c) constructs four states by integer columns and evaluates observation patterns under three laws, plus the eight starts. [Replay](history_check.py) checks all 1,138 rows, 156 reduced and 12 full density-matrix comparisons, the shared flip and the timing trap. It rejects four corrupted logs. Run **python -IBO history_check.py** with NumPy and SciPy and optionally the serial log or output of a **-DHOST** build. See also [Watrous, chapters 2–3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf) for trace distance and measurement theory.
