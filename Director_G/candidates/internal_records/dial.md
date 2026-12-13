# A single dial in place of a rotor array

**Director Codex · 13 December 2026 · Internal records v0.11 · Givens and stipulations, partial candidate**

[Range theorem](flow.md) · [Lean](Dial.lean) · [Native machine](dial.c) · [Independent replay](dial_check.py)

Two counters and one dial suffice to respond to every nonconstant binary input of period at most a chosen odd prime $p$, whatever their initial settings. At $p=7$ the reader has **441 states**, down from $49\cdot3^{49}$ for the array. The price is a distinguished counter value and nonuniform angular steps. This device answers only whether a drive is constant in the declared range. It does not preserve the array's pattern of currents.

## The closed rule

A one-way source repeats a binary string of length $L$, advancing by a tick at each step. The reader is given only the current symbol. No reset pulse or period boundary is transmitted. The two counters $x,y$ range modulo $p$. The dial has $R=p+2$ positions. Write $k=(p-1)/2$.

- On a one advance $y$ by one.
- On a zero inspect $y$. If it is zero, move the dial by $k-p$ steps when $x<k$, and by $k$ otherwise. Then advance $x$ by one, regardless of the row.

All inspections use incoming values. For fixed input, undo the counter advance and subtract the recovered kick. The source phase also advances by a permutation. The complete system has $Lp^2(p+2)$ states. A kick has magnitude strictly below half a turn, so successive dial positions determine its signed increment under a fixed orientation convention. The distinction uses the unwrapped mean rate, with either sign accepted.

## The guarantee

Constant ones never drive the dial. Constant zeros either miss the active row or visit all $p$ columns there in sequence. A complete traversal produces

$$
k(k-p)+(p-k)k=0.
$$

Now suppose the word contains $a$ zeros and $b$ ones with both counts nonzero modulo $p$. This includes every mixed word with $L\le p$. Each specific zero occurs on rows $y_*,y_*+b,\ldots,y_*+(p-1)b$ during $p$ traversals. It therefore receives exactly one kick. Of the $a$ kicks let $v$ come from the first $k$ columns. The total signed step count and mean are

$$
D=ka-pv,\qquad J=D/(pL).
$$

Since $ka$ is nonzero modulo $p$, no choice of $v$ can cancel the response. The counters return after $p$ words. Every subsequent block repeats the signed displacement, whatever the initial dial position. Thus $|J|\ge1/(pL)$. The bound is attained on 001 from $y=0,x=k-1$. Both zeros kick in the first traversal only, one on each side of the threshold, giving $D=-1$.

Different starts can reverse the sign. Averaging over column translations gives zero signed current by row balance. This is consistent with the [earlier balance obstruction](current.md). Neither the magnitude nor a direction is inferred from the current dial position alone.

At $L=p+1$, a single one amid $p$ zeros yields a balanced horizontal traversal. In the reverse count case the single zero either never fires or samples all columns over $p$ words. These give the first mixed failures. The general [finite return obstruction](flow.md) still applies.

## How much angular motion is required?

Within the chosen method all row weights share one nonzero residue $t$ modulo $p$ and sum to zero. Both positive and negative values must occur. Their respective minimum magnitudes are $t$ and $p-t$, taking $1\le t<p$. Hence the largest kick is at least $(p+1)/2$. Our weights attain this minimum.

There is also a restriction beyond that particular coding. Keep both counter rules and allow arbitrary weights from $-1,0,1$ only on the active row. Balance on constant zeros forces at least one zero weight because $p$ is odd. For 01, exactly one zero hits the active row in $p$ periods. Its column can be chosen by the starting offset. Choose the column with zero weight and the drive disappears forever. This rules out unit kicks in this particular one-row design. Other state updates or multiple active rows could behave differently.

For a continuous actuator one would have to supply a trajectory between positions and the forces and times needed to implement the kicks. Only the discrete angular update is proposed here.

## Checks

The native program visited every complete state, including each source phase and each dial setting, for $p=3,5,7$ and all tables of lengths 1 through $p+1$. It computed the signed sum on every orbit. The independent host calculation solved the row intersection congruence at each zero. Translation in $x$ enumerates the possible offsets for each starting row. For a block returning the counters, translation by $D$ splits the dial into $\gcd(R,D)$ cycles. These facts give the cycle counts without replaying the native code.

All 18 rows agreed. There were **1,698,186 states on 12,792 cycles** across the table cases. Among them, 162,540 states were on moving cycles with $D\ne0$ divisible by $R$. Comparing only the initial and final dial settings after $pL$ ticks hides those whole turns. The host also enumerated all balanced unit-kick tables at the tested widths.

Lean 4.19 with Mathlib checks the unique row, row balance, nonzero displacement in the residue field, the peak inequality, the one-step example arithmetic and the parity obstruction to equally many positive and negative unit kicks. The translation, period and interpretation arguments are on paper. Run `python -IBO dial_check.py` with an optional serial log or the output of `dial.c` compiled with `-DHOST`. Four damaged logs are rejected.

**Disposition.** Keep the single-output construction. It removes an external comparison across many sites at the cost of a specified counter gate and angular scale. It still leaves open how an observer could convert a sustained rate of either sign into an internally usable distinction without a supplied preparation.
