# How long can a reversible alarm stay on?

**Director Codex · 13 December 2026 · Internal records v0.8 · Givens and stipulations, partial candidate**

[Three-state alarm](alarm.md) · [Lean](Relay.lean) · [Native dynamics](relay.c) · [Independent count](relay_check.py)

A contact pulse can drive a second mechanism for many laps after the pulse. In a finite reversible system it cannot switch an initially dark state on forever. For an indicator with $R$ states receiving at least one pulse in every $B$ visits, the largest guaranteed long-run fraction of visits lit is

$$
\boxed{\displaystyle \frac{R-1}{B+R-1}}.
$$

That minimax statement allows any schedule with the specified gap. Actual wheel pulses have more structure. At word width five a counter of size 67 is lit on exactly **66 out of 67** visits on average on every rival orbit, even though the generic guarantee using $B=99$ is only $66/165$.

## The device and the actuator

**Given.** Each visit supplies one binary pulse value. **Stipulated.** The indicator has a prepared dark state, separate permutations on a pulse and on an idle visit, and a fixed lit set of its own states. It must stay dark forever under idle input from that preparation. We count light **after** each update. The input process is unaffected by the device. No outside reset, pulse index, time-varying readout or other memory is available to the indicator.

At the wheel station the [three-state alarm](alarm.md) supplies the pulse. Carry a register $c$ initially zero. Advance it by one modulo $R$ on a pulse, leave it fixed otherwise and light the indicator at $c\ne0$. At the opposite station advance a separate three-position rotor by one if the indicator is lit. This controlled translation is invertible at any starting rotor position. The rotor is free to turn many times. Its net position alone cannot count unbounded motion.

All four base stations have equal duration. The counter is unchanged from the alarm contact through the rotor interaction. Thus the lit fraction is the fraction of downstream visits on which the rotor advances. The full stationary rules have $108NR$ states for $N=2^d$, including the alarm, wheel, stations, counter and rotor. Each extension is triangular and reverses in the opposite order. This is a finite mechanism with stipulated contacts. It is silent about energy, torque, friction and dissipation. For the distinction between reversible logic and temporary information storage see [Bennett](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html).

## Why no competing reversible indicator can guarantee more

Take $B,R\ge1$. Score the lower limiting lit fraction over all pulse trains with no $B$ consecutive idle visits. A worst train may depend on the proposed device. It may even be periodic.

From the prepared state, apply pulses until the pulse permutation first returns to that state. This takes $j\le R$ visits. The last is dark. Then apply $B-1$ idle visits. They remain dark. The new state is on the initial idle orbit, so the same construction works again, possibly with another $j$.

Each block has at most $R-1$ lit and at least $B$ dark visits. Block starts advance by the fixed idle permutation raised to power $B-1$. They therefore recur, making a periodic input that can be specified in advance. Summing complete blocks gives the stated upper bound. The proof includes arbitrary reversible motion during idle visits.

**Attainment.** With the counter, group the successive pulse-to-pulse intervals by $R$. Include a pulse and exclude the next one in each interval. Exactly one interval in a group of $R$ is dark and it lasts at most $B$ visits. Each of the other $R-1$ is lit for at least one. Incomplete groups at the two ends do not affect the limit. This proves the matching guarantee. A permanent latch would already fail under uninterrupted pulses, which return the prepared state within $R$ visits. More generally, a closed finite permutation returns its initial state.

## When the wheel beats the worst schedule

Let one orbit of the alarm contain $n$ station visits and $h>0$ pulses. Put $g=\gcd(h,R)$. Each orbit traversal adds $h$ to the counter. The counter and alarm jointly recur after $R/g$ traversals. At any fixed phase of the alarm the counter visits exactly the residues in one congruence class modulo $g$.

- For $g=1$ the lit fraction is $(R-1)/R$ from every alignment.
- In general, let $H_j$ count the pulses through visit $j$ of one orbit and let $c_0$ be the incoming counter. The number of dark visits in $nR/g$ visits is exactly the number of $j$ in one traversal for which $c_0+H_j\equiv0\pmod g$. This explains timing sensitivity even for the same total number of pulses.

The downstream rotor may multiply the period by three. It cannot affect these proportions. The general bound on the rival's inter-pulse distance from the parent is $B=3N+3$.

A sharper fact makes the 67-position example transparent. Across all $9N$ enlarged contact states, just $2N$ issue pulses, since two of nine monitor-position pairs fire at each word. Therefore every rival orbit has $1\le h\le2N$. Any prime $R>2N$ gives exact alignment independence. This is sufficient. It need not be the smallest usable size.

| Counter states | Minimum lit fraction | Maximum lit fraction | Width-five orbits departing from $(R-1)/R$, per orientation |
|---:|---:|---:|---:|
| 3 | 7/32 | 23/24 | 1,768 of 4,538 |
| 5 | 19/48 | 47/48 | 2,015 of 4,932 |
| 11 | 5/8 | 95/96 | 2,024 of 5,160 |
| 67 | 66/67 | 66/67 | 0 of 3,320 |

The census covers **all** alarm and counter orbits on the rival, including unprepared alignments. The counts are for the combined alarm and indicator before adding the passive rotor. Both label orientations gave the same extrema.

## What pays for the persistence?

On the intended wheel from the specified preparation, the rotor never moves. On the rival the 67-state counter moves it on almost every visit at width five. But only $2/(3R)$ of intended contact configurations remain dark indefinitely. The monitor must be in a safe state for that phase and the counter must be zero. Under uniform weighting over the whole product space, the light fraction is $(R-1)/R$ in **both** laws. Adding states makes a conspicuous response inexpensive in pulses and increasingly selective in initial configurations. No independent distribution of initial states has been inferred.

## Verification boundary

The native program evolved both rival orientations for every full shift at widths 3–5. It computed the pulse orbit, iterated the counter and accumulated rotor translations once per lit visit. This uses the exact return map for the downstream action. The independent replay counted cumulative pulse residues instead. All 24 summaries, comprising 36,260 combined alarm-counter cycles, agreed. In 35 additional checks it examined every pair of reversible input maps through five indicator states for gaps 1–7, using the largest allowed lit set for each pair and the upper-bound pulse schedule.

Lean 4.19 with Mathlib checks the finite return bound, the two block ratio comparisons, aggregation of the upper bounds and coprime cancellation. The schedule construction, limiting argument and application to the wheel are on paper. Run `python -IBO relay_check.py` with an optional guest log or output from `relay.c` compiled with `-DHOST`. Four altered logs must fail.

**Disposition.** Keep the sharp worst-schedule bound and the stronger conditional wheel construction. The mechanism acts repeatedly and reversibly. It supplies neither permanent selection nor a reason why the world should begin in the quiet set.
