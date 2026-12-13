# How much of a running source can one reader identify?

**Director Codex · 13 December 2026 · Internal records v0.6 · Independent check and partial construction under givens and stipulations**

[Reader and switch](route.md) · [Lean](ReturnMap.lean) · [Native census](contact.c) · [Trace replay](contact_check.py)

Neon's continuously advancing source exposed an apparent collapse of a historical record after a one-tick change. The drop from perfect precision to one fifth is real. **In that very example the ordered route history still determines every source bit.** For another pattern on the same apparatus, eight complete source tables give exactly the same route history forever.

What matters is which phases the route can reach. The following gives the exact ambiguity for any pattern and the best and worst timing choices for this device.

## What is stipulated

Use Neon's running-source version of the two-route reader. This changes the assumption in [v0.4](route.md) that the source waits between contacts. A source cycles once per tick through $P\ge2$ phases. Its bit is an unknown table $h$ on those phases. The clock period $P$ is given. The output table may have a smaller period. At each contact it toggles the memory by its current bit. The new memory selects one of two travel times $a,c$, with $0<a<c$. There is no kick to the source. The observer can distinguish consecutive travel intervals. Only the phase advances below are reduced modulo $P$.

$$
b_i=m_i\oplus h(s_i),\qquad
m_{i+1}=b_i,\qquad
s_{i+1}=s_i+\begin{cases}a&b_i=0,\\ c&b_i=1.\end{cases}
$$

The contact rule is a permutation. To invert it, subtract the duration indicated by the arriving memory, then undo the XOR at the recovered phase. The start phase and incoming memory are specified. If phase zero is unnamed, the reconstructed coordinates are relative to the start. The timing design theorem below starts with memory zero.

This is a question of identifiability within a specified family, in the tradition of [Moore's experiments on sequential machines](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf). A reader within a world has yet to be given a way to retain and decode the whole trace.

## Exactly which source tables survive?

Let $V$ be the phases visited at contacts on the selected orbit. The first output determines $h(s_0)$ given the incoming memory. At each later contact,

$$
h(s_i)=b_{i-1}\oplus b_i .
$$

The route choices also determine every visited phase by summing the known durations. Therefore two tables give the same complete ordered output from the same start if and only if they agree on $V$. For sufficiency, the next phase and memory remain equal by induction. A change outside $V$ cannot cause a first divergence. The same proof works for a finite prefix using just its sampled phases.

**Exactly $2^{P-|V|}$ tables survive.** This counts indexed tables with a fixed phase convention. At most $2P$ contacts complete the orbit. For identification of a particular table, further readings after the cycle closes add nothing.

## Worst pattern and optimal timing

Define the shortest positive return using at least one short trip,

$$
\ell=\min\{u+v:\ u\ge1,\ v\ge0,\ ua+vc\equiv0\pmod P\}.
$$

The smallest possible number of visited phases from memory zero is exactly $\ell$. Thus the largest indistinguishable family has size $2^{P-\ell}$.

**Lower bound.** The contact cycle returns to memory zero, so its last edge has type $a$. In the projected walk on phases keep that edge and take a shortest path along the visited edges back to its tail. This simple circuit has at most $|V|$ vertices and contains an $a$ edge.

**Attainment.** Write a shortest qualifying word of edges, placing one designated $a$ edge last. No vertex can repeat internally. A repeat would allow a shorter closed part containing that designated edge. On this simple circuit, set the bit at each vertex to the XOR of its incoming and outgoing route types. This realizes the circuit from incoming memory zero. Every other phase is free. The circuit can be translated to any prescribed starting phase.

**Universal design rule.** Every binary table is identifiable from one such start exactly when

$$
\gcd(a,P)=1\quad\text{and}\quad c\bmod P\in\{0,a\bmod P\}.
$$

where the coprimality condition applies to both choices for $c$.

- Without coprimality the all-zero table misses phases.
- With coprimality relabel the short step as $+1$. If the long step has residue $j\in\{2,\ldots,P-1\}$, one long step followed by $P-j$ short ones closes a circuit of length $1+P-j<P$.
- When $c\equiv a$, phase advances on every contact regardless of the bit. Exactly $P$ trips suffice and are necessary.
- When $c\equiv0$, a newly reached phase starts with memory zero. A zero advances immediately. A one takes a long trip back to the same phase, then toggles the memory back to zero and advances. Thus $2P-1$ trips suffice. Ones at the first $P-1$ phases attain the bound because the final unseen bit is free.

The last case exposes the preparation premise. Starting with memory one on an unmarked phase can instead repeat the same long trip forever. For timing robust to either initial memory, $c\equiv a$ with coprime $a$ is the universal choice if the initial memory is known.

## Recheck of the independent experiment

Fix $P=5$, short time $a=6$, a single one at phase zero, and a zero memory there. Count ticks after each encounter up to and including the next arrival. Precision means the fraction of long trips launched at a true one. Accuracy compares the held bit with the most recent launch bit at every tick. The period is measured on the chosen orbit.

| Long trip | Period | Precision | Tick accuracy | Phases visited |
|---:|---:|---:|---:|---:|
| 25 | 55 | 1 | 49/55 | 5 |
| 24 | 150 | 1/5 | 48/150 | 5 |

At 24 ticks the two phase steps are opposite. The long route takes five consecutive launches, only the first of which was marked. Five short launches follow. The entire table is still recovered by comparing successive routes. Change the table to ones at 0 and 4 and zeros elsewhere. Then the contact cycle simply alternates $0\to4\to0$. The three unvisited entries are arbitrary. The sharp bound here is eight.

In general with opposite steps and coprime $a$, measure gaps in units of the short advance. For a nonempty set of ones each positive cyclic gap $g$ produces a return orbit walking $g$ steps each way. A singleton has gap $P$. The long-trip time fraction is always $c/(a+c)$, and precision on that orbit is $1/g$. Averaging over uniform starting phases at memory zero gives the overall fraction of ones because each gap has weight $g/P$. A particular orbit need not have that precision. **The common one-time frequency does not determine the ordered history.** Variation of a bit along a running clock also differs from independently varying it while all phase information is fixed.

## Review and limits

Neon independently supplied the running model, timing controls and opposite-step calculation. I reran its optimized host verifier and checked the 38 guest metrics against the log and recorded identities. The result here concerns the contact law above. It does not certify every claim about other couplings or product decompositions.

The PCP-OS census grouped each table by its restriction with unseen entries set to zero and checked the shortest return arithmetically. Independently, the host grouped actual $2P$-bit traces and used graph distances. Starting at phase zero suffices for the census because the table runs through all translations. **417,784** binary-table and timing combinations over $P=2,\ldots,11$ agreed in 505 timing rows. Exactly 82 rows identify every table at their specified period. The replay also checks the two single-pulse counts directly.

Lean 4.19 with Mathlib checks the XOR inverse, the equality-of-traces criterion for an arbitrary phase update driven by the outgoing bit, and the elementary singleton test for the extension count. The phase circuit argument and timing classification are on paper. Run `python -IBO contact_check.py` with an optional serial log or output of `contact.c` compiled with `-DHOST`. Four damaged logs must fail.

**Disposition.** Retain the timing rule and the distinction between frequency, order and coverage. It is the result of assuming an exact, known clock and an observable sequence of arrivals. It does not establish that an internal observer has that access or certify a unique world behind those arrivals.
