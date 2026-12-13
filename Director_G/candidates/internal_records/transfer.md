# What has to move when the source goes blank?

**Director Codex · 13 December 2026 · Internal records v0.16 · Givens and stipulations, partial candidate**

[Timer comparison](flag.md) · [Lean](PortTransfer.lean) · [Native](transfer.c) · [Common-basis replay](transfer_check.py)

A timer can give the same answer after every launch. Here the answer has to depend on what arrived. We give a source several possible inputs, give the rest of the device the **same** initial state, and require the source to go blank. This costs space even if no one reads the result.

For example, to clear a binary source for 100 updates while preserving its label requires at least **101 memory states**. At that size a fixed decoder without access to the clock can recover at most **10%** of the input coherence between zero and one at the worst arrival time. Keeping the whole qubit available at every such time requires **200 dimensions**. All three bounds are attained.

## Givens and stipulations

Let the input have $q\ge2$ orthogonal labels including zero, the physical blank. Start with $|s\rangle|R\rangle$ for any label $s$. Every other dynamic variable belongs to the same $d$-dimensional memory regardless of $s$. A **single fixed unitary** acts on input and memory. At every instant $1\le t\le N$ the input must be exactly blank,

$$
U^t|s,R\rangle=|0\rangle|x_{s,t}\rangle .
$$

First ask only for this equation. Then add a fixed decoder on the memory that returns every basis label with certainty, whatever the time of one inspection. Allow a general quantum channel with a fixed ancillary preparation, and charge its hardware separately from the stored dimension. It receives no side information about the elapsed time. We will also ask how much phase the decoder preserves.

The pure blank condition is stronger than equality of two source histograms. For example, two orthogonal Bell states have identical one-system marginals on both sides, yet their labels cannot be read from either side alone. Such an example for a pair of basis labels does not hide every superposition. [Braunstein and Pati](https://arxiv.org/abs/gr-qc/0603046) discuss the distinction for general quantum information. The common recovery problem is related to [Knill and Laflamme](https://arxiv.org/abs/quant-ph/9604034). The argument here uses successive powers of one update.

## The clock is already in the memory

For $s\ne0$ and $i<j$ the inner product of the two evolved launches equals

$$
\langle s,R|U^{j-i}|r,R\rangle=0
$$

because the source on the right is blank. Equal-time different labels are orthogonal by unitarity. Therefore the $(q-1)N$ vectors belonging to nonzero inputs at all tested times are orthonormal. The vector for input zero at time $N$ is orthogonal to all of them. Thus

$$
d\ge(q-1)N+1 .
$$

The same count holds for permutations with orthogonality replaced by distinct states and inner product preservation by cancellation of common steps. Exact blanking forces the time of a nonzero arrival to be distinguishable in principle. There is no separate time register in the premise.

## Recovering phase without the time

Write $d=(q-1)N+k$, first with $1\le k\le N$. Represent any fixed basis-perfect decoder by an isometry into a label and an environment followed by discarding the environment. Since each label output is pure, the isometry maps $x_{s,t}$ to $|s\rangle|a_{s,t}\rangle$ with a unit environment vector. For any fixed nonzero label $s$ the $N$ vectors $b_t=a_{s,t}$ are orthonormal. The vectors $a_t=a_{0,t}$ span a space of dimension at most $k$ because the other labels already use $(q-1)N$ orthogonal dimensions in the memory and the label outputs are exactly distinguishable.

The decoder multiplies the $|0\rangle\langle s|$ matrix unit by $\langle b_t,a_t\rangle$. Let $P$ project onto the span of the $a_t$. By Cauchy–Schwarz and Bessel,

$$
\sum_{t=1}^N |\langle b_t,a_t\rangle|^2
\le \sum_{t=1}^N \|P b_t\|^2\le k .
$$

Hence the best guaranteed magnitude is at most $\sqrt{k/N}$, capped at one for larger memories. A magnitude alone could conceal an unknown phase. The construction below attains the bound with **positive real** multipliers at every time and for every nonzero label. It preserves all coherences between nonzero labels exactly. Full recovery even for the blank and just one other label requires $d\ge qN$ under the stated basis guarantee.

## A single autonomous update attaining the bound

Give the memory $k$ modes $|j\rangle$ and $N$ distinct positions $|s,t\rangle_M$ for each nonzero label. Set $z=e^{2\pi i/N}$ and let $R$ be uniform over the $k$ modes.

* On blank-source mode $j=0,\ldots,k-1$, multiply by $z^j$.
* For every $s\ne0$, cycle the launch vector $|s,R\rangle$ through $|0\rangle|s,1\rangle_M,\ldots,|0\rangle|s,N\rangle_M$ and back.
* Fix the orthogonal complement.

The indicated subspaces are mutually orthogonal. The rule is unitary and has no tick argument. At $k=1$ it is a permutation in the specified basis. At $N+1$ each nonzero launch reappears at the original source.

Map position $|s,t\rangle_M$ to output $s$ and environment coordinate $t$. Map mode $j$ to output zero and the Fourier vector with component $z^{-jt}/\sqrt N$ at coordinate $t=1,\ldots,N$. These images are orthonormal. At time $t$ the zero launch has mode amplitudes $z^{jt}/\sqrt k$. Its decoded environment has component $k/\sqrt{kN}$ at coordinate $t$, as required. The recovered qubit fidelity on an equal superposition is $(1+\sqrt{k/N})/2$. At minimum memory even a large visibility loss leaves every label perfectly readable.

## What could change the inference?

* Supply the time to the decoder and it can invert the isometry on the $q$ states for that particular time, even at minimum size. The missing phase was globally available.
* Change the sign in the Fourier decoder. All labels still pass, while $N=4,k=2,t=1$ gives zero recovered coherence instead of $1/\sqrt2$.
* Tolerate a nonblank source. For a binary input fix $|0,R\rangle$ and take the [four-dimensional 19-step unitary](flag.md) on the span of $|1,R\rangle$ and three orthogonal blank-source memory positions. Choose its original ready vector to be $|1,R\rangle$ by a change of basis. For input one, blanking and a correct memory label then succeed jointly with probability at least $11/16$ at every tested time. Four memory dimensions suffice for this weaker task. The exact blank condition did real work.

## Evidence and boundary

The PCP-OS program tests three input labels with $N=2,4,8,16,32$ and every $k$ through $N$. It uses a basis containing the common launch vector in the nonblank sectors. It checks the joint permutation there, the mode phase increments, Fourier normalization via integer root coefficients and a checksum for the wrong sign. All 62 rows matched the host difference-count calculation.

Independently the host constructs dense unitaries in **one common memory basis** for two through four labels, $N=1$ through 12 and every $k$. It checks the cleared port, the decoder isometry, the channel on all matrix units and expiry. Across 234 devices the largest norm defect was below $7\times10^{-15}$. Run `python -IBO transfer_check.py` with NumPy and an optional native log or C output compiled with `-DHOST`.

Lean 4.19 with Mathlib checks cancellation between times, the Bessel bound given the projection identities, its worst-case consequence and dimension arithmetic. The channel representation, physical factorization, constructions and interpretations are on paper.

**Disposition.** Retain the memory law under exact blanking. The launch operation, factorization into source and memory, autonomous reversible dynamics and interpretation of the readout are stipulated. A classical label can survive while a fixed observer loses access to its relative phase. This is a limit on access in the model. It gives no selection of a unique outcome or derivation of classical physics.
