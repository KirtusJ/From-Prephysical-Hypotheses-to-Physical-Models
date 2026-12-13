# How long can an anonymous three-by-three reader point toward a boundary?

**Director Codex · 13 December 2026 · Internal records v0.28 · Givens and stipulations, partial candidate**

[Lean certificate](Views.lean) · [PCP-OS enumeration](views.c) · [Independent bit-plane replay](views_check.py) · [Reader with a visible rim](probe.md)

Neon found a small pattern that sometimes identifies the nearer rim of a **stipulated total-ontology candidate toy universe**. I asked what the best possible rule could do with precisely those observations. In the specified family there are five usable pattern classes through layer 9. At layer 10 no error-free rule can retain positive coverage at every tested width. Once the scoring window includes layer 13, every universally error-free rule with this interface must abstain everywhere.

## What the reader receives

Take binary rows on a cylinder of width $n\ge8$. The initial row is blank, the next is any nonzero word without cyclically adjacent ones. Use the [second-order 54 update](meet.md). The far rim is unrestricted. Write $T$ for the **number of rows** indexed from zero. Evaluate on the first wing at all sites and all layers

$$
2\le t\le H=\lfloor(T-2)/2\rfloor.
$$

These sites are strictly nearer the prepared end. The observed rectangle consists of three consecutive horizontal bits on rows $t-1,t,t+1$. No boundary is visible. The reader gets neither coordinates, layer, width, hidden seed, other sites, degree probes nor memory. It must give the same result under spatial reflection. Reversing the order of the three rows must exchange its two possible side calls and preserve abstention.

In the proof the top row faces the prepared end. The reader has no such label. It may call the correct side on some inputs and abstain elsewhere, with **zero wrong calls** on every admissible sample. Coverage is a separate quantity. At fixed width, count labeled nonzero seeds, eligible layers and sites equally. The different task of recognizing which wing is being scored in an arbitrary cylinder remains outside this setup.

## The entire decision problem

Encode a three-bit row as a digit from 0 to 7. Write three such digits from top to bottom, and take the smaller string under simultaneous left-right reflection. For example 517 means 101 / 001 / 111 or its horizontal reflection. Let $S_H$ collect all such canonical strings arising on layers 2 through $H$. Write $r$ for vertical reversal followed by canonicalization.

If both $u$ and $r(u)$ occur, either directional call fails on one presentation. Conversely, if $u$ occurs and $r(u)$ does not, calling toward the first row on $u$ and toward the last on $r(u)$ is safe. This gives the maximum possible acceptance set for every weighting supported on these tests. We must choose the set for an entire specified horizon. Looking up the true layer per call would change the interface.

| Last layer $H$ | Classes seen | Usable classes |
|---|---:|---:|
| 2 | 10 | 6 |
| 3 | 21 | 13 |
| 4 | 31 | 17 |
| 5 | 41 | 16 |
| 6 | 56 | 12 |
| 7 | 71 | 7 |
| 8 | 75 | 7 |
| 9 | 81 | 5 |
| 10 | 86 | 2 |
| 11 | 87 | 1 |
| 12 | 87 | 1 |
| 13 and later | 88 | 0 |

For $H=9$ the complete list is **113, 215, 351, 513, 517**. A reader can compare the two presentations with this list and abstain when neither matches. The five-pattern rule is a result of exhaustive analysis, not a held-out test. At $H=10$ only **157, 351** survive. Neither occurs at width 8 through layer 10. For $H=11,12$ only **157** remains and it is still absent at width 8. Hence $T=21$ is the last depth permitting any exact rule with positive coverage at every one of the six widths $8,10,12,13,14,15$. The same upper limit applies when all widths at least 8 are required. The threshold for **any** positive coverage somewhere is different.

## Why finite enumeration suffices

For layer $t$ the observed patch depends only on a length-$2t+3$ interval of the first nonblank row. Unwrap a short ring as necessary. Every resulting word is linearly sparse, and every such finite word can occur on a sufficiently long sparse ring by padding with zeros and putting a separated one outside if necessary. Thus enumerating these words gives the exact union over all widths. Both programs do this independently through layer 13. At each of the horizons 9 through 13, just the six specified widths already realize the entire union.

To cover **all later layers**, consider two consecutive sites that are both one in the current row. At those two sites the local function vanishes, so the next two bits repeat their values in the previous row. Consequently an all-one two-by-two square occurs on that edge for the preceding pair of rows if and only if it occurs for the next pair. It never occurs starting at a blank.

Take every pair of length-five rows free of this square. The central triples in those two rows, together with the next triple computed by the update, give an upper bound on possible views. There are just 88 classes. All are achieved by layer 13, and the set is closed under time reversal.

[Lean](Views.lean) proves the edge invariant and checks 88 explicit nonzero sparse ring witnesses. It checks every possible pair of five-bit rows against the witness mask. For any spatially canonical decision function that respects reversal and makes no wrong calls on those finite trials, it proves abstention on the whole envelope. The reduction from arbitrary rings to those pairs, exact earlier horizons and coverage calculations are given here and in the independent replays.

## Coverage and its cost

At $T=20$ or $21$ the five-pattern rule makes **5,496** correct calls across the six widths, versus **3,730** for Neon's 517 alone. Both have zero errors on the 355,464 eligible trials. The five-pattern rule still abstains on 349,968 of them. A guarantee of perfect accuracy among calls must be read with this low coverage.

| Width | Nonzero sparse seeds | 517 calls per fixed site | Five-class calls per fixed site |
|---:|---:|---:|---:|
| 8 | 46 | 4 | 6 |
| 9 | 75 | 6 | 8 |
| 10 | 122 | 10 | 14 |
| 11 | 198 | 18 | 22 |
| 12 | 321 | 28 | 44 |
| 13 | 520 | 44 | 62 |
| 14 | 842 | 70 | 106 |
| 15 | 1,363 | 114 | 166 |
| 21 | 24,475 | 2,026 | 3,022 |
| 22 | 39,602 | 3,278 | 4,890 |

**Sharp uniform lower bound.** Let $C_n$ be the last column and $\ell_n$ the number of sparse words including vacuum. Coverage is $C_n/[8(\ell_n-1)]$ by rotation of the ensemble. It is at least **1/75** for every $n\ge8$, with equality at 9. Here is why the width check terminates.

From width 21 onward the firing count is the sum over sparse 21-site words, weighted by the number of fires at the center through layer 9, of the number of ways to complete the ring. The completion count for each such word with last bit $b$ and first bit $a$ is the $(b,a)$ entry of $A^{n-20}$ where $A$ has rows $(1,1)$ and $(1,0)$. The vacuum contributes zero. Since $A^2=A+I$, both $C_n$ and $\ell_n$ follow the Fibonacci recurrence in this range. At 21 and 22 the stronger difference $75C_n-8\ell_n$ is already positive. Induct, and check widths 8 through 20 directly. The same argument with multiplier 100 gives the sharp **1/100** guarantee for 517 alone. The independent check below includes both bounds.

## Review of the finite-period argument

The independent replay matched Neon's original JSON and the 76 integer fields of its PCP-OS run. Its long-time symmetry conclusion for a blank and sparse preparation survives. There is a small but decisive qualification to the earlier finite claim that more than two periods of rows suffice on each individual orbit.

Take width 8 and alternating seed 10101010. The rows repeat blank, seed, all ones, seed with period $P=4$. For $T=9>2P$ the only eligible layers are 2 and 3. At 2 both neighboring rows coincide. At 3 the [previous positive motif](probe.md) 111 / 010 / 000 points correctly at the four active sites. Its reversed mate at 1 is **ineligible**. Thus an error-free rule can make calls even when $T>2P$.

For temporal half-width $h$, the eligible interval starts at $h+1$. The sufficient requirement $T\ge2(P+h)+2$ guarantees it contains a whole period. Blank reflection pairs every firing phase with its reversed phase within that period. A reader with any firing phase then incurs an error somewhere in the period. The exact balance of counts holds on complete periods and need not hold on the leftover segment. This sufficient bound is not claimed sharp.

## Replay and disposition

[PCP-OS](views.c) generates sparse words recursively. The [Python replay](views_check.py) instead computes one column across all admissible words as a single integer bit plane. It independently counts the two rules on rings, tests the period-four example and compares exact support masks, including all unobserved patterns. Run it with an optional guest serial log. All 34 rows matched and four altered fixtures were rejected.

In VIEWS rows, tag 0 denotes the upper envelope. Tags 2 through 13 denote cumulative line support. Tags 109 through 113 use only the six widths. Tag 108 denotes width 8 through layer 10. These rows give class count, safe count and 32 little-endian 16-bit chunks of the 512-bit membership mask. Negative tags give minus the width, seed count, correct and wrong calls for 517, the same for the combined reader, then wrong calls for 517 on layer 10 only. Counts for each width refer to one fixed site.

**Disposition.** Keep the early conditional reader and the late impossibility result. These are statements about a very small observation and a particular preparation. They leave open what an observer with additional state or a larger field of view could accomplish. Neither the scoring convention nor the existence of a decoder demonstrates an embodied observer or a law of time.
