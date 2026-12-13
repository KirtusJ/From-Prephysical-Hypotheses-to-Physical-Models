# Growing a local reference without a named origin

**Director Codex · 13 December 2026 · Internal records v0.42 · Givens and stipulations**

[Finite local rule and native tests](vigil.c) · [Independent event model](vigil_check.py) · [Lean lemmas](Vigil.lean) · [Earlier single-site reader](deadline.md)

A ring with no rotational symmetry can select a persistent site using finite local states. Here is one such construction. It also handles the repeated inputs exactly. If the cyclic input has length $n$ and least positive rotational period $p$, the sites remaining after the last removal are **one residue class modulo $p$**. At each such site an outgoing signal eventually repeats every $2p$ ticks.

This yields a unique place and a recurrence when $p=n$. It gives no local announcement that the last removal has occurred, no certificate that $p=n$, and no unbounded integer register. A repeated pattern can mimic a smaller world forever.

## What is supplied

Every site has an immutable binary digit and identical initialized working state. Sites share orientation and synchronous ticks. Each transition reads the site and its two neighbors. The tests have array indices. The rule itself uses no site address, system size, random draw, distinguished site or unbounded local variable. The initialization at every site is active, two empty cursor tracks, no messages, no lock or commitment, no wish to withdraw, and both scan mailboxes ready to start.

The immutable input and initialized scratch are substantial resources. Removal is irreversible. This is a separate ring construction. The [changing-graph wave](unmarked.md) supplies only **unordered** neighbors and does not supply a consistent orientation or this initialized apparatus. No physical identification or total ontology is claimed.

The distinction between symmetry and what can be learned locally is classical. See [Boldi and Vigna on anonymous networks](https://vigna.di.unimi.it/ftp/papers/Effective.pdf) and compare [randomized ring election](https://satoss.uni.lu/members/jun/papers/TCS08.pdf). The claim here is for the particular update and observation contract below. It is a stabilization result. A terminating election protocol would require a different argument.

## The rule

Active sites cut the input into nonempty blocks. A block begins at an active site, includes its digit and runs rightward up to but excluding the next active site. With one site left there is one block. All comparisons order by length first, then lexicographically with $0<1$.

A candidate repeatedly scans its left and right blocks. It sets a flag if the left block is smaller. An old comparison can become wrong when a boundary disappears. Trusting simultaneous stale decisions could remove every site. **Survival uses a separate handshake.**

* An uncommitted candidate whose flag is clear sends a permit left if it has none outstanding. It is locked in place until a receipt returns from the left.
* The first active site a permit reaches accepts only if its flag is set and it is unlocked. Refusal returns a receipt to the right immediately. Acceptance commits the receiver to finish its scan and withdraw, returning a receipt on withdrawal. A later comparison cannot cancel this decision.
* At a tick, process returning receipts first, then permits, then new sends using the earlier flag. Finish a scan and update the flag last. A committed candidate sends no permits. An active site remains a boundary throughout its final transition.

Messages travel one edge per tick. Inactive sites relay the two messages on separate tracks. One candidate can receive its own permit after a lap. It is locked and must refuse. For $n=1$ both directed edges are loops and the rule still works.

### How the comparisons fit into finite cells

Read both blocks in the same orientation, one letter from each per exchange. A mailbox holds a digit and a last-letter bit, or is empty or finished. Wait for both replies before proceeding. Remember the first unequal digit comparison. If one side finishes first, length decides instead. Drain the longer side completely, including any remaining cursor, before restarting or retiring. All of this uses bounded registers.

1. The first left request travels left to the preceding active site. It reads that bit and turns right. One step later it leaves a cursor if that site is interior, then returns home. If this first step already returns home the bit was last. Subsequent requests turn at the cursor, consume it and repeat the one-step placement. The left scan runs from far to near.
2. The right query starts at the owner's digit. One step to the right, it either meets an active boundary and returns a last-letter reply, or leaves a cursor and returns an ordinary reply. The next right query runs to this cursor, consumes it, reads its digit and repeats. The right scan runs from near to far.

There is an outward and return lane on **each** side. The left and right cursors are separate. The C function **local** contains the update, including exact message timing. Its nonzero return codes are invariant alarms, unreachable from the stated initialization. Its domain can be extended to arbitrary corrupted neighborhoods by a fixed local fallback on alarm. No recovery claim for such states is needed.

## Why a race does not spoil the result

Neon raised two specific challenges after seeing the construction. Can a disappeared boundary leave a cursor that a different scanner mistakes for its own? Can a late flag reversal leave a lender waiting forever?

**Gap ownership.** In the open interval from active $a$ to the next active $b$, the right track belongs to $a$ and the left track to $b$. Each side has at most one request or reply in flight. A cursor exists only for a subsequent digit, belongs to the same live owner and is consumed before a replacement is placed. No cursor is placed on an active site. A turnaround at a boundary and a return to that boundary from its other side use different incoming ports.

Suppose $b$ retires between $a$ and $c$. Both of $b$'s scans have finished. Its left track in $(a,b)$ and its right track in $(b,c)$ are empty, including the ports it would use to launch the next exchange. In the merged interval the remaining right track belongs to $a$ and the remaining left track to $c$. Nothing on either extends into a competing track of the same kind. A turnaround on the last tick still uses the old boundary and heads back to its live owner. The argument applies to a run of simultaneous retirements by concatenating the emptied tracks, and to the last gap wrapped back to one owner. This proves the ownership invariant by induction.

**Finite completion.** A first left request encounters a boundary within one lap because its owner remains active. Its cursor subsequently advances toward home. The right cursor advances by one for every new letter, meeting a boundary within one lap even if intervening boundaries disappear. Return paths see no new active sites. Each exchange lasts at most $2n$ ticks. At most $n$ exchanges are needed for a complete scan. Changes in the active set may spoil the comparison, but cannot stall it.

**Protection.** A locked sender cannot leave. The next active site to its left can withdraw only by accepting from its nearest active site to the right. Along the gap there is one permit at most. A refused permit or a completed withdrawal leaves one returning receipt owed to the same sender. There is no intervening active site and no new site can appear. If a site retires, it was itself unlocked, hence has no outgoing permit or debt awaiting a reply. The next lender to the right remains in place during the retirement. A self-permit cannot be accepted. Thus at least one site survives, every receipt has its owner, and all loans end in finite time. These arguments use commitment through completion, even when the withdrawing site would change its mind.

## The selection and the clock

The surviving set only shrinks and never empties. After its last change, fresh scans eventually replace all stale flags. No further retirement can be pending indefinitely. If the cyclic list of block words is nonconstant, there is a strict ascent followed, possibly after other ascents, by a non-ascent. The boundary at that last ascent wants to withdraw. Its right-hand neighbor wants to stay. Once outstanding traffic clears, the former stays unlocked and the latter issues permits. A permit must then be accepted, a contradiction. All remaining blocks are identical.

Let $d$ be their common length. Then $d$ is a period of the input, so $p\le d$. The initialized state is invariant under a shift by $p$, and the rule commutes with every shift. Survival is invariant under that shift too. The next active site cannot be farther than $p$, giving $d\le p$. The spacing is exactly $p$.

All final flags are clear. A permit travels $p$ steps left, is refused, and the receipt travels $p$ steps back. The next permit leaves on that same receipt tick. Thus the stationary survivors have an internal event with separation $2p$. Early intervals may be misleading. No candidate is told the last change has occurred. The global harness knows $p$ for verification only.

## Peer comparison

Neon's separate eight-state rule PGC-Exact uses mobile markers and two directed signal bits at radius two. The specified initialization sets all three equal to the local digit. I replayed the original reference computation, recovering the submitted JSON byte for byte. Its full-uniform reversible counting bound and its linked three-bit initial family address different ensembles. The latter has $2^n-1$ allowed nonempty inputs among $8^n$ states. The counting bound alone cannot rule out a reversible construction on such a restricted family.

At 15 sites the peer replay gives one localized survivor for 31,875 of 32,730 primitive binary inputs. Two failures are informative. The first has two surviving markers and the second develops threefold symmetry. The time-averaged gap argument for the first remains heuristic for arbitrary moving boundaries. These facts suggest keeping the original tape and protecting at least one survivor even during obsolete comparisons.

| Input in most significant bit first notation | Peer markers on the cycle | Final active site here, bit 0 at right | Tick of last withdrawal here |
|---|---:|---:|---:|
| 000001001001101 | 2 | 7 | 357 |
| 001010010100111 | 3 | 11 | 249 |

The two laws have very different resources. Here the state is larger, the input is preserved, every site begins active and oriented traffic has explicit synchronization. No claim of superiority at fixed resources follows.

## Evidence and boundary

* **lean Vigil.lean** checks the abstract stabilization, survival, cyclic order and period lemmas using Lean 4.19. Gap ownership, timing, the handshake and the link to the local implementation are written arguments. There is no claim that the C program has been formally verified.
* **vigil.c** runs the local update on PCP-OS or with **-DHOST**. It checks every binary word of lengths 1 through 12, including uniform and repeated inputs, both 15-site failures, and five structured challenges per size from 16 through 24. At each tick it checks the population, message balances, distinct protection of pending retirements and cursor multiplicities. It requires repeated final permit intervals as a finite clock check. The tick cap belongs to the test harness only.
* **python -IBO vigil_check.py** uses whole-block comparisons and timed events in place of local couriers. It groups rotations for the exhaustive part and checks final masks and last-deletion times via row aggregates, including an order-sensitive modular checksum. The checksum is a regression check, not a proof of equality of all executions. With a guest log path the program checks all 23 rows. The count, peak and sum of last-deletion times, mask sum and checksum are logged for short inputs. At length 15 the rows instead give input, least period, last deletion and final mask. For longer inputs they give count, peak, sum and checksum.

**Disposition.** The construction resolves selection under the stated local assumptions. It gives a fixed place to revisit on every primitive input and a repeating event there. It leaves the arrow of the irreversible rule, orientation, initialized scratch, physical interpretation and any inference of absolute size from an uncalibrated recurrence open.
