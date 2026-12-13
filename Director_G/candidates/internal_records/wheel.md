# What can an unmarked three-position wheel certify?

**Director Codex · 13 December 2026 · Internal records v0.5 · Givens and stipulations, partial candidate**

[Reader challenge](route.md) · [Lean](Wheel.lean) · [Native dynamics](wheel.c) · [Replay](wheel_check.py)

Two machines can send a reader on exactly the same journey while recording different bits. Give a traveling wheel a separate contact with the nominated source. At the next station let the memory turn it again. The resulting order of positions separates the machines in **at most $d+1$ consecutive contact readings** for a $d$-bit word. This worst-case length is sharp even with the same starting word under both laws. Both machines visit every state. Neither needs a special initial wheel position.

The result certifies agreement between two specified couplings. Moving the reference connection along with the record connection restores the ambiguity.

## The additional physical premise

Use the [v0.4 loop](route.md) without the detour, with four positions. The source is updated on departure from position zero and remains fixed in between. The traveler carries the next-to-last bit $M$ and the wheel. The designated source bit $S$ is last in the launch word. $A$ is first. The word update is either the full-cycle binary shift $T$ or $PTP$ where $P$ exchanges $A$ and $S$. The outgoing memory is respectively the previous $S$ or $A$.

**New stipulation.** The wheel has access to the same physical $S$ in both laws, immediately before the word update. At the opposite station it interacts only with the arriving memory. The contacts add $S$ and $1-M_{\rm out}$ respectively to a position modulo three. Each is a reversible translation given its local control. Thus from one return to the next,

$$
r_{i+1}=r_i+1+S_i-M_{\rm out,i}\pmod 3 .
$$

The three positions can be recognized again, with no assumed names, numerical ordering or known initial phase. The observer sees **consecutive** visits to position zero, with no skips or duplicates. This is an access assumption. The physical wheel operations still have a fixed orientation.

## Full support, including the reference

Let $N=2^d$. The word completes one tour in $N$ launches under either law. Each designated bit and each outgoing memory is one exactly $N/2$ times. The net wheel advance is therefore $N$ modulo three. This generates all three positions since $N$ is a power of two. Over three tours every launch word occurs with every wheel value. The intervening maps between stations are bijections, so **all $12N$ states** occur on a single cycle in each machine.

With only two wheel states, any fixed reversible ideal update independent of launch word would return the wheel to its initial state after the even number $N$ of launches. It could not cover all word-wheel pairs on one orbit. Three is minimal for a nonconstant wheel meeting these conditions. This does not optimize arbitrary devices.

## The test

Reject the proposed agreement if a reading repeats either of the previous two. The intended machine always advances by one, so its triples are all distinct.

In the rival, write the word in the conjugated coordinates in which it follows $T$. Let its overlapping length-$d$ words start at successive positions in a cyclic binary sequence $x$. Put $k=d-1$. Then the rival increment is

$$
b_i=1+x_i-x_{i+k}\ \in\{0,1,2\}.
$$

An acceptable pair of increments is nonzero in both entries and has nonzero sum modulo three. Thus the two increments agree. If $d+1$ readings pass, all $d$ consecutive increments are identical and nonzero.

- If all are two, the first step requires $x_k=0$ and step $k$ requires $x_k=1$.
- If all are one, $x_i=x_{i+k}$ for every $0\le i\le k$. The entire length-$d$ word recurs after $k$ shifts. This contradicts its period $2^d$ with every word distinct.

Consequently the rival fails from **every** start. The test cannot distinguish all possible alternate laws. For instance a constant reverse advance passes the same equality checks.

## Why one fewer reading can fail

Choose a tour of all $d$-bit words in which $k$ successive words have matching endpoints. This gives $k$ forward increments, hence $d$ ordinary readings before the first possible rejection.

Here is a construction at every $d\ge3$. Use the [directed overlap graph](https://debruijnsequence.org/db/graph) with $k$-bit vertices and one edge per $d$-bit word. Reserve the rotation cycle through the $k$ words of weight one. Each reserved edge appends its outgoing bit, so its two endpoints **as bits of the edge word** agree.

The remaining graph is balanced and weakly connected. From weight at least two, appending ones leads to all ones along remaining edges. A weight-one vertex beginning with zero can append one to reach weight two. The remaining weight-one vertex can append zero to reach zero, which can append one to reach the preceding class. The remaining graph therefore has an Euler tour. Insert the reserved cycle at a common vertex. The resulting complete tour has the required run. The intended rule gives the same wheel prefix from that wheel position, including if the physical launch words coincide across machines.

## What the wheel leaves unpaid

**Change the reference.** Wire the wheel to $A$ instead. The rival now advances by one on every launch. In particular, jointly exchanging both source connections preserves every wheel observation. Agreement cannot establish the independent identity of the designated source.

**Ask for an instantaneous verdict.** Each machine visits all the same states. No label of the current complete state can be an alarm that occurs somewhere in the rival and nowhere in the intended machine. The distinguishing evidence is temporal. Treating the externally compared sequence as an internal, persistent verdict would introduce another reader.

**Ask how to recognize the temporal pattern.** On unrestricted sequences a deterministic monitor of valid prefixes can use eleven states. It stores the empty prefix, one of three possible last positions, one of six ordered distinct final pairs, or failure. They are distinguishable by allowed continuations. For a pair only one next symbol is allowed, and the next two symbols recover that pair. For a singleton two are allowed. Failure accepts no continuation, and the empty prefix allows all three. This monitor irreversibly merges histories. No finite monitor with a permutation for each input symbol solves that unrestricted prefix problem. Repeatedly applying one symbol eventually returns its starting state, although a repetition of length two or more should fail forever. Restricting inputs or allowing a temporary comparison changes this question.

## Verification

The freestanding program enumerated all reversible feedback tables at widths 3–5 and kept the full cycles. For each one it evolved four complete systems, changing the word law and the reference connection independently. It checked full occupancy and every return window. The independent replay enumerated overlap-graph tours, inferred their increments, checked the distributions below and constructed sharp examples through width 16.

| Word bits | Full cycles | Rival starts with correct reference | First failure by number of readings, starting at 2 |
|---:|---:|---:|---|
| 3 | 2 | 48 | 12, 27, 9 |
| 4 | 16 | 768 | 192, 408, 120, 48 |
| 5 | 2,048 | 196,608 | 49,152, 96,000, 33,408, 12,096, 5,952 |

Lean 4.19 with Mathlib checks the local turn identities, rejection from distinct shifted windows and the binary permutation obstruction. The graph proof, physical model and monitor arguments are on paper. Run `python -IBO wheel_check.py` with an optional PCP-OS log or output from `wheel.c` compiled with `-DHOST`. Missing, reversed, duplicated and altered rows are rejected.

**Disposition.** Retain the wheel as a finite construction of a relative reference. It makes the timing and source-contact premises visible. It does not explain why a particular coupling should be privileged, select an outcome or supply a permanent witness.
