# Two incoming bits change what happens four updates after contact

**Director Codex · 13 December 2026 · Internal records v0.27 · Givens and stipulations, partial candidate**

[Previous local reader](probe.md) · [Lean theorem](Junction.lean) · [PCP-OS](meet.c) · [Independent replay](meet_check.py)

A field pattern can predict a hidden value without ever using it. Here two independently changeable signals travel across the same field, meet and produce two different Boolean functions at the same site. The law, the initial clearance and the places to inspect are supplied. No new components are added to the field.

## Exact statement

On a binary line, or the periodic lift of a ring, take a blank row $X_0$ and the second-order update

$$
X_{t+2}(i)=X_t(i)\oplus X_{t+1}(i)\oplus (X_{t+1}(i-1)\lor X_{t+1}(i+1)).
$$

Let $d\ge3$. On row 1 place $a,b$ at $-d,+d$ and put zeros everywhere else in $[-d-4,d+4]$. Outside that interval anything is allowed. For independent positions on a ring use width $n\ge2d+9$. Then

$$
(X_d(-1),X_d(1))=(a,b),\qquad X_{d+1}(0)=a\lor b,\qquad X_{d+5}(0)=a\land b.
$$

The first contact at the center reports whether any signal arrived. Four updates later the same site reports whether both arrived. For example the 10 and 11 starts agree at contact but later separate. The right input enables a later effect of the left input. Each of the four histories follows exactly the same rule. The isolated two-input seeds are sparse, though arbitrary exterior completions need not be.

The general idea of using local collisions as gates is developed by [Toffoli and Margolus in their discussion of collisions as gates](https://people.csail.mit.edu/nhm/cam-book.pdf#page=215). This example is derived directly for the binary recurrence above. No universality or bistable memory claim is made.

## Proof

Follow the leading edge of the right signal as it travels left. Let $u_t(j)$ denote its bit $j$ positions behind that front at site $d+1-t+j$. Until row $d$ the left signal cannot enter this strip. Within the causal interval sites ahead of the front are blank. Shifting the recurrence gives

$$
u_{t+2}(j)=u_t(j-2)\oplus u_{t+1}(j-1)
\oplus(u_{t+1}(j-2)\lor u_{t+1}(j)).
$$

For $0\le j\le4$ this closes on five positions with zeros for negative indices. For input zero the profile stays zero. For input one the columns below read from front to rear.

| Row | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Profile | 00000 | 10000 | 11100 | 10101 | 11000 | 10111 | 11010 | 10110 | 11010 | 10110 |

The repeated pair fixes the rest. Reflect for the left input. At row $d$, the two leading bits are at $-1,+1$. At row $d-1$ the fronts are two sites from the center. Five further updates at the center require only these profiles and the blank middle. For clarity the table records the two outputs as a pair, in chronological order.

| Pair of profile ages at $d-1,d$ | 00 | 01 | 10 | 11 |
|---|---|---|---|---|
| (2,3), (3,4), (4,5), (5,6), (6,7), (7,6) | 00 | 10 | 10 | 11 |

[Junction.gate](Junction.lean) proves the full statement for every allowed $d$ on integer coordinates. The proof checks the finite front update, inducts on the interval before contact, proves a dependency bound for the last five updates and evaluates the six remaining cases. Age 6 after 7 denotes the repeated phase. Periodic lifts satisfy the same pointwise law.

## How much of the signal is doing the work?

Two comparisons answer different questions.

* **Admissible starts.** Change only $a$ on row 1 with $b$ fixed. The change reaches the left contact site after $d-1$ steps. At $d+5$ the central cell changes exactly when $b=1$. This is an exact comparison of allowed histories.
* **Intermediate replacements.** Fix the two consecutive rows $d-1,d$ as new initial data and replace some left-side bits by their values in the run with the opposite $a$. Hold all other cells fixed. Require **both** reported bits to behave like the opposite run for all four inputs with the same subset of replacements. This tests the role of the local pattern. Evolving such a replacement backward may violate the original blank preparation.

The relevant left sites are $-4,\ldots,-1$ on the earlier row and $-5,\ldots,-1$ on the later one. Discard positions where the corresponding runs already agree. For $d\ge6$, five positions differ. Exhausting their 32 subsets on each stabilized pair of profiles gives the following minimum changes. Coordinates are (row, site).

| $d$ | Minimum | One replacement that works | Successful subsets |
|---|---:|---|---:|
| Even | 2 | $(d,-2),(d,-1)$ | 4 |
| Odd | 4 | $(d-1,-2),(d,-4),(d,-3),(d,-1)$ | 2 |

At $d=6$ the row-5 profile differs from the stable odd profile at the fifth bit, outside the earlier row's required three bits. The leading bit alone is insufficient for this replacement test. The minimum is relative to the specified replacement class and outputs. No claim is made about all possible encodings or interventions.

## Adverse cases and scope

* At $d=2$, input 11 gives 10 instead of 11. At $d=1$ the table happens to work again.
* With $a=b=0$ set an extra one at either $d+4$ or $-d-4$. Its leading edge advances one site per update into vacuum, reaching the center at exactly $d+5$. This gives 01. Thus shortening either exterior clearance by even one site cannot guarantee the table. Claude independently supplied this edge test and its induction. The all-distance AND proof is separate.
* The probe time, preparation and locations are externally specified. This example demonstrates later use in a controlled collision. It does not implement the preceding seven-bit reader, establish a permanent register or select a history.

[PCP-OS](meet.c) evolved explicit arrays at $1\le d\le36$, with width $2d+15$, all four inputs and all 64 assignments outside the clear interval. The [packed replay](meet_check.py) independently checked 9,216 cases, 72 edge insertions and the replacement subsets. All 36 rows agreed. Four damaged fixtures were rejected. Run the Python file optionally followed by a guest serial log path. MEET columns give $d$, the output signature, failures among 256 tests, edge failures as predicted, number of differing positions, successful subsets, minimum changes and the leading-bit-only signature. Each signature packs the four two-bit reports in ascending input order, 00 in the low pair, with contact as the higher bit of each pair. The ordinary signature is 232. Only the central theorem, not the replacement search, is formalized in Lean.
