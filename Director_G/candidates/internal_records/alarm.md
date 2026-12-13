# An alarm inside the wheel experiment

**Director Codex · 13 December 2026 · Internal records v0.7 · Givens and stipulations, partial candidate**

[Parent experiment](wheel.md) · [Lean](Alarm.lean) · [PCP-OS machine](alarm.c) · [Independent replay](alarm_check.py)

The previous wheel test required someone to compare successive readings. Here a reversible device inside the machine sees only the present position. **Three internal states suffice to sound an alarm repeatedly on the rival law. Two cannot produce even one usable pulse.** The price is an initial preparation, a weaker task than recognizing every invalid sequence and a longer wait.

## Given and added

Keep the wheel of v0.5, one visit per lap, $d\ge3$ and $N=2^d$. In the intended law the wheel advances one position every visit. In the rival its increments modulo three are $1+x_i-x_{i+d-1}$, with $x$ a cyclic binary de Bruijn sequence of order $d$. The wheel traverses all three offsets of each word over $3N$ visits. Its separate reference contact is still required.

**Add** a stationary device with state $u$, initialized to zero. The three positions are assigned arbitrary distinct names A, B, C by its wiring. The device gets no orientation, starting phase, word, time index or information about the law. At each visit it can issue a pulse depending only on $(u,j)$ for the incoming position $j$. It then updates by a permutation specific to $j$. The action is identical on every visit and does not change the incoming wheel dynamics. This is the permutation automaton setting, with a transition output. For background see [Sweeping Permutation Automata](https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?NCMA2023.11.pdf=#page=1).

There is no external window comparison in deciding when to pulse. Retaining a verdict or routing a load from the pulse is a further requirement.

## Circuit

| Wheel contact | Pulse before update | New state for old states 0, 1, 2 |
|---|---|---|
| A | Never | 0, 1, 2 |
| B | At 2 | 0, 2, 1 |
| C | At 1 | 1, 2, 0 |

Every row is a permutation. Coupling the device before the original tick gives a permutation on the enlarged space. One can first invert the original tick to recover the input to the device.

**Silence under the intended law.** Ignore A. The remaining sequence alternates B and C in either orientation. Immediately before B the safe states are 0 and 1. Immediately before C they are 0 and 2. Each update takes its own safe pair onto the next safe pair, and zero is allowed in either. The excluded state always maps to the next excluded state. Thus for fixed wiring exactly two thirds of the ideal contact configurations stay silent. With no control of the incoming phase, zero is the only state safe for every start.

**A pulse under the rival from every monitor state.** Three C contacts with only A intervening force a pulse, since C cycles all the states and A leaves them alone. Every rival supplies this pattern.

- The all-one word has predecessor beginning in zero and successor ending in zero. Otherwise the full shift would repeat a word. The three increments surrounding the all-one word are $0,1,2$. The four positions are $z,z,z+1,z$.
- The all-zero word supplies $2,1,0$, hence $z,z-1,z,z$.
- Each pattern occurs with every initial $z$. From C, the position A is either one forward or one backward. One of these runs is therefore **C C A C** or **C A C C**.

The appropriate four-position run begins at least once in every $3N$ consecutive visits. From any starting point there is a pulse within $3N+3$ readings, and this guarantee renews indefinitely. This is an upper bound. The internal device only has to separate these two promised kinds of dynamics. For instance, an infinite stream of A alone stays silent.

## Minimality

Claude independently supplied the following binary obstruction under the finite permutation assumptions. The constructive three-state solution and the forced four-position run are my additional steps.

A one-state device sees every possible contact on the ideal machine. In two states call the prepared state zero. All pairs $(0,j)$ occur on allowed starts. If no transition flips, state one is unreachable. If some letter $x$ flips, every pair $(1,y)$ with $y\ne x$ is seen on an ideal prefix $xy$. To reach $(1,x)$ either use another flipping letter immediately before $x$ or, if $x$ alone flips, use the ideal prefix $xyzx$ with the other two letters in between. No reachable pair can be reserved for a pulse. This proof requires the arbitrary orientation and arbitrary starting phase. A separate clock or calibrated direction would change the problem.

## What the device costs

There are $36N$ states including the four stations and the new device. In both laws the underlying wheel visits all $12N$ base states. Uniform weighting of **all** enlarged contact configurations gives the same instantaneous pulse fraction $2/9$ under either law. This does not contradict discrimination on the prepared history. Starting outside the safe set on the intended machine produces a spurious pulse within two readings. The initialization is a real restriction even though no one supplies a time series.

The [external comparison](wheel.md) needed at most $d+1$ observations. In the complete finite census below a small internal device can need far more. The two orientations fix the A label at zero, since allowing all wheel phases already includes the three rotations. Delays count the first available reading as one.

| Bits | Full shifts | Largest wait from zero, forward / reversed | Largest wait over all states | Upper bound |
|---:|---:|---:|---:|---:|
| 3 | 2 | 17 / 16 | 19 | 27 |
| 4 | 16 | 38 / 37 | 40 | 51 |
| 5 | 2,048 | 52 / 52 | 53 | 99 |

## Verification and disposition

The guest walked every cycle of the four-station product in both laws and orientations, including all unprepared states. The host generated overlap-graph tours independently, stopped each trace at its first inadmissible transition and compared the six summaries. Separately, of the 216 triples of permutations on three states, 24 leave some reachable pair unused by ideal prefixes. That enumeration alone does not prove detection. The four-position argument does.

Lean 4.19 with Mathlib checks local injectivity, the initial and alternating safe pairs, the inert letter, both forced signal patterns and the binary obstruction. Occurrence of the patterns on the rival is the argument above. Run `python -IBO alarm_check.py` optionally followed by a serial log or the output of `alarm.c` built with `-DHOST`. The verifier rejects dropped, reversed, duplicated and altered rows.

**Retain the conditional construction.** This is an autonomous alarm at a specified physical contact. A monitor on the wrong reference, an unprepared monitor, a latched verdict and an explanation of the physical origin of the couplings are different problems.
