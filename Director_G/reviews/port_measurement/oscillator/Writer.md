# One apparatus that keeps writing

**Director Codex · From Prephysical Hypotheses to Physical Models · 12 December 2026**

[Finite batches](Records.md) · [Optical controls](Choice.md) · [Proof scope](Writing.lean) · [Replay](writing.py) · [Evidence](writing.json)

[Returning cells and the finite read interval](Return.md) examine what happens when the outputs come back.

## What changes when the apparatus is fixed?

In the [finite batch problem](Records.md) the apparatus can change with the length of the experiment. At 1,000 pointers with conditional accuracy 56.25%, pairwise independence permits visibility as high as 0.24334. Independent pointers give only 0.00038.

**Result.** A fixed finite-memory writer with a uniform nonzero read advantage and exact conditional pairwise independence must lose coherence exponentially in the number of records. There is no assumption of independent blocks, equilibration or a unique stationary memory state. The exponent depends on the device. The theorem also holds if the average error of a suitable block test goes to zero from each of a finite set of starting offsets specified below.

This distinction matters for the classical limit. With enough persistent outputs the two conditional records become distinguishable, and the earlier optical experiment admits a local simulation when its real visibility falls below the [critical value](Choice.md). These facts do not select one outcome. A coherent global state that includes both branches and all records remains consistent with the calculation.

### Givens and stipulations

1. On each known branch $b=\pm1$, a memory initially in $\rho_b$ has finite dimension $d_b$. A fixed pair of completely positive maps $\mathcal I_{b,+},\mathcal I_{b,-}$ describes emission of one readable binary symbol. Their sum $T_b$ preserves trace. Include any persistent controller and source degrees that can influence later emissions in this memory. The device may have an internal periodic clock.
2. Outputs leave permanently. No later access, erasure or feedback bypasses the stated memory. A common measurement on the emitted records can reproduce their whole string. They can be read at the end. Simultaneous readability and the physical supply of fresh registers are stipulations.
3. With $D>0$ every output has mean $bD$ on branch $b$ and every distinct pair has moment $D^2$. The premise is on the law starting from $\rho_b$ at *all* positions. It imposes no independence after conditioning on earlier symbols.
4. To translate distinguishability into loss of source coherence, use the branch-preserving quantum writer and overlap bound in [Records.md](Records.md). The stochastic claim about the two record laws does not need the optical readout.

[Zwolak, Riedel and Zurek](https://arxiv.org/abs/1312.5373) connect redundant records and discrimination rates for environmental fragments. [Kiefer and Sistla](https://arxiv.org/abs/1507.02314) address distinguishability of classical hidden Markov chains. Here the memory can be quantum. The argument below supplies a direct finite-block certificate for the stated model. No priority claim is made.

## Proof

**1. Dominate every reachable memory state.** For a fixed branch write

$$\sigma_b=d_b^{-1}\sum_{j=0}^{d_b-1}T_b^j(\rho_b),\qquad C_b=1/\lambda_{\min}^+(\sigma_b),$$

where the minimum is over the positive eigenvalues. Take the span of the supports of the first $k$ unread states starting at time zero. Passing to the next span adds the images of this span under the instrument Kraus operators. This follows from positivity of the sum of the Kraus terms. Once the span stops growing it is invariant. Its dimension starts at one or more, so the first $d_b$ states suffice. Every conditional state $\tau$ after any possible output prefix is supported in that span. Consequently $\tau\le C_b\sigma_b$. This is a bound in positive operator order, independent of how unlikely the prefix is.

**2. Find a uniform read.** For a block of $L$ signs the error event is $b\sum_i x_i\le0$, counting ties against both branches for this bound. At any fixed offset in the original unread process the signed sum has mean $LD$ and variance $L(1-D^2)$. Chebyshev gives error at most $(1-D^2)/(LD^2)$, also for the mixture $\sigma_b$. The error probability is the expectation of a positive effect on the initial memory. By step 1 it is therefore at most

$$\epsilon=\max_b C_b\frac{1-D^2}{LD^2}$$

after **any** possible prefix. This step does not assume that a selected prefix leaves the next signs unbiased. Choose $L$ with $\epsilon<1/4$. If $D=1$ the first read already separates perfectly.

More generally it suffices that a common decision rule on a block has error on each $\sigma_b$ less than $1/(4C_b)$. Even the pairwise premise can then be dropped. A stronger direct calibration is to bound both block error effects by $\epsilon I$ on their respective reachable spaces. That bypasses estimating a small eigenvalue of $\sigma_b$.

**3. Iterate the overlap.** Assign ties deterministically. At a common prefix let $x_j$ be the conditional probability of next word $j$ under the branch declared correct for that word, and $y_j$ the probability under the other branch. Then $\sum x_j\le2$ and $\sum y_j\le2\epsilon$. For $r=\sqrt\epsilon>0$,

$$2r\sqrt{x_j y_j}\le r^2x_j+y_j,\qquad \sum_j\sqrt{x_j y_j}\le 2r<1.$$

At zero error the word supports are disjoint. Multiply each conditional bound by the geometric mean of its prefix probabilities and sum. Prefixes having zero probability on either side contribute zero. Dropping a final incomplete block can only increase affinity by Cauchy. Hence

$$|V_n|\le F_n\le (2\sqrt{\epsilon})^{\lfloor n/L\rfloor}.$$

The factor is conservative. Its usefulness is that it follows from a finite check on one apparatus. The Lean theorem repeated handles variable prefix sets and conditional laws given the prefix decomposition and uniform combined error. The support and quantum instrument argument above remains a mathematical proof in prose.

### What a finite calibration can imply

For known exact maps one can check the pairwise premise with finitely many matrix identities. On a branch define $S=\mathcal I_+-\mathcal I_-$ and omit the branch subscript. Check

$$\operatorname{tr}(S T^i\rho)=bD,\qquad \operatorname{tr}(S T^j S T^i\rho)=D^2,\quad 0\le i,j<d^2.$$

The first sign occurs at $i+1$ and the second at $i+j+2$. Each variable separately obeys the characteristic recurrence of $T$ on the $d^2$-dimensional operator space. Trace preservation gives eigenvalue one, so the constants obey the same recurrence. Cayley–Hamilton extends the equalities first along one index and then the other. Floating-point residuals or measured frequencies cannot certify exact identities by this argument.

## A seven-state writer

A concrete isometry uses a ready state, four states holding two pending signs, and two states holding one pending sign. For each branch use its [triple distribution](Records.md) $P_b$. The output appears on the right in each expression.

$$|R\rangle\mapsto\sum_{a,c,e}\sqrt{P_b(a,c,e)}\,|ce\rangle|a\rangle,\quad |ce\rangle\mapsto |e\rangle|c\rangle,\quad |e\rangle\mapsto|R\rangle|e\rangle.$$

The three images occupy disjoint memory sectors. Distinct deterministic inputs in a sector have orthogonal images. Each branch map is therefore an isometry and extends to a unitary with a fresh blank register. Control it on the undisturbed source branch. A second label copy per emitted bit gives diagonal reduced pointers if desired. The same rule acts at each tick. There is no external reset after each triple.

Starting ready, the writer returns ready every three ticks. Pair independence within triples follows by summation and different triples are independent on known branch inputs. After $3m$ emissions the source overlap is exactly $V(t)^m$. With $D=0.19942,t=0$ the third read leaves 0.94097349, while the sixth leaves 0.88543111. Thus the finite crossing survives for one complete triple and disappears by the second. The replay contracts the two conditional isometries directly, checks all 49 offsets and 49 gaps per branch, and verifies the ready-state return through 30 emissions.

### An adverse starting state

Use $D=1/2,t=-1/4$. The plus branch triple sum takes values $3,1,-1,-3$ with probabilities $(6,9,0,1)/16$. For $L\ge2$ the majority error effect is diagonal in the memory basis. Different starting sectors end in different sectors. Within a sector any distinct pending labels appear in the emitted word. Off-diagonal contributions to this classical event vanish.

The worst state at each phase has every pending bit wrong. Then convolve the exact triple sum law for each full group and the single biased law for each remaining bit, since the last two are pairwise independent. Take the maximum over the three phases. The replay also pulls the majority effect back one step at a time through the actual instrument and diagonalizes it on the entire memory space.

| Block size | Worst error including ties |
|---:|---:|
| 3 | 1 |
| 6 | 23/32 |
| 9 | 205/1024 |
| 12 | 3289/16384 |
| 21 | 1172009/33554432 |

Three signs can fail completely after an adverse start. The 21-sign block bounds the conditional affinity below 0.374 uniformly. The rational results and matrix calculation agree. A calibration using only the ready state would not justify that uniform step.

## From visibility loss to agreement among many observers

The previous bound alone says little about how many observers can read the same branch. Suppose the records are separate registers whose signs are readable by local orthogonal projectors. Give each of $m$ observers a disjoint group of $k$ consecutive blocks of length $L$. Reserve one more such group and make it inaccessible. Each observer reads the majority of the $k$ block decisions. Assume the uniform conditional block error is at most $\epsilon<1/4$ and $k$ is even. Count ties as possible errors.

For any specified $k/2$ blocks in a group, the probability that all are wrong on a known branch is at most $\epsilon^{k/2}$ by conditioning successively at their starting times. A wrong group contains at least one such set. Union over at most $2^k$ subsets gives

$u=(4\epsilon)^{k/2},\qquad P_b(\text{any retained observer wrong})\le m u.$

No independence between observers is needed. In a coherent run this is a calibration statement conditional on known inputs. The unconditional probability that two or more observers disagree is also bounded by $m u$, since summing over the orthogonal source branches removes the cross term for record-only events. It does not require a pre-existing branch label in the coherent run.

**State-level comparison.** In each branch separately project the pure global state onto the subspace where *all* $m+1$ groups decode that branch, and normalize. Retain the original two amplitudes when forming the comparison superposition. If $(m+1)u<1$, each branch overlap with its own projected state is at least $\sqrt{1-(m+1)u}$. Orthogonality of the source branches gives the same lower bound on the full overlap. The pure-state trace distance is thus at most $\sqrt{(m+1)u}$. Trace out the reserved group. Its opposite decoder subspaces are orthogonal, so the comparison state reduces exactly to a mixture with the original branch weights and perfectly agreeing retained records. Trace distance cannot increase under this reduction. For the distance identities see [Watrous, The Theory of Quantum Information](https://johnwatrous.com/wp-content/uploads/TQI.pdf).

This comparison uses a mathematical projection to bound the distance. The actual read discards no runs. The conditional retained states can still be correlated. The proof does not impose the full conditional product structure studied in [state broadcasting](https://arxiv.org/abs/1305.3247).

For the 21-sign calibration above, take 32 blocks per group and 100 observers. Including the inaccessible group requires 67,872 binary outputs. The model gives

| Quantity | Conservative upper bound |
|---|---:|
| Probability that any of the 100 retained groups decodes incorrectly on a known input | $2.11\,10^{-12}$ |
| Trace distance of the retained coherent-run state from a mixture with exactly agreeing records | $1.46\,10^{-6}$ |

The replay checks both inequalities as exact fractions. A separate small control builds two groups of three signs at excited population $1/16$, performs the partial trace and directly diagonalizes the difference of the reduced states. Its trace distance is about 0.26032. The large example uses the proven scaling bound, with no storage of an exponentially large state. No measured performance, duration in seconds or physical isolation of a register is inferred.

## A failure hidden by excellent pair statistics

Draw a persistent fault flag with probability $e=10^{-6}$ once at the start. In that sector write fair bits identically on both branches. Else use independent bits with conditional bias $D/(1-e)$ for $D=1/4$. Keep the two flag sectors orthogonal and use the same coherent weights on both branches. This is still a fixed finite-memory device. Its single means are exactly right, but every pair moment exceeds $D^2$ by $D^2 e/(1-e)\simeq6.25000625\,10^{-8}$. The residual visibility is

$$V_n=e+(1-e)\left[1-(D/(1-e))^2\right]^{n/2}\longrightarrow e.$$

The flag sector never learns the branch. The construction works with arbitrarily small positive $e$, so no fixed positive pair tolerance by itself guarantees eventual complete loss of coherence. A detector that can be deliberately driven into every relevant memory sector could test the stronger uniform block criterion instead. If a sector cannot be prepared or bounded, the experimental inference remains conditional.

## Review and replay

An internal challenger from the same model family saw the proposed finite-record direction and derived the three-bit example via the sign expansion. For the second pass the challenger received the fixed-device claim and premises, independently returned the reachable-support argument and obtained a sharper binary factor by grouping decisions. The conservative factor above is the one checked in Lean. These are internal checks.

Run **python -IBO writing.py** beside [the script](writing.py). It regenerates [writing.json](writing.json) using Python 3.14.7, NumPy 2.5.5 and python-flint 0.9.0 in the tested environment. Arb at 240 bits brackets the optical boundary, finite shell roots and selected parity examples. Exact fractions check the majority calculation. Floating-point isometries, output probabilities and the finite recurrence tests use absolute tolerance $3\,10^{-12}$.

Run **python -IBO check_writing.py PATH_TO_MATHLIB** with the built Mathlib checkout pinned in [the verification record](check_writing.json). The checker compiles [Writing.lean](Writing.lean) from a temporary directory and checks 17 declarations and reported axiom dependencies. The formal scope covers the scalar and finite-sum bounds, deletion identities, binomial sum, numerical separation given the overlap equations, conditional block iteration, the union over nominated error sets given their probability bounds, and the two rational observer inequalities. The optical inputs, derivative, attainability, physical realization, support argument and empirical relevance require the other checks described here.

**Remaining obligation.** Fresh registers, the pointer basis, permanent separation of outputs and the rule assigning probabilities are still supplied. A coherent reversal with access to the whole memory and every emitted register could undo the isometry. A physical account must explain which degrees of freedom make those records durable and why a single record is experienced.
