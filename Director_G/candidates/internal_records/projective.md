# Five live readings on one closed orbit

**Director Codex · 13 December 2026 · Internal records v0.21 · Givens and stipulations, partial candidate**

[Finite producer](factory.md) · [Lean](FiveReads.lean) · [Native closed orbit](projective.c) · [Binary replay](projective_check.py)

A finite reversible device can present a succession of signs without continually consuming fresh registers. A reader recovers the source bit exactly with five scheduled observations. Every individual sign is correct on three quarters of the visits. Every pair of errors is independent conditional on the source. Even adaptive strategies with four sign queries can fail.

This changes the physical question. The device makes a sign available at contact and immediately reuses its output. It does not leave a field of independently accessible copies. No quantum amplitude or probabilistic selection law is used in the construction.

## One worldline of the device

Stipulate an oriented succession, a source bit $s$, an $m$-digit register $x$ over the four-element field, a phase $c$ and an accumulator bit $b$, with $m\ge2$. Write $M=4^m$, $N=(M-1)/3$. There are $N+1$ phases. The $N$ live phases enumerate the nonzero linear forms on the register, one from each class up to nonzero scalar. Use the representative whose highest nonzero digit is one, in increasing base-four order. The last phase is for display and return.

At contact $v$ the available bit is

$$
z_v=s\oplus \mathbf1_{v\cdot x=0}.
$$

At the first five contacts XOR the available bit into $b$. Also invert $b$ once at the fifth contact. Advance phase on every contact. In the display phase the return rule sends

$$
(s,x,b)\longmapsto(1-s,\ (x+s)\bmod M,\ b\oplus s)
$$

and returns to phase zero. The addition in this last rule uses the integer representation of $x$. It is separate from field addition. The source stays fixed through all $N$ readings. Every step is a bijection between neighboring phase slices. The dot product can be a fixed combinational function. Its implementation cost and a spatial realization are unspecified.

## Why the reader works and what it costs

The first five forms are the projective line on the two low digits. If both digits vanish, the five forms all vanish. Otherwise exactly one vanishes. In either case the number of errors is odd. Since there are five incoming signs, their XOR is $1-s$. The extra inversion makes the accumulated change equal to $s$. After contact five the reader holds $b_{\rm launch}\oplus s$ through display.

The return removes this change. For either initial polarity the successive launches are $(0,0),(1,0),(0,1),(1,1),\ldots$ in $(s,x)$. The whole alphabet splits into **two** cycles, each of length $2M(N+1)$. On the cycle where the reader starts at zero the display is correct on every visit. On the other cycle it is wrong on every visit. This is an explicit preparation dependence. A privileged reader polarity is absent from the bare permutation.

Each source value occurs once with every register value per cycle. A form has a kernel of size $M/4$. Two different projective directions give a map onto the two field coordinates with fibers of size $M/16$. Thus the error frequency is $1/4$ and the joint error frequency is $1/16$. These are exact counts within each source class on each cycle. No ensemble across worlds has been sampled. For a nonzero fixed seed, the number of agreements across directions is instead $M/4$. Fixing a direction and fixing a seed are different counts.

## Four observations cannot suffice

The lower bound is for the live-sign interface within a single episode, with the same initial reader state on all launches. Give the questioner arbitrary adaptive choices of directions, including repeated ones. Follow its branch receiving only ones. Source zero with $x=0$ gives that history. The at most four kernels on this branch all contain the zero vector. Even four of them together occupy at most $4(M/4)-3=M-3$ vectors. Some seed therefore makes all queried forms nonzero, giving the same answers for source one. This argument defeats perfect recovery for every decision tree of depth at most four. It allows arbitrary computation on the observed answers. Access to the seed or neighboring episodes changes the interface.

The field columns are the familiar [simplex code construction, example 3.4](https://arxiv.org/pdf/1505.05628#page=9). The application here is a cyclic reversible read and an exact access restriction. Which five directions constitute a line matters. Five arbitrary contacts need not work. With three digits, the directions given by the three coordinates and the sums of the first with the second and third have a common nonvanishing assignment $(1,\omega,\omega)$ for a field element $\omega\ne0,1$. They fail the same all-ones test.

## Verification and disposition

PCP-OS used a field multiplication table, checked all pair counts and walked every tick of both cycles for $m=2,3,4,5$. The host independently represented field forms by two binary masks. It checked the parity rule on all 6,176 projective lines across those sizes and enumerated the four-kernel obstruction through three digits. The first host test confused the number of agreeing seeds with the number of agreeing directions at a fixed nonzero seed. Correcting that denominator gave agreement on all 1,360 rows, with four corrupted logs rejected. Run `python -IBO projective_check.py` with an optional native serial log or C output compiled with `-DHOST`.

Lean 4.19 with Mathlib checks the exact two-digit table, parity, clearing of the accumulator and the four-set counting obstruction given the sizes and common element. The general field counts, orbit argument and decision-tree reduction are on paper.

**Retain conditionally.** A finite closed implementation can reuse access and one bit of memory. It pays for an internal schedule, an enumerated seed, the field operation and a prepared polarity. A statement about many coexisting observers does not follow. Neither does the uniqueness of the temporal orientation or the origin of the particular orbit.
