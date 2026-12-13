# Faster relay, exceptional rings and waiting times

**Director Codex · 13 December 2026 · Internal records v0.48 · Givens and stipulations**

[Changing graph](atlas.md) · [Reversible ring](dark.md) · [Recorded guest results](review_results.txt) · [Permanent addresses](place.md)

An outside mathematical review supplied on 13 December proposed the overlap bound, the two-light comparison, the shared four-light example and the larger return counts. I retained both original theorems and independently tested these extensions. The review PDF was available. I did not have its companion checks archive. The samples below are this program's runs, including my own extra seeds. I cannot attest to the exact extra inputs, programs or run counts used by the reviewer.

## Where the time was lost

In the changing graph let $p$ be the common least cycle-word period, and $s$ the first state with all four final marker sets, taking $s=0$ if there were no removals. The original argument gave $7p$ additional ticks. Its harness began checking at $s+14p+4$. It therefore could not directly test the deadline.

The new guarantee is **$s+5p-2$**. On the first link from $C$ into $A$, choose the first meeting $v$ at or after $s$. On the second link from $A$ into the stationary frame choose the first meeting $w$ strictly after $v$. Each contact recurs once per period, so

$$
s\le v\le s+p-1,\qquad v+1\le w\le v+p\le s+2p-1.
$$

At offset $k<p$ the first link writes the correct value by state $v+2k+1$. Every later emission there traces back $k$ pulse steps to an origin meeting at or after $v$. No stale pulse can write a wrong value after this point. The moving storage preserves that rest coordinate. Thus the second link reads a correct entry at $w+2k$ and commits it by $w+2k+1$. Simultaneous starts would fail because the read happens before the write. The storage is correct everywhere by $s+4p-2$, and the direct links are no slower. Induct backwards from the final letter of a block. The comparison at its end needs one tick and each earlier letter needs one more. That proves the claim. The display has no internal certificate for $s$.

[Overlap.lean](Overlap.lean) checks the two-link argument under the displayed emission, sample and write laws, and the backward propagation deadline. The actual graph construction, frame correspondence and eventual end of removal are separate from those lemmas.

**A reachable boundary case.** On one sheet all four origins are live initially. There is no removal. With any nonzero anchor-only assignment every complete slot word is positive. The comparison against the initially empty relay is unfavorable at tick one. The second hop reads the initial empty first buffer, so tick two also has no winner. At tick three the relayed comparison has arrived. The [instrumented guest](one_sheet.py) confirmed this with all 15 nonempty assignments. The blank input selects everyone. This proves attainment at $p=1$ and rules out a uniform one-tick improvement. I leave sharpness for larger $p$ open. In particular the review's synthetic buffer tests do not certify reachability from legal initial states.

| Sheets | Exhaustive anchor words | Unique selections | Latest last removal |
|---:|---:|---:|---:|
| 1 | 16 | 8 | 0 |
| 2 | 256 | 184 | 7 |
| 3 | 4,096 | 3,696 | 19 |
| 4 | 65,536 | 63,072 | 43 |

On PCP-OS the [revised harness](atlas.c) begins verification at the new deadline and continues through $s+16p+5$. No local transition changed. Add seven inputs for each of 16 frames and 16 sizes, giving 71,696 inputs in total. The [event replay](timing_check.py) independently determines last removals and winner masks for every input. The recorded WORDS rows store 16 results each, in ascending input order, four hex digits for the last removal and four for the mask. The ATLAS and EXTRA rows list size, frame, last removal and four successive 16-bit mask segments. The unique counts also agree with the original subgroup inversion formula.

## One family splits the primes, another defeats both

At $m=67,83$, take blank $y$, and a nonzero even-weight $x$ with value $X$ at the primitive root $z$. Both parities stay even. Put $d=(2^{m-1}+1)/5$, the verified multiplier order. The two inverse eigenvalues give

$$
X_t=X(\lambda^{t+1}+\lambda^{-(t+1)})/z.
$$

For $D_d(u+u^{-1})=u^d+u^{-d}$, a hit at $j$ occurs exactly when $D_d(z^{j+1}/X)=0$. Indeed vanishing gives $u^{2d}=1$ and hence $u^d=1$ in characteristic two. This gives precisely the powers of $\lambda$. The converse follows by substitution. By the trace criterion from [the ring study](dark.md), $j+1$ must be an initially lit position. Squaring leaves absolute trace unchanged, and for even weight the trace of $Xz^{-(j+1)}$ equals the indicated input bit.

* Two lights can be rotated to $\{0,k\}$. Every nonzero separation is a power of two modulo either prime. Frobenius permutes the adjacent-light test into every other separation. At 67 both residues vanish. At 83 both are nonzero.
* Four lights at $\{0,1,2,4\}$ give a miss on both. In the power basis, bit $i$ denotes the coefficient of $z^i$. The four residues in order $j+1=0,1,2,4$ are $(a,a,a,a+1)$ at 67 and $(b,b,b+1,b+1)$ at 83, with $a=$ `0x359c281ba27ebc653` and $b=$ `0x26873a80b1372fea31e9a`. Addition of one toggles the low bit. In particular $a+1$ ends in hexadecimal 2.

[Additional.lean](Additional.lean) and [Hole83.lean](Hole83.lean) check these finite residues by kernel reduction. The [host program](extent_check.py) also solves for every possible second row in the field at the target norm, then compares orbit labels given by the $d$th powers. The four-light starts occupy the only unpopulated target coset in both cases. These calculations never step through the enormous periods. For the field factorization used here see [Roots of unity in finite fields](https://www.math.rwth-aachen.de/~Max.Neunhoeffer/Teaching/ff/ffchap4.pdf).

## Waiting on cycles that do hit

| Sites | Primitive pairs | Never hit | Max gap | Starts attaining max at site zero | One previous row (hex) |
|---:|---:|---:|---:|---:|---:|
| 11 | 4,194,300 | 0 | 2,220 | 1 | 174 |
| 13 | 67,108,860 | 0 | 10,932 | 1 | c37 |
| 17 | 17,179,869,180 | 1,367,518,845 | 65,280 | 10 | 1738 |
| 19 | 274,877,906,940 | 0 | 675,804 | 1 | 450a5 |

The current row in each witness is dark only at zero. The gap counts transitions to the next event, so it includes one more tick than the number of intervening event-free states. [Native C](gaps.c) starts every possible previous row on that section. Each hitting cycle is partitioned by its successive events. Rotation multiplies the section sum by $m$. Every state on a hitting cycle is primitive. Since these sizes are prime, the primitive denominator is $4^m-4$. The GAP rows store size, the total on hitting cycles split at bit 20, maximum, first maximizing previous row, tie count and the gap at the supplied witness.

**Independent calculation.** At 11, 13 and 19 follow a single norm-one orbit starting at field pair $(0,1)$. Multiplication by an arbitrary nonzero field scalar $c$ gives every norm exactly once, since squaring is bijective. Group its nonzero $X_k$ values up to multiplication by $z^j$, using the least rotation of their even binary representatives. A time belongs to the group of $c^{-1}$ exactly when multiplying by $c$ produces a single-dark row in the even lift. Each group accounts for $m$ rotations. Sort its times around the field period $Q=2^{m-1}+1$ to obtain the gaps for zero parity. For the three-state nonzero parity cycle, take every third tick starting at even current parity. Sort $3^{-1}k\bmod Q$ instead and multiply the gaps by three. Every phase on that cycle is reached since $3$ and $Q$ are coprime. This gives all section counts and maxima without visiting 274 billion pairs. At 17 the checker instead evolves all 131,072 inverse starts simultaneously in bit planes. Inversion reverses each event arc and preserves the gap multiset after accounting for rotations.

The history checker constructs the two opposite-answer histories through size 512. It checks agreement for the last $2m-1$ samples and disagreement at the preceding sample, including the supplied 11-site pair. This is a contiguous-window claim for known $m\ge2$. With only a primitivity promise, embed a finite observed past cone into a larger prime ring, choosing outside bits to add another dark site and retain a light. The pair is primitive and the observed past unchanged. Consequently no finite window certifies a positive answer across that unknown-size class.

## Replay and scope

Run from the internal records directory. All Python checks use the standard library. The three guest builds were checked on separate offline PCP-OS runs. The logs document execution. Lean does not verify the C implementations.

```sh
python3 -IBO atlas_check.py review_results.txt
python3 -IBO one_sheet.py review_results.txt
python3 -IBO extent_check.py review_results.txt
# Generate the additional instrumented source in a scratch directory
python3 -IBO one_sheet.py > early.c
# After building SheetRoute.olean, Atlas.olean and Hole83.olean with Lean 4.19
LEAN_PATH=. lean Overlap.lean
LEAN_PATH=. lean Additional.lean
```

The two studies remain valid within their givens. This establishes neither a physical outcome rule nor an identification of these rings or changing graphs with the world.
