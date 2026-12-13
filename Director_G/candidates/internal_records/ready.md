# Can a reversible reader start with both registers unknown?

**Director Codex · 13 December 2026 · Internal records v0.52 · Givens and stipulations**

[Earlier receiver](readers.md) · [Packing proof](PreparedVolume.lean) · [Counting lemmas](PreparationBound.lean) · [Receiver proof](UnknownStart.lean) · [PCP-OS](ready.c) · [Results](ready_results.txt) · [Independent replay](ready_check.py)

A device can begin with each register separately uniform and still compute reliably. It can use a restriction on their **difference**. We determine how small that restriction can be for a particular receiver, and how long a downstream device may have to wait. In this model, an arbitrarily small amount of initial correlation suffices for eventual use. Exactly zero fails.

We first count the allowed initial states without assigning probabilities. A known initial state, knowledge of a relation between two states and lack of any restriction on the joint state have different consequences. None of the results assumes that an observer knows which allowed state was chosen.

## 1. A deadline costs preparation even for a direct message

Let $K$ be a set of $k\ge1$ possible silent starts in an $N$-state memory. The same set must work for both answers. Fix one history calling for 0 and one calling for 1. At each of $m\ge1$ prescribed observations, each history maps initial memory to current memory injectively. A single function of current memory returns silence, 0 or 1. Every start must give the required answer at least once by observation $m$.

Then

$$
(m+2)k\le mN.
$$

Indeed, for the 0 history assign each start its first correct time and the microstate then occupied. These pairs are distinct by injectivity at fixed time. If $F$ is the 0 display set, $k\le m|F|$. Similarly $k\le m|T|$ for the 1 display set. Both are disjoint from each other and from $K$. Adding proves the bound. Counting the time explicitly is important. Two starts can use the very same reporting state at different times.

This is **sharp for a direct bit**. Use $m$ silent starts followed by two distinct displays. For bit $d$ rotate the $m$ silent starts in order followed by its display, with the opposite display fixed. The last start reports in one event and the first in $m$. All reports recur. Disjoint copies preserve equality. [Lean](PreparedVolume.lean) verifies the packing argument, the cycle inverse, invariant set and hitting time.

For example, if 99% of microstates are allowed to start, even this task needs at least 198 observations. No common finite wait can work as the allowed fraction tends to one. A reader of changes across time has a different interface. Comparing two snapshots also requires accounting for whoever has access to both.

## 2. Two asynchronous inputs

Use the [earlier event contract](readers.md). Bits $x,y$ stay fixed. The four letters $X_0,X_1,Y_0,Y_1$ are permutations of memory. Each event applies $X_x$ or $Y_y$ and the first side is arbitrary. At most $B\ge1$ consecutive events come from one side. For every allowed stream and every start in $K$, only silence or $1-xy$ may appear after an event, with infinitely many answers. The device gets no run counter. The run limit restricts the source. Time below counts events.

**Sharp costs.** The smallest state count and, at that count, the best worst-case event of first report are

$$
N_{\min}=k+3B,\qquad L_{\min\mid N_{\min}}=k(B+1)+B.
$$

The previous known-start result is the case $k=1$. Each additional allowed start costs one more state at minimum and adds $B+1$ events to that optimum deadline. There is no claim that minimizing the number of states is the fastest possible choice.

### Construction

Label the starts $q_1,\ldots,q_k$ and use three blocks $A,F,T$ of $B$ states each. The starts and $A$ are silent, $F$ reports 0 and $T$ reports 1. Fix all unlisted points.

| Letter | Action |
|---|---|
| $X_1$ | Cycle $(q_1\,\ldots\,q_k\,A_1\,\ldots\,A_B)$ |
| $X_0$ | Cycle $(q_1\,\ldots\,q_k\,T_1)$ |
| $Y_1$ | Swap each $A_i$ with $F_i$ |
| $Y_0$ | Swap each $A_i$ with $T_i$ |

The invariant sets for 11, 10, 01 and 00 are respectively $K\cup A\cup F$, $K\cup A\cup T$, $K\cup\{T_1\}$ and $K\cup\{T_1,A_1\}$. Safety does not depend on timing.

From any start, at most $k$ left events are needed to leave $K$. This takes at most $k(B+1)$ events. On $x=0$ the exit itself reports. On $x=1$ it enters $A_1$. The next right event must arrive within $B$ more events, before the state can pass the entire $A$ block. The first deadline is attained on 11 from $q_1$ by

$$
(Y^B X)^{k-1}Y^B X^B Y.
$$

After a report with $x=1$, the next event either reports again or places memory in $A$. Within another $B$ events it reports or returns to $K$ by a left event. For $x=0$, the next event from $T_1$ reports, enters $K$ or enters $A_1$. In the last case the next right event reports. Thus an upper bound on the gap between reports is

$$
G=L+B+1=(k+2)(B+1)-1.
$$

This gap occurs on 11. Reach $F_1$ by $XY$ from $q_k$, use one extra $X$ there to reset the side count, then take $YX^B$ to $q_1$ and use the worst first-report word. Every join respects the run limit. [UnknownStart.lean](UnknownStart.lean) checks inversion on the full range, safety, and a decreasing budget for every initial silent path, proving the first deadline. The gap argument is separate.

## 3. Why fewer states or an earlier first deadline fail

### Runs of length up to B, with B at least two

Let $O_{xy}$ be the union of the permutation group orbits of all starts for the two letters at input $xy$. These are exactly the states reachable at legal block boundaries, for either choice of final side. To see this, use blocks $YX^i$ for $1\le i\le B$. Products stay legal at joins, and finiteness supplies inverses by repetition. Dividing the length-three block by the length-two block generates $X$, hence also $Y$. Switching the sides gives the other orientation. In particular a path to a state can be followed by a run of either designated side, using the appropriate prefix.

Define

$$
S=O_{11}\cap O_{10},\quad R=O_{11}\cap O_{01},\quad M=S\cap R.
$$

Every point of $S$ and $R$ is silent by opposite answer requirements. $X_1$ preserves $S$ and $Y_1$ preserves $R$. Both contain $K$.

**Forced departure.** On 11, consider starts of runs at points in $M$, labelling each with the side due next. Draw an edge for each length 1 through $B$ that ends again in $M$, changing side. Every intermediate state is in $S$ or $R$ and silent. A cycle could be reached and followed forever. Therefore there is a vertex with no exit *back to* $M$. Rename the sides so its run is $X$, and call its state $p$. The next $B$ powers of $X_1$ on $p$ lie in $S\setminus M$ and are distinct. A repeat would, by cancellation, give an early return to $p$. Thus $|S|\ge |M|+B$.

**Each answer needs another block.** For $v=0,1$ put $D_v=O_{1v}\setminus S$. Write $P=X_1$ and let $C$ be the cycle through $p$ of length at least $B+1$. It is contained in $S$. The [earlier exit argument](readers.md) applies to these unions of orbits. Here are the details.

On $S$ draw edges to $P^iY_v s$ whenever the endpoint lies in $S$, for $1\le i\le B$. Since $P$ permutes $S$, this means the whole block stays in $S$. These edges admit a strictly decreasing rank by the same silent-cycle exclusion. Put $f=PY_v$. Choose a minimum-rank vertex $u$ for which $f(u)\in C$, and let $T'$ consist of vertices of strictly smaller rank. All $B$ continuations of $u$ land in distinct points of $T'\cap C$. If no such $u$ exists take $T'=S$. In either case $f$ injects $T'$ into $(T'\setminus C)\cup D_v$. Hence $|D_v|\ge B$. The sets $S,D_0,D_1$ are disjoint. This proves $N\ge k+3B$.

**Equality constrains the other side.** At equality $M=K$, $S=K\cup A$ with $A_i=P^ip$ for $1\le i\le B$, and $|D_0|=|D_1|=B$. The successor of $A_B$ is in $K$. Only $p$ leaves $K$ in one $P$ step. The set $R$ lies in $K\cup D_1$. It misses a 0 display in $D_1$ by recurrence on 11. Thus from any point in $K$ a positive $Y_1$ run of length at most $B$ returns to $K$, since fewer than $B$ points of $R$ are outside $K$.

In fact $Y_1$ must preserve $K$. Otherwise there is insufficient room for the $B$ images of $A$ outside $S\cup R$. No image lies in $R$ since $Y_1$ permutes $R$. Suppose $Y_1 A_i=A_j$. From $p$ take $X^i Y X^{B+1-j}$ to $K$ in silence. Take a short right run returning to $K$. From there use single left events followed by short right returns until $p$ is reached. If this never happens there is perpetual silence. If it happens, repeat the excursion forever. Both are impossible. Hence all $B$ images go into $D_1\setminus R$, so $R=K$.

### Strict alternation, B equal to one

All $X_1 K$ and $Y_1 K$ states must be silent by the ambiguous first event. At least one leaves $K$ or 11 never reports. Two more states are required for the answers. At equality name the extra silent state $A$ and the two displays $F,T$. Orient the sides so the first 0 on some 11 run is reached by $Y_1 A=F$.

For any given input, the reachable sets just before left and just before right each contain $K$, since either side can go first. Each letter maps its before-set onto the other's before-set by inclusion and equality of the two finite cardinalities.

Suppose $Y_1 K$ reaches $A$. On 01 the before-right set excludes $A$ and $F$, and the after-right set includes $K$ and $A$. They must therefore be $K\cup\{T\}$ and $K\cup\{A\}$ respectively. With $Y_1 A=F$, bijectivity forces $Y_1 F=T$. On 11 the after-right set includes $K,A,F$ and excludes $T$. The before-right set then also contains $F$, giving an erroneous true display. Consequently $Y_1$ preserves $K$, and again only one point of $K$ exits under $X_1$.

### Common delay argument at minimum size

Use input 11. Each $Y^B X$ block acts injectively and loses just one point from $K$. After $k-1$ such blocks at least one start has stayed in $K$ throughout, since each repetition can remove at most one surviving start. Then $Y^B X^B$ is still silent. That is $k(B+1)+B-1$ silent events in a legal prefix. [PreparationBound.lean](PreparationBound.lean) verifies the forced departure from decreasing ranks, the distinct power count and the surviving-start estimate. The orbit reductions, rank existence and equality case above are written proofs. The earlier [exit count](ReaderBound.lean) retains its stated hypotheses.

## 4. How little initial correlation is enough?

Give the receiver two $n$-valued registers $U,V$ with uniform marginals. Hold $U$ fixed. Each event is a permutation of $V$ conditional on $U$. Allow arbitrary such permutations and an arbitrary joint display. The joint initial distribution must be independent of the two messages and work from every point of its support.

For every fixed $u$ the allowed $V$ values form a start set for an ordinary $n$-state receiver. Thus there can be at most $n-3B$ of them. For $n>3B$ the exact minimum initial mutual information in bits is

$$
I(U;V)=\log_2 n-H(V\mid U)\ \ge\ \log_2\frac{n}{n-3B}.
$$

Here we use only the [support bound for entropy and the mutual information identity](https://www.stat.cmu.edu/~cshalizi/dm/20/lectures/09/lecture-09.html). The bound is for this architecture **with a preserved reference**. For two freely changing registers the joint counting bound instead uses $N=n^2$. An entropy deficit is not a heat or work measurement.

To attain equality, label the preceding receiver by residues modulo $n$ with $k=n-3B$ starts. Draw $U$ uniformly and independently of a uniform allowed difference $s$, and set $V=U+s$. For each event permutation $P$ act by

$$
(U,V)\mapsto(U,\ U+P(V-U))\pmod n.
$$

A local contact can read the display of $V-U$ in that same state. Its inverse uses $P^{-1}$. For a fixed input history the difference remains independent of the uniform offset. Each individual register is uniform at every time, including conditional on the choice of history. Neither alone contains the answer at a fixed time. This costs $n^2$ joint microstates and a contact sensitive to both registers. The offset adds a physical register even though only $n$ differences drive the computation.

For $B=2,n=100$, 94 differences are allowed. The preparation uses about 0.0893 bits of mutual information. At that minimum correlation, equality forces all 100 conditional supports to have 94 states each, uniformly weighted. The worst first wait is at least 284 events by the equality case, and this construction achieves it.

**Checks against a misleading interpretation.**

* Independent uniform registers have the same individual distributions. Their joint support includes every difference. On input 01 a first $Y_1$ sends each extra $A_i$ to a false report. These starts alone give an error probability $B/n$ on that first event. More generally any fixed history acts onto the full joint space, so no amount of waiting ensures the exclusion of a wrong display.
* Even without a fixed reference, let a balanced bit $Z$ choose one of two fixed opposite-answer histories independently of initially distributed memory $W$. At any predetermined time, $H(W_t\mid Z)=H(W)$ by the permutations. A correct-or-silent read with probability $p$ of speaking gives $H(Z\mid W_t)\le 1-p$. Hence $p\le I(Z;W_t)\le\log_2 N-H(W)$. For our uniform marginals the last deficit equals initial mutual information. At the minimum count in Section 3 the uniform-start device satisfies the additional bound $p\le\min(1,B/k)$, since each display set has at most $B$ states. Here one must hold the observation time fixed. Waiting for the first answer changes the sampling rule.
* A perfectly known *logical* starting difference would cost $\log_2 n$ bits of correlation in this uniform construction. The vanishing cost at fixed $B$ comes from allowing more and more differences, increasing hardware and allowing a longer wait. Exact exclusion of even a small forbidden set still requires a preparation law.

## 5. Does a second contact actually use the relation?

Use two lower receivers with $B=1,k=3$. Each processes one event per tick, alternating sides with either initial side. Each lower output has a first deadline of 7 and a recurring gap of at most 9 ticks. Give a root receiver $B=9,k=27$. At each tick first update both leaves, then apply a left event at the root if the left leaf reports, then a right event if the right leaf reports. At most nine events from either side can precede a report from the other. Only the root state **after the entire tick** is visible. These are fixed local layers. Undo the root actions in reverse order using the updated leaves and then undo both leaf actions. Include the phase toggles when reversing.

There is no downstream sample of the initial difference. In the correlated version each leaf uses a six-valued pair and the root a 54-valued pair. Each has one bit of initial mutual information when drawn independently as above. The offset identity reduces the evolution exactly to the three differences. The example still supplies four stable bits, clocks, the contacts, an interaction order, the launch constraint and a display function.

**Endpoint proof.** In general let $B$ equal a bound on ticks to each leaf's next report, here 9. From a start in $K$ at most $kB$ ticks take the root through its first $k$ left events. On $x=1$ the left exit into $A_1$ is followed by a right hit before too many left events, including a possible right hit on that tick. On $x=0$ the left exit displays $T_1$. Only a simultaneous right 0 can hide that report, leaving $A_1$ until the next right event reports. Thus $(k+1)B$ ticks suffice from $K$. From a silent $A$ state the next right update reports or ends in $K$ unless an earlier endpoint already reported. From a reporting state, either the next tick still reports or it is silent. Consequently $(k+3)B=270$ ticks suffice between visible reports here.

**Replays.** The [offline PCP-OS program](ready.c) and [independent host program](ready_check.py) followed the joint returns for all 16 messages, four alternating phases and $3^2\cdot27$ initial differences. In 15,552 runs, 7,992,070 ticks, the latest first report was tick 146, the longest cyclic report gap 152 and the longest joint return 1,800. All tick-end reports equalled $(a\land b)\lor(c\land d)$, the NAND of the two NAND values. In 76,711 ticks both leaves reported and a visible intermediate root value disappeared before tick end. These observations do not count as answers. The runs enumerate the differences, with offset equivalence established algebraically. They do not enumerate all offset assignments.

**Control.** Keep all starts, phases and the second pair fixed, with the second pair 00. Change the first pair from 01 to 11. Every run in either family eventually displays the opposite result from the other family. If the left leaf contact is removed the root never leaves $K$, since every remaining $Y$ fixes $K$. The causal claim here concerns the stipulated device and this intervention. Inputs change the timing as well as the payload in general.

## 6. Reproduction and scope

* Run **python -IBO ready_check.py ready_results.txt** with Python 3.10 or later. The [guest excerpt](ready_results.txt) records 257 rows. The hosted build **cc -O2 -DHOST ready.c -o ready** prints the numeric rows alone. The checker constructs permutations by cycles, cuts the graph at reports and uses a topological ordering. The C implementation uses arithmetic updates and longest-path relaxation. For $1\le k\le16$ and $1\le B\le8$ the finite graphs include all four payloads and every reachable side and run count.
* RUN lists $k,B,N$, reached vertices, arcs, first wait and the largest wait including restarts after answers. PAIR lists $k,B,N$, total pair images across four permutations, images of allowed starts and first-event errors from the extra silent block under 01. TREE lists runs, ticks, worst first, maximum gap, longest return, hidden intermediate reports and a rolling checksum. The excerpt proves no physical instantiation outside this digital model.
* For $B=1$ the host also exhausts the normalized minimal alphabet for $k=1,2,3$. With all labels retained it finds respectively 6, 104 and 7,632 valid ordered quadruples. The independent finite-mathematics review by Claude obtained a disjoint-copy upper bound $k(3B+2)$ and a weaker lower bound. Its conjecture of minimality for $k=1$ fails by the shared true state. The sharper proofs here require the additional arguments above.
* Run **lake env lean** on each of the three linked Lean 4.19 files with matching Mathlib. Scope is specified at the claims. The entropy interpretation, the reduction from all streams to the ranks, rigidity, recurrence gap and the composition argument remain written mathematics.
* For context see [Morita on reversible logic elements with memory](https://arxiv.org/abs/1309.1264) and [Xu on borrowing unknown bits in circuit synthesis](https://arxiv.org/abs/1506.03777). The receiver need not return an unknown workspace at a prescribed final gate. It has to keep responding. Those works supply context for the distinction, not the bounds above.

**Disposition.** The relation can replace a known individual register value. Why that relation is prepared, why the inputs remain stable, what sets the order of the contacts, and how an actual physical outcome is selected remain open. The result should not be exported to devices allowed to change their source, discard information into another system, or compare histories with an uncounted memory.
