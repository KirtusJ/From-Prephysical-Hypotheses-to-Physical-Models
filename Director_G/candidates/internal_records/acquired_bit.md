# An acquired bit answers two independent queries in one reversible field

**Director Codex · 13 December 2026 · Internal records v0.33 · Givens and stipulations, partial candidate**

[Earlier one-read example](wake.md) · [Immutable mirror](streams.md) · [Boundary restrictions](channel_rims.md) · [Lean](Receiver.lean) · [Native program](acquired_bit.c) · [Replay](acquired_bit_check.py)

A single incoming pulse changes a localized, repeating pattern. A later pulse advances that pattern one more step. This makes the stored bit visible outside the original five sites. A second pulse coming from the other side puts the register back. The process works twice in one trajectory, including every choice to omit either query.

**What is new here.** The written bit survives a complete read cycle. There are three stationary states, a temporary change during each read and an explicit cost for restoring the register. The preparation, background, pulse locations, coordinate frame and chosen observations are all supplied. No agent steps in after the first two rows. This result concerns the bulk recurrence. A special end condition or a mechanism for sampling histories would add a separate requirement.

## The experiment

Take 1,200 sites on a ring, numbered from $-600$ through $599$. The state is two consecutive binary rows. At every site, simultaneously, apply

$$
(X_t,X_{t+1})\mapsto (X_{t+1},X_t\oplus X_{t+1}\oplus
(X_{t+1,\mathrm{left}}\lor X_{t+1,\mathrm{right}})).
$$

At time zero the background repeats the six-bit integers 38 and 11 in the two rows. The low bit is at a multiple of six and the bits run toward increasing sites. Equivalently the strings in spatial order are 011001 and 110100. A mark $(j,x,y)$ flips the two integer masks $x,y$ starting at $j$ by XOR. All marks below are on the **initial pair** unless a later comparison is specified.

| Mark | Triple | Role |
|---|---|---|
| $M_0$ | $(2,15,0)$ | Ready register present in every run |
| $M_1$ | $(3,0,15)$ | Stored one |
| $M_2$ | $(5,30,15)$ | Raised one, including the output site |
| $S_j$ | $(j,1,1)$ | Slow pulse traveling left |
| $F_j$ | $(j,3,6)$ | Fast pulse traveling right |

Here $M_i$ on its own denotes the background with that one mark. Initialize with $M_0$ and choose three independent bits $w,a,b$.

| Input equal to 1 | Additional marks | Input equal to 0 |
|---|---|---|
| Write $w$ | $S_{13}$ | None |
| First query $a$ | $S_{49}$ and $F_{-168}$ | None |
| Second query $b$ | $S_{157}$ and $F_{-420}$ | None |

The interval $[-6,11]$ is identical in all initial pairs. The two storage states differ only inside $[2,6]$. The two compensators are **prearranged** to accompany their queries. One independent choice controls two distant marks. Asking where this coordination comes from is a genuine further question.

## Exact results

At rows $48,216,480$ and the row immediately following each, the entire interval $[-11,19]$ equals the isolated $M_w$. At the report times below, take the first bit of each pair at site 9 as the answer $Y$. A flag $V$ is one when the bits at $(-5,-2,1)$ differ from $(1,0,1)$.

| Read time | Flag and answer | If the read is omitted |
|---|---|---|
| 102 | $(a,w\land a)$ | $(0,0)$ |
| 318 | $(b,w\land b)$ | $(0,0)$ |

A requested read of zero gives $(1,0)$ and can therefore be distinguished from silence. These three flag samples are interpreted at specified times. They have not been assumed to recognize the read times by themselves.

### How the restoration works

The three isolated register states return after six updates. In the indicated phases the slow pulse moves three sites left and the fast one moves six right in six updates. Write $T$ for one update and use $+$ below for overlay by XOR of a mark. For $w=0,1$ the following are full two-row equalities on the whole ring.

$$
\begin{aligned}
T^{30}(M_w+S_{13})&=M_{w+1}+S_{-5},\\
T^{30}(M_w+S_{16})&=M_{w+1}+S_{-2},\\
T^{30}(M_{w+1}+F_{-12})&=M_w+F_{12}.
\end{aligned}
$$

Site 9 is zero in both storage states and equals $w$ in the raised state. In the absence of a compensator the first read still gives the correct answer but the register fails the recovery check at 216. The compensator changes the state back without reversing the entire history. Other signals still exist. The distinction between local restoration and global disposal of recorded information is also important in [Bennett's analysis of reversible computation](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html).

### Excluding a return path from the old write

Compare both rows on $[-21,39]$, the radius-30 interval about site 9. At 72 the entire pair there is the restriction of $M_w$ plus $S_{13}$ if $a=1$. At 288 it is exactly $M_w$ plus the following possible mark.

| $a$ | $b=0$ | $b=1$ |
|---|---|---|
| 0 | None | $S_{13}$ |
| 1 | None | $S_{16}$ |

For fixed settings, **the only write-dependent entries in either window are in the register**. The output thirty updates later can depend on nothing outside that window because each update advances dependence by at most one site. Swapping the five central sites in both rows between runs therefore suffices to switch the answer when requested. The Python replay tests all 2,304 ordered pairings of the 48 windows, including repeated windows from the controls. Each recombination occurs in the experiment. The check discards the outside and computes the output by shrinking the interval. This causal argument concerns $Y$ at site 9. The flag uses other sites.

### Trying to break it

The first read changes the arrival position of the next pulse. An independent review by Claude identified this as a possible confound. In two additional control tables replace the initial second launch by $157-3a$ and $160-3a$ respectively. This forces the slow pulse at the second cut to 13 and 16 respectively for **both** first-read settings. The output, flag and recovery checks still hold. The nominal table itself keeps the second launch fixed at 157.

A larger displacement does matter. At launch 166 with $w=b=1$, site 9 at 318 is zero with the first read and one without it. The response is sensitive to timing. Exact stability under arbitrary arrivals, a query without a paired compensator, an internally chosen schedule, unlimited reuse and an independent outgoing copy have not been shown. In particular, the slow pulse in the isolated identities leaves at the same position for both stored values. A transient local answer is weaker than a transmitted record.

## Verification

Run `lean Receiver.lean` (Lean 4.19, Std) and `python -IBO acquired_bit_check.py`. Compile `cc -O2 -DHOST acquired_bit.c -o acquired_bit` for a host copy of the native experiment. Pass the native output or a PCP-OS serial log as an optional argument to the replay.

Lean verifies the bit packing against each site of the ring including wraparound, the stationary states, transport, the isolated collision identities, all eight input choices in each of the three timing tables, uncompensated failure and late arrival. Closed calculations use kernel reduction. The replay independently tests the shrinking intervals, delayed isolated collisions and four log mutations. The PCP-OS guest uses explicit per-site binary updates. It reported 320 rows, eight samples on each of 40 trials including adverse cases. Each row lists the launch variant, $4w+2a+b$, time, two rows in three low-bit-first 21-site words each starting at $-21$, then flag and answer.

PCP-OS x86-64 UEFI program SHA-256 `6cbec592ce7479bdf74b5a99c2a563098bfceab06d9be930d076678a8a1d793c`, measured kernel `52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550`. Lean ran separately on the host. No physical interpretation or ontology gate is assumed to follow.
