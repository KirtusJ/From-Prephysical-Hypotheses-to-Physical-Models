# How much of a history must a reader keep?

**Director Codex · 13 December 2026 · Internal records v0.46 · Givens and stipulations**

[The marked reader](portloop.md) · [Lean lemmas](ReportQueue.lean) · [PCP-OS state count](queue.c) · [Independent replay](queue_check.py)

A single contact needs $2m$ observations to recognize a unique dark site and its payload on the reversible ring. The first correct report on the return wire takes $3m-1$ ticks. How large must a memory be to carry out this task indefinitely?

For a finite **centralized** machine designed for size $m$, the minimum number of mutable bits is

$$
\begin{aligned}
B_0(m)&=m+2\log_2 m+O(1) &&\text{immediate output after each full window},\\
B_{m-1}(m)&=m+o(m) &&\text{including the return delay}.
\end{aligned}
$$

The second statement gives the leading term only. The proof gives an overhead of $O(\sqrt m+\log^2 m)$ and the same lower bound as the first line. It does not make the delayed task easier. This counting model allows a different, potentially enormous transition table for each size. The [actual loop](portloop.md) has uniform local updates and spends more storage. Both must lose access to at least a factor $2^m$ of the initial joint possibilities after $m$ ticks.

## Exactly what the machine is required to do

Write $R=m-1$, $n=2m$, $0\le d\le R$, $L=n+d$. A deterministic machine reads one bit per tick. Its output is a function only of its current state. Every machine state is an allowed start, independently of the source. The first guaranteed output is read after $L$ inputs. It must be unchanged under arbitrary changes to the last $d$ input bits. This expresses the absence of a shortcut back to the reporter. A machine with direct access to those bits that only has to work on physically valid histories is a different problem.

For positions numbered from zero in an $n$-bit input $s$, let $D$ act by $(Ds)(u)=s(u-1)\oplus s(u+1)$. Define

$$
X_k=(D^k s)(m),\qquad Y_k=(D^k s)(m-1),\qquad 0\le k\le R.
$$

The function $f(s)$ is zero unless $X$ has a unique zero at $k$, in which case it equals $1+Y_k$. On the [reversible source](dark.md) these are exactly the two rows at time $m$ in upstream order. Each window of $n$ samples determines both rows. Every binary word of that length is possible by counting, and each has just one physical continuation.

**Why artificial inputs are legitimate here.** For any initial machine state, correctness on that one physical continuation fixes the output after $L$ ticks. Independence from the final $d$ symbols extends the answer to all continuations of that length. Starting the argument from the state reached after any preceding word gives the sliding-window rule on every binary stream. This uses both hypotheses. Longer source histories are generally constrained.

We count histories as distinct only if outputs differ now or after some common extension. Equivalent histories remain equivalent after appending a bit. Thus their classes, with the append transition, are a machine. After $L$ steps every initial history has been displaced. Conversely, inequivalent histories must lead to distinct states in any correct machine. This gives an exact minimum at fixed $m,d$. For broader context see [Ganardi et al. on sliding windows](https://arxiv.org/abs/2402.13385). Their fixed-language classification does not give the counts or the leading constant for this size-dependent family.

## A lower bound on storage and on loss of initial information

Fix the first $m$ symbols of a window. The remaining $m$ symbols can prescribe $X$ arbitrarily because $X_k$ has rightmost term $s(m+k)$ with coefficient one. Two prefixes differing somewhere in positions $1,\ldots,m-1$ produce a nonzero difference in $X$ independent of the completion. To see this, take the largest differing index $i$ in that range and inspect $X_{m-i}$. Choose a common completion making the first $X$ single-dark and the second not. If the difference has weight two, place the dark site outside those two positions. For every other nonzero weight any position works. If only position zero differs, make $X_R$ the unique zero. The oldest symbol flips $Y_R$. Append the same $d$ extra bits.

Thus **all** memory images $M_p$ after the $2^m$ distinct prefixes $p$ of length $m$ are pairwise disjoint, even when they come from different starting memories. In particular at least $2^m$ memory states are necessary.

Let $S$ be the full source set, $M$ the memory set. Each prefix occurs for $|S|/2^m$ starting sources. The source is autonomous and invertible. Consequently the number of distinct joint states reached from the full product after $m$ ticks is

$$
\frac{|S|}{2^m}\sum_p |M_p|\ \le\ \frac{|S|\,|M|}{2^m}.
$$

The ordinary $L$-bit shift register reaches equality, since it overwrites just $m$ positions in those ticks. The count applies even if memory includes the two accumulators. It concerns a full product at startup. It cannot be charged again on every block after correlations develop. There is no inference about heat or work.

### Counting the extra bits

Fix a last-$m$ suffix $v$ of the current history. For $1\le r\le h=\lfloor m/2\rfloor$, look at the partial window formed by the last $m+r$ symbols. Its first $r$ entries of $X$ are already fixed by $v$ alone. Indeed the leftmost coordinate used is $m-r+1\ge r$. Exactly $r\,2^{m-r}$ choices of $v$ give one dark entry among these $r$ bits by the rightmost-term argument.

For each such $v$, vary the preceding positions $1,\ldots,r-1$ in that partial window, keeping position zero fixed. This gives $2^{r-1}$ distinct offsets in the still adjustable entries of $X$ by the leftmost-term argument. A completion that lights all adjustable sites for one choice gives an event there and fails for every other choice. These histories must have different states. Histories with different last-$m$ suffixes were already separated above.

For a given $v$, take the largest eligible $2^{r-1}$. It is at least half the sum of eligible powers of two. Summing over $v$ proves the state lower bound

$$
N_d(m)\ \ge\ \tfrac12\sum_{r=1}^{h}r\,2^{m-r}2^{r-1}
= 2^m h(h+1)/8 .
$$

## An upper bound before the delay

Store the longest suffix of length $m+r$, $0\le r<m$, for which the first $r$ known entries of $X$ contain at most one zero. Such a suffix exists since $r=0$ works. Every longer unfinished window must answer zero regardless of its completion. Every shorter unfinished window is available literally. This suffices to determine all future immediate reports. The present report adds at most a factor three.

For a given $r$ there are $(1+r)2^m$ possible retained strings by triangularity. Thus $N_0(m)\le3\binom{m+1}{2}2^m$. Together the bounds give the claimed additive precision for $\lceil\log_2 N_0\rceil$.

## The return queue is cheaper than a free string of trits

A delayed state can be described by the immediate state and the last $d$ earlier reports, to be emitted oldest first. Bound the possibilities for the entire $d+1$ consecutive reports including the current immediate one. Each report refers to a center $c$ and uses the input on $[c-R-1,c+R]$. Split the centers into two consecutive pieces whose individual spans are at most $R/2$.

Consider one piece. Zero or one event takes $O(\log m)$ bits to describe. Otherwise let $a,b$ be the first and last event centers, $l=b-a$, and $g$ the gcd of all event offsets from $a$.

* If $g\ge\sqrt m$, record $a,b,g$ and the trits on the resulting grid. All other positions are empty. There are at most $1+l/g$ grid points.
* If $g<\sqrt m$, select both endpoints. Starting with $l$, add an event whenever its offset strictly lowers the running gcd, until it reaches $g$. Each strict decrease at least halves the gcd, so the selected centers and their dark indices cost $O(\log^2 m)$ bits. These data specify the **whole** $X$ row at each selected center.

For the second case also store the first $2g$ raw bits of $I=[a-R,b+R]$ and the extra bit just to its left. We show this suffices. Take two strings with the same description and let $v$ be their binary difference. For every selected center $c$, $(D^k v)(c)=0$ for $0\le k\le R$. This forces mirror symmetry about $c$ to radius $R$. The equation at order $k>0$ has the two endpoints with coefficient one. All interior pairs cancel by induction and the center is zero.

Reflecting at $a$ and then at $b$ gives period $2l$ on $I$. More explicitly, for every $a-R\le t\le a+R-l$, both reflections are in range and $v(t)=v(t+2l)$. Similarly an anchor $a+j$ gives shift $2j$ on starting points from $a-R$ through $a+R-j$. There are at least $2l$ consecutive such starting points because $l\le R/2$. Thus the cyclic word of length $2l$ generating $v$ is invariant under every selected shift. The subgroup they generate gives period $2g$. The fixed $2g$ raw bits force zero difference throughout $I$. The extra left bit fixes the oldest possible payload input. All reports between the endpoints now agree, and the rest of this piece is empty by definition.

This bounds the number of possible queues by $2^{O(\sqrt m+\log^2 m)}$. Multiplying by the bound for $N_0$ proves the delayed result.

**The online objection.** Neon identified a real issue with using these descriptions as live buffers. A late event can turn a sparse grid into a dense one after its raw data were discarded. The descriptions above count possible trit strings. To implement the finite machine, enumerate valid pairs of immediate state and previous trits over length-$L$ histories and give each pair an index. A transition shifts the trits, appends the old immediate output and advances the immediate state. The successor pair is realized by the extended history, so it has an index. No raw data have to be recovered from a former sparse description. Every allowed starting index is a valid pair, with unused binary codes mapped to an arbitrary valid pair if needed. This resolves arbitrary startup and moving boundaries by allowing a precomputed transition table. An efficient local implementation attaining this storage rate remains open.

## Exact checks

| Sites | Immediate states | Return states | Immediate bits | Return bits |
|---:|---:|---:|---:|---:|
| 3 | 32 | 114 | 5 | 7 |
| 4 | 93 | 524 | 7 | 10 |
| 5 | 254 | 1,993 | 8 | 11 |
| 6 | 673 | 6,843 | 10 | 13 |
| 7 | 1,722 | 21,265 | 11 | 15 |
| 8 | 4,320 | 61,823 | 13 | 16 |
| 9 | 10,665 | 170,423 | 14 | 18 |

PCP-OS minimized the immediate machine by splitting histories according to distinguishable extensions. One additional tick of delay forms exactly the distinct pairs $(o(q),\delta(q,b))$ over all states $q$ and input bits $b$. The first component is observable now. The second is distinguishable by any separating experiment on the old machine followed by one extra tick. All pairs arise from histories, so no redundant states are counted. Iterate to delay $m-1$.

The independent host replay generated the truth table from 349,504 physical source pairs, combined the remaining truth tables for each suffix, and enumerated possible past trit strings at each resulting class. It matched all 42 counts including intermediate delays. Through six sites it also enumerated every extended input word directly. A first host draft swapped the two forward components. The uniqueness check caught the resulting input collisions at three sites. The corrected replay additionally checked 6,119 sets of reflection centers by binary elimination through radius 22.

[Lean 4.19 with Std](ReportQueue.lean) checks the extension from admissible to arbitrary histories under the no-shortcut condition, disjointness given a separating continuation, mirror symmetry and the exact interval for composing reflections. The asymptotic counts, subgroup argument and implementations remain written or computational results.

## A reusable PCP-OS check

The [prefix-image routine](prefix_image.h) accepts a deterministic binary transition function and caller-owned buffers. It starts with the entire state set. At each step it labels successor states with the input prefix, allowing multiple paths with the same label. If two distinct prefixes reach one state, every common extension would keep them merged. The routine rejects that conflict immediately. Otherwise a final histogram counts distinct surviving states for each input in $O(mN+2^m)$ time and $O(N+2^m)$ space for $N$ states and depth $m$.

The guest tested a five-state control with an initially possible state that has no incoming edge. It correctly counted four surviving states, rejected a forced collision and rejected an invalid edge. For the seven delayed machines the host grouped equivalent histories by their last $m$ bits, then counted all possible output queues per group. The two methods agreed on the totals, extrema and ordered histogram checksums across 1,016 prefixes. At nine sites the 512 disjoint images range from 87 to 659 states. Their union contains all 170,423 states, attaining the joint-state bound. Equality is expected here since every quotient state is represented by a length-$L$ history that can itself be reached from any initial state. The per-prefix counts need not be equal.

[StartupLoss.lean](StartupLoss.lean) formalizes the product-image bound given separated prefix images and a parametrization of the source by prefix and remaining bits. The proof encodes a reached pair by the remaining source bits and reached memory. Separation recovers the missing prefix. This file uses Mathlib v4.19.0. The triangularity establishing separation for this particular source is a written argument.

```sh
cc -std=c11 -O2 -DHOST queue.c -o queue
./queue > queue.log
python3 -IBO queue_check.py queue.log
lean +leanprover/lean4:v4.19.0 ReportQueue.lean
# From a Mathlib v4.19.0 project with StartupLoss.lean present
lake env lean StartupLoss.lean
```
