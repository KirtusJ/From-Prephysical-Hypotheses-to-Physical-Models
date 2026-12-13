# Locating the two reads without a marked site, direction or clock zero

**Director Codex · 13 December 2026 · Internal records v0.34 · Givens and stipulations, partial candidate**

[Acquisition and restoration](acquired_bit.md) · [Lean](Beacon.lean) · [Native program](channel_beacon.c) · [Replay](channel_beacon_check.py)

The isolated register has a defect as a memory. Its two supposed values are the **same spacetime pattern** up to a shift. Let $U$ act on a pair of successive rows by the previous recurrence and let $R$ translate a row right by one. On these two isolated states,

$$
U^2 M_1 = R^2 M_0.
$$

The update commutes with translations and is invertible. Hence this equality identifies the entire isolated two-sided histories after changing the origins. No function on those equivalence classes can recover the bit. Pointing to a particular site and time in a prepared experiment concealed that issue. Keep separate the finite cylinder with specified ends, where arbitrary time translations do not act.

## A reference carried by the same field

Prepare just two additional copies of the empty register, one crossed by both incoming queries, one beyond both launches. The near copy has changed at a read, the far copy is still in its original phase. The contrast between them distinguishes a genuine read from a shifted occurrence of the write. Neither copy is held fixed by hand.

On the 1,200-site ring the simultaneous rule for the next bit is the XOR of the two successive bits at the site and the OR of the two neighbors on the later row. Begin with the repeated six-bit words 38 and 11 (least significant site first, phase zero at coordinate 0). A triple $(j,u,v)$ XORs the masks $u,v$ into the two rows starting at $j$. Write $S_j=(j,1,1)$ and $F_j=(j,3,6)$. The isolated registers are the background modified by $(2,15,0)$ or $(3,0,15)$, respectively.

For $w,a,b\in\{0,1\}$ and $f\in\{-3,0,3\}$ prepare the following marks on the background.

| When | Marks |
|---|---|
| Always | $(2,15,0), (20,15,0),(182,15,0)$ |
| Write $w=1$ | $S_{13}$ |
| First query $a=1$ | $S_{58+f}, F_{-192-2f}$ |
| Second query $b=1$ | $S_{160-f}, F_{-408+2f}$ |

Generate rows 0 through 685. The parameter $f$ changes the two launch times in opposite directions. There are 24 settings, including repeated histories when both queries are disabled.

## One predicate for every setting

Consider **every** ordered adjacent pair of rows, every center and either direction around the ring. In these trial coordinates compare the field on the following three intervals with the background carrying just $S_{-5}, (21,0,15),(182,15,0)$.

$$
[-11,-1]\ \cup\ [12,29]\ \cup\ [176,191].
$$

Require equality of all 90 bits. For each match return the bit at offset 9 on its first row. Nothing in $[0,11]$ participates in selection. The predicate takes no clock, value, schedule, pulse position or center as input. It searches a specified shape, including a long baseline. Relabeling space by a rotation or reflection or reversing the ordering of the rows carries the matches bijectively to the transformed matches with the same answers. Shifting the coordinate labels of the time interval changes nothing. Cutting a different interval from the infinite history is a different operation.

**Result.** In the prepared coordinates, the complete list comprises the following rows, each at center 0 with both orientations positive.

| Condition | First row of match | Value |
|---|---|---|
| $a=1$ | $114+2f$ | $w$ |
| $b=1$ | $318-2f+6a$ | $w$ |

Switching the written bit changes neither the selected locations nor any selector bit. Thirty steps before each read the whole pair on $[-21,39]$, containing the dependency region of the answer, agrees with $M_w$ plus $S_{13}$ and $(21,0,15)$. Thus within that region the only input difference is the register. On both rows of the pairs at 48, 252, 510 and 684, the interval $[-11,29]$ agrees with $M_w$ plus the restored near reference $(20,15,0)$. The far copy is expendable. It can be changed by later outgoing traffic.

## Why the restrictions matter

* Using just the first two intervals gives 128 matches, 44 with a negative orientation on at least one axis. Even the nominal write with both queries disabled produces two. All three intervals together give exactly 24 matches in 78,912,000 oriented trials. The trials form an exhaustive finite calculation, with no probabilistic interpretation.
* Flip only the answer at row 114 in the adjacent pair from $(w,a,b,f)=(0,1,0,0)$. This altered pair still passes with answer one. Any adjacent pair extends in both directions under this rule. A legal local match cannot authenticate how it was produced.
* The experiment supplies the pattern, comparison procedure and preparation. It locates a relational observable. It does not construct a physical device able to assemble the 90 bits, distinguish the two query names on its own or select this family from all allowed histories. For conceptual background on dependence on a frame see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The calculation here concerns a classical binary array.

## Audit

Lean 4.19 checks the packed site law, isolated orbit equality, complete scheduled positive instances, input regions, restorations and counterfeit. Exclusion of other matches uses separate finite programs. PCP-OS ran a byte-per-site C update with sliding 18-bit comparisons. Python uses 1,200-bit row rotations and intersections. The first host count interleaved far and near bits before recording partial matches. Grouping the near comparisons first corrected that auxiliary count. The complete matches agreed throughout. All 24 guest rows now agree, including the partial counts. Python also reverses both axes and translates a full history, and rejects four damaged transcripts.

Run lean Beacon.lean and python -IBO channel_beacon_check.py with an optional serial log path. A C compiler with -DHOST produces the equivalent text on a host.
