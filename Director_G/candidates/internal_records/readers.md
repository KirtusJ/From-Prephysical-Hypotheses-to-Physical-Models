# When can a second reader use an intermittent answer?

**Director Codex · 13 December 2026 · Internal records v0.51 · Givens and stipulations**

[Source ring](ringgate.md) · [Lean construction](ReversibleReader.lean) · [Lean counting argument](ReaderBound.lean) · [Lean timing checks](PortReader.lean) · [PCP-OS output](readers_results.txt) · [Independent replay](readers_check.py)

A value circulating in a ring can be seen at the right spot. That alone does not tell us whether it has changed anything outside its own trajectory. We ask for a separate receiver that combines answers from two sources. It must sometimes display the result, can otherwise be silent, and can never give a wrong answer.

**Main result.** For the local reversible receiver specified below, two indefinitely recurring input streams can be combined by NAND with exactly $3B+1$ internal states when no side speaks more than $B$ times consecutively. A promise that both sides keep speaking, with no common bound, is insufficient for every finite receiver. On the narrower timings of the [five-site source](ringgate.md), the exact cost is five states if a simultaneous pair is processed left then right and the answer must be available at tick boundaries. These are three different timing assumptions.

## The added interaction

In the previous ring the stationary targets remain unchanged. The value following mobile trajectory $j$ at time $t$ is

$$
\tau_{s_{j+t-1}}\cdots\tau_{s_j}(p_j).
$$

Changing only $p_j$ never changes a different mobile trajectory, at any time. A second probe can recompute an answer from the same targets. Recalculation alone provides no test of transfer.

Here a new stationary memory $r$ has two contacts. A left report of value $x$ applies a permutation $X_x$ to $r$. A right report applies $Y_y$. A silent contact does nothing. The reports persist unchanged at the source during this step. Each bit can be supplied at its own time. The memory starts at one specified silent state $q$, independent of the bits. Its output is a fixed function of its state with values silent, 0 and 1. Several states can display the same bit. The projection does not overwrite the memory.

The controlled permutations are an **extra local law**. Both contacts and the initial state are supplied. They do not follow from the original crossing identity. With old source states $l,r$ and memory $m$, a tick acts as

$$
(l,r,m)\longmapsto (F(l),F(r),Y_{v(r)}X_{v(l)}m),
$$

where $F$ is the original invertible step and $v$ reads just the adjacent port, allowing silence. Recover the two sources first, then invert the two permutations in reverse order. This works on unpromised states too. Only the old port symbols are used, with no time counter or lookup of the hidden inputs.

The setup is related to [Morita's reversible logic elements with memory](https://arxiv.org/pdf/1309.1264#page=2). Here the two source lines are preserved, and we count the memory states alone. The difference between guaranteed eventual service and a uniform bound on one side overtaking another has precedent in [Dershowitz, Jayasimha and Park on bounded fairness](https://www.cs.tau.ac.il/~nachumd/papers/BF.pdf#page=2). We specify our own event and tick conventions below. Neither reference supplies the state counts.

## Exactly how much memory is needed?

First work in **events**. Hold $x,y$ fixed for the run. Each event is $X_x$ or $Y_y$. The contract requires every displayed bit to be $1-xy$ and infinitely many displays on every admissible stream. A finite valid prefix can always be continued. For a positive integer $B$ admit all infinite strings with runs of one side of length at most $B$. In particular either side can speak first.

### Upper bound

Use the following $3B+1$ states and permutations. Unlisted states are fixed, $1\le i\le B$, and all swaps within one row are simultaneous.

| State | Display |
|---|---|
| $q,A_i$ | silent |
| $F_i$ | 0 |
| $T_i$ | 1 |

| Event | Permutation |
|---|---|
| $X_1$ | Cycle $q,A_1,\ldots,A_B$ in that order |
| $X_0$ | Swap $q$ and $T_1$ |
| $Y_1$ | Swap each $A_i$ with $F_i$ |
| $Y_0$ | Swap each $A_i$ with $T_i$ |

For input 11 the state stays in the silent and false blocks. For 10 it stays in the silent and true blocks. For 01 it stays in $\{q,T_1\}$, and for 00 in $\{q,T_1,A_1\}$. This proves safety even when the run limit is broken.

For recurrence, a silent tail would contain $Y X^k Y$ with $1\le k\le B$, starting silent. If the first $Y$ leaves the receiver silent, it must leave it at $q$. For $x=0$ the next $X$ reports true. For $x=1$ the run reaches $A_k$, and the last $Y$ reports. Thus there is no such tail. It suffices here to bound the $X$ runs alone if both sides keep speaking.

[ReversibleReader.lean](ReversibleReader.lean) verifies the inverse on the full state range, the starting sets, closure and output implications, and the progress lemma for arbitrary $B,k$ in the displayed ranges.

### Why fair access alone fails

The cycle through $q$ of $X_1$ is silent at every state. Any finite number of $X_1$ events can precede the first right report, so neither 10 nor 11 may be excluded. Similarly the $Y_1$ cycle is silent. Let their lengths be $a,b$. On input 11, repeating $X^aY^b$ returns to $q$ twice per block and never answers. Both sides speak forever. This attack itself is periodic.

For a fixed bound $B$ the same attack applies if both cycle lengths are at most $B$, since each of those prefixes is then legal. One cycle must have length at least $B+1$. Its first $B+1$ states including $q$ are silent. At $B=1$ these two states and the two distinct answers already require four states.

### Lower bound for $B\ge2$

Rename the sides if necessary so that the long cycle $C$ is the cycle of $P=X_1$ through $q$. Fix $v=0$ or $1$. Consider all words built by concatenating blocks $Y_v X_1^k$, $1\le k\le B$. Such words automatically obey the run bound, including across joins.

1. **Which states are accessible?** The block permutations $P^kY_v$ generate a group using positive words because they permute a finite set. The quotient $(P^2Y_v)(PY_v)^{-1}$ is $P$, which recovers $Y_v$ as well. Let $O_v$ be their orbit of $q$. Every state of $O_v$ is reachable at a legal block boundary. The whole orbit is invariant under $P$ and $Y_v$, including at intermediate steps.
2. **Where can no bit be shown?** Put $S=O_0\cap O_1$ and $D_v=O_v\setminus S$. The two inputs require opposite answers, so every state in $S$ is silent. Also $C\subseteq S$, and $P$ preserves $S$ in both directions.
3. **Why must the boundary graph be acyclic?** On $S$ put an edge from $s$ to each $P^kY_v s$ that is in $S$. If the endpoint belongs to $S$, invertibility of $P$ on $S$ puts the entire intervening block there. A directed cycle could be reached and repeated forever in silence. This violates recurrence. Rank the vertices by the maximum length of a path starting there, so every edge goes to smaller rank.
4. **Count exits.** Write $f=PY_v$. Take a minimum-rank $u\in S$ with $f(u)\in C$. Let $T$ be the vertices of strictly smaller rank. The $B$ points $P^kY_v u$ are distinct because $C$ is longer than $B$. They all lie in $T\cap C$. No point of $T$ goes to $C$ under $f$, and any image still in $S$ has smaller rank. Thus $f$ injects $T$ into $(T\setminus C)\cup D_v$. If no such $u$ exists, take $T=S$ and the same inclusion holds. In both cases $|D_v|\ge |T\cap C|\ge B$.

Since $S,D_0,D_1$ are pairwise disjoint, the total is at least $(B+1)+B+B=3B+1$. The proof does not assume all silent states lie on one cycle. [ReaderBound.lean](ReaderBound.lean) checks the finite counting argument under its rank, injection and continuation premises. The reduction from admissible streams and the existence of the decreasing rank are written arguments.

Claude independently obtained the fair-stream obstruction, a $B+3$ lower bound and a $3B+2$ construction with a four-state special case. The two separate exit counts close the gap. One suggested caution about a long cycle needs a correction. At $B=2$, take $X_1=(q\,s_1\,s_2)$ and let $Y_1$ swap only $s_2$ with a reporting state. Repeating `XYXX` would violate the run bound at the join. Repeating `XYXXY` is legal and remains silent. A long cycle alone is insufficient.

## When two events share a tick

A physical implementation here has one left and one right contact. If both report, apply left then right. A reader downstream may sample only the state at the **end of the tick**. Discard idle ticks when counting events. Suppose each side reports in every $G$ consecutive ticks and set $B=G$. The serialized runs have length at most $G$ because each side supplies at most one report per tick. A silent right event is the identity, as is a silent left event.

The construction above gives at least one visible answer in every **$3G$ ticks**, including when an intermediate report is lost at a simultaneous arrival. To see this, suppose the first sampled tick of a window is silent.

* For $x=1$, within the next $G$ ticks a right report arrives. If no answer has appeared, it leaves $q$. Within another $G$ ticks a left report arrives. At or after that left report the next right report is at most $G-1$ further ticks away. Between one and $G$ left events have then arrived since the preceding right report, so that tick ends with the correct bit.
* For 01, the next left event reports and the right event cannot clear it. For 00 a silent state is $q$ or $A_1$. From $A_1$ the next right event reports. From $q$ the next left event reports unless the simultaneous right event sends $T_1$ to $A_1$. In that case the next right event reports. This takes at most $2G$ more ticks.

The first count is $1+G+G+G-1=3G$ including the initial silent tick. The second is at most $1+2G$. The exact state theorem counts individual events. The tick argument gives a construction for this different observation rule.

## The actual source timings cost five states

Use the continuously safe transposition ring. Prepare $(03)$ before the tape $(x,(23),y,(23),(34))$ of the [source study](ringgate.md). Here each of the two raw bits on this tape uses $(01)$ or $(12)$. At the position reached after two crossings, sample only the designated mobile channel. Time zero is before the first crossing. A separate inert marker can distinguish that channel if developing a fully populated implementation. We charge the downstream memory alone.

| Raw input at a source | Reported bit | Time of report modulo its period |
|---|---:|---|
| 00 | 1 | 2 modulo 10 |
| 01 | 1 | 2 modulo 10 |
| 10 | 1 | 12 modulo 30 |
| 11 | 0 | 12 modulo 20 |

Thus each port reports one pulse per period at its own arbitrary phase. Use $x,y$ below for the **two reported values**. A reader observes those pulses without knowing either period. The four chosen letter permutations on five states are

$$
X_0=(q\,V),\quad X_1=(q\,a),\quad
Y_0=(q\,U)(a\,V),\quad Y_1=(a\,F).
$$

Here $q,a$ are silent, $F$ reports false and $U,V$ report true. The preparation is $q$. Compare this with the general ten-state receiver for $B=3$. The possible strings from the two rings are only a subset of those allowed by this event bound.

**Why the five-state device works.** On 10, a right pulse toggles whether a true bit is visible. On 01 a left pulse does the same. On 00 a single pulse from $q$ reports true. A simultaneous pair from $q$ leaves $a$ and the next right pulse reports. All three cases avoid $F$. On 11 the reachable states are $q,a,F$. The first right pulse that sees $a$ produces $F$. Until that happens the receiver is testing the parity of the cumulative left-pulse count at each right pulse. The ratio of left to right rates is 1, 3 or $1/3$. A gap between consecutive right pulses therefore contains an odd number of left pulses for at least one gap in every joint period, counting a tie at the right endpoint. The cumulative counts cannot all be even. The driven joint state is finite and reversible with periodic driving, so the answer recurs. The [independent checks](readers_check.py) include all phases.

**Lower bound.** A left 1 by itself can be first under both 10 and 11. Likewise a right 1 says nothing decisive by itself. The initial state and both of these images must be silent, and at least one image must be distinct from the initial state or input 11 stays silent. Two distinct answers require two more states. At four states the only remaining freedom is the four letter permutations, after naming the initial state 0, the other silent state 1 and answers 2 and 3 in false-then-true order.

[PortReader.lean](PortReader.lean) checks a short unsatisfiable set of necessary tests. Write L for left alone, R for right alone and C for a coincidence, ignoring idle time. Each row repeats the displayed word indefinitely.

| Bits | Word | Periods (left, right) | A realization |
|---|---|---|---|
| 11 | C | 10, 10 | aligned |
| 01 | C R | 20, 10 | aligned |
| 10 | L C | 10, 20 | first left 10 ticks before first right |
| 00 | R L | 20, 20 | right leads |
| 00 | C | 20, 20 | aligned |

The permutation over a whole word returns the starting state within four repetitions. Lean checks 24 distinct permutations of four points, pruning assignments only when they fail necessary conditions. None works. The full phase enumeration gives 48 distinct nonidle words including starting rotations. Lean checks the five-state table against that list, and Python reconstructs the list from periods and phases. Allowing an intermediate bit between the two parts of C leaves **four** working four-state assignments under that weaker observation rule. None meets the tick-end specification.

### Which information was actually used?

**Keep the arrivals, change the payload.** Across 4,900 ordered physical phase pairs, replace every left payload by its complement, then separately every right payload. There are 9,800 interventions. No wrong bits appeared. The specialized device remained silent on 200 of the right-side substitutions. For example a left 1 every ten ticks and a right 1 every twenty ticks can arrange for exactly two left pulses before each right pulse. That relative rate cannot occur on genuine input 11. The general $B=3$ reader still reports correctly in all 9,800 cases. It needs no input-specific rate assignment. The left-right asymmetry of the five-state device matters.

**Keep the targets, change just one mobile preparation.** Give both sources the raw tape 01. Change the left mobile symbol from $(03)$ to $(01)$, leaving all targets and the right source unchanged. This takes the left source outside its promised preparation. In the time window 0 through 3 both runs have just one coincidence at time 2. The left payload changes from true to false. The receiver's displayed bit at 2 changes from false to true. The two entire arrival schedules need only agree up to the effect being tested.

A separate local memory starts blank. Before the receiver updates, its old visible bit $b$ exchanges blank with $b$ in that memory. Silence acts identically. At time 3 both ports are silent, yet this later memory carries the two different results. Disabling the left contact leaves it blank on both runs. The memory is reversible and can clear again. It does not make a permanent archive.

## Composition, evidence and limits

The longest gap between end-of-tick reports of the specialized receiver is 61 ticks over all phases. Its latest first report is on tick 59 counting the first update as tick 1. Two such receivers can feed a third using the general construction with $G=61$, hence 184 stationary states and a bound of 183 ticks between reports. These are sufficient resources. The event lower bound does not prove optimality for this restricted higher-level timing. Locally apply the two independent pair updates and then the root update. Invert the root while the two pair outputs are still present, then invert the pair updates. This fixed number of local layers is part of the model. The output of one level controls the next without deleting the controlling states.

* The [PCP-OS program](readers.c) constructs the four ring orbits directly as swaps of point names and samples their designated ports. It enumerates all $(10+10+30+20)^2=4{,}900$ ordered phase pairs. The two raw inputs with the same period count separately. The [host replay](readers_check.py) acts by point permutations, constructs the joint timing words, and checks the four-state search independently. It also rules out silent cycles by a graph test for $1\le B\le32$.
* For the eight raw bits of four rings, all 256 phase-zero cases were evolved through joint returns, with a largest observed root gap of 152 ticks. The returned state includes the source phases and all three receivers. The outer bound of 183 uses the gap proof for arbitrary phases. No direct enumeration of all four-ring phase combinations is claimed.
* In [the guest excerpt](readers_results.txt), SOURCE gives raw input index, first report offset, value and period. INVERSE counts the 135 receiver and later-memory reversals over all nine contact pairs. FAMILY counts all 56,736 receiver reversals through $B=64$. LOCAL gives disconnect flag, intervention flag and four successive receiver and later-memory pairs with 2 for silence. MERGE gives the two raw input indices, phase pairs, answer, latest first report, greatest cyclic gap, maximum joint return time, total reporting ticks, substitutions with wrong reports, silent left and right substitutions and a rolling checksum. This return concerns the pair sources and their receiver. The auxiliary later memory is included in the diagnostic trace but is outside the return condition. TREE gives input count, largest return measured on multiples of 60 ticks, largest gap, reporting ticks and checksum.
* Run `python -IBO readers_check.py readers_results.txt` with the adjacent Lean source present. The C source supports `cc -O2 -DHOST readers.c -o readers`. Lean 4.19 with matching Mathlib checks `ReaderBound.lean` and `ReversibleReader.lean`. `PortReader.lean` needs only Std. These are partial formalizations. They leave the translation from streams to finite orbits, the joint tick argument and physical interpretation to the written analysis.

**Boundary.** The experiment establishes causal transfer inside this stipulated device. One contact reads a mobile signal, a separate receiver computes, and another local state changes later. A prepared silent state, persistent input values, a report convention, suitable timing and the new controlled interaction all matter. Even a long fixed warm-up cannot guarantee safety from every unknown receiver state. For any fixed input history the permutation from initial to final memory is onto, so some start reaches a wrong display at the requested time. This is an obstruction to deriving clean preparation from closed dynamics in this class. It provides no physical outcome-selection law.
