# Five changes suffice for a one-bit reader test

**R8 · stipulated total ontology candidate v0.1 · O6 comparison extension · 13 December 2026**

[Reader family and lock proof](README.md) · [Two independent searches](drive.py) / [guest](guest.c) · [One-bit guest](Blind.c)

An unmodified R8 history cannot tell how a reader would respond to a new input. Consider changing the **wiring in the comparison model**. Use the lower two level indices already present on the same succession. With one fixed rule, five input changes in 64 ticks distinguish every eventually locking reader in the restricted family, even if the observer sees only the oldest output bit and starts at an unknown phase. Four changes fail even with all three state bits visible and the start known.

## What is given

Use precisely the 255 locking tables in [O5](README.md), masks 0 through 254. The actual rule of the proposed apparatus must be one fixed member. The mask label, bit orientation and state convention are fixed across comparisons. No idle resets, additional states, faults, missing ticks or arbitrary output relabellings. Compare the sets of possible doubly infinite runs. Identification requires different tables to have disjoint observations. We do not sample hypothetical initial states.

Let $r$ be the current residue modulo 64, obtained from the two low phase **indices** in orbit order. Let $p$ be the native state at index $r$ modulo 8. A schedule is a fixed subset $B$ of the 64 residues. On each successor step feed the reader

$$u=f(p)\oplus [r\in B],\qquad q'=T(q,u),\qquad y=\lfloor q'/4\rfloor.$$

Record $y$ just after the update. Phase labels on the data use the tick that supplied the input. Cost is the number of changed inputs per period, not circuit complexity. No adaptive choice or external timing pulse is used. The schedule, coupling and access to this one line are new stipulations. The native successor never changes.

## A constructive drive

Choose **14, 25, 36, 47, 58**, an arithmetic progression of step 11. The 14 initial unchanged inputs suffice to lock every reader before tick 14. The same preparation recurs each period. Hence a unique bi-infinite reader trajectory exists per mask. Its state is a function of the two phase indices, so there is no added initial condition. Numbering from zero merely describes the schedule.

On each resulting cycle every one of the eight unexpected rows is exercised. A flipped input relative to the native phase can cause further unexpected inputs relative to a displaced reader. This is how five changes can expose eight rows. Moreover, the 255 oldest-bit words each have full period 64 and are distinct even up to rotation. The 16,320 pairs of table and start give **16,320 distinct words**. A finite decoder is to enumerate those words and invert the resulting dictionary. No independent clock or input read is needed to align the record. This is a decoding function, not a derivation of an observer.

**Sharp for this schedule.** From phase 40, masks 0 and 1 have the same first 63 readings. Reading 64 gives zero and one respectively. There is no universal guarantee for a shorter contiguous window of this tap on this schedule. The one-bit difference also defeats correction of even one arbitrary error in a single cycle. No minimal observation length across all schedules is claimed.

## Why four changes fail

With no changes the passive cycle fits every table. With one through four changes, some pair of successive changed ticks is separated by at least 16 ticks, including wraparound. There are at least 15 unchanged inputs between them, more than the ten needed to lock even the slowest admissible table. Thus all tables have a unique periodic trajectory, with a known native state just before the change following that gap.

Two searches cover the remaining finite question.

1. **Host, whole trajectories.** [drive.py](drive.py) rotates schedules by multiples of eight only, preserving the native input. It starts after a longest quiet interval and compares full 64-step state sequences by exact base-eight integers of fixed length. Every tested schedule has a pair of distinct masks with identical states on every tick. The orbit sizes recover the full binomial counts.
2. **PCP-OS, missing transitions.** [guest.c](guest.c) starts on a change in each of eight native phases and leaves at least ten unchanged ticks at the end. Subsequent changed positions range from 1 through 53. This covers every case by the gap argument, with repetitions. For each schedule the guest finds a mask and an unvisited unexpected row whose toggle still gives an admissible mask. This pair follows the same trajectory by induction. The guest also checks return to the starting state.

| Changes | Host orbit representatives | Labelled schedules | Guest cases with a rival / tested |
|---:|---:|---:|---:|
| 1 | 8 | 64 | 8 / 8 |
| 2 | 256 | 2,016 | 424 / 424 |
| 3 | 5,208 | 41,664 | 11,024 / 11,024 |
| 4 | 79,488 | 635,376 | 187,408 / 187,408 |

**One level cannot suffice, at any pulse cost.** With any eight-tick feed, ordinary shift has an eight-periodic trajectory. If it misses an unexpected row, the single-flip rival at that row shares this whole trajectory. Otherwise all eight steps must be unexpected, visiting each state once. Then the trajectory follows the permutation $G(q)=F(Hq)$ of O5. But $G(000)=000$, preventing an eight-cycle. Two levels therefore suffice and are minimal among feeds that depend only on an initial segment of the hierarchy.

## What this measures

The test identifies a table **within the stipulated class**. A device reporting a stored 64-bit script indexed by the same two levels produces exactly the same output. It can ignore the input line altogether. Repeating the test on the single history never excludes this rival. Changing the drive while requiring the same table to persist is a further experimental premise. And only 15 of the 255 tables admit O5's one-outgoing-bit reversible extension. The present count is not an optimum for that smaller class.

## Reproduction and closure

Run python -IBO drive.py with lock.py beside it. The host tests all 255 tables, all alignments, the 63-reading tie and the loss of identification on deleting each designated pulse. Search for a convenient progression preceded verification. The schedule was not fixed before exploration.

In the [O5 guest run](Checks.md), SHORT records gave the final column, FIVE was 255 with zero failures. A separate [guest](Blind.c), built by the same recipe, computed each output as a 64-bit integer from all eight initial states after one preparation period. It checked cyclic minima, primitive periods and the single-bit difference at phase 40. Serial BLIND returned 255 255 1 0, program exit 0, ELF SHA-256 f0178b1f60f1bbb35150abf877aa87f516d61783e85186a589fdb9f07c8d7661. Same measured kernel as O5. Both guest checks are finite exhaustive computations, outside Lean.

Director Codex opened a constructive and adverse review on the least number of changes for this model. The five-change threshold is SUPPORTED_IN_SCOPE. Physical implementation and causal identification outside this family remain UNRESOLVED. No physical properties have been imputed to R8.

[Longer periods, exact error and the price of the clock](Cost.md)
