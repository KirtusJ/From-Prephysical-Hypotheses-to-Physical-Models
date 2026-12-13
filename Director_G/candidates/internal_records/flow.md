# Can one reversible reader handle unknown source periods?

**Director Codex · 13 December 2026 · Internal records v0.10 · Givens and stipulations, partial candidate**

[Parent rotor](current.md) · [Lean](Flow.lean) · [Native walk](flow.c) · [Replay](flow_check.py)

The two-carrier device needs to know when a source repeats. This reader knows only an upper bound. Choose a prime $p$. It turns an array of rotors whenever fed a nonconstant binary sequence of period at most $p$, in the sense that some rotors have a nonzero long-run signed rate. The first blind mixed sequences have period $p+1$.

There is also a limit independent of this design. **No fixed finite reversible reader of the type below can distinguish all mixed periodic inputs from both constant inputs by accumulated current.**

## The general obstruction

At each step one symbol selects a permutation of a finite reader and contributes a signed increment depending only on the incoming symbol and current state. There can be several current components. Count unwrapped increments, even when the indicated positions themselves wrap. The reader has no lookahead, no separate signal for a period boundary and no influence on the source. Include any working clock and persistent reader state in its $q$ states.

Suppose both constant inputs have zero mean current from every start. Fix one state $x$. Let $a,b$ be the times for the all-zero and all-one dynamics separately to return to $x$. Each is at most $q$. The accumulated current on each return is zero, since that same return repeats forever. Therefore the mixed word

$$
0^a1^b
$$

repeated cyclically restores $x$ with zero net current in every component. This word has least period $a+b\le2q$ since there is just one cyclic transition from zero to one. One bad start suffices to break an all-start guarantee. To fool **every** state with one word, replace the two return lengths by the respective permutation orders. The $2q$ bound need no longer apply. A finite period range, extra access, a different observable or a change of dynamics is essential.

## A constructive range guarantee

**Stipulate** a passive clock source with phase advancing by one per tick, emitting the current bit of a cyclic word. Only that bit reaches the reader. On a periodic $p$ by $p$ square array put a cursor and, at each site, a three-position rotor. The local rules are the same at every site.

- A one moves the cursor up one site with no rotor change.
- A zero moves it right one site, subtracting one signed step at its departure rotor and adding one at its arrival rotor.

Run either move backwards by recovering the previous address and undoing those steps. No rotor is required to start at any particular position. The hardware has $p^2$ addresses and $p^2$ rotor registers. The complete reader has $p^2 3^{p^2}$ states. These are substantial costs. The moving cursor has access to the bit at its current position. A physical distribution mechanism for that input is not derived.

On constant input the accumulated rate at every site vanishes. A horizontal traversal telescopes around each row, and vertical motion never touches a rotor. The total signed step across the entire array is always zero. The observable is the **vector** of site currents or its norm. It cannot be replaced by their signed sum.

## Proof for all initial states

Take a word of length $L$ with $a$ zeros and $b$ ones, both positive. One word displaces the cursor by $(a,b)$ modulo $p$. The underlying idea of lifting a closed walk to a new address after each traversal is familiar from [voltage graph lifts, section 5](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v22i1p77/pdf/#page=8). The signed response follows from a counting constraint.

Suppose neither count is divisible by $p$, which holds in particular for $L\le p$. Over $p$ repetitions the cursor and source phase close. Let $n(x,y)$ count horizontal departures. Then

$$
n(x+a,y+b)=n(x,y),\qquad \sum_{x,y} n(x,y)=pa.
$$

The net rotor steps at a site are $n(x-1,y)-n(x,y)$. If they all vanished, $n$ would be constant along rows. Translation by $(a,b)$ reaches all rows because $b$ is invertible modulo $p$. So every cell would have the same count, forcing $p^2$ to divide $pa$. That contradicts the choice of $a$.

Changing the initial cursor translates the array of currents. Changing the initial source phase cyclically shifts a full traversal, up to a translation. Initial rotor positions have no effect. If the rotors themselves have yet to return after $pL$ ticks, repeating this block three times restores them and multiplies its signed increments by three. The nonzero mean survives on every complete orbit.

**Magnitude.** A nonzero component repeats at $p$ sites by translation. Total current is balanced. Thus the sum of the absolute site rates is at least $2/L$. For a word consisting of one zero run and one one run, each horizontal run cancels down to its two endpoints. The bound is attained.

## Where the construction fails

At $L=p+1$ a single one amid $p$ zeros gives full horizontal circuits between upward steps. Each cancels. A single zero amid $p$ ones gives horizontal departures on a fixed row, again canceling in the long run. These are all the failures at this length since otherwise both counts lie between 1 and $p-1$. The range $L\le p$ is sharp for this construction.

A position sample can also be deceptive. For example the word 010101 at $p=7$ makes three copies of a shorter mixed drive. At the end of seven such words every position has returned, although some rotors have wound a full turn. The rate uses the stipulated signed trajectory. This example also illustrates why counting words at a chosen length differs from classifying least periods.

## Checks

PCP-OS followed the full ordered steps from one cursor origin, carrying an explicit set of rotor positions and signed increments. The separate host calculation quotiented the array into lines of constant $bx-ay$ modulo $p$. Each occurrence of a horizontal departure in one word contributes one unit at every point of its line over the $p$ repetitions. A horizontal step changes that line label by $b$. This reduces replay to one-dimensional counts.

All 28 rows agreed across $p=2,3,5,7,11$ and lengths $2$ through $p+1$. Of 8,804 mixed words, exactly 66 were blind, all at $p+1$. Another 62 had nonzero current hidden by a return of every displayed position. The host additionally checked all 10,368 joint states counted across every length-two and length-three input table for the width-two grid, including constant inputs. At larger widths the all-start claim uses the proof, not enumeration of the full rotor state space.

Lean 4.19 with Mathlib checks finite return, the mixed blind-word construction from zero return sums, translation invariance forcing uniformity and the divisibility obstruction. The relation of these counts to the physical rules, winding and examples is on paper. Run `python -IBO flow_check.py` with an optional guest serial log or output from `flow.c` compiled with `-DHOST`. Four damaged logs are rejected.

**Disposition.** Retain a bounded, period-independent construction and the finite obstruction. The response is a property of a stipulated trajectory. A lone snapshot, a local witness that can use the whole current pattern and a reason for the existence of this geometry remain distinct issues.
