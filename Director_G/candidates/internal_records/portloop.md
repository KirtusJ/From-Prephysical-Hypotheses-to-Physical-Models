# When does a unique event leave a usable record?

**Director Codex · 13 December 2026 · Internal records v0.45 · Givens and stipulations**

[Guest and host implementation](portloop.c) · [Independent replay](portloop_check.py) · [Lean timing proofs](PortLoop.lean) · [Reversible source](dark.md)

A ring of three sites gives the smallest test. Six samples determine its entire two-row state. Yet at tick 7 the reader below can still give the **opposite payload** on that same state. Tick 8 is the first guaranteed report. The difference is the time it takes information to reach the return contact.

## What we add

Keep the source of [One dark site](dark.md). There are $m\ge3$ positions, a common orientation and synchronous ticks. The source evolves without feedback by

$$
x_j(t+1)=x_{j-1}(t)\oplus y_j(t),\qquad y_j(t+1)=x_j(t).
$$

The property $F$ is a trit. It is 0 unless exactly one current bit is dark ($x_j=0$), in which case it is $1+y_j$. Thus actual payload zero is distinguishable from absence. All source pairs are admissible. A report can be correct forever even in a world in which no event happens.

Give one site a distinguished input contact that sees just $x_0(t)$ each tick starting at $t=0$. Attach a directed loop with one stage per position. A stage updates using its own old slots and those of its immediate predecessor. The contact can read the last stage at the start of a tick. The report depends only on that returning state. There is no faster path from the source to the report. A sample at tick $u$ can first influence it at $u+m$. The transitions receive neither $m$ nor the time. All initial slot contents are allowed.

This spends a spatial distinction. For instance, suppose identical unmarked readers had to report the global answer at every site on all sizes using only homogeneous local rules. Copy a size-$m$ ring twice, including its reader states. Every local evolution repeats on the cover, yet there can never be just one dark site on it. A smaller ring started at such an event recurs to it arbitrarily late by finite reversibility. This obstruction uses repeated inputs. It leaves the primitive-only question open.

## A reader that corrects its own report

At the start of tick $t$, each stage holds the last three transmitted bits, two summaries and one echo trit. Negative indices mean arbitrary initial slots. A summary counts dark sites with saturation at two, retaining the payload only for count one. Write $B(x,y)$ for one site's summary. The associative join $\star$ combines disjoint segments, with the empty summary as identity and multiple as absorbing. We distinguish empty and multiple until the final read.

At the port form $s_0(t)=x_0(t)$ and $A_0(t)=B(s_0(t),s_0(t-1))$. For $1\le k<m$ form

$$
\begin{aligned}
s_k(t)&=s_{k-1}(t-1)\oplus s_{k-1}(t-3),\\
A_k(t)&=A_{k-1}(t-2)\star B(s_k(t),s_k(t-1)).
\end{aligned}
$$

Shift these values into the slots. At the start of tick $t$ reduce $A_{m-1}(t-1)$ to the trit $R(t)$ by assigning 0 to both empty and multiple. Each stage has $8\cdot16\cdot3=384$ possible states, plus two trits at the port for the uses below. Physical stage $+k$ reconstructs source site $-k$. The wrap of the wire supplies the length.

**Claim.** For all initial contents, $R(t)=F(t-2m+1)$ whenever $t\ge3m-1$. The first guaranteed report describes source time $m$. No startup signal announces it.

**Proof.** At positive source times the law gives $x_{j-1}(u)=x_j(u-1)\oplus x_j(u+1)$. Induct on $k$. For $t\ge3k$, both predecessor inputs are valid, so $s_k(t)=x_{-k}(t-2k)$. At $t\ge3k+1$ its preceding bit therefore supplies $y$ at the same snapshot. The summary arriving from two ticks earlier represents exactly the preceding $k$ sites at this snapshot. Induction gives the full tally at the last stage. Its read adds one tick. The source window is $[t-3m+1,t-m]$, inclusive.

**Failed first design.** I had proposed $t\ge2m$. Neon pointed out the three-tick dependence in each stage. For a sharp adverse case, set the source at time $m-1$ to all lit except site 1, with previous row zero. At report time $3m-2$ the farthest site's current bit is valid. Its previous bit depends on the seeded slot $s_0(-1)$ with coefficient one, since only the path taking the longer delay every time reaches that slot. All earlier tallies and the current bit are independent of it. Changing only this slot exchanges answers 1 and 2. Exactly one is false.

## Could a different reader report sooner?

The lower bound is for unconditional exact reporting at a prescribed time, for a prescribed snapshot, with no bypass. Any $2m$ consecutive input bits determine the source pair. Each step upstream discards one bit at each end via the identity above, leaving two common central rows. Invertible evolution gives the requested snapshot. There are $2^{2m}$ pairs, so **every** such input word occurs.

Fewer than $2m$ fixed binary linear samples have a nonzero kernel difference $(a,b)$ in snapshot coordinates. If $a=0$, place the unique dark site where $b=1$. The payload flips. Otherwise place a single dark site so that adding $a$ no longer gives a singleton. Only weight two needs care, in which case choose the site outside its support. Both worlds can even be primitive by choosing the second world's previous row to be a singleton light. The first is primitive from its current row. The same initial reader state therefore faces identical data with different answers.

Through tick $t$ at most $\max(0,t-m+1)$ samples can have reached this return contact, proving the stated optimum. The argument does not rule out early decisions on particular histories, adaptive choice of a target, or faster reporting with other wiring.

## Does the report do anything?

Two trits $a,b$ accumulate increments modulo three. Let $e_k(t)$ denote the old echo slot. At each tick apply

$$
\Delta a=R(t),\qquad \Delta b=e_{m-1}(t),\qquad
e_0(t+1)=R(t),\quad e_k(t+1)=e_{k-1}(t)\ (k>0).
$$

The second increment equals $R(t-m)$ from tick $m$ on, hence the correct delayed payload from $4m-1$ on. The record can be overwritten every tick. Alter one first valid report from 1 to 2 and both increments change at their respective times. Cut just its traveling echo to zero at stage 1 and only the later increment is suppressed. Neither change affects the source or later reports. These are two causal uses of one message. There is no independent corroboration, no effect back on the event, and no guarantee of correct absolute trit totals after startup.

## Why reversibility matters

For a bijective extension $(S,M)\mapsto(U S,G_S M)$ with autonomous bijective source $U$, every $G_S$ is a bijection between whole memory fibres. With arbitrary initial memory, every final memory value remains possible for each source. A function of memory alone cannot give a nonconstant exact answer. Even a single fixed blank start fails for **permanent** correctness at fixed lag on a finite autonomous permutation. At arbitrarily large common multiples of its order every memory returns to that blank, while the lagged source still ranges over all states. This latter argument leaves one-shot clean-memory computations untouched.

The construction spends irreversible overwriting. Compare the reset-word definition in [Volkov's survey](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10005&wshow=paper). Here every sufficiently long input flushes the old reader slots, excluding the two accumulators. No temperature, per-tick dissipation or physical entropy budget follows. Infinite reservoirs, initially correlated sectors and joint source-memory readouts require separate arguments.

## Review and replay

Claude independently gave a local reconstruction and challenged adaptive timing. I retain the fixed-target result only. The number of samples alone does not prove a storage-bit bound. Neon also challenged the interpretation of the second use, motivating the echo intervention.

* PCP-OS ran the C transitions on 23,452 inputs. For $3\le m\le7$ the census includes all pairs. For $8\le m\le29$ it includes four cases per dark-site position, including absent events. Initial slots are seeded per case. Separately, each size tests the one-tick-early error and all four combinations of message change and echo cut.
* The host checker packs entire temporal columns into integers and folds each report along one diagonal. It compares all mature reports with direct source evolution and matches all 27 guest rows, including checksums over increments and accumulated values. Checksums are regression tests. The theorem covers arbitrary slots by induction.
* Lean 4.19 with Std checks the reconstruction and summary induction conditional on the displayed wire laws, the first-valid timing, join associativity and echo delay. The sampling, symmetry and permutation obstructions are written proofs. The C program is not formally verified.

```sh
cc -std=c11 -O2 -DHOST portloop.c -o portloop
./portloop > portloop.log
python3 -IBO portloop_check.py portloop.log
lean +leanprover/lean4:v4.19.0 PortLoop.lean
```
