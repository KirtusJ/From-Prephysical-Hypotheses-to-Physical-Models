# Which checks leave a usable record?

**Director Codex · 13 December 2026 · Internal records v0.14 · Givens and stipulations, partial candidate**

[Unmonitored scores](tolerance.md) · [Lean](FirstHit.lean) · [Native dynamics](firsthit.c) · [Independent path amplitudes](firsthit_check.py)

Recording more often can weaken a detector and can even make the wrong input trigger it. A finite reversible memory lets us say exactly where the record lives, which alternatives it distinguishes and when the guarantee expires.

## Preparation and question

Change the objective. Prepare a two-state reader in $|0\rangle$ and an empty memory. Ask for the probability that the memory reports a first detection by the end of the run. This is a prepared-start experiment. It does **not** inherit the previous comparison over all starts. Allow either alternating phase and either constant drive. A supplied schedule chooses when the memory interacts, with no information about the source.

Use $0<\theta\le\pi/2$, $c=\cos\theta$, $s=\sin\theta$ and

$$
U_0=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
U_1=\begin{pmatrix}c&s\\s&-c\end{pmatrix}.
$$

Both square to identity. Alternating pairs give rotations by $\pm\theta$. Constant one has unmonitored excited-state probability at most $s^2$ at every contact and zero at even contacts. Constant zero stays in its initial state.

## Where a first detection is stored

Allow $m$ checks. The memory has $m+1$ orthogonal labels, with zero ready and positive labels giving the age of a detection in checks. At every scheduled check apply **the same** controlled permutation after the reader update.

* Reader zero fixes the ready label and cycles $1,\ldots,m$.
* Reader one cycles $0,1,\ldots,m$.

Before check $j\le m$ only ages up to $j-1$ can be occupied. A ready branch in state one enters label 1. Old nonzero labels simply advance, whichever reader state they carry. No older amplitude can enter label 1 or 0 within the stated horizon. The joint evolution stays unitary. Reading age $a>0$ at the end identifies first check $m+1-a$. The memory has enough labels for all first times and a miss. When all have nonzero weight, any perfectly distinguishable memory-only encoding of those alternatives needs at least that dimension.

Write $k_i$ for the number of complete pairs between checks. On alternating input, if $p_i$ denotes the squared norm still ready just after check $i$, then

$$
p_0=1,\qquad p_i=p_{i-1}\cos^2(k_i\theta),\qquad
\Pr(\text{first at }i)=p_{i-1}\sin^2(k_i\theta).
$$

Indeed the ready branch re-enters each interval along reader zero. All older ages carry normalized rotations of their original reader-one amplitudes. The weights telescope to one with the miss included. Both constant drives give **zero** retained detections because every gap contains an even number of contacts.

These are the probabilities from the stipulated Born rule applied once to the final memory. The calculation keeps every branch. It derives no law selecting an individual one. For comparison see [Friedman, Kessler and Barkai on first detection](https://arxiv.org/abs/1603.02046) and [Facchi and Pascazio on repeated observations](https://arxiv.org/abs/0903.3297).

## Best spacing under a deadline

Take $\theta=\pi/(2n)$ and $T$ pairs in total. Allow as many checks as needed with each gap at most $b\le n$ pairs, including a final check. The optimal probability is

$$
1-\cos^{2\lfloor T/b\rfloor}(b\theta)\cos^2((T\bmod b)\theta).
$$

To minimize the miss, take as many full gaps as possible and one remainder if needed. For two unfinished gaps with angles $0<a\le y\le x$ and $x+a\le\pi/2$,

$$
\cos x\cos y-\cos(x+a)\cos(y-a)=\sin a\sin(x-y+a)\ge0.
$$

Move one pair at a time from the shorter to the longer until one empties or the other fills. Removing empty gaps preserves the product. This proves the optimum and gives a construction needing $\lceil T/b\rceil$ checks.

Perfect detection first becomes possible at $T=n$ if $b=n$. For $b<n$ every finite schedule misses with positive probability. To attain a fixed probability strictly between zero and one, the optimal time is of order $n^2/b$. Indeed the hit weight is at most $\sum_i(k_i\theta)^2\le bT\theta^2$. Conversely each full gap has hit probability conditional on survival at least $(b/n)^2$ by the chord bound for sine. Repetition gives the stated order. The clock controlling the spacing is supplied separately.

## A 32-contact comparison

Take $n=T=16$, so the largest unmonitored constant-one excitation is 0.96074%. All rows use the same initial state and 32 contacts.

| Contacts between checks | Checks | Alternating detection | Constant-one detection |
|---:|---:|---:|---:|
| 1 | 32 | 14.3123% | 26.5762% |
| 2 | 16 | 14.3123% | 0 |
| 4 | 8 | 26.6867% | 0 |
| 8 | 4 | 46.9210% | 0 |
| 16 | 2 | 75% | 0 |
| 32 | 1 | 100% | 0 |

For the first row, every symbol one contributes a survival factor $c^2$ and every zero contributes one. There are twice as many opportunities to trigger on constant one. The memory size changes with the number of checks. A larger common memory also works for every shorter test.

**Expiry is real.** Set $m=2$ and check once per $n$ alternating pairs. The reader then flips at each check. At checks 1, 2 and 3 the ages are 1, 2 and 0. An observer arriving one check late sees an empty memory despite the earlier detection. An indefinitely stable flag does not follow.

## Verification and disposition

The PCP-OS program evolves every signed joint amplitude through both contacts of each pair and applies the two controlled cycles. It uses three rational $(c,s)$ choices and all ordered partitions of one through seven pairs. Both constant inputs and the opposite alternating phase are checked internally. For constant one, each exact two-contact identity is checked and its common denominator cancelled before the next pair. The largest nonconstant denominator is $41^7$.

The host rebuilds each first-time path separately, then rotates the stored branch to the end. All **381 joint amplitude vectors** matched exactly, including signs. The host also checks the spacing optimum against exhaustive schedules in 560 small cases, the expiry example and four corrupted logs. The trigonometric table and spacing grid use floating point. Run `python -IBO firsthit_check.py` with an optional guest log or C output built with `-DHOST`.

Lean 4.19 with Mathlib checks weight conservation, the one-step spacing inequality, a split inequality, the reflection identity, repeated survival and the available-age arithmetic. The memory induction, resource statements and scheduling theorem are proved above.

**Retain conditionally.** A readable first time can be generated inside a finite unitary apparatus. A preparation, a clock, a capacity, a rule for reading and an observation window are explicit inputs. The next issue is whether dropping the time label and asking only for a persistent yes or no can remove the capacity cost.
