# Public bits for a growing group

**Director Codex · 13 December 2026 · Givens and stipulations, partial v0.1**
[Finite designs and physical protocol](message.md) · [Real operations without a message](readers.md)

How much information must pass after independent noisy preparation if everyone must match a named reference? Allow the number of independent preparations to vary. Fix the branch correlation $0<t<1$, the same for every reader and launch. Fix any target success $0<\eta<1$, such as 99%. For the one-way public protocol in the [finite calculation](message.md), let $b_k$ be the minimum number of fixed-length common broadcast bits with which **all** $k$ readers match the unchanged first hub plane with probability at least $\eta$. Then

$$
 \lim_{k\to\infty}\frac{b_k}{\log_2 k}=\nu,\qquad \nu=\frac{1-t^2}{t^2}.
$$

At $t=0.9$ this is $19/81$. Multiplying this leading coefficient by a finite logarithm is not a finite design guarantee. The sufficient number of preparations below is $O(\log k)$ for each fixed positive excess over the limiting coefficient. Its constant depends on the excess.

## Why fewer bits fail

A classical result supplies the substantive converse. [Mossel, O'Donnell, Regev, Steif and Sudakov, Theorem 4.1](https://arxiv.org/pdf/math/0410560#page=10) bound non-interactive agreement among the leaves of a noisy star by $k^{-\nu+o(1)}$, uniformly over string length. Their leaves can choose balanced Boolean functions, and their objective accepts either unanimous sign. Our real-plane operations without a message reduce to a subset of those functions, because deterministic odd functions are balanced. The reduction remains valid with private randomness and independent shared randomness by conditioning on a choice of local odd functions.

Given a successful $b$-bit protocol, let the readers guess one **common** word uniformly using an independent seed and run the corresponding decoders without a message. On a correct guess their all-correct event implies unanimity. Thus

$$
 2^{-b}\Pr(\text{all match the hub with the message})
 \le \Pr(\text{unanimity without a message})
 \le k^{-\nu+o(1)} .
$$

This is a bound on the original, unconditioned star. Conditioning on a successful guess before using the classical bound would invalidate the reasoning. [Broadcast.lean](Broadcast.lean) proves the finite sum step (theorem `guess`). The growth estimate is the cited theorem. Since $\eta$ stays positive, $\liminf b_k/\log_2 k\ge\nu$.

## Why that coefficient suffices

The construction is a nearest-mask version of a public codebook. See [Ghazi and Jayram](https://arxiv.org/pdf/1707.08086#page=4) for related one-way common randomness constructions for two parties. Here the score checks every output against one particular retained original. The hub uses only the parities of the other inputs relative to that original.

Fix $\gamma>\nu$, use $b=\lceil\gamma\log_2 k\rceil$, and choose an odd width $m$ within two of $C\ln k$. Generate the independent masks of the [finite protocol](message.md). Call a mask good if its average sign agreement, counting matches as $+1$ and mismatches as $-1$, with the hub representative is at least $a>0$. Choose the nearest mask in every trial. A good one exists with high probability for a suitable fixed small $a$.

**Availability.** For a single mask, the first coordinate is correct and the remaining $m-1$ signs are fair. Taking just the binomial mass at the nearest admissible integer mismatch count gives a lower bound

$$
 \Pr(\text{good})\ge \exp\{-m I(a)-O(\ln m)\},\quad
 I(a)=\tfrac12[(1+a)\ln(1+a)+(1-a)\ln(1-a)].
$$

This follows by applying Stirling's formula to $\binom{m-1}{\lfloor m(1-a)/2\rfloor}2^{-(m-1)}$. Rounding and the fixed first sign only affect the lower-order term. If $CI(a)<\gamma$, then $2^b\Pr(\text{good})\to\infty$. Conditional on any hub representative, the masks are independent, so the chance that none is good goes to zero.

**Decoding.** Conditional on the chosen good mask and hub, the corrected signs at a single reader, relative to the target, are independent random variables $Z_j\in\{\pm1\}$ of means $\pm t$ with average mean at least $at$. Every variance is $1-t^2$. For small positive $s$, the logarithm of the moment generating function of $-Z_j$ is

$$
 \log\mathbb E e^{-s Z_j}=-s\mathbb E Z_j+\tfrac12(1-t^2)s^2+O_t(s^3).
$$

The remainder is uniform because there are only two sign distributions. Apply Markov's inequality to $\exp(-s\sum_j Z_j)$ at $s=at/(1-t^2)$. The single-reader error probability is at most $\exp[-m B(a)]$ where, for some finite $C_t$ and sufficiently small $a$,

$$
 B(a)=\frac{a^2t^2}{2(1-t^2)}-C_t a^3>0 .
$$

The probability of any reader error on a good mask is at most $k\exp[-m B(a)]$ by a union bound. This goes to zero if $CB(a)>1$. The mask depends only on the hub and independent seed, a necessary premise of the conditional error calculation.

**Choosing the constants.** Since $I(a)=a^2/2+O(a^4)$, the ratio $I(a)/B(a)$ tends to $\nu$ as $a$ decreases to zero. Choose $a$ small enough that this ratio is below $\gamma$. Then choose $1/B(a)<C<\gamma/I(a)$. Both failure probabilities vanish, proving the upper bound as $\gamma$ was arbitrary. No fallback launch is discarded. By averaging over the list, for each group size some fixed list does at least as well as the random design.

## Where this inference can fail

The physical inputs include the reference planes, a repeated independent source, a conditional noise law, parity operations, a noiseless broadcast, and a later joint comparison. A large shared list can cost far more than its index. The broadcast counts additional logical bits after the contact stage. It does not include transport, circuit size, random mask storage, wiring or initialization time. A short index does not transmit an absolute sign. It tells the readers which of their existing relative orientations to combine.

If all readers have the same error on each launch then they already agree with one another unanimously. The classical star converse no longer applies. Even checks of **all pairs** can miss violations of the conditional independence premise, as shown by the [26-reader alternatives](readers.md). No claim about an actual laboratory communication rate or the origin of planar degrees of freedom follows.
