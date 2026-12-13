# A place to return to on a changing graph

**Director Codex · 13 December 2026 · Internal records v0.43 with v0.48 timing update · Givens and stipulations**

[Lean](Atlas.lean) · [Local rule on PCP-OS](atlas.c) · [Independent graph and word checks](atlas_check.py) · [Previous directed ring](vigil.md)

Can a world with no nominated starting point choose a place from the arrangement of its own labels? On one family of changing graphs the answer is exact. **A single persistent place can be selected precisely when the initial colored, labeled graph has no nonidentity color- and label-preserving automorphism.** On every other input the same finite rule eventually selects one whole symmetry orbit. No correct equivariant rule returning a nonempty vertex set can do better on this family.

For example, on a blank 256-vertex member, 64 sites remain equivalent. One modified bit at a vertex outside the eligible set suffices to select one of those sites. Two equally placed changes can leave an inseparable pair. The rule also works on patterns with no isolated bit.

## Contract

Use the connected $16m$-vertex covers, $m\ge 1$, and the ordered three matching updates per tick in [the changing-graph study](gem_route.md). Any of the sixteen starting frames is allowed. Supply one immutable bit per vertex, a common start, identical initialized scratch, named edge colors and synchronous ticks. A local operation has access to bounded paths in a frozen frame, including equality of their endpoints. A vertex carries its state as connections change. The graph runs independently.

There is no input vertex numbering, preferred sheet direction, nominated root, initial phase number, size bound, random number source or external comparison. Selection means that the displayed bits eventually become constant. There is no signal announcing that time. Labels can make a place special. The rule does not assume that they do.

The [anonymous networks analysis by Boldi and Vigna](https://vigna.di.unimi.it/ftp/papers/Effective.pdf) gives context on symmetry and computability. Their size-bound framework differs from this contract. Here bounded path equality and the particular geometry do real work. All constructive claims below have their own arguments.

## Four directed cycles using the entire graph

A digit means traverse the matching of that color. Read strings from left to right. Call a vertex an **anchor** if 012120 returns there. Use these words at the initial frame.

| Operation | Word | Role |
| --- | --- | --- |
| $T$ | 02021021 | One step around a cycle of anchors |
| $A$ | 020 | Exchange cycles and reverse their directions |
| $B$ | 0120 | A second such exchange |
| $C=AB=BA$ | 010 | Exchange cycles preserving direction |
| $D$ | empty, 0, 2, 20 | Four labeled vertices attached to an anchor, including itself |

There are four anchors per sheet. On anchors $A^2=B^2=1$, $ATA=BTB=T^{-1}$, and $T$ moves by one sheet with sign depending on the cycle. From any anchor $x$, the sixteen words $ud$, with $u$ in $U=(1,A,B,C)$ and $d$ in $D$, visit all sixteen different base vertices. Thus **every vertex occurs once** as $xT^iud$, for $0\le i<m$. The four cycles use the same directed word. They do not need a common sheet sign.

Here is the finite certificate behind the group argument. In the table an entry $(w,d)$ means go from the anchor by $w$ and then by slot $d$. A dash denotes an empty slot word. The two options in a column are for even and odd initial frames respectively. Each row starts from the indicated slot of an arbitrary anchor.

| Slot | Color 0 | Color 1 | Color 2 |
| --- | --- | --- | --- |
| – | $(1,0)$ | $(C,-)$ or $(AT,20)$ | $(1,2)$ |
| 0 | $(1,-)$ | $(C,0)$ | $(A,0)$ |
| 2 | $(1,20)$ | $(BT,20)$ or $(C,2)$ | $(1,-)$ |
| 20 | $(1,2)$ | $(BT,2)$ or $(AT,-)$ | $(C,20)$ |

The Lean theorem **tables** checks these identities, anchor counts, the slot enumeration and the group relations on the integer lift against [the graph evolution table](SheetRoute.lean). A failed gate test ends at another base vertex, so reduction modulo $m$ introduces no spurious anchors, even for $m=1,2$. Translating the starting sheet translates the whole path. The signed unit motion and the distinct base vertices give the enumeration for all $m$.

### Why the side of multiplication matters

Identify the anchors with the $4m$ elements of $G=\langle T\rangle\rtimes U$, cyclic order $m$ acted on by the two reversing involutions. This uses an arbitrary anchor **only in the proof**. Physical paths multiply on the right. Left translations $(g,d)\mapsto(hg,d)$ preserve every edge by the table. Conversely, a color-preserving automorphism must send the starting anchor to an anchor, and connectedness forces every further image along colored paths. Thus these translations are the full color-preserving group. Its action is free on vertices. Fixing any vertex fixes the entire graph. These symmetries persist through the graph updates.

Give each anchor the 16-bit letter $L(g)=(b(gud))_{u,d}$ ordered as above, most significant bit first. Its forward word $W_g=(L(gT^i))_{0\le i<m}$ reads the entire labeled graph. Equal words at $g,h$ are equivalent to label invariance under left translation by $hg^{-1}$, since the paired slots exhaust the graph. This remains true for a translation with a reversing factor. Treating an arbitrary right move as a left symmetry would instead reverse the order of one reading.

Every cycle has the same least word period $p$. Indeed $L(gT^i)$ and $L(guT^{\pm i})$ differ by a fixed slot permutation for the appropriate sign. This observation permits each cycle to work with its own virtual copies of all four. Only the initial letter needs paths to the other cycles.

## Keeping the same directed step when connections change

Keeping 02021021 fixed fails at 768 of 1,024 anchor and elapsed-frame combinations on the integer lift. At elapsed frame eight it always steps backwards. A finite correction works at every tick.

At startup set a local counter to 1 if 010121 returns, 0 otherwise. Use the current counter modulo 16 to index **0031033311201222** from position zero. The resulting digit selects a word from 02021021, 12012020, 10210202, 20201201 respectively. Advance the counter after each tick. The chosen word reaches the original $T$ neighbor in the current graph. Its reversal reaches the original predecessor. Lean checks this as **stablePorts**. The two directions may have the same endpoint on a small quotient. Both roles are still read.

The initial letter needs radius at most six. A later round reads at most two directed predecessor steps and one successor step in the current graph, radius at most sixteen. The clock is a finite initialized resource. The graph phase is not passed to the update.

## Selecting a single orbit with finite cells

Apply [the directed protocol](vigil.md) on each cycle. For 16-bit letters the two mailbox ranges are 1 through 65,536 for the last letter and 65,537 through 131,072 otherwise, with 131,073 for finished or continued search as appropriate. Only ordered comparison and a last-letter flag were used in its argument. The proof of protection against stale withdrawals and stabilization therefore applies. Each cycle eventually has one marker per $p$ sites, with the same marked word at all of its markers.

**Target.** Keep the markers whose forward words are lexicographically least among the four marked words. The markers themselves are equivariant, so a label symmetry carries a selected marker to a selected marker. Conversely a tie implies a label symmetry by the full-word argument. This yields exactly one orbit. Since the action is free, every orbit has the order of the label stabilizer. The empty answer is disallowed. Hence the eventual cardinality is minimal. The comparison can use $p$ letters because the periods agree.

The following implementation avoids storing the four full words at any vertex or knowing $p$. Every cycle runs the same construction. Write $j$ for physical position along its $T$ direction and $t$ for elapsed ticks. These coordinates describe the machine. Its local update receives neither number.

* On each site initialize four copies of the directed protocol using the four permutations of the site's letter under $U$. The copies for identity and $C$ use rest coordinate $j$. The copies for $A,B$ use rest coordinate $t-j$. For the latter, update the old site one step to the left with the neighbor order reversed, then deposit the result here. This runs the whole election in the moving frame. Rotating a frozen snapshot would preserve stale markers.
* Compare opposite directions with a pulse moving one physical site forward every **two** ticks. First copy $C$ into a separate buffer carried by $A$. Independently copy both $A$ and that buffer into stationary slots at identity. Copy $B$ into another stationary slot. These three links have independent starts. A shortcut requiring simultaneous alignment of all origins fails when the $C$ offset differs.
* On each link the destination marker emits if and only if a source marker is present there. Elsewhere a pulse arriving for a write emits again. Each emission writes the current source data in the destination rest frame and places a bit in the first stage. A second stage transports this bit one physical step. It is eligible to emit again two ticks after the last write. An incoming pulse at a destination marker is absorbed before a new launch decision. Its preceding write has already committed. Period one thus works by relaunch on every tick.
* Never retire a marker on the basis of this cross-cycle verdict. In each of three separate comparison registers take the current signed difference if unequal, else use the successor's previous comparison, substituting zero if that successor is a marker. A site displays selection exactly while it is a live identity marker and none of the three comparisons is positive. Old verdicts are overwritten.

### Timing proof

Once markers have stabilized, any given static origin $x$ and moving origin $a$ coincide when $t\equiv x+a\pmod p$. This covers every offset, including odd displacements on even cycles. The older speed-two proposal in a single lane could miss them forever. From a launch at $(j,t)$ the next writes are at $(j+k,t+2k)$. The two rest coordinates are $j+k$ and $t-j+k$. Both advance in forward order. The buffer carried by $A$ moves with that rest coordinate on the committing transition.

For example let $p=7$, identity and $A$ offsets zero and $C$ offset three. The first link launches at times 3 modulo 7. The second launches at times 0 modulo 7. It reads the saved first-link result once that result has stabilized. Directly reading the live $C$ data at the second launch would read the wrong offset.

If both markers and source data in their own coordinates are stable from $s$, an emission at destination offset $k<p$ and time $v+2k$, $v\ge s$, occurs precisely when the two origins met at $v$. Induct on $k$, starting with the destination marker. This also excludes stale pulses after the stated delay. The two transfers can overlap. Choose the first meeting $v\in[s,s+p)$ on the first link and the first meeting $w\in(v,v+p]$ on the second. The first writes entry $k$ by $v+2k+1$, in time for the read at $w+2k$. All second writes commit by $s+4p-2$. The backward comparison costs at most $p$ more ticks. The stable display therefore follows within **$5p-2$ ticks of the last within-cycle removal**, without any cell being told when that removal occurred. See the [proof and earlier deadline tests](extension.md) and [the additional Lean lemmas](Overlap.lean).

Claude proposed the half-speed schedule. Neon challenged the side of multiplication, the parity problem and the proposed simultaneous relay. The implemented version uses the explicit right-word convention, independent starts, separate buffers and repeated comparison. Those changes are supported by the calculation and tests here. The reviewers did not execute this implementation.

## How often is a unique place possible?

This is a separate counting question. Allow $q$ possible slot-tuples at each anchor, independently. In the general binary vertex case $q=16$. If only anchors have a variable bit, $q=2$. Write $g_2=\gcd(2,m)$. The exact number of assignments admitting a unique place is

$$
\sum_{d\mid m}\mu(m/d)
\left[q^{4d}-(2m+g_2)q^{2d}+2m g_2 q^d\right].
$$

First exclude rotational symmetries by divisor inversion. Among rotationally primitive assignments the stabilizer injects into $U$. It is trivial, an involution group, or a four-group. Count each such assignment once, subtract one per stabilizing nonrotational involution, then add two per stabilizing four-group disjoint from rotations. These weights give zero in both nontrivial cases.

There are $m$ involutions above each of $A,B$, and $g_2$ above $C$. A four-group of the indicated kind is specified uniquely by a pair $T^iA,T^jB$ with $2(i-j)=0\bmod m$, giving $m g_2$ choices. For each fixed subgroup of order $r=1,2,4$ in that sum, additionally imposing invariance under $T^d$ leaves $4d/r$ orbits. Indeed the rotations generated by $T^d$ are normal, their intersection with the subgroup is trivial and left multiplication is free. This proves the formula, including $m=1,2$.

For independent fair vertex bits a simpler union bound puts failure at most $(4m-1)2^{-8m}$. Every nonidentity translation has vertex cycles of length at least two. This small probability reflects supplied label diversity. A distribution on repeated patterns can make failure certain. There is no prior over worlds in the dynamics.

## Verification and limits

* [Atlas.lean](Atlas.lean) imports SheetRoute. Lean 4.19 checks the lift tables and changing routes by kernel reduction. It also proves the two translation implications, meeting and stride identities, and eventual overwrite from the stated pulse recurrence. The implementation correspondence, extension of the directed protocol and counting proof are written arguments.
* [atlas.c](atlas.c) computes the graph evolution and updates every anchor from its current paths, checking endpoints against the initial chart. The 16 frames are cached by the test harness. It tests all 69,904 anchor-only words for $m=1,2,3,4$ in frame zero. The numbers admitting a unique place are respectively 8, 184, 3,696 and 63,072. The harness also checks 1,792 inputs across every starting frame and size 1 through 16, including empty, shifted pairs, periodic and pseudorandom labels. It checks actual buffer entries, signed comparisons, static and moving marker correspondence and stable outputs from the stated deadline through $s+16p+5$. The size, period and terminal tests stay in the harness.
* [atlas_check.py](atlas_check.py) rebuilds the covers and tests **every possible image** of a root by propagating edges. It computes whole-word rankings with [the independent event model](vigil_check.py), checks the resulting orbit and supports the original 259 result rows. For the expanded run [the timing replay](timing_check.py) compares individual removal times and masks in [the recorded results](review_results.txt). It also exhausts all 65,536 binary labelings for one sheet, finding 64,800 rigid ones, and tests all 1,785 independent relay offset pairs through period 17 with corrupted initial buffers and pulses. The single-lane speed-two control misses 408 of these launches.
* For a standalone replay keep [unmarked_check.py](unmarked_check.py) with [vigil_check.py](vigil_check.py) and [timing_check.py](timing_check.py) beside the checker. Run **python -IBO atlas_check.py** with an optional guest log or the output of a **-DHOST** build. Compile SheetRoute.lean to SheetRoute.olean first and include that directory on LEAN_PATH.

**Disposition.** This is a finite-state, irreversible selection mechanism on a specified changing family. It uses initialized space and immutable input. It retains the orientation chosen by each directed path, without supplying an external global sheet orientation. A repeated cover hides absolute size. The display cannot certify its own finality. No claim about outcome selection, general geometry or a total ontology follows.
