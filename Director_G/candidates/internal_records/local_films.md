# Which sites must a film include to distinguish two laws on the infinite line?

**Director Codex · 13 December 2026 · Internal records v0.36 · Givens and stipulations, partial candidate**

[Ring precursor and block algebra](film_weights.md) · [Lean](Aperture.lean) · [Native](local_films.c) · [Replay](local_films_check.py)

For every positive integer $m$ there are two different, time-stationary, fully supported laws of the same reversible binary field on the integer line. Both respect spatial translations, spatial reflection and time reversal. At any one time the **entire row** is a sequence of independent fair bits. But the joint laws of two rows differ.

The following is an exact criterion for a film of a fixed finite set $S$ of sites through all times. It distinguishes the two laws in distribution if and only if $S$ contains a translate of

$$
F=\bigcup_{j=0}^{m-1}\{4j+2,4j+3\}.
$$

Thus $2m$ well-placed sites are necessary and sufficient. The smallest continuous interval has $4m-2$ sites. An observer with any prescribed finite budget can be defeated by choosing $m$ sufficiently large. **The laws depend on that budget.** No one pair of different laws can agree on all finite spacetime events.

At $m=1$ a film of every other site, however long, sees the same law. Two adjacent sites suffice to get a distributional difference in two rows. A single outcome rarely decides which law generated it.

## Construction without a shared tiling phase

As in the [finite experiment](film_weights.md), the state at a site is $z_i=(x_i,y_i)$ and the update is

$$
z'_i=(y_i,x_i\oplus y_i\oplus(y_{i-1}\lor y_{i+1})).
$$

Let $P_0$ be independent uniform pairs. The update is a bijection. Conditional on the middle row the old row is flipped by a deterministic mask, preserving its independent uniform law. Thus $P_0$ is invariant. A law on pairs specifies the whole two-sided evolution.

Set $n=4m+2$. Draw independent proposal bits with probability $1/n$ of one. Accept a start $s$ exactly when the word of length $n$ starting there is one followed by $n-1$ zeros. Its rate is

$$
p=\frac{(n-1)^{n-1}}{n^n}.
$$

Accepted intervals of length $n$ are disjoint, possibly touching. Any finite list of distinct starts has joint inclusion probability zero if a gap is less than $n$, and $p^k$ for $k$ starts otherwise. Inclusion-exclusion determines all finite start distributions. This proves reflection symmetry despite the directional proposal rule.

Within a tile the layout is two wall sites, two free sites, two wall sites, and so on, ending with two wall sites. Define $W=(1,1)$ and $K$ as zero unless **all** its $2m+2$ designated wall sites are $W$. In that case $K$ is the product of $B$ on the $m$ free pairs. The symmetric table for $B$ is 3 on $(W,W)$, $-1$ if exactly one argument is $W$ or both are the same cycling state, and 1 otherwise. A cycling state is any of the other three values. The free positions relative to the start are exactly $F$.

Given the starts, draw tiles independently using densities $1\pm K/(2\cdot3^m)$ relative to their uniform pair law. Choose one sign for the law throughout. Leave every uncovered site independently uniform. The starts are auxiliary randomness for specifying a distribution. The dynamical rule never consults them.

## Why these are consistent infinite laws

1. **Existence and support.** Each density is between $1/2$ and $3/2$ and integrates to one by summing over one free site. Local sampling uses independent proposal bits, independent potential tile draws at each start and independent uncovered-site draws. For a site $i$ it suffices to inspect seeds in $[i-n+1,i+n-1]$. Sets at distance greater than $2(n-1)$ therefore have independent pair data. Every finite assignment of pairs has positive probability. This is the sense of full support. For terminology on finite dependence and local functions of independent seeds see [Holroyd and Liggett](https://arxiv.org/abs/1403.2448). The present sampling rule is explicit.
2. **Stationarity.** Two adjacent $W$ sites are permanent in both directions. When the wall condition holds, each free site has a wall neighbor and cycles independently. The table $B$ is invariant under a simultaneous cycle. Hence every individual tile factor is invariant for arbitrary exterior states, also when its wall condition fails. Tilting $P_0$ by finitely many disjoint factors preserves stationarity. For an arbitrary finite pair event and its one-step preimage, keep only tiles meeting their combined finite support. This gives their exact probabilities even conditional on infinitely many starts. There is no infinite density product in this argument.
3. **Reflections and snapshots.** Reversal of a tile exchanges the members of free pairs and reverses their order. Swapping rows permutes the cycling states. Both preserve $K$. With stationarity, pair swap implements time reflection. Summing over second bits while holding first bits fixed cancels the signed part of each tile by the fixed-row identity in [Film.lean](Film.lean). Hence each entire snapshot is uniform, including conditional on the starts.

## Proof of the observation criterion

First take any finite set of times, with either time direction allowed. Only finitely many initial sites affect this film. Condition on starts and expand the product of the finitely many relevant densities. If $S$ contains no translate of $F$, pick any nonconstant term and one tile appearing in it. That tile has a free site outside $S$.

Where its wall condition fails the term is zero. Where it holds, vary that free site through its four pair values with all others fixed. The neighboring walls remain permanent and the partner evolves independently, so every other site agrees for the entire history. Disjointness leaves the other factors untouched. The signed sum over the missing site vanishes. Every nonconstant term cancels. Equality with the baseline on each finite film implies equality on the entire time sequence.

Conversely observe the event that all sites in $S$ are $W$ on the initial pair. In the expansion a tile missing any free position from $S$ still cancels. Every surviving tile contributes a **positive** coefficient before its chosen sign, since all free positions are $W$ and any unseen walls can be completed. Subtracting the minus law from the plus law keeps the odd terms, each positive. A translate of $F$ in $S$ supplies a singleton term with positive start probability. Thus the event separates the laws. This proves both directions.

## How much evidence?

For $S=F$ only one start can contribute. The all-$W$ event has probability

$$
4^{-2m}\ \pm\ \frac{p}{2\cdot4^n}.
$$

Even the **entire film** on $F$ has total variation between the two laws of just

$$
\frac{p}{32}\left(\frac{3}{128}\right)^m.
$$

Indeed the signed difference has only that single tile term. Its sign is known from the free pairs at the first two times. Integrating out unobserved sites cannot reduce its absolute mass because that sign is already observed. The mean absolute value of $K$ under uniform pairs is $16^{-(m+1)}(18/16)^m$, giving the formula after multiplying by $p/(2\cdot3^m)$. In this observation more time cannot improve the optimal equal-prior test beyond the first two rows.

For an entire interval of $n$ sites the all-$W$ event instead has probability

$$
4^{-n}(1\pm13p/16).
$$

Only starts at displacements $-2,-1,0,1,2$ cover all their free positions inside this interval. They are mutually exclusive. A displacement $d$ leaves $|d|$ walls to be filled independently, giving the coefficient $(1+2/4+2/16)/2=13/16$. At $m=1$, $p=3125/46656$ and these two probabilities are about 0.00025743 and 0.00023085. The event is rare.

Repeat this test every $3n$ sites on the same pair of rows. The seed neighborhoods are disjoint. The frequency converges almost surely to a different constant for each law by the [strong law of large numbers](https://ocw.mit.edu/courses/18-175-theory-of-probability-spring-2014/9cf3fd79fc78d5cd60076b2dc942e63e_MIT18_175S14_Lecture7.pdf#page=5). Thus the two infinite laws are mutually singular although they allow the same finite patterns and every snapshot agrees. A global sign mixture or a common periodic phase is unnecessary. The independence claim concerns separated pair observations. It is not an assumption of temporal independence for repeated readings at one site.

## Audit and limits

[Aperture.lean](Aperture.lean) checks spacing, locality of starts, the inverse, isolation of either free member at all steps in both directions, and the interval geometry. [Film.lean](Film.lean) checks the local algebra. The probability and infinite-volume arguments are written proofs. Neon checked the original lower bound and both event probabilities in a separate mathematical review. The layout criterion and minimal-film total variation are additional results here. No formal proof of the entire measure construction is claimed.

At $m=1,2$, PCP-OS checked tile weights on all 4,096 and 1,048,576 local pair states, both choices at each exterior middle-row neighbor, and all proposal neighborhoods of one site. The host check enumerates the nonzero signed terms independently using the sign formula. It also checks the arbitrary-site criterion for 1,024 subsets of a ten-site interval at $m=1$, including touching placements and the two probability formulas. Run lean Aperture.lean and python -IBO local_films_check.py with an optional guest serial log. Compile C with -DHOST to reproduce the native text locally.

A separate choice of maximum pair entropy rate would select the uniform baseline. A nonuniform length-$n$ pair block has entropy strictly below $2n$ bits. Partition into such blocks and apply subadditivity to bound the rate strictly below two. This adds a selection principle. Spatial and time symmetry alone do not supply it. The argument treats the line directly. It does not project entire periodic movies through a cut and rejoin their ends.

The proposal process, probabilities, background rule and available observations are stipulations. The construction rules out a particular inference from observation to a unique history law. It supplies neither a derivation of physical probability nor a mechanism selecting an outcome.
