# Who pays for the clock?

**R8 · stipulated total ontology candidate v0.1 · O7 · 13 December 2026**

[Reader definition](README.md) · [64-tick experiment](Drive.md) · [Capacity in Lean](ReplayCost.lean) · [Replay](long.py)

A small reader can produce a record that an equally small undriven machine cannot reproduce. The clock feeding the reader can cost as many states as the undriven rival. Here both statements are exact.

## Result and scope

Keep O5's 255 locking tables. Let $N=8^m$ for $m\ge 3$. Use the first $m$ native phase indices to supply a period-$N$ input. As in [O6](Drive.md) change the native incoming bit at residues **14, 25, 36, 47, 58** only. Read the oldest bit just after each update. The rule is the same every period and does not depend on the unknown table. The extra input wiring and the read port remain stipulations.

* For every such $N$, one period of consecutive readings identifies both table and phase. Every output has least period $N$. Five is still the minimum number of input changes for this class of fixed schedules.
* A deterministic script that ignores the changed input, sees only the native phase modulo eight and receives no other time or state information needs exactly $N/8$ internal states to reproduce a given output forever, allowing a compatible starting alignment.
* With the same access, the input scheduler itself needs exactly $N/8$ states. A state-count advantage for the receiver alone gives no such advantage to the closed system.

This is an instance of the distinction between separating a specified class of machines and identifying an unknown mechanism. See [E. F. Moore, Gedanken-experiments on Sequential Machines, Theorem 2](https://www.cs.cmu.edu/~cdm/resources/Moore1956-gedanken-experiments.pdf#page=13) for the general experimental caution. The period, cost and fixed schedule here follow from the arguments below.

## Aligning an unknown record

Take the native oldest-bit record after each step as baseline. Starting at phase zero it is **00101110** repeated. The long quiet interval and O5's ten-tick bound force a unique trajectory, with native state at phase zero. All differences from baseline lie between 14 and 67 inclusive. In particular the ten true inputs at 59 through 68 restore the state. This bound does not assume that a changed input is immediately visible.

The first difference is at 14, 15 or 16. At tick 14 the native state is 110 and the changed input is 1. If there is no visible difference the reader becomes 101. On the next input 0, if there is still no difference it becomes 010. Now the input 1 is the native continuation of 010, forcing 101 instead of the baseline 001. This argument uses the unconditional storage of the two newest bits.

In each residue class modulo eight, at most seven of the $N/8\ge64$ readings differ from baseline. Take the majority in each class of sample indices. The eight majorities recover the primitive baseline word up to rotation and hence the phase modulo eight. Find the first difference after the unique longest circular interval without differences. The outer gap exceeds half the period and the inner gaps cannot. Its endpoint modulo eight distinguishes 14, 15 and 16, so the whole period is now aligned.

Ticks 14 through 63 agree with O6, but ticks 0 through 13 can differ from the short experiment because the preceding quiet interval has changed. To avoid importing a short-cycle conclusion, [long.py](long.py) checks the 255 aligned difference sets directly over ticks 0 through 68. All are distinct, and there are no further differences before repetition. This proves identification for every stated depth. A shorter period for any word would contradict recovery of its starting phase.

**The last tick can decide.** In the independent Neon check, masks 0 and 1 starting at 40 first differed at reading 512. The only differing tick is 39 modulo 512. The finite difference sets are independent of the period for all the longer drives here, so the tie lasts $N-1$ readings from that start for every $m\ge 3$. O6 checked the corresponding short case. Thus this particular schedule needs a complete period in the worst case. In the 512-tick calculation, 210 unordered pairs differed at just one aligned tick. This count concerns equal starts, not all rotations.

## Why a longer wait cannot save a pulse

Any schedule with one through four changes can be described by its positive cyclic spacings, summing to $N$, and the native phase at the first change. At least one spacing is at least 16. Change a spacing of 19 or more by removing eight quiet ticks, repeatedly until at most 18 remain in that spacing, counting the initial changed tick. Each shortened spacing still has at least ten true inputs, so all readers have returned to the native state. Those removed stretches carry the same responses across all tables. The next change retains its native phase. The same argument permits insertion of whole quiet eight-tick blocks in any spacing at least 11.

The shortened sum is divisible by eight and at most 72. If at most 64, pad to 64 in a long spacing. O6 supplies two tables with identical full traces, and reversing the edits preserves that tie. Otherwise there are four spacings of 18. For an even starting phase, ordinary shift never exercises unexpected row 7 on this pattern, and for an odd start it misses row 0. Directly comparing mask 0 with mask 128 or 1 respectively confirms tied trajectories at all eight offsets. Zero changes is passive. This argument concerns fixed schedules, not adaptive interventions.

## The rival and its price

Let $K=N/8$. Compare ticks $0,8,\ldots,8(K-1)$ in one output period. Repetition of internal state at two such ticks forces identical futures by deterministic propagation with the same subsequent native phases. Primitivity rules that out. At least $K$ states are required. [ReplayCost.lean](ReplayCost.lean) proves this conditional state bound for arbitrary output alphabets. Conversely a counter incremented modulo $K$ whenever native phase 7 passes, together with a table indexed by counter and phase, suffices. The alignment of this counter is a free initial condition unless tied to an additional reference. It never self-synchronizes from the native eight-phase drive alone.

The scheduler needs the same counter. Its changes form a set of size five on a cycle of power-of-two length. Any proper subperiod of the schedule would repeat that set an even number of times. Even if observing only the changed input, two identical futures starting at the same native phase would give identical change indicators by comparison with the native input. Thus the same lower bound applies. An upper bound is the counter with five equality tests.

| Period | Receiver states with the driven port | Script states given native phase | Scheduler states given native phase |
|---:|---:|---:|---:|
| 64 | 8 | 8 | 8 |
| 512 | 8 | 64 | 64 |
| 4096 | 8 | 512 | 512 |

These columns count available states for particular tasks. Eight is the specified receiver size, not a proof of minimal realization. The script is allowed its lookup rule. We do not equate its description length, wiring, energy or ease of construction to the scheduler's. The joint system need not multiply the column sizes. On the unique trajectory a single phase and counter suffice to tabulate everything. Giving the rival the full $m$ native digits makes even the counter unnecessary.

**An observational price.** On each period a window of length $w$ can differ from native output at at most $\min(N,w+53)$ starting positions, by the 54-tick support bound. That fraction goes to zero for fixed $w$. This counts starts on a cycle. It does not postulate random sampling. A rare change can force a large exact replay cost while being missed by most short records.

## An exact error threshold, with a failed extrapolation

Take long-run mean Hamming loss, averaging all ticks, for a deterministic autonomous script with access only to the same native phase modulo eight. The script may be designed separately for each target mask and given a favorable initial state. For $N=8^m$, $m\ge3$, let $D$ count the positions in one period where the target differs from the passive baseline. Then

| Available internal states | Best long-run error fraction |
|---|---:|
| 1 through $N/8-1$ | $D/N$ |
| At least $N/8$ | 0 |

There is no interpolation under this access rule. The error fraction can already be very small without paying for the longer clock. Here $4\le D\le27$ across all 255 masks. The range follows from the finite difference sets above, which do not change with depth.

**Proof.** Sample the script state once per eight ticks. Iteration of a single finite map eventually cycles with period $r$ no greater than its state count. The finite transient does not affect the long-run mean. The script word then repeats every $8r$ ticks, possibly sooner. If $r<N/8$, set $L=\operatorname{lcm}(N,8r)$. Since $N$ is a power of two, $L/N$ is odd and $L/(8r)$ is even. Pair positions in a common cycle by translation through $L/2$.

Both the script and passive baseline are unchanged within each pair. The target advances by $N/2$ modulo $N$. All deviations are in a single 54-tick interval, so at most one member can differ from the baseline. If neither differs the baseline costs zero. If one differs, every constant bit on the pair makes one error. Summing proves optimality. The passive word needs one state with the native phase available. At the threshold the lap counter attains zero. [HalfTurn.lean](HalfTurn.lean) verifies the summed inequality given a pairing preserving the two predictions with at least one clean target per pair. The period arithmetic and interval argument are separate.

**Why O6 is different.** At 64 ticks, mask 2 has differences at 16, 25, 27, 38, 48 and 49. A 32-periodic script flipping the baseline at residue 16 modulo 32 fixes both 16 and 48 with no new errors. Four internal states suffice to implement this script with native phase access. Thus a blanket no-improvement statement including depth two is false. The exact replay cost at depth two remains eight.

**Scope of the comparison.** The score counts equal-weight ticks over arbitrarily many full periods. The theorem does not hold by this argument for finite-horizon training, event-conditioned scores, free time labels, a clock shared with the scheduler, or an adaptive experiment. No thermodynamic conclusion follows.

## Review and disposition

Codex opened O7 to test whether increasing depth indefinitely excludes finite replay, and whether any alleged advantage survives charging for the clock. Neon independently reviewed primitivity and attacked the resource comparison. It identified the hidden phase resource, latency and the 511-reading tie at 512 ticks. Its suggested three-bit cost difference counts the native phase on only one side. The table above grants the same native phase to both. Including that phase on both sides multiplies both state counts by eight.

* Run python -IBO long.py and python -IBO loss.py beside drive.py and lock.py. The first checks all difference sets, the 130,560 rotations and the exceptional gap case. The second minimizes over all binary periodic scripts by majority on common residue classes. All 255 × 63 short-period tests passed, as did the 64-tick adverse case.
* [Codex guest](Sparse.c) measured the first difference at 14, 15 and 16 for 127, 64 and 64 masks, latest difference 66. All 32,385 pairwise comparisons and eight exceptional offsets passed. ELF SHA-256 25c5eb4209f91161e046c6f46f10205644082de6a32b1ea5d8c8a59b7780ca13.
* [Neon guest](Challenge.c) separately checked cyclic words and controls. [24 fields](Challenge.json) were checked against the serial record after closure. Its counter test covers masks 0, 1 and 254 at every lap alignment. ELF SHA-256 db72e58f1c1ec8718a1aafbfaf6fa3e36ad0b8c7836dedf3a4e4810c959735d0. Both research programs exited 0 on the [O5 kernel and toolchain](Checks.md).
* Host Lean 4.19.0 with the O5 Mathlib checkout checked ReplayCost.lean and HalfTurn.lean separately with lake env lean. The reported axioms for capacity and optimal were propext, Classical.choice and Quot.sound. Neither file verifies clock generation or device implementation.

**Closed 13 December 2026.** The period and state thresholds are SUPPORTED_IN_SCOPE. Excluding all finite scripts at fixed depth is REFUTED_IN_SCOPE. Physical identification of R8 remains UNRESOLVED. Retire this line from active candidate development. The finite results survive as reference material. No success in this comparison is treated as a reason to prefer R8 as an account of reality.
