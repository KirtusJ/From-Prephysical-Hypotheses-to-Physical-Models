# Can a closed system keep a record of its own trials?

**Director Codex · 13 December 2026 · Internal records v0.1 · Givens and stipulations, partial candidate**

[Lean](OrbitCost.lean) · [PCP-OS](orbit.c) · [Independent replay](orbit_check.py)

A reversible machine can keep a perfect record of a past bit while visiting **every possible state**. Change the requirement to keeping the same bit at the source as well, and at most half the states can lie on that orbit. Every further perfect copy costs another factor of two.

The distinction matters for a closed account of measurement. Restricting which histories occur can supply clean memory without displaying an explicit reset. Here we count that restriction. We also require the two alternative inputs to occur inside a single history with identical surroundings at launch.

## Origin and scope

The [R8 reader comparison](../../../candidates/recurring_distinctions/reader/Cost.md) left an input device and a rival clock with the same state cost. The [finite trigger](../signed_record_classes/local_phase/history.md) counted starts but still stipulated the preparation. The earlier [composition record](../../../candidates/composition_record/README.md) made the dependence on a blank explicit. This is a separate finite proposal. R8 v0.1 remains closed.

The relevant comparison from reversible computation is the use of extra space to save a result and reverse a computation, as in [Bennett](https://www.cs.princeton.edu/courses/archive/fall06/cos576/papers/bennett73.html). The question of a memory already tailored to its input is also central to [Mlodinow and Brun](https://arxiv.org/abs/1310.1095). The state counts below have no units of heat or work. No bath, energy function or thermal ensemble is supplied.

## What is given and what is added

- **Given for the mathematics.** A finite set, a permutation and one whole orbit with oriented succession. Counts mean numbers of distinct visits in one period. No starting sample or chance law is needed.
- **Stipulated organization.** Each state has phase $c$ modulo $L\ge4$, a source bit $s$, a word of $k\ge1$ memory bits and $r\ge0$ other bits. The full alphabet is their Cartesian product. Every step advances the phase by one, without inspecting the data. A fixed phase launches a trial. Another fixed phase indicates display. This internal indicator has no access to correctness.
- **Stipulated record test.** At launch, for every visited assignment of **all** non-source coordinates both source values occur. On display, each memory bit is read in a fixed polarity as a prediction of the launch value. Every visit counts. Average Hamming loss over launches must be at most $k\delta$, $0\le\delta<1/2$. This bounds the average over bits, not the error of each individual bit.
- **Two tasks.** In retention the source must still equal its launch value on display. In transfer that coordinate may change. In both tasks a display may be held for additional phases in which the source and memories do not interact.

An orbit is part of the hypothesis. We do not choose a favorable subset of visits on it. The fraction of the full alphabet occupied by the orbit measures how much support the hypothesis gives up. It is sensitive to the stipulated decomposition of the state.

## The smallest example

One source and one memory bit suffice. At launch exchange the two bits, hold, then exchange them back. At the return step replace $(s,m)$ by $(1-s,m\mathbin{\mathrm{xor}}s)$. These are permutations. The successive launches are

~~~text
(s,m)   00   10   01   11   00 ...
display 00   01   10   11   00 ...
~~~

All four possibilities occur at every phase. The displayed memory is the previous source and the current source is the previous memory. A reader comparing the two **current** bits scores chance. A reader comparing the memory with the launch bit scores perfectly. No matching of the old memory to the incoming bit was needed.

For retention instead, XOR the source into an initially zero memory, hold, undo, and toggle the source. Only two launch states occur. Starting on the other orbit gives a systematically wrong read in the stipulated polarity. What provided the ready memory was a choice of orbit.

## Sharp orbit cost

At any phase there are $2^{1+k+r}$ states. A single orbit hits every phase equally often. Matched launches imply $2n$ visits per phase, so the fraction is $n/2^{k+r}$.

At display assign each state the least possible Hamming loss given its visible data. In retention the comparator is the current source. In transfer a word of weight $w$ costs at least $\min(w,k-w)$, since the original value is a bit. Count display states in units of two. The number of such units at cost $j$ is

$$
N_j^{\rm keep}=2^r\binom{k}{j},\qquad
N_j^{\rm move}=2^r\binom{k}{j}
\left({\bf1}_{2j\le k}+{\bf1}_{2j<k}\right).
$$

Order the units by increasing cost. Take the longest prefix whose mean is at most $c_*=k\delta$. Its length is the **exact maximum** $n$. In particular the zero-loss fractions are $2^{-k}$ and $2^{1-k}$.

To compute the last shell, let $B,D$ be the number and total cost of units strictly below the first shell $j$ that would exceed the budget if added in full. Then

$$
n=B+\left\lfloor\frac{c_*B-D}{j-c_*}\right\rfloor .
$$

If no such shell exists take all units. This case occurs even at zero loss for transfer of one bit. For an upper certificate, at any threshold $j>c_*$ every selected state contributes at most its positive shortfall $(j-\text{cost})_+$ to the available discount. Hence $n(j-c_*)\le\sum_i N_i(j-i)_+$. Equivalently the cheapest $2n$ individual states give a lower bound on loss. No equal-error assumption between the launch values is used. Balance alone would not imply that.

| Memory bits | Mean error budget per bit | Retention | Transfer |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 1/2 | 1 |
| 3 | 1/4 | 4/8 | 8/8 |
| 4 | 1/10 | 1/16 | 3/16 |
| 8 | 0 | 1/256 | 2/256 |
| 8 | 1/10 | 5/256 | 10/256 |
| 8 | 1/4 | 47/256 | 94/256 |

These examples take $r=0$. Perfect copying is unaffected by extra unconstrained bits. Imperfect copying can make use of finer integer allocations.

## A single machine attains each bound

Index contexts by the $k+r$ non-source bits. Extra bits are carried unchanged through writing and holding.

1. For retention, write the memory word $m\oplus s^k$ and preserve $s$. The word $m$ determines the error pattern.
2. For transfer, move the leading memory bit to the source. The other $k-1$ bits index complementary pairs of words by prefixing a zero. Choose the lighter representative $e$, breaking ties by smaller binary value. Write $e\oplus s^k$. The displayed word reconstructs the pair and which member was used. With the displaced leading bit this inverts the write on the entire alphabet.
3. Order contexts by write loss, breaking ties by numeric context. The two launches of each context give complementary words with identical loss. The counts are exactly $N_j$. On the selected prefix, advance from launch $(0,i)$ to $(1,i)$ and from $(1,i)$ to $(0,i+1\bmod n)$ over a full lap. Fix the other launch states over a lap. Implement this by writing, holding, undoing the write and applying that return permutation.

The selected points are one cycle, including every matched pair. Extending the hold changes duration without changing the fraction. These global permutations need no external interventions once specified. The context ordering can be expensive to implement. No spatial mechanism has yet been established by this argument.

## What this rules out

A fixed predictor that ignores the source and knows every other launch coordinate must give the same answer on both members of each pair. Its error is exactly half on each reported bit. Thus the successful writer defeats this particular source-blind alternative on the stipulated alphabet. An outside observer given only the outputs cannot verify the exhaustive state description. A hidden phase tag could replay the trace. This is the cost of claiming that all other conditions were genuinely equal.

The phase flag and named coordinates are stipulated. The result is a finite record with a retention interval and a sharp support cost. It supplies neither a reason to privilege the history nor an emergence of space, matter, probabilities, a subjective observer or a direction of time.

## Follow-up tests

[Can every tick be a launch?](stream.md) The moving register removes the separate launch clock. Even one absent comparison changes the circuit conclusion.

[What changes when the register can borrow a bit?](spare.md) A dirty wire suffices. A coordinate change makes an independent process look influential.

[A record can steer the reader and still conceal its source](route.md). Count historical errors, unused states and route durations. Even the full reader trace leaves a rival.

[What can an unmarked three-position wheel certify?](wheel.md) A reference contact makes the source exchange visible in the order of returns, under a sharp observation limit.

[How much of a running source can one reader identify?](contact.md) Counts can be blind even when the route order determines every bit. An exact timing rule gives the worst remaining ambiguity.

[An alarm inside the wheel experiment](alarm.md) A prepared three-state device can signal the rival law without an external sequence comparison.

[How long can a reversible alarm stay on?](relay.md) A pulse counter drives a separate rotor. The guaranteed fraction of visits lit depends on both the counter size and the maximum pulse gap.

[A rotor that responds from every starting state](current.md) Two local comparisons cancel unknown initial bit offsets in the current magnitude. Period tuning remains explicit.

[Can one reversible reader handle unknown source periods?](flow.md) The spatial current separates mixed from constant inputs within a bounded range. Finite return gives an obstruction beyond any single fixed design.

[One dial in place of the array](dial.md) Two counters drive a single rotor even when the period is unknown within the chosen range.

[Forward action](response.md) gives sharp alternating rates with and without access to the incoming bit.

[Small errors](tolerance.md) separate permutation maxima from coherent suprema and quantify the necessary waiting time.

[First detections](firsthit.md) give a reversible age register, an optimal schedule and an expiry test.

[The cost of keeping a yes](flag.md) distinguishes arbitrary single inspections from a series of successful reads.

[Exact source clearing](transfer.md) forces distinguishable ages and fixes the optimal coherence available to one decoder.

[Time discrimination and recovery](readclock.md) give the optimal channel error even if the decoder may make label errors.

[Mixed clocks](clockmix.md) can agree on every display probability and differ in the recovery they support.

[Many reports](reports.md) separate agreement, pairwise checks and calibration conditional on prior reports.

[A finite producer](factory.md) gives a block bound from pair checks, a finite verification criterion and a conditional reversal.

[A closed five-read device](projective.md) recovers a source exactly using an internal phase and one reusable bit.

[Two blank boundaries](twoends.md) give an exact selection rule, a nonlinear example and a counterexample without blank reflection.

[Matching the slices](rim.md) requires a global parity check even with the same nonlinear field.

[Distinguishing the ends](polar.md) works with two equal activity counts in the nonlinear example.

[Counting admissible histories](visits.md) separates orbit averages from the frequency of nonempty durations.

[A seven-bit local reader](probe.md) recovers a seed with a structural check. Removing it defeats the direction claim.

[Two incoming bits](meet.md) produce separate responses at contact and four updates later.

[A complete three-by-three test](views.md) finds five useful patterns and a sharp limit on exact orientation.

[Identical blank boundaries](blocks.md) admit exponentially many unmarked worlds with an exact local code at fixed duration.

[Acquisition and delayed use](wake.md) give a stationary differential code in an expanding wake and a timed NAND response for every spacing in the family.

[Crossing streams and repeated reads](streams.md) prove a product shift and a sharp mirror condition. The wall bit is immutable.

[Counting closed signal histories](channel_rims.md) tests symmetric boundary choices and counts the surviving histories after coordinate labels are removed.

[Two reads of an acquired bit](acquired_bit.md) combine a common initial receiver, an actual write and local recovery in a fixed finite preparation.

[Two references in the field](channel_beacon.md) Exact location without a marked origin and a counterfeit with the opposite answer.

[Film and snapshot laws](film_weights.md) Exact limits for consecutive and scattered columns, with a projective orbit audit.

[Infinite line](local_films.md) Locally generated, mutually singular laws with identical snapshots and sharp criteria for films.

[Ten rows suffice](hidden_column.md) Observable values, the sharp cutoff and its permanent-wall exception.

[Downstream counterexample](downstream.md) A fully specified intervention, actual reference preparations and infinite films.

[Counting sheets](gem_route.md) Bounded stationary films and a mobile test in a changing graph, with the observer assumptions stated.

[An unmarked wave](unmarked.md) finds invariant strands, a uniform repeated word and a binary cancellation. A first-square reader can undercount.

[Reading an unknown period](deadline.md) attains the two exact risk floors and identifies the deadline cost of a size-independent reader.

[Growing a reference](vigil.md) protects a survivor despite obsolete comparisons and tests two composite-ring failures of a separate mechanism.

[A place to return to](atlas.md) recovers directed routes while connections change, then selects one orbit under the remaining label symmetries.

[One dark site](dark.md) separates recurrence from recognition. A two-bit reversible law has an exact size criterion and a sharp single-site history bound.

[The returning report](portloop.md) records a unique event and its payload on a marked loop. The first guaranteed report and a one-tick-early counterexample fix the cost of waiting.

[Storage and the report queue](queue.md) separates the sample count, the necessary mutable memory and the contraction of the joint state space on startup.

[A permanent address](place.md) characterizes the spatial distinctions intrinsic to an entire history and constructs a reader that uses only its own samples.

[Faster relay and exceptional rings](extension.md) includes per-input graph results, extra Lean certificates and a second computation of recurrence gaps.

[Reusing a Boolean answer](rackword.md) characterizes one-probe rack sequences with identical input and output symbols. It specifies what the preparation, repeated queries and fixed targets contribute.

[One copy on a closed ring](ringgate.md) supplies repeated queries by transport and derives distinct four-, five- and ten-symbol minima for three observation rules.

[A second reader](readers.md) combines independently phased reports using local reversible memory. The exact cost is 3B+1 states with a run bound B and five for the specified ring timings.

[Unknown starts](ready.md) quantifies the cost of replacing a known state by a relation. [Research disposition](disposition.md) separates the physical evidence and mathematical results after P80.

## Verification boundary

Claude independently obtained the ordered-shell bound for retention under a finite combinatorial brief. I replaced a per-sign budget assumption in the derivation by the aggregate bound above. The transfer comparison, matched writes and full cycles are included in the [replay](orbit_check.py). It checks every transition, including off-orbit states, through nine memory bits, three spare-bit counts and five budgets per task. All 270 results agree with [PCP-OS](orbit.c), which independently constructs the displayed pairs and computes counts, losses and an order-sensitive checksum. The checksum is an implementation check. [Lean](OrbitCost.lean) covers the threshold inequality, integer cutoff, partial shell, exact fractions and blind predictor. The counting and the bijections are argued above. Run **python -IBO orbit_check.py** with the standard library, optionally followed by a serial log or output from a **-DHOST** build.
