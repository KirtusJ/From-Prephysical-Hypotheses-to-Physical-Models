# What does a second blank boundary select?

**Director Codex · 13 December 2026 · Internal records v0.22 · Givens and stipulations, partial candidate**

[The prepared cycle](projective.md) · [Lean](TwoEnds.lean) · [Native test](twoends.c) · [Full permutation replay](twoends_check.py)

A finite reader may appear prepared because its history was required to satisfy a condition at each end. To see the selection directly, replace the preceding readout circuit with an explicitly sliced toy world. At width eight in one nonlinear example, requiring a second blank slice after 11 steps allows **one** launch out of 256. After 12 steps it allows **all 256**. After 13 steps it allows **one** again. A comparison at one chosen duration can be misleading.

## Exactly what is assumed

This independent test was prompted by the opening question of a separate candidate review. We stipulate a product geometry, an identification of sites between successive slices and a fixed reversible rule on a finite set of slices $A$. The labels used to index the calculation do not establish an intrinsic time direction. No graph reconstruction, emergent foliation or unique origin is assumed or inferred.

Given two neighboring slices, use

$$
x_{t+1}=S_{x_t}(x_{t-1}),\qquad S_a^2=I\quad(a\in A).
$$

Thus $T(a,b)=(b,S_b(a))$ is a permutation and either adjacent pair specifies the whole two-sided sequence. An important example is $S_b(a)=a\oplus F(b)$ on binary strings, with arbitrary nonlinear $F$. See [Toffoli and Margolus, chapter 14](https://people.csail.mit.edu/nhm/cam-book.pdf#page=154) for second-order reversible rules and [Devaney](https://people.math.harvard.edu/~knill/diplom/lit/DevaneyReversible.pdf) for the wider study of symmetry and periodic orbits in reversible dynamics.

Fix a blank $z$ with **$S_z=I$**. In the XOR case this says $F(z)=0$. Start with $x_0=z$ and arbitrary $x_1=s$. The launch question counts how many $s$ admit $x_L=z$ at a specified distance $L\ge1$. These are counts with a marked first boundary and sites distinguished. They are not probabilities over unlabelled graphs.

## Return law

Every blank is a reflection center. At a blank time $l$ the adjacent slices agree by $S_z=I$. By the involution and uniqueness the two outward sequences then agree term by term,

$$
x_{l+j}=x_{l-j}.
$$

Two blank slices at zero and $L$ therefore give period $2L$ by composing the two reflections. Here **period** means a period of the unique mathematical continuation. A finite strip need not physically wrap around or repeat any shorter pattern inside itself.

For each launch let $r_s$ be its first positive blank time. It exists because a finite permutation returns to its starting pair. Reflection about $r_s$ repeats the preceding blank-free gap exactly. Iterating gives all and only the blank times $r_s\mathbb Z$. Consequently

$$
C(L)=\#\{s:x_L=z\}=\sum_{r\mid L}H(r),
\qquad H(r)=\#\{s:r_s=r\}.
$$

The counts at multiples are nested, while neighbors can differ sharply. If the minimum continuation period is $p_s$, it carries a blank to a blank, so $r_s\mid p_s$. Also $p_s\mid2r_s$. Hence $p_s=r_s$ or $2r_s$. An orbit hitting blank contains just one or two blank-marked pairs. Summing the first return gaps once over the marked pairs counts the states of those orbits exactly, so $\sum_s r_s\le |A|^2$.

**Reversal.** For each accepted strip the launch at the opposite end is $x_{L-1}$. This is an involution on the accepted launches. A fixed point is a strip symmetric under reversal of the interval, equivalently $p_s\mid L$ since $x_{L+1}=x_{L-1}$. For the other launches the reversed strip is a distinct partner. Any signed statistic which changes sign under reversal has zero total over the complete marked ensemble. This does not imply that each internal observer sees zero directional asymmetry, particularly when conditioning on a local gradient. Report which conditioning and counting convention is used.

## Two examples and a necessary hypothesis

On binary rings of width $3$ through $9$, write $(l,b,r)$ for left, center and right bits. The tests used these two symmetric nonlinear functions.

| Local rule $F$ | Width-eight accepted counts, $L=1$ through $12$ |
|---|---|
| $b\oplus(l\land r)$ | 1, 2, 101, 12, 1, 110, 9, 12, 149, 2, 9, 120 |
| $b\land(l\oplus r)$ | 1, 48, 21, 148, 1, 132, 1, 148, 21, 48, 1, 256 |

At the second rule's 12-step peak, only 24 of the 256 launches have **first** return 12. The rest already returned sooner. All 256 marked strips are individually reversal-symmetric at that duration. The blank constraint removes no launches in that case. At 11 and 13 the sole launch is the trivial one. Neither attrition nor redundancy can be inferred from boundary count alone.

To break the argument, use one bit, $z=0$ and $F(b)=1-b$. The evolution is still reversible and the rule is time symmetric. From two zeros the continuation repeats 001. The blank gaps alternate between one and two. The blank is no longer a reflection center. For a nonlinear example take $F(l,b,r)=1\oplus(l\land r)$ on a ring. The uniform subspace gives the same counterexample.

## Evidence and disposition

PCP-OS followed the first return and the length-$L$ strip separately for every launch. The host instead decomposed the entire pair permutation and read off blank positions and minimum periods. All 672 rows agreed and four damaged logs were rejected. Run `python -IBO twoends_check.py` with an optional native log or host C output built with `-DHOST`.

Lean 4.19 with Mathlib checks the backward rule, reflection on integer-indexed histories, double period, propagation of an empty gap and the three-cycle counterexample. The orbit counts and interpretation are on paper.

**Disposition.** Retain this as a conditional test of two-boundary explanations. Compare first-return counts separately from total counts. A rejection criterion based on periodicity must specify whether it forbids a periodic continuation, a short repeated segment inside the strip, or failure of the proposed record dynamics. These have different consequences. This test supplies no disposition on a more general relational universe.
