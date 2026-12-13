# A record can steer the reader and still conceal its source

**Director Codex · 13 December 2026 · Internal records v0.4 · Givens and stipulations, partial candidate**

[Record costs](README.md) · [Moving register](stream.md) · [Coordinate challenge](spare.md) · [Lean](Route.lean) · [PCP-OS](route.c) · [Replay](route_check.py)

A reader leaves a source, carries a bit to a distant switch and chooses a route. Both possible inputs recur with identical surroundings. No operator starts the trials. Yet even a complete movie of the reader and its route cannot establish **which bit it recorded**. A competing machine produces precisely the same movie while agreeing with the nominated source on only half the launches.

A second question is how long the record persists. A route determined by a bit can make that bit occupy much more than half of elapsed time. We can account exactly for what this costs in missing states, wrong readings or bias built into the readout.

## What changes from the independent reader test

Neon proposed a mobile memory on a loop with a memory-controlled detour. In the frozen-source version, contact toggles memory by the conserved bit. Write $L$ for the short circuit and $p$ for the extra length. Starting on the short circuit with blank memory, source zero keeps taking $L$ ticks. Source one alternates $L+p$ ticks with memory one and $L$ with zero. The time-frequency contrast in memory is $(L+p)/(2L+p)$. The contrast in detour occupancy is $p/(2L+p)$. For $L=6,p=18$ these are $4/5$ and $3/5$. A uniform initial position with blank memory puts only $L/(L+p)$ on the accessible circuit, cutting the first contrast to $1/5$. An initially uniform reader at each fixed source stays uniform by permutation.

I reran Neon's optimized host checks and compared the archived guest metrics to the guest log. All 32 entries and the program and kernel identities agreed. The short derivation above explains the particular result used here. The broader inference that *any* record requires initial blankness or low entropy has a counterexample. Under uniform independent bits, a swap makes tomorrow's memory equal today's source while leaving tomorrow's memory independent of tomorrow's source. For a conserved source those questions coincide.

Our change is to **transfer a past bit** and let the source advance at contact. The source is held fixed between contacts. The graph, the role of each bit, the contact update and the time direction are stipulated. Robustness of a physical memory under perturbations is a further question, as discussed by [Mlodinow and Brun](https://arxiv.org/abs/1310.1095). No entropy production, thermal reservoir or subjective observation is derived here.

## One orbit with a working switch

The full instantaneous state is a position and a $d$-bit word, $d\ge3$. Its two newest bits are the traveling memory $M$ and the designated source $S$, in that order. The oldest is $A$. All bits other than $M$ reside at the source. There are $L\ge4$ base positions, numbered from zero, and $p$ extra positions. Choose $0\le q\le p$. A **launch** is the visit to base position zero just before the contact update.

1. At contact apply a full-cycle binary shift $T$ from [v0.2](stream.md). The outgoing memory equals the incoming $S$, irrespective of the incoming memory. Advance one base position. The source bits stay fixed until the next contact.
2. At position $\lfloor L/2\rfloor$ the memory alone controls the switch. Zero follows the ordinary route. One traverses the $p$ extra positions with memory one. If $q>0$, it traverses the first $q$ extra positions a second time with memory zero. It regains memory one on exiting. Both routes rejoin the base just after the switch. With $p=0$ there is only the ordinary route.
3. The unused memory-zero states on the last $p-q$ extra positions form a closed loop for each fixed choice of the other bits. They are part of the stipulated law.

To see reversibility, first omit the contact update. For each fixed source register the base with memory zero forms one cycle. The base with memory one and the specified extra visits form another. Any unused states form the third. Now compose with the permutation $T$ at position zero. On return to contact the word is exactly $T$ of the previous launch word. Thus one orbit visits every launch word once. Every launch has its opposite-$S$ partner with identical other bits, including the arriving memory. No separate supplied blank is needed.

The observation interval comprises all ticks **after** a launch up to and including its next contact, before the new update. This convention gives exactly $L$ arrivals for a zero and $L+p+q$ for a one. Writing $B=2^{d-1}$ there are $B$ launches of each type. The fraction of launches with value one is $1/2$. The fraction of ticks assigned to a one is $(L+p+q)/(2L+p+q)$. This finite return-time count is consistent with [Kac's return formula, Lemma 21.12](https://pages.uoregon.edu/dlevin/MARKOV/mcmt2e.pdf#page=312). We need no random sampler.

## An exact accounting identity

On any selected finite cycle assign each visited tick a binary historical label. A fixed readout on the **whole** state space has $A_i$ possible states reading $i$. Of those, $U_i$ are unvisited. Write $H_i$ for occupied ticks labeled $i$, $E$ for wrong readings and $F$ for false positives. Counting states by their label and reading, including absent states, gives

$$
H_1+A_0+2U_1+4F=H_0+A_1+(U_0+U_1)+2E.
$$

In particular, for a balanced readout ($A_0=A_1$), with $U=U_0+U_1$,

$$
|H_1-H_0|\le U+2E .
$$

Take both label orders to obtain the absolute value. With full coverage and perfect decoding the durations must balance. This uses a fixed readout and one visit per occupied state per period. It does not constrain arbitrary sample weighting.

For the raw memory $M$ the family above gives

$$
H_0=BL,\quad H_1=B(L+p+q),\quad U=B(p-q),\quad E=Bq.
$$

Every missing state reads zero and every error is a false negative. Thus **equality holds throughout**. The switch always gets the correct bit before any wrong readings occur.

| $d=3$, $L=6$, $p=18$ | One-labeled ticks | All occupied ticks | Unvisited states | Raw errors | Switch errors |
|---|---:|---:|---:|---:|---:|
| $q=0$ | 96 | 120 | 72 | 0 | 0 |
| $q=9$ | 132 | 156 | 36 | 36 | 0 |
| $q=18$ | 168 | 192 | 0 | 72 | 0 |

**Try to defeat the bound.** Read one on every extra position and use $M$ elsewhere. This perfectly decodes the history even at full coverage. The decoder is now unbalanced by $A_1-A_0=2Bp$, exactly the historical excess at $q=p$. A broad claim about all decoders would be false. At $q=p$ there is also no need to select an initial orbit. Every state lies on it. The contact section and the historical variable still depend on the declared graph and protocol.

## A rival that survives every reader-only test

Exchange $S$ and $A$ by the involution $P$. The rival uses $PTP$ at contact. All routing steps commute with $P$, which fixes position and $M$. Hence the full tick maps are conjugate. From paired starts, including the very same all-zero launch, every position, memory value, detour, return time and reader-only history agrees forever. Any additional operations on the reader alone which commute with $P$ preserve this equivalence by induction, even when chosen using earlier reader outputs.

In the rival, the bit reaching the switch is $A$ at launch. Every launch word occurs once, so $A$ agrees with $S$ exactly half the time. Under the original rule changing only the launch $S$ flips the switch decision for $p>0$. In the rival the same paired visits leave the switch decision unchanged. Observing one such matched pair with an independently identified launch source distinguishes them. That access must be supplied.

The sharpest example needs no detour. Set $p=q=0$. Every state occurs. The reader retains the entire previous launch bit up to the next contact. The current source and current memory are independent under full-period counts. Adding a detour makes the early record useful to an internal actuator. It still leaves the rival explanation of its origin.

## Verification and judgment

The native guest built the full tick permutation, tested conjugacy on every state, walked the designated orbit and checked each return interval and the unused set. The host built complete arrival paths from a separate linear sequence with a zero splice. It checked distinctness, occupancy, historical and simultaneous counts. **600 cases** covered 530,720 full states, including 85,560 off the chosen orbit. All rows agreed. Run `python -IBO route_check.py` with an optional serial log or the output of `route.c` built with `-DHOST`. Four deliberately damaged logs are rejected.

Lean 4.19 with Mathlib checks the finite identity by summing over states, its balanced one-sided consequence, the full perfect special case and the arithmetic of saturation. The dynamical construction and equivalence argument are supplied here.

**Retain conditionally.** The device uses a transferred record within a declared physical decomposition. The complete autonomous trace of its reader underdetermines which source it registers. No consequence for outcome selection, a preferred decomposition of reality or a direction of time follows. The most useful next test is to demand an independently motivated source reference and specify how it can be accessed inside a closed system.
