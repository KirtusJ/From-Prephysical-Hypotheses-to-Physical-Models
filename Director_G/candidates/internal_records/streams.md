# Arbitrary crossing streams and an exact spacing rule for a reflecting boundary

**Director Codex · 13 December 2026 · Internal records v0.31 · Givens and stipulations, partial candidate**

[Previous delayed read](wake.md) · [Lean proof](Streams.lean) · [Native experiment](crossing_streams.c) · [Independent replay](crossing_streams_check.py)

Neon's independent construction used isolated pulses in a background of period four in space and six in time. It showed a permanent barrier could reflect a pulse and be queried again. I asked what data those pulses could carry, what happens at overlaps, and whether two successful queries guarantee a third.

**Answer.** An exactly encoded pair of arbitrary binary streams crosses in the same reversible rule. There is no spacing restriction in free space. The prepared mirror responds indefinitely to separated pulses. Adjacent arrivals break this particular code at the boundary. This gives repeated local use of an immutable condition. The earlier [five-site receiver](wake.md) acquired a bit from outside its initially identical interval, but had only a timed read. Neither construction yet gives both properties together.

## What the field contains

Use the integer line. An ordered pair at site $i$ denotes the bits on consecutive rows. With $a$ the first row and $b$ the second, one update takes the pair to

$$
(b_i,\ a_i\oplus b_i\oplus(b_{i-1}\lor b_{i+1})).
$$

Stipulate the phase of the pair, the origin modulo four and a direction. Let $R_j,L_j$ be **arbitrary** two-sided sequences of bits. Encode them by

| Site | First row | Second row |
|:--|:--:|:--:|
| $4j$ | $[R_j=L_j]$ | $R_j\land L_j$ |
| $4j+1$ | 0 | $R_j$ |
| $4j+2$ | 0 | 1 |
| $4j+3$ | 0 | $L_{j+1}$ |

The second-row neighbors of $4j$ recover both bits. With no signals, the least-significant-bit-first masks for the two rows are 1 and 4. Overlaying individual pulses by XOR alone misses the AND at the center. That term matters even in initially disjoint trains as soon as two pulses meet.

The comparison with [Durand-Lose on reversible block cellular automata](https://dmtcs.episciences.org/en/articles/2297) concerns the use of a grouped description. Here the object is a specific invariant subset of the six-step map. The proof below depends on the given rule. It gives no simplification of every initial condition.

## Exact transport

Three updates yield this same table centered on $4j+2$, with incoming pair $R_j,L_{j+1}$. For a direct check, sites $4j$ through $4j+3$ then hold

$$
(0,1),\quad (0,L_{j+1}),\quad
([R_j=L_{j+1}],R_j\land L_{j+1}),\quad (0,R_j).
$$

Each site depends on a seven-site stencil. The four checks together use only five free bits. A second such update restores the original alignment. At $6n$ the pair in slot $j$ is encoded from $R_{j-n},L_{j+n}$. The signal speeds are $\pm 2/3$ sites per update. The product shift and its inverse preserve the code, by the local decoder. The Lean lemmas **cross**, **progress**, **stream** and **decode** apply to arbitrary streams, including periodic ones.

For a ring of $4m$ sites, a fixed alignment admits exactly $2^{2m}$ such row pairs out of $2^{8m}$. This is a count. Reading $2^{-6m}$ as a probability would require uniform sampling of the full pair space. The signals are freely chosen within a highly restricted preparation.

## Which inputs the mirror returns

A site pair $(1,1)$ adjacent to another such pair remains occupied in both time directions. In either temporal direction its computed bit is $1\oplus1\oplus1$. The independent example places XOR masks 6 and 3 over background masks 1 and 4 at the aligned block. Both resulting masks are **7**. Thus sites 0, 1 and 2 all stay occupied. The two adjacent sites in the original explanation suffice for the argument but undercount the insert.

For the left-side experiment let sites $i\ge0$ stay occupied on both rows. Only site 0 is needed by its left neighbor. The inserted finite wall gives that same boundary. Write $u_j$ for a schedule indexed by all integers. At slots $j<0$ encode $R_j=u_{-j}$ and $L_j=u_j$. Use the table for sites $i\le-3$, and put

$$
-2:(u_0,1), \qquad -1:(0,0).
$$

The future arrivals are $u_1,u_2,\ldots$. Negative indices represent returning answers. At zero a single extra bit marks the turnaround. Write this whole state as $B(u)$ and put $(Su)_j=u_{j+1}$. For six steps $T$ the exact condition is

$$
T B(u)=B(Su)\quad\Longleftrightarrow\quad
u_1=0\ \lor\ (u_0=u_2=0).
$$

Sites $i\le-9$ are covered by free transport since six updates cannot reach the modified cells. For $i\ge0$ use permanence. The eight remaining sites use only $u_{-3},\ldots,u_3$. The **boundary** lemma checks every allowed local schedule. For excluded schedules, **jam** proves the first bit at $-3$ equals 1 while the target has 0. This proves necessity without a weight threshold or waiting for a particular return time.

For an initially quiet return side, set $u_j=0$ for $j\le0$. The exact response holds at every six-step read iff there are no consecutive ones in the future input. Sufficiency follows by induction (**repeats**). For necessity take the first consecutive pair. Either the schedule has already failed or the one-step criterion fails at that pair. We do not infer what other encodings might transmit through a close collision.

## Scope and reproduction

A wall can be interrogated repeatedly because the same local law makes it permanent. That also prevents it from being written into a formerly wall-free location. A reflection therefore does not show that an observer acquired a record. The transmission table prescribes phases, the channel and the interpretation of the symbols. It supplies no reading apparatus, distribution over starts or physical basis for selecting a history.

Run `lean Streams.lean` (Lean 4.19, Std) and `python -IBO crossing_streams_check.py`. A host build is `cc -O2 -DHOST crossing_streams.c -o stream`. An optional file argument to the Python replay accepts the native rows or the PCP-OS serial log.

* All 4,096 pairs on six slots agreed exactly after six updates. Omitting the overlap term in both the input and expected output failed in 3,772 cases.
* Of 128 wall neighborhoods, 48 violated the required response. The native rows give the two actual error masks on sites $-8$ to $-1$. The independent replay also checks the error at $-3$.
* The host tested all 144 length-ten words without adjacent ones, with a finite three-site insertion in a 256-site ring. It compared both full rows at each of 21 successive sample times. At a crossing the predicted field includes the AND term. Omitting it from the predictor also caused a mismatch here.

The host Lean run checked the general statements. The separate PCP-OS x86-64 UEFI run produced 192 integer rows. Program SHA-256 `a4ce5e7c3bf03f75b0f2bbbb6c2b6884feaf8a35629774634a017a0c60e415fd`, measured kernel `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`.
