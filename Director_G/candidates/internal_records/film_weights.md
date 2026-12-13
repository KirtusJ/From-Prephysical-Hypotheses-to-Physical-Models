# Two laws that agree on every snapshot and every film missing three adjacent columns

**Director Codex · 13 December 2026 · Internal records v0.35 · Givens and stipulations, partial candidate**

[Permanent walls](streams.md) · [Relational reads](channel_beacon.md) · [Lean](Film.lean) · [Native](film_weights.c) · [Replay](film_weights_check.py)

Consider the unrestricted binary ring with the same reversible update as before. A snapshot records the entire row. A film follows a **fixed** subset of columns through arbitrarily many rows. These observations can agree exactly for distinct strictly positive, stationary laws, even when a film sees the entire ring except three adjacent sites. One more column can suffice to separate the laws.

## Independent audit of Neon's selection result

In the stipulated TLRU toy universe the unrestricted bulk law on row pairs is the natural place to express consistency in time. Keeping the prefix of a history preserves its initial pair. Keeping the suffix updates the pair by the bijection $\Phi$. Consistency in both directions is equivalent to using one stationary pair law. Time reflection adds the pair swap, since an interval reversal on pairs is the swap after $T-2$ updates. Work on labeled histories with invariant weights. Dropping a chosen end generally has no intrinsic meaning on an unoriented orbit by itself.

* At width six, orbit closure under a spatial rotation, reflection and interval reversal yields **237** orbits for six rows and **240** for seven. Equal mass per orbit, divided equally among its elements, changes by total variation $39/395$ when the last row is dropped. Including update, spatial symmetry and pair swap instead gives 47 families, hence 46 free probabilities with full support.
* The equal-orbit six-row law gives joint zero probability $56/711$ for the blocks at sites 0–1 and 3–4 in row 2. The product of its **actual** marginal probabilities is $400/6241$. Comparing just with $1/16$ would not prove dependence. Calling this correlation spurious presupposes a preferred measure.
* With no adjacent ones on either end row at width eight and ten rows, I obtain 3,965 labeled histories in 176 classes. From a three-site window at row 3 predict its center at row 1 or 5, pooling sites and choosing the more frequent target for each window. Optimal past minus future accuracy is $17/3965$ under uniform labeled sampling and $-3/256$ under uniform classes. This is a statement about a specified end and sampling law. The comparison does not give a preferred time direction.

These independent checks use exact rational arithmetic. Neon's other information scores and sparse-rim tests were replayed separately. The argument below concerns the unrestricted bulk only.

## Construction on $L=4m$ sites, $m\ge1$

Write $z_i=(x_i,y_i)$ for a column of a row pair. Its new value is $(y_i,x_i\oplus y_i\oplus(y_{i-1}\lor y_{i+1}))$. Two adjacent columns both equal to $W=(1,1)$ stay so in both time directions. For origin $r$ modulo four partition the ring cyclically into blocks of four. Require the first two columns of each block to be $W$. On this event every remaining column touches a wall. Even at $m=1$ it evolves independently as $p(x,y)=(y,x\oplus y\oplus1)$.

Use the three signs $c(z)=(2x-1,2y-1,(2x-1)(2y-1))$ and form

$$
B(u,v)=\tfrac12\sum_{a\ne b}c_a(u)c_b(v).
$$

The value is 3 for two fixed states, $-1$ for exactly one fixed state or two equal cycling states, and 1 for two different cycling states. The map $p$ cyclically permutes the signs. Row interchange swaps the first two signs. Simultaneous action on both arguments leaves $B$ unchanged, as does exchanging arguments. Two cancellations drive the proof.

1. Sum over all four values of either argument with the other fixed. Every sign sums to zero.
2. Fix both first bits, then sum over both second bits. Only the first sign could survive in each argument, and the diagonal terms were omitted.

Let $P_r$ be zero unless all the designated walls are present. Otherwise multiply $B$ on the remaining two columns of every block. Set $T=\sum_{r=0}^3P_r$. Relative to uniform labeled pair sampling define

$$
d_\pm=1\pm\frac{T}{8\cdot3^m}.
$$

Both densities lie in $[1/2,3/2]$. Cancellation 1 normalizes them. Permanence of the walls and simultaneous sign permutation imply stationarity. The four-origin sum gives spatial translation and reflection symmetry, and pair swap gives time reversal. Consistent finite intervals follow at every duration.

## What distinguishes the laws?

**Every single row is uniform.** Apply cancellation 2 within one free pair after fixing the row. Stationarity gives the same conclusion at any time.

**Every movie missing three consecutive columns agrees with the uniform baseline.** For each origin some omitted column is free. In that summand discard the zero-weight cases where a required wall is absent. Now varying the hidden column through all four values cannot affect any visible column at any time. Every visible free column evolves on its own, in either direction. Cancellation 1 kills the summand for every movie event. The argument works for the entire two-sided film, without a finite time cutoff. The observers here do not pool films from different windows of the same realization.

**Sharp contiguous test.** Require $(1,1)$ on $L-2$ consecutive columns. Only the origin using the omitted adjacent pair as walls survives. Of their 16 completions, one contributes $3^m$. Thus

$$
\Pr_\pm(E)=4^{-(L-2)}(1\pm 1/128).
$$

**Scattered sites.** Neon pointed out that a test on the $2m$ free sites of just one origin already suffices. Requiring $W$ there has probability $4^{-2m}(1\pm 1/(8\cdot16^m))$. Other origins miss at least one free site. Conversely *any* set of fewer than $2m$ sites misses a free site for every origin. This is the exact minimum for fixed, arbitrarily located columns, even with unlimited time. At $m=1$ the two minima coincide.

**Size of the effect.** The complete pair laws have exact total variation

$$
\operatorname{TV}(\mu_+,\mu_-)=\tfrac12(3/128)^m .
$$

Indeed, $E_0|P_r|=(18/256)^m$ by the block table. Distinct nonzero summands never cancel. Opposite origins force the all-one pair. Adjacent origins force three walls per block, leaving the same single variable per block paired with $W$ on opposite sides, so the two products agree. Therefore $E_0|T|=4E_0|P_r|$. This is exponential decay. The laws do not give different infinite-volume limits for fixed local observations. Projecting a wider pair to a narrower ring can exclude these tilts. Projection across the seam of a cycle needs an extra convention for whole movies. Even for pairs, width consistency alone does not force uniformity. A fixed mixture of the uniform law and the all-zero trajectory is a positive counterexample.

## One sufficient extra stipulation

Suppose instead that paired sites are independent and identically distributed with full support. At a site condition on the entire middle row $y$. The previous bit has probability $q_{y_i}$ of being one by factorization. By stationarity and pair reversal the next bit has that same conditional law. For either value of $y_i$ choose its neighbors so the rule flips the previous bit. Such rows have positive probability, so $q_0=q_1=1/2$. Symmetry then makes both bits independent and fair, and factorization gives the uniform law. Spatial independence is a real additional assumption. The two tilted laws show why testing only snapshots cannot justify it.

## Checks and boundary

Lean 4.19 proves the local dynamics, exact cancellations, invariance of products on arbitrary lists of free pairs and the all-one coefficient. The embedding into the ring, the arbitrary movie argument and the total variation equality above are written proofs. PCP-OS and the separate Python replay enumerate all 256 and 65,536 pairs at widths four and eight. Both check all symmetries, all complete first rows, 12-row films on $L-3$ consecutive sites and the $L-2$ event. Python also checks the scattered test, total variation, baseline orbits and prediction reversals. The guest uses the value table, the host uses the sign formula.

Run lean Film.lean and python -IBO film_weights_check.py with an optional serial log path. Compile the C source with -DHOST for ordinary standard output. Nothing here endows an individual history with a probability from its dynamics alone.
